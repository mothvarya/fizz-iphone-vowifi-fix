"""Offline checks for the documentation: links, anchors, translations, evidence and privacy."""
import pathlib
import re
import unittest
import xml.etree.ElementTree as ElementTree

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKIP = {".git", "__pycache__", ".DS_Store", "_site", ".jekyll-cache", ".jekyll-metadata", ".sass-cache"}  # local files, see .gitignore
FILES = sorted(p for p in ROOT.rglob("*") if p.is_file() and not SKIP & set(p.relative_to(ROOT).parts))
PAGES = [p for p in FILES if p.suffix == ".md"]
README = ROOT / "README.md"
FRENCH = ROOT / "README.fr.md"
INDEXES = [ROOT / "docs" / "repository-index.md", ROOT / "docs" / "fr" / "repository-index.md"]
PAIRS = [(README, FRENCH), (ROOT / "evidence" / "README.md", ROOT / "evidence" / "README.fr.md")] + [
    (page, page.parent / "fr" / page.name) for page in sorted((ROOT / "docs").glob("*.md"))]
FENCE = re.compile(r"^```.*?^```[ \t]*$", re.M | re.S)
LINK = re.compile(r"\]\(([^)\s]+)\)|\b(?:src|srcset|href)=\"([^\"]+)\"")
QUOTE = re.compile(r"^(?:CommCenter|Preferences|trustd|profiled)\b[^`\n]*: .*$", re.M)


def text(page):
    return page.read_text(encoding="utf-8")


def links(page):
    prose = re.sub(r"(?<!\[)`[^`\n]*`(?!\])", "", FENCE.sub("", text(page)))
    return [a or b for a, b in LINK.findall(prose)]


def anchors(page):
    """Heading anchors as GitHub builds them."""
    found = []
    for heading in re.findall(r"^#{1,6} +(.+?) *$", FENCE.sub("", text(page)), re.M):
        plain = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", heading).replace("`", "").lower()
        slug = re.sub(r"[^\w\- ]", "", plain).replace(" ", "-")
        count = sum(1 for name in found if name == slug or re.fullmatch(re.escape(slug) + r"-\d+", name))
        found.append(f"{slug}-{count}" if count else slug)
    return found


def resolve(page, link):
    path, _, anchor = link.partition("#")
    return ((page.parent / path).resolve() if path else page), anchor


def targets(page):
    return {resolve(page, link)[0] for link in links(page) if not re.match(r"[a-z]+:", link)}


class Documentation(unittest.TestCase):
    def test_internal_links_and_anchors(self):
        for page in PAGES:
            for link in links(page):
                if re.match(r"[a-z]+:", link):
                    continue
                with self.subTest(page=str(page.relative_to(ROOT)), link=link):
                    self.assertFalse(link.startswith("/"), "use a relative link")
                    target, anchor = resolve(page, link)
                    self.assertTrue(target.is_file(), "missing file")
                    self.assertIn(ROOT, target.parents, "outside the repository")
                    if anchor:
                        self.assertIn(anchor, anchors(target), "missing anchor")

    def test_images_are_local(self):
        for page in PAGES:
            for source in re.findall(r"!\[[^\]]*\]\(([^)]+)\)|<img[^>]*src=\"([^\"]+)\"", text(page)):
                self.assertNotRegex("".join(source), r"^(https?:)?//", page.name)
            for tag in re.findall(r"<img[^>]*>", text(page)):
                self.assertIn("alt=", tag, page.name)

    def test_indexes_list_every_file(self):
        for index in INDEXES:
            listed = targets(index)
            self.assertEqual([], [str(p.relative_to(ROOT)) for p in FILES if p not in listed], index)

    def test_readmes_reach_documents_logs_and_tools(self):
        for readme, docs in ((README, "docs"), (FRENCH, "docs/fr")):
            linked = targets(readme)
            for folder in (docs, "evidence/logs", "evidence/tls", "evidence/screenshots", "tools"):
                for path in (ROOT / folder).iterdir():
                    if path.is_file():
                        self.assertIn(path.resolve(), linked, f"{readme.name}: {path.name}")

    def test_every_page_links_back(self):
        for english, french in PAIRS[1:]:
            self.assertIn(README, targets(english), english)
            self.assertIn(FRENCH, targets(french), french)
        self.assertLessEqual({README, FRENCH}, targets(ROOT / "SECURITY.md"))

    def test_translations_have_the_same_structure(self):
        def shape(page):
            body = text(page)
            prose = FENCE.sub("", body)
            return {
                "headings": [len(h) for h in re.findall(r"^(#{1,6}) ", prose, re.M)],
                "code": [b for b in FENCE.findall(body) if "ses.videotron.com:443 sends" not in b and "ses.videotron.com:443 envoie" not in b],
                "table rows": len(re.findall(r"^\|", prose, re.M)),
                "list items": len(re.findall(r"^(?:- |\d+\. )", prose, re.M)),
                "admonitions": re.findall(r"\[!\w+\]", prose),
                "images": [re.sub(r".*?(?:en|fr)?/([\w-]+\.\w+)$", r"\1", i) for i in re.findall(r"<img[^>]*src=\"([^\"]+)\"", prose)],
                "outside links": sorted(link for link in links(page) if link.startswith("http")),
            }

        for english, french in PAIRS:
            self.assertTrue(french.is_file(), french)
            self.assertIn(french, targets(english), "missing language switch")
            self.assertIn(english, targets(french), "missing language switch")
            left, right = shape(english), shape(french)
            for key in left:
                self.assertEqual(left[key], right[key], f"{english.relative_to(ROOT)}: {key}")
        self.assertEqual({f.name for f in (ROOT / "assets/en").iterdir()}, {f.name for f in (ROOT / "assets/fr").iterdir()})

    def test_no_absolute_times_or_dates(self):
        clock = re.compile(r"(?<![\d:+])\d{1,2}:\d\d:\d\d(?:\.\d+)?(?![\d:])|\b\d{1,2}:\d\d ?[AP]M\b|\b\d{1,2} h \d\d\b")
        date = re.compile(r"\b20\d\d-\d\d-\d\d|\b(?:Dec|December) \d{1,2}\b|\b\d{1,2} d[ée]cembre\b", re.I)
        address = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")
        for path in FILES:
            if path.suffix in {".png", ".crt"} or "tests" in path.parts or "tools" in path.parts:
                continue
            body = text(path)
            if path.name in {"server-leaf-certificate.txt", "intermediate-certificate.txt"}:
                body = re.sub(r"^not(?:Before|After)=.*$", "", body, flags=re.M)  # public certificate validity
            for pattern in (clock, date, address):
                self.assertIsNone(pattern.search(body), path)

    def test_no_sequence_or_local_numbers(self):
        """The evidence must not contain values that match one line in an operator's records."""
        private = [r"\b[TC]\+\d", r"\bConnection \d", r"CommCenter[^:\n]*: \w\.\w ", r"\w\[\d{2,}\]", r"\butun\d", r"issued today \d",
                   r"iPhone ?\d\d", r"\biOS \d", r"number (?:transfer|porting)", r"transfert de numéro", r"sip\.reg\.\w+\.\d"]
        for path in FILES:
            if path.suffix in {".png", ".crt"} or "tests" in path.parts or "tools" in path.parts:
                continue
            for pattern in private:
                self.assertNotRegex(text(path), pattern, path)

    def test_images_carry_no_metadata(self):
        for path in ROOT.rglob("*.png"):
            data, offset, kinds = path.read_bytes(), 8, set()
            while offset < len(data):
                size = int.from_bytes(data[offset:offset + 4], "big")
                kinds.add(data[offset + 4:offset + 8].decode("ascii"))
                offset += 12 + size
            self.assertLessEqual(kinds, {"IHDR", "PLTE", "tRNS", "IDAT", "IEND"}, path)

    def test_llms_txt_links(self):
        listed = targets(ROOT / "llms.txt")
        self.assertGreater(len(listed), 10)
        for path in listed:
            self.assertTrue(path.is_file(), path)

    def test_every_page_has_unique_site_metadata(self):
        config = text(ROOT / "_config.yml")
        entries = re.findall(r"path: ([\w./-]+\.md)\}\n    values:\n      title: \"(.+)\"\n      description: \"(.+)\"$", config, re.M)
        self.assertEqual(sorted(str(p.relative_to(ROOT)) for p in PAGES), sorted(path for path, _, _ in entries))
        self.assertEqual(len(entries), len({title for _, title, _ in entries}))
        self.assertEqual(len(entries), len({description for _, _, description in entries}))
        for path, title, description in entries:
            self.assertLessEqual(len(title), 70, path)
            self.assertLessEqual(len(description), 160, path)

    def test_site_addresses_drop_only_a_whole_index_name(self):
        # "index.html" alone would also cut the end of repository-index.html
        for name in ("_layouts/default.html", "sitemap.xml"):
            body = text(ROOT / name).replace('"', "'")
            self.assertIn("replace: '/index.html', '/'", body, name)
            self.assertNotIn("replace: 'index.html'", body, name)

    def test_quoted_log_lines_exist_in_evidence(self):
        evidence = set()
        for log in (ROOT / "evidence" / "logs").glob("*.log"):
            evidence.update(text(log).splitlines())
        quoted = [(page.name, line) for page in PAGES for line in QUOTE.findall(text(page))]
        self.assertTrue(quoted)
        for name, line in quoted:
            self.assertIn(line, evidence, name)

    def test_experiment_is_described_without_counts_or_order(self):
        exact = re.compile(r"A/B/A|\b\d+ (?:of|sur) \d+\b|\b0/4\b|\b5/5\b|\b0/7\b|three phases|trois phases", re.I)
        drawings = [path for path in (ROOT / "assets").rglob("*.svg")]
        for path in [*PAGES, ROOT / "llms.txt", ROOT / "_config.yml", *drawings]:
            self.assertIsNone(exact.search(text(path)), path.name)
        for page, condition in ((README, "| without the intermediate |"), (FRENCH, "| sans le certificat intermédiaire |")):
            self.assertIn(condition, text(page))

    def test_logs_are_marked_as_excerpts(self):
        for log in (ROOT / "evidence" / "logs").glob("*.log"):
            self.assertTrue(text(log).startswith("# De-identified and shortened excerpt."), log)

    def test_artwork_is_valid_and_self_contained(self):
        for path in (ROOT / "assets").rglob("*.svg"):
            ElementTree.parse(path)
            self.assertNotRegex(text(path).replace("http://www.w3.org/2000/svg", ""), r"https?://|<script|@import", path.name)

    def test_drawings_have_a_readable_phone_version(self):
        for language in ("en", "fr"):
            for phone in (ROOT / "assets" / language).glob("*-mobile.svg"):
                tree = ElementTree.parse(phone).getroot()
                scale = 343 / float(tree.get("width"))  # width of a page on a 375-pixel phone
                sizes = [float(node.get("font-size")) * scale for node in tree.iter() if node.get("font-size")]
                self.assertGreaterEqual(min(sizes), 12, phone.name)
        for page in PAGES:
            for name in re.findall(r"<img src=\"([^\"]*assets/(?:en|fr)/[\w-]+)\.svg\"", text(page)):
                self.assertIn(f'<source media="(max-width: 640px)" srcset="{name}-mobile.svg">', text(page), page.name)

    def test_lowercase_headings_except_in_formal_texts(self):
        formal = {"SECURITY.md", "vendor-report.md"}
        names = r"(?:CommCenter|DigiCert|Fizz|IMS|TLS|Wi-Fi|iPhone|iOS|NSURLErrorDomain)\b"
        for page in PAGES:
            for heading in re.findall(r"^#+ +(?:\d+\. )?(.+)$", FENCE.sub("", text(page)), re.M):
                if page.name in formal:
                    self.assertRegex(heading, r"^[A-ZÉ]", page.name)
                else:
                    self.assertRegex(heading, r"^\[?(?:[a-zéèêàç]|" + names + ")", page.name)

    def test_code_fences_are_closed(self):
        for page in PAGES:
            self.assertEqual(len(re.findall(r"^```", text(page), re.M)) % 2, 0, page.name)
            self.assertEqual(text(page).count("<details>"), text(page).count("</details>"), page.name)


if __name__ == "__main__":
    unittest.main()
