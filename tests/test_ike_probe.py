"""Offline tests for the IKE response parser. All packets are built here."""
import importlib.util
import os
import pathlib
import struct
import unittest

PATH = pathlib.Path(__file__).resolve().parent.parent / "tools" / "ike-probe.py"
SPEC = importlib.util.spec_from_file_location("ike_probe", PATH)
ike = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ike)

REQUEST = ike.ike_sa_init("192.0.2.10", 500)


def packet(payloads, spi_i=None, spi_r=b"RESPONSE", version=0x20, exchange=34, flags=0x20, message_id=0, length=None):
    kinds = [kind for kind, _ in payloads] + [0]
    body = b"".join(ike.payload(kinds[i + 1], data) for i, (_, data) in enumerate(payloads))
    size = 28 + len(body) if length is None else length
    header = struct.pack("!8s8sBBBBII", spi_i or REQUEST[:8], spi_r, kinds[0], version, exchange, flags, message_id, size)
    return header + body


def good(sa=None, ke=None, nonce=None):
    return [
        (ike.SA, ike.sa_body() if sa is None else sa),
        (ike.KE, struct.pack("!HH", 2, 0) + os.urandom(128) if ke is None else ke),
        (ike.NONCE, os.urandom(32) if nonce is None else nonce),
    ]


def notify(code):
    return [(ike.NOTIFY, struct.pack("!BBH", 0, 0, code))]


class Response(unittest.TestCase):
    def rejected(self, reply, text):
        with self.assertRaisesRegex(ike.Invalid, text):
            ike.parse_response(REQUEST, reply)

    def test_request_is_well_formed(self):
        self.assertEqual(struct.unpack_from("!I", REQUEST, 24)[0], len(REQUEST))
        kinds = [kind for kind, _ in ike.split_payloads(REQUEST[16], REQUEST[28:])]
        self.assertEqual(kinds, [33, 34, 40, 41, 41])
        self.assertEqual(set(ike.selected_transforms(ike.sa_body())), ike.OFFERED)

    def test_valid_response(self):
        self.assertTrue(ike.parse_response(REQUEST, packet(good()))[0])
        extra = good() + [(43, b"vendor")] + notify(16388)
        self.assertTrue(ike.parse_response(REQUEST, packet(extra))[0])

    def test_refusals_are_not_success(self):
        for code, name in ((14, "NO_PROPOSAL_CHOSEN"), (17, "INVALID_KE_PAYLOAD"), (99, "error 99"), (16390, "cookie")):
            ok, text = ike.parse_response(REQUEST, packet(notify(code), spi_r=bytes(8)))
            self.assertFalse(ok)
            self.assertIn(name, text)

    def test_header(self):
        self.rejected(b"\0" * 27, "shorter")
        self.rejected(packet(good(), spi_i=b"NOTOURS!"), "SPI does not match")
        self.rejected(packet(good(), spi_r=bytes(8)), "responder SPI")
        self.rejected(packet(good(), version=0x10), "not an IKEv2")
        self.rejected(packet(good(), exchange=35), "not an IKEv2")
        self.rejected(packet(good(), message_id=1), "not an IKEv2")
        self.rejected(packet(good(), length=20), "length field")
        self.rejected(REQUEST, "not marked as a response")

    def test_payload_chain(self):
        self.rejected(packet(good())[:-1], "length field")
        broken = bytearray(packet(good()))
        broken[30:32] = b"\xff\xff"
        self.rejected(bytes(broken), "payload length")
        broken[30:32] = b"\x00\x00"
        self.rejected(bytes(broken), "payload length")
        self.rejected(packet(good() + good()[:1]), "expected one SA")
        self.rejected(packet(good()[:2]), "expected one SA")
        self.rejected(packet([(43, b"vendor")]), "neither an SA")

    def test_selected_algorithms(self):
        weaker = bytearray(ike.sa_body())
        weaker[18:20] = struct.pack("!H", 128)  # key length 128 instead of 256
        self.rejected(packet(good(sa=bytes(weaker))), "not the ones offered")
        self.rejected(packet(good(sa=ike.sa_body()[:-8])), "exactly one IKE proposal")
        self.rejected(packet(good(ke=struct.pack("!HH", 14, 0) + bytes(256))), "DH group 2")
        self.rejected(packet(good(nonce=b"short")), "nonce length")

    def test_random_input_never_crashes(self):
        valid = packet(good())
        for _ in range(3000):
            data = bytearray(valid)
            for position in os.urandom(3):
                data[position % len(data)] = os.urandom(1)[0]
            try:
                ike.parse_response(REQUEST, bytes(data[: len(data) - os.urandom(1)[0] % 40]))
            except ike.Invalid:
                pass


if __name__ == "__main__":
    unittest.main()
