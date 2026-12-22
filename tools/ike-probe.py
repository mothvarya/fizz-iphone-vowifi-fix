#!/usr/bin/env python3
"""Send one IKE_SA_INIT to the Fizz ePDG and check the answer.

Usage: ike-probe.py [address ...]

Uses the IKE proposal from the iOS carrier bundle (AES-256, SHA2-256, DH group 2).
The reply is parsed and compared with the request. IKE_SA_INIT is not
authenticated, so a valid reply shows that something at this address speaks
IKEv2 and selected the offered algorithms. It does not prove who answered, and
it does not test SIM authentication, entitlement, IMS registration or calls.

Exit status: 0 at least one valid IKE_SA_INIT response, 1 none.
Requires Python 3.8+. No third-party modules.
"""
import hashlib
import os
import socket
import struct
import sys
import time

EPDG = "epdg.epc.mnc500.mcc302.pub.3gppnetwork.org"
PLACEHOLDER = "192.0.2.1"  # RFC 5737; forces NAT detection, as behind a home router
SA, KE, NONCE, NOTIFY = 33, 34, 40, 41
KE_LENGTH = 128  # DH group 2
# (type, identifier, key length) for encryption, PRF, integrity, DH group
OFFERED = {(1, 12, 256), (2, 5, None), (3, 12, None), (4, 2, None)}
ERRORS = {7: "INVALID_SYNTAX", 14: "NO_PROPOSAL_CHOSEN", 17: "INVALID_KE_PAYLOAD"}
COOKIE = 16390


class Invalid(ValueError):
    """The packet is not a valid answer to our request."""


def transform(last, kind, ident, attributes=b""):
    return struct.pack("!BBHBBH", last, 0, 8 + len(attributes), kind, 0, ident) + attributes


def payload(following, body):
    return struct.pack("!BBH", following, 0, 4 + len(body)) + body


def sa_body():
    transforms = (
        transform(3, 1, 12, struct.pack("!HH", 0x800E, 256))  # AES-CBC-256
        + transform(3, 2, 5)  # PRF HMAC-SHA2-256
        + transform(3, 3, 12)  # HMAC-SHA2-256-128
        + transform(0, 4, 2)  # MODP 1024
    )
    return struct.pack("!BBHBBBB", 0, 0, 8 + len(transforms), 1, 1, 0, 4) + transforms


def ike_sa_init(address, port):
    spi = os.urandom(8)

    def nat_hash(ip, udp_port):
        return hashlib.sha1(spi + bytes(8) + socket.inet_aton(ip) + struct.pack("!H", udp_port)).digest()

    def notify(kind, data):
        return struct.pack("!BBH", 0, 0, kind) + data

    body = payload(KE, sa_body())
    body += payload(NONCE, struct.pack("!HH", 2, 0) + b"\x7f" + os.urandom(KE_LENGTH - 1))
    body += payload(NOTIFY, os.urandom(32))
    body += payload(NOTIFY, notify(16388, nat_hash(PLACEHOLDER, 500)))
    body += payload(0, notify(16389, nat_hash(address, port)))
    return struct.pack("!8s8sBBBBII", spi, bytes(8), SA, 0x20, 34, 8, 0, 28 + len(body)) + body


def split_payloads(first, data):
    found, offset = [], 0
    while first:
        if offset + 4 > len(data):
            raise Invalid("truncated payload header")
        following, _, length = struct.unpack_from("!BBH", data, offset)
        if length < 4 or offset + length > len(data):
            raise Invalid("payload length out of range")
        found.append((first, data[offset + 4:offset + length]))
        first, offset = following, offset + length
    if offset != len(data):
        raise Invalid("data after the last payload")
    return found


def selected_transforms(body):
    if len(body) < 8:
        raise Invalid("SA payload too short")
    last, _, length, _, protocol, spi_size, count = struct.unpack_from("!BBHBBBB", body)
    if last != 0 or length != len(body) or protocol != 1 or spi_size != 0:
        raise Invalid("SA payload does not hold exactly one IKE proposal")
    chosen, offset = [], 8
    for index in range(count):
        if offset + 8 > len(body):
            raise Invalid("truncated transform")
        more, _, size, kind, _, ident = struct.unpack_from("!BBHBBH", body, offset)
        if size < 8 or offset + size > len(body) or more != (0 if index == count - 1 else 3):
            raise Invalid("malformed transform")
        attributes, key_length = body[offset + 8:offset + size], None
        if attributes:
            if len(attributes) != 4 or attributes[:2] != b"\x80\x0e":
                raise Invalid("unexpected transform attribute")
            key_length = struct.unpack("!H", attributes[2:])[0]
        chosen.append((kind, ident, key_length))
        offset += size
    if offset != len(body):
        raise Invalid("data after the last transform")
    return chosen


def parse_response(request, reply):
    """Return (True, text) for a valid SA response, (False, text) for a valid refusal."""
    if len(reply) < 28:
        raise Invalid("shorter than an IKE header")
    spi_i, spi_r, first, version, exchange, flags, message_id, length = struct.unpack_from("!8s8sBBBBII", reply)
    if spi_i != request[:8]:
        raise Invalid("initiator SPI does not match")
    if version >> 4 != 2 or exchange != 34 or message_id != 0:
        raise Invalid("not an IKEv2 IKE_SA_INIT message")
    if not flags & 0x20 or flags & 0x08:
        raise Invalid("not marked as a response from the responder")
    if length != len(reply):
        raise Invalid("length field does not match the packet")
    payloads = split_payloads(first, reply[28:])
    by_type = {}
    for kind, body in payloads:
        by_type.setdefault(kind, []).append(body)

    if SA not in by_type:
        for body in by_type.get(NOTIFY, []):
            if len(body) < 4:
                raise Invalid("notify payload too short")
            code = struct.unpack_from("!H", body, 2)[0]
            if code == COOKIE:
                return False, "gateway asked for a cookie"
            if code < 16384:
                return False, f"gateway refused: {ERRORS.get(code, f'error {code}')}"
        raise Invalid("neither an SA payload nor an error")

    if spi_r == bytes(8):
        raise Invalid("responder SPI is zero")
    if any(len(by_type.get(kind, [])) != 1 for kind in (SA, KE, NONCE)):
        raise Invalid("expected one SA, one KE and one nonce payload")
    chosen = selected_transforms(by_type[SA][0])
    if len(chosen) != len(OFFERED) or set(chosen) != OFFERED:
        raise Invalid("selected algorithms were not the ones offered")
    exchange_data = by_type[KE][0]
    if len(exchange_data) != 4 + KE_LENGTH or struct.unpack_from("!H", exchange_data)[0] != 2:
        raise Invalid("key exchange data does not match DH group 2")
    if not 16 <= len(by_type[NONCE][0]) <= 256:
        raise Invalid("nonce length out of range")
    return True, "valid IKE_SA_INIT response, offered algorithms selected"


def probe(address, port):
    marker = bytes(4) if port == 4500 else b""
    request = ike_sa_init(address, port)
    problem = "no reply"
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
        started = time.monotonic()
        try:
            sock.connect((address, port))  # drop packets from other addresses
            for _ in range(3):
                sock.send(marker + request)
                deadline = time.monotonic() + 2
                while (left := deadline - time.monotonic()) > 0:
                    sock.settimeout(left)
                    try:
                        packet = sock.recv(65535)
                    except socket.timeout:
                        break
                    if marker and not packet.startswith(marker):
                        problem = "invalid reply: missing non-ESP marker"
                        continue
                    try:
                        ok, text = parse_response(request, packet[len(marker):])
                    except Invalid as error:
                        problem = f"invalid reply: {error}"
                        continue
                    return ok, f"{text} ({len(packet)} bytes, {(time.monotonic() - started) * 1000:.0f} ms)"
        except OSError as error:
            return False, str(error)
    return False, problem


def main():
    if sys.argv[1:2] in (["-h"], ["--help"]):
        print(__doc__)
        return 0
    try:
        addresses = sys.argv[1:] or sorted(
            {info[4][0] for info in socket.getaddrinfo(EPDG, 500, socket.AF_INET, socket.SOCK_DGRAM)}
        )
    except OSError as error:
        print(f"cannot resolve {EPDG}: {error}", file=sys.stderr)
        return 1
    answered = False
    for address in addresses:
        for port in (500, 4500):
            ok, detail = probe(address, port)
            answered |= ok
            print(f"{address} udp/{port}: {detail}")
    return 0 if answered else 1


if __name__ == "__main__":
    sys.exit(main())
