"""Checks that every skill in skills/ is well formed, that the samples have
expectations, and that the analyzer's script still gives the expected flags
and counts on the samples.

Run from the repository folder:

    python3 tests/check_skills.py            # offline checks
    python3 tests/check_skills.py --online   # also checks every link opens

Needs only Python 3.9 or later, no extra packages.
"""

import json
import re
import subprocess
import sys
import unittest
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
ONLINE = "--online" in sys.argv
OWN_REPO_URL = "https://github.com/DynAax-AB/dynaax-d365fo-batch-skills"
SAMPLES = ROOT / "samples"
EXPECTED = SAMPLES / "expected-findings.md"
ANALYZER = SKILLS / "batch-job-analyzer"
SCRIPT = ANALYZER / "scripts" / "analyze-export.py"
TODAY = "2026-11-15"

REQUIRED_SECTIONS = [
    "## When to use this skill",
    "## Ask these first",
    "## How to work through it",
    "## How to answer",
    "## When to hand over to a person",
    "## Ground rules",
    "## Further reading (Microsoft Learn)",
]
NAME_PATTERN = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
LINK_PATTERN = re.compile(r"\[[^\]]*\]\((https?://[^)\s]+)\)")
ALLOWED_LINK_HOST = "https://learn.microsoft.com/"
CATEGORIES = [
    "Configuration issue",
    "Missing or incorrect query range",
    "Dependency problem",
    "Incorrect company context",
    "Parameter serialization problem",
    "Functional processing problem",
    "Performance issue",
]
EVIDENCE_LABELS = ["VERIFIED", "HYPOTHESIS", "MISSING EVIDENCE"]
RATINGS = ["Functional", "Operational", "Cosmetic"]
TEXT_SUFFIXES = {".md", ".py", ".json", ".yml", ".csv", ".txt"}


def skill_dirs():
    return sorted(p for p in SKILLS.iterdir() if p.is_dir())


def parse_frontmatter(text):
    """Reads the simple YAML used in SKILL.md: top-level keys plus one nested map."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError("SKILL.md must start with a '---' frontmatter line")
    try:
        end = lines.index("---", 1)
    except ValueError as exc:
        raise ValueError("frontmatter has no closing '---' line") from exc

    data, current_map = {}, None
    for line in lines[1:end]:
        if not line.strip():
            continue
        key, _, value = line.strip().partition(":")
        value = value.strip().strip('"')
        if line.startswith((" ", "\t")):
            if current_map is None:
                raise ValueError(f"indented line outside a map: {line!r}")
            current_map[key] = value
        elif value:
            data[key], current_map = value, None
        else:
            current_map = data[key] = {}
    return data, "\n".join(lines[end + 1 :])


def links_in(path):
    return LINK_PATTERN.findall(path.read_text(encoding="utf-8"))


def repo_files():
    return [p for p in ROOT.rglob("*") if p.is_file() and ".git" not in p.parts and "dist" not in p.parts]


class SkillChecks(unittest.TestCase):
    def test_there_are_skills(self):
        self.assertTrue(skill_dirs(), "no skill folders found under skills/")

    def test_frontmatter(self):
        for folder in skill_dirs():
            with self.subTest(skill=folder.name):
                meta, _ = parse_frontmatter((folder / "SKILL.md").read_text(encoding="utf-8"))
                name = meta.get("name", "")
                self.assertEqual(name, folder.name, "name must match the folder name")
                self.assertRegex(name, NAME_PATTERN)
                self.assertLessEqual(len(name), 64)

                description = meta.get("description", "")
                self.assertTrue(description, "description is missing")
                self.assertLessEqual(len(description), 1024, "description is too long")
                self.assertNotRegex(description, r"[<>]", "description must not contain < or >")

                self.assertEqual(meta.get("license"), "MIT")
                extra = meta.get("metadata", {})
                self.assertIsInstance(extra, dict, "metadata must be a map")
                status = extra.get("status", "")
                self.assertTrue(
                    status.startswith("draft") or status == "reviewed",
                    f"status must start with 'draft' or be 'reviewed', got {status!r}",
                )
                self.assertTrue(extra.get("checked-against"), "checked-against is missing")

    def test_body(self):
        for folder in skill_dirs():
            with self.subTest(skill=folder.name):
                text = (folder / "SKILL.md").read_text(encoding="utf-8")
                meta, body = parse_frontmatter(text)
                positions = [body.find(h) for h in REQUIRED_SECTIONS]
                for heading, pos in zip(REQUIRED_SECTIONS, positions):
                    self.assertNotEqual(pos, -1, f"missing section {heading!r}")
                self.assertEqual(positions, sorted(positions), "sections are out of order")
                self.assertLess(len(text.splitlines()), 500, "keep SKILL.md under 500 lines")
                if meta["metadata"]["status"].startswith("draft"):
                    self.assertIn("**Draft: Nurlin to review.**", body, "draft banner missing")

    def test_referenced_files_exist(self):
        for folder in skill_dirs():
            with self.subTest(skill=folder.name):
                text = (folder / "SKILL.md").read_text(encoding="utf-8")
                for ref in re.findall(r"`((?:references|assets|scripts)/[\w./-]+)`", text):
                    self.assertTrue((folder / ref).is_file(), f"{ref} is mentioned but missing")

    def test_test_questions(self):
        for folder in skill_dirs():
            with self.subTest(skill=folder.name):
                path = folder / "test-questions.md"
                self.assertTrue(path.is_file(), "test-questions.md is missing")
                questions = re.split(r"^### ", path.read_text(encoding="utf-8"), flags=re.M)[1:]
                self.assertTrue(3 <= len(questions) <= 5, f"need 3-5 questions, found {len(questions)}")
                for question in questions:
                    self.assertIn("Must cover:", question, f"no 'Must cover:' under {question.splitlines()[0]!r}")

    def test_skill_links_point_to_learn(self):
        for path in SKILLS.rglob("*.md"):
            for url in links_in(path):
                with self.subTest(file=str(path.relative_to(ROOT)), url=url):
                    self.assertTrue(url.startswith(ALLOWED_LINK_HOST), "skills link only to Microsoft Learn")
                    self.assertNotIn("?", url, "drop tracking or context parameters from links")

    def test_handovers_stay_in_this_repo(self):
        known = {p.name for p in skill_dirs()}
        for path in SKILLS.rglob("*.md"):
            text = path.read_text(encoding="utf-8")
            for name in re.findall(r"\b(batch-job-[a-z]+|d365-[a-z-]+)\b(?!\.json)", text):
                with self.subTest(file=str(path.relative_to(ROOT)), skill=name):
                    self.assertIn(name, known, "hands over to a skill that isn't in this repo")

    def test_no_long_dashes(self):
        for path in repo_files():
            if path.suffix in TEXT_SUFFIXES:
                with self.subTest(file=str(path.relative_to(ROOT))):
                    text = path.read_text(encoding="utf-8")
                    self.assertNotIn(chr(0x2014), text, "use commas, colons or full stops, not em dashes")
                    self.assertNotIn(chr(0x2013), text, "use 'to' or a hyphen, not en dashes")

    @unittest.skipUnless(ONLINE, "run with --online to check links")
    def test_links_open(self):
        urls = sorted({u for p in ROOT.rglob("*.md") if ".git" not in p.parts for u in links_in(p)})
        urls = [u for u in urls if "..." not in u and "<" not in u]
        # Links to this repo's own GitHub pages (badges, Actions) only open
        # once the repo is public, so they're left out.
        urls = [u for u in urls if not u.startswith(OWN_REPO_URL)]
        for url in urls:
            with self.subTest(url=url):
                request = urllib.request.Request(url, headers={"User-Agent": "skill-link-check"})
                try:
                    with urllib.request.urlopen(request, timeout=20) as response:
                        self.assertEqual(response.status, 200)
                except urllib.error.HTTPError as err:
                    self.fail(f"HTTP {err.code}")


class AnalyzerChecks(unittest.TestCase):
    def test_seven_categories_everywhere(self):
        for rel in ["SKILL.md", "assets/report-template.md"]:
            text = re.sub(r"\s+", " ", (ANALYZER / rel).read_text(encoding="utf-8"))
            for category in CATEGORIES:
                with self.subTest(file=rel, category=category):
                    self.assertIn(category, text)

    def test_causes_use_known_categories(self):
        text = (ANALYZER / "references" / "symptom-to-cause.md").read_text(encoding="utf-8")
        for row in re.findall(r"^\|[^|\n]+\|\s*([^|\n]+?)\s*\|[^|\n]+\|$", text, flags=re.M):
            if row in ("Category", "---"):
                continue
            with self.subTest(category=row):
                self.assertIn(row, CATEGORIES)

    def test_evidence_labels(self):
        for rel in ["SKILL.md", "assets/report-template.md"]:
            text = (ANALYZER / rel).read_text(encoding="utf-8")
            for label in EVIDENCE_LABELS:
                with self.subTest(file=rel, label=label):
                    self.assertIn(f"**{label}**", text)

    def test_comparison_ratings(self):
        folder = SKILLS / "batch-job-comparison"
        for rel in ["SKILL.md", "references/comparison-rules.md"]:
            text = (folder / rel).read_text(encoding="utf-8")
            for rating in RATINGS:
                with self.subTest(file=rel, rating=rating):
                    self.assertIn(rating, text)

    def test_script_only_reads(self):
        source = SCRIPT.read_text(encoding="utf-8")
        for banned in ["urllib", "socket", "http.client", "requests", "subprocess", "os.remove", "shutil"]:
            with self.subTest(banned=banned):
                self.assertNotIn(banned, source, "the script must stay local and read-only")
        for mode in re.findall(r"open\([^)]*?,\s*[\"']([rwax+bt]+)[\"']", source):
            self.assertNotRegex(mode, "[wax+]", "the script must not write files")


def run_script(*args):
    result = subprocess.run(
        [sys.executable, str(SCRIPT), *args, "--today", TODAY],
        cwd=ROOT, capture_output=True, text=True, check=False,
    )
    if result.returncode != 0:
        raise AssertionError(f"script failed: {result.stderr}")
    return json.loads(result.stdout)


def flag_set(output):
    return {(f["code"], f["severity"], f["source"]) for f in output["flags"]}


def expected_sections():
    """Returns {sample file name: section text} from expected-findings.md."""
    parts = re.split(r"^## ", EXPECTED.read_text(encoding="utf-8"), flags=re.M)[1:]
    return {p.splitlines()[0].strip(): p for p in parts}


def documented_flags(section):
    """Reads 'CODE (severity, source)' pairs from the Script flags line."""
    line = re.search(r"\*\*Script flags:\*\*(.+?)(?=\n- \*\*|\Z)", section, flags=re.S).group(1)
    line = re.sub(r"\s+", " ", line)
    return {(c, s, src.strip()) for c, s, src in re.findall(r"([A-Z_]{4,}) \((\w+), ([^)]+)\)", line)}


class SampleChecks(unittest.TestCase):
    def test_every_job_sample_has_expectations(self):
        jobs = sorted(p.name for p in SAMPLES.glob("*.json"))
        self.assertTrue(jobs, "no sample jobs found")
        self.assertEqual(sorted(expected_sections()), jobs, "samples and expected-findings.md differ")
        for section in expected_sections().values():
            self.assertIn("**Must find", section)
            self.assertIn("**Script flags:**", section)

    def test_every_sample_file_is_described(self):
        readme = (SAMPLES / "README.md").read_text(encoding="utf-8")
        for path in SAMPLES.iterdir():
            if path.name != "README.md":
                with self.subTest(sample=path.name):
                    self.assertIn(f"`{path.name}`", readme)

    def test_samples_say_synthetic(self):
        for path in SAMPLES.glob("*.json"):
            with self.subTest(sample=path.name):
                note = json.loads(path.read_text(encoding="utf-8")).get("_note", "")
                self.assertTrue(note.startswith("SYNTHETIC"), "JSON samples need a SYNTHETIC _note")
        for path in SAMPLES.glob("*.txt"):
            with self.subTest(sample=path.name):
                self.assertTrue(path.read_text(encoding="utf-8").startswith("SYNTHETIC"))

    def test_script_flags_match_expected_findings(self):
        for name, section in expected_sections().items():
            with self.subTest(sample=name):
                self.assertEqual(flag_set(run_script(f"samples/{name}")), documented_flags(section))

    def test_prod_job_headline(self):
        out = run_script("samples/batch-job-prod.json", "--expected", "samples/expected-orders.csv")
        self.assertEqual(flag_set(out), {("LATE_SELECTION_OFF", "high", "tasks[T1].query.lateSelection")})
        self.assertEqual(out["expectedRecords"], {
            "expectedCount": 31,
            "columns": ["Company", "CreatedDate", "Processed", "SalesId", "SalesStatus"],
            "processedCount": 12,
            "notProcessedCount": 19,
            "jobLastModified": "2026-10-06",
            "notProcessedCreatedAfterJobModified": 19,
            "processedCreatedAfterJobModified": 0,
            "companiesInExpected": ["USMF"],
        })
        task = out["tasks"][0]
        self.assertEqual((task["taskId"], task["lateSelection"], task["company"]), ("T1", False, "USMF"))
        self.assertTrue(out["tasks"][1]["packedParametersSupplied"])

    def test_test_job_has_late_selection_on(self):
        out = run_script("samples/batch-job-test.json")
        self.assertNotIn("LATE_SELECTION_OFF", {f["code"] for f in out["flags"]})
        self.assertTrue(out["tasks"][0]["lateSelection"])

    def test_exercise_job_planted_problems(self):
        out = run_script("samples/batch-job-exercise.json")
        self.assertEqual({f["code"] for f in out["flags"]}, {
            "NO_BATCH_GROUP", "RECURRENCE_ENDED", "MULTIPLE_COMPANIES", "FIXED_DATE_RANGE", "ORPHAN_CONSTRAINT",
        })
        self.assertEqual(sum(f["severity"] == "high" for f in out["flags"]), 3)

    def test_expected_counts_in_the_findings_file(self):
        section = expected_sections()["batch-job-prod.json"]
        for text in ["expected 31", "processed 12", "not processed 19", "2026-10-06",
                     "Missing or incorrect query range", "**Confidence:** High"]:
            with self.subTest(text=text):
                self.assertIn(text, section)

    def test_bad_today_is_refused(self):
        result = subprocess.run(
            [sys.executable, str(SCRIPT), "samples/batch-job-prod.json", "--today", "15/11/2026"],
            cwd=ROOT, capture_output=True, text=True, check=False,
        )
        self.assertNotEqual(result.returncode, 0)


def report_review_markers():
    markers = []
    for path in sorted(ROOT.rglob("*.md")):
        if ".git" in path.parts:
            continue
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if "REVIEW:" in line and "<!--" in line:
                markers.append(f"  {path.relative_to(ROOT)}:{number}")
    if markers:
        print(f"\n{len(markers)} REVIEW notes still open:")
        print("\n".join(markers))


if __name__ == "__main__":
    argv = [a for a in sys.argv if a != "--online"]
    result = unittest.main(argv=argv, exit=False, verbosity=2).result
    report_review_markers()
    sys.exit(0 if result.wasSuccessful() else 1)
