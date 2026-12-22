#!/usr/bin/env python3
"""Extract Wi-Fi Calling activation events from an iOS syslog capture.

Usage: filter-ios-log.py [--no-times] capture.txt > events.txt

Input is the text output of `idevicesyslog --no-colors`. Common identifiers are
masked, including IP addresses, formatted phone numbers and token-like strings.
This is a first pass, not anonymization: names, network names and unusual
formats can remain. Read every line before sharing it.

--no-times removes dates and times, and process, connection and request numbers.
The order of the lines still shows. Exact times can help an operator that has its
own records identify you.
Exit status: 0 events found, 1 none found, 2 wrong usage or unreadable file.
Requires Python 3.8+. No third-party modules.
"""
import ipaddress
import re
import sys

EVENTS = re.compile(
    r"Trust evaluate failure|TLS Trust result|MissingIntermediate|Response Status:"
    r"|getEntitlement abuse|VoWiFi (known result|Entitlement:|service disabled)|VoWiFi, switch state"
    r"|service is not provisioned|Returning generic error alert|Checking ePDG address"
    r"|handover detected|IMS registration state changed|RCS registered:"
    r"|(Beginning profile installation for|Removing profile|[Pp]rofile .* installed\.)"
    r"|not allowed in international roaming"
)
PROCESSES = re.compile(r" (CommCenter|trustd|profiled|Preferences)(\([^)]*\))?\[\d+\] ")
# SHA-256 of the public DigiCert intermediate. The iOS profile identifier is this value plus "a".
KNOWN_PUBLIC = "c8025f9fc65fdfc95b3ca8cc7867b9a587b5277973957917463fc813d0b625a9"
MASKS = [
    (re.compile(r"<mask\.hash: '[^']*'>"), "<mask.hash: redacted>"),
    (re.compile(r"(?i)\b(bearer|basic|digest)\s+[\w.~+/=-]{8,}"), r"\1 <token>"),
    (re.compile(r"\beyJ[\w-]+\.[\w-]+(?:\.[\w-]*)?"), "<token>"),
    (re.compile(r"(?i)\b((?:access|auth|refresh|id|push|session)?[_-]?(?:token|secret|password|passwd|api[_-]?key))"
                r"(\s*[=:]\s*)[\"']?(?!<)[^\s,;\"'}]{6,}[\"']?"), r"\1\2<token>"),
    (re.compile(r"\b[0-9A-Fa-f]{8}(?:-[0-9A-Fa-f]{4}){3}-[0-9A-Fa-f]{12}\b"), "<uuid>"),
    (re.compile(r"(?i)\b(sips?|tel):[^\s;>,\"]+"), r"\1:<redacted>"),
    (re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+"), "<address>"),
    (re.compile(r"(?<![0-9A-Fa-f:])(?:[0-9A-Fa-f]{2}[:-]){5}[0-9A-Fa-f]{2}(?![0-9A-Fa-f:])"), "<mac>"),
    (re.compile(r"\b0x[0-9a-fA-F]{6,}\b"), "<ptr>"),
    (re.compile(r"(?<![\w.])(?:\d{1,3}\.){3}\d{1,3}(?![\w.]*\d)"), "<ip>"),
    # Phone numbers written with separators, with or without a country code.
    (re.compile(r"(?<![\w.:])(?:\+?\d{1,3}[ .-]?)?(?:\(\d{3}\)|\d{3})[ .-]\d{3}[ .-]\d{4}(?!\w)"), "<number>"),
    (re.compile(r"\+\d(?:[ .()-]{0,2}\d){7,14}(?!\w)"), "<number>"),
    (re.compile(r"(?<![\w.])\+?\d{10,}(?!\w)"), "<number>"),
]
IPV6 = re.compile(r"(?<![\w:.])[0-9A-Fa-f:]*:[0-9A-Fa-f:]*:[0-9A-Fa-f:]*(?![\w:])")
LONG = re.compile(r"[A-Za-z0-9+/_=-]{32,}")


def mask_ipv6(match):
    try:
        ipaddress.IPv6Address(match.group())
    except ValueError:
        return match.group()
    return "<ip>"


def mask_long(match):
    text = match.group()
    if text.lower() in (KNOWN_PUBLIC, KNOWN_PUBLIC + "a") or not re.search(r"\d", text) or not re.search(r"[A-Za-z]", text):
        return text
    return "<token>"


def mask(line):
    for pattern, replacement in MASKS:
        line = pattern.sub(replacement, line)
    return LONG.sub(mask_long, IPV6.sub(mask_ipv6, line))


STAMP = re.compile(r"^[A-Z][a-z]{2} +\d+ \d\d:\d\d:\d\d(?:\.\d+)? ([^\[]+)\[\d+\](?: <\w+>:)?")
NUMBERS = [
    (re.compile(r"\bConnection \d+"), "Connection <n>"),
    (re.compile(r"\[C\d+(?:\.\d+)*"), "[C<n>"),
    (re.compile(r"(<uuid>>?)\.<\d+>"), r"\1.<n>"),
    (re.compile(r"issued today \d+ times"), "issued today <n> times"),
    (re.compile(r"^(CommCenter[^:]*:) \w\.\w (?=\S)"), r"\1 <context> "),
]


def without_times(line):
    """Drop the time and local counters. None if the time format is not known."""
    match = STAMP.match(line)
    if not match:
        return None
    line = f"{match.group(1)}:{line[match.end():]}"
    for pattern, replacement in NUMBERS:
        line = pattern.sub(replacement, line)
    return line


def main():
    arguments = sys.argv[1:]
    hide_times = "--no-times" in arguments
    files = [name for name in arguments if name != "--no-times"]
    if set(arguments) & {"-h", "--help"}:
        print(__doc__)
        return 0
    if len(files) != 1 or files[0].startswith("-"):
        print(__doc__, file=sys.stderr)
        return 2
    found = skipped = 0
    try:
        handle = open(files[0], encoding="utf-8", errors="replace")
    except OSError as error:
        print(f"cannot read the file: {error.strerror}", file=sys.stderr)
        return 2
    with handle:
        for line in handle:
            if not (PROCESSES.search(line) and EVENTS.search(line)):
                continue
            line = mask(line)
            if hide_times:
                line = without_times(line)
                if line is None:  # never print a line whose time was not understood
                    skipped += 1
                    continue
            sys.stdout.write(line)
            found += 1
    print(f"{found} matching lines", file=sys.stderr)
    if skipped:
        print(f"{skipped} lines left out: time format not recognized", file=sys.stderr)
    return 0 if found else 1


if __name__ == "__main__":
    sys.exit(main())
