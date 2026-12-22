"""Offline tests for log masking. Every identifier here is fictional or reserved."""
import importlib.util
import os
import pathlib
import subprocess
import sys
import unittest

PATH = pathlib.Path(__file__).resolve().parent.parent / "tools" / "filter-ios-log.py"
SPEC = importlib.util.spec_from_file_location("filter_ios_log", PATH)
log = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(log)

HIDDEN = {
    "phone": ["5145550123", "+15145550123", "514-555-0123", "514.555.0123", "514 555 0123", "(514) 555-0123",
              "+1 (514) 555-0123", "1-514-555-0123", "+49 30 5550 1234", "+44 20 7946 0958"],
    "SIM and device": ["001010123456789", "8900000000000000000", "89000000000000000000000000000000"],
    "IP": ["192.0.2.44", "2001:db8::1234", "2001:db8:0:0:0:0:0:1", "fe80::1"],
    "MAC": ["00:00:5e:00:53:01", "00-00-5E-00-53-01"],
    "address": ["user@example.org", "sip:user@ims.example", "tel:+15145550123"],
    "token": ["Bearer abcDEF123456789", "Authorization: Bearer abc.def-123456", "eyJhbGciOi.eyJzdWIiOi.c2lnbmF0dXJl",
              "token=s3cr3tvalue", "auth_token: 'zzzzYYYY1'", "password=hunter2hunter2",
              "dGhpc0lzQUZha2VUb2tlbkZvclRlc3RzMTIzNDU2Nzg5MA==", "0123456789abcdef0123456789abcdef01234567"],
    "UUID": ["123e4567-e89b-12d3-a456-426614174000"],
}
KEPT = [
    "Jan 01 00:00:01.000000 CommCenter[1] <Notice>: 1.1 Response Status: '<private>', Result: 1 (<private>), Status: '200' (<private>), ErrorCode: '0' (<private>)",
    "Jan 01 00:00:02.000000 CommCenter(CFNetwork)[1] <Notice>: Connection 7: TLS Trust result -9807",
    "Jan 01 00:00:03.000000 CommCenter[1] <Notice>: RCS registered: [kRegistered] over wifi (switchover=false)",
    "Jan 01 00:00:04.000000 CommCenter[1] <Notice>: 1.1 VoWiFi known result is --, reason CheckEntitlementsReason::kUserInitiated",
    "Jan 01 00:00:05.000000 profiled[2] <Notice>: Beginning profile installation for " + log.KNOWN_PUBLIC + "a",
]


class Masking(unittest.TestCase):
    def test_identifiers_are_hidden(self):
        for kind, values in HIDDEN.items():
            for value in values:
                for template in ("x: {} end", "x: [{}]", "x: '{}',", "{}"):
                    line = template.format(value)
                    with self.subTest(kind=kind, line=line):
                        masked = log.mask(line)
                        core = value.split()[-1].split("=", 1)[-1].strip("'") if kind == "token" else value
                        self.assertNotIn(core, masked)
                        if kind in ("phone", "SIM and device"):
                            self.assertNotRegex(masked, r"\d{4}")

    def test_evidence_is_unchanged(self):
        for line in KEPT:
            self.assertEqual(log.mask(line), line)

    def test_times_and_counters_are_removed(self):
        lines = [
            "Jan 01 00:00:01.000000 CommCenter(CFNetwork)[1] <Notice>: Connection 7: TLS Trust result -9807",
            "Jan  1 00:00:02.000000 CommCenter[1] <Notice>: 1.1 VoWiFi Entitlement:Allowed",
            "Jan  1 00:00:03 CommCenter[1] <Notice>: 1.1 getEntitlement abuse, issued today 3 times",
            "Jan  1 00:00:04 CommCenter(CFNetwork)[1] <Error>: Task <123e4567-e89b-12d3-a456-426614174000>.<5> failed",
        ]
        self.assertEqual([log.without_times(log.mask(line)) for line in lines], [
            "CommCenter(CFNetwork): Connection <n>: TLS Trust result -9807",
            "CommCenter: <context> VoWiFi Entitlement:Allowed",
            "CommCenter: <context> getEntitlement abuse, issued today <n> times",
            "CommCenter(CFNetwork): Task <<uuid>>.<n> failed",
        ])
        self.assertIsNone(log.without_times("2020-01-01 00:00:00 CommCenter[1] TLS Trust result 0"))

    def test_only_relevant_lines_are_selected(self):
        self.assertTrue(log.PROCESSES.search(KEPT[0]) and log.EVENTS.search(KEPT[0]))
        self.assertFalse(log.PROCESSES.search("Jan 01 00:00:00.000000 kernel()[0] <Notice>: TLS Trust result 0"))

    def test_exit_status(self):
        def status(*arguments):
            return subprocess.run([sys.executable, str(PATH), *arguments], capture_output=True).returncode

        self.assertEqual([status("--help"), status(), status("--unknown"), status("a", "b"), status("/nonexistent"), status(os.devnull)], [0, 2, 2, 2, 2, 1])



if __name__ == "__main__":
    unittest.main()
