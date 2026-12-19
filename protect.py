"""Check the Git index before commit and in CI. Never echo matched data."""
from pathlib import Path
import re
import subprocess
import sys

MEDIA = {"docs/setup-1.png": "2cbe3eaafca34b37d277586514aa81f6bf385a0f",
         "docs/setup-2.png": "f0f453650c8692ed196ab0bac82e7b2177a104fa",
         "docs/setup-3.png": "bd614845d5c6c3f28fb0059a05a7a6587e40e500",
         "banner.png": "352e986bb8e9e544c7894255c3a5df36faa7ff06",
         "logo.png": "4f8433f7cc864f9205e21d52627716c636558abe",
         "demo.mp4": "e7afdcd87d501c88b827f49489abac6831754e85"}
PUBLIC = set("""LICENSE .gitignore .github/FUNDING.yml .github/workflows/tests.yml
SKILL.md README.md PRIVACY.md CHANGELOG.md BEHAVIOR.md
CONTRIBUTING.md SECURITY.md ROADMAP.md CODE_OF_CONDUCT.md FAQ.md
.github/ISSUE_TEMPLATE.md .github/PULL_REQUEST_TEMPLATE.md
localize.py docs/pl.html docs/es.html docs/de.html docs/fr.html docs/pt.html docs/it.html
docs/README.md docs/index.html docs/calculator.html docs/examples.md docs/benchmarks.md
references/company-intelligence.md references/profile-and-discovery.md references/data-formats.md
references/documents-and-privacy.md references/compensation-interviews-monitoring.md
references/search-and-ranking.md build.py dashboard.py records.py test_applyrivet.py protect.py""".split())
RISK = re.compile(r"(?i)[\w.+-]+@[\w.-]+\.[a-z]{2,}|gh[pousr]_[\w]{24,}|github_pat_[\w]{20,}|sk-[\w-]{24,}|-----BEGIN [A-Z ]*PRIVATE KEY-----|(?:\+\d[ -]?)(?:\d[ -]?){9,14}\b|(?:salary|home address|phone|password|api_key)\s*[:=]\s*['\"]?[\w£$€]{4,}")
RISK = re.compile(RISK.pattern +
    r"|(?:AKIA|ASIA)[A-Z0-9]{16}|AIza[\w-]{35}|xox[baprs]-[\w-]{6,}"
    r"|\b(?:access[_-]?token|token)['\"]?\s*[:=]\s*['\"]?[^\s'\"]+"
    r"|\b[A-Z]{2}\d{2}(?:[ -]?[A-Z0-9]){11,30}\b"
    r"|\b07(?:[ -]?\d){9}\b")
BASELINE = "04e961549cbf579e385f7aed9fc5e390578d7a5c"
NOREPLY = re.compile(r"[\w.+-]+@(?:users\.)?noreply\.github\.com")


def git(*args):
    return subprocess.check_output(["git", *args], stderr=subprocess.DEVNULL)


def files(entries, cache, tree=False):
    for row in entries.decode().split("\0"):
        if not row:
            continue
        meta, name = row.split("\t", 1)
        mode, oid, stage = meta.split()
        if tree:
            oid, stage = stage, "0"
        if mode != "100644" or stage != "0":
            raise ValueError("unexpected index entry")
        if MEDIA.get(name) == oid:
            continue
        if name not in PUBLIC:
            raise ValueError("unexpected file or unreviewed media")
        if oid in cache:
            continue
        cache.add(oid)
        data = git("cat-file", "blob", oid).decode()
        if "\0" in data or RISK.search(data):
            raise ValueError("review file privately")


def history():
    if git("rev-parse", "--is-shallow-repository").strip() != b"false":
        raise ValueError("full checkout required")
    # Recheck all post-4.0 trees including merge parents and reverted changes.
    args = ["rev-list", "HEAD"]
    try:
        git("cat-file", "-e", BASELINE)
    except subprocess.CalledProcessError:
        pass  # Independent history: scan from the root.
    else:
        args.append("^" + BASELINE)
    cache = set()
    for rev in git(*args).decode().splitlines() or ["HEAD"]:
        author, committer, rest = git("show", "-s", "--format=%ae%n%ce%n%an%n%cn%n%B", rev).decode().split("\n", 2)
        if not NOREPLY.fullmatch(author) or not (NOREPLY.fullmatch(committer) or committer == "noreply" + "@" + "github.com"):
            raise ValueError("review identities")
        if RISK.search(NOREPLY.sub("", rest)):
            raise ValueError("review metadata")
        files(git("ls-tree", "-r", "-z", rev), cache, True)


def check():
    files(git("ls-files", "-s", "-z"), set())
    if "--ci" in sys.argv:
        history()
        return
    identities = [git("var", "GIT_" + who + "_IDENT").decode().rsplit("<", 1)[1].split(">")[0]
                  for who in ("AUTHOR", "COMMITTER")]
    if not all(NOREPLY.fullmatch(x) for x in identities):
        raise ValueError("use GitHub noreply")


if __name__ == "__main__":
    if sys.argv[1:] == ["--install"]:
        hook = Path(git("rev-parse", "--git-path", "hooks/pre-commit").decode().strip())
        hook.parent.mkdir(parents=True, exist_ok=True)
        with hook.open("x") as f:
            f.write("#!/bin/sh\nexec python3 -I protect.py\n")
        hook.chmod(0o755)
    else:
        try:
            check()
        except (ValueError, IndexError, subprocess.CalledProcessError):
            sys.exit("Privacy check failed. Review staged files, media and noreply identities locally.")
