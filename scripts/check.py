"""Look for private-looking text, broken links and entries missing from the index.

Run from anywhere in the repository: python3 scripts/check.py
It prints where a problem is and its kind, never the text itself, because
GitHub's logs for a public repository are public too.
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

PRIVATE = {
    "email address": r"[\w.+-]+@[\w-]+(?:\.[\w-]+)*\.[A-Za-z]{2,}",
    "JWT": r"eyJ[\w-]{10,}\.eyJ[\w-]{10,}",
    "provider key": r"\b(?:sk-[\w-]{16,}|sb_secret_\w{10,}|AIza[\w-]{30,}|GOCSPX-[\w-]{10,}"
    r"|gh[pousr]_\w{20,}|github_pat_\w{20,}|AKIA[A-Z0-9]{16}|xox[abpr]-[\w-]{10,})",
    "private key": r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
    "home folder path": r"/(?:Users|home)/[a-z][\w.-]+/",
}
ALLOWED_EMAIL = re.compile(
    r"^git@github\.com$|@(?:[\w-]+\.)*example\.(?:com|org|net)$|@users\.noreply\.github\.com$"
)
LINK = re.compile(r"\]\(([^)\s]+)\)")
FENCE = re.compile(r"^```.*?^```", re.M | re.S)


def tracked_files():
    # Tracked files plus new ones not yet added, but nothing ignored.
    out = subprocess.run(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
        cwd=ROOT, check=True, capture_output=True, text=True,
    ).stdout
    return [name for name in out.split("\0") if name and (ROOT / name).is_file()]


def anchors(text):
    titles = re.findall(r"^#+ (.+)$", FENCE.sub("", text), re.M)
    return {re.sub(r"[^\w\- ]", "", t.lower()).strip().replace(" ", "-") for t in titles}


def links(name, text):
    for target in LINK.findall(FENCE.sub("", text)):
        if re.match(r"[a-z]+:", target):
            continue
        path, _, anchor = target.partition("#")
        yield target, (ROOT / name).parent.joinpath(path).resolve() if path else ROOT / name, anchor


def main():
    problems = []
    files = tracked_files()
    for name in files:
        text = (ROOT / name).read_text(encoding="utf-8", errors="replace")
        for number, line in enumerate(text.splitlines(), 1):
            for kind, pattern in PRIVATE.items():
                for hit in re.findall(pattern, line):
                    if kind != "email address" or not ALLOWED_EMAIL.search(hit):
                        problems.append(f"{name}:{number}: possible {kind}")
        if not name.endswith(".md") or name.startswith("templates/"):
            continue
        for target, path, anchor in links(name, text):
            if not path.exists():
                problems.append(f"{name}: broken link to {target}")
            elif anchor and path.suffix == ".md" and anchor not in anchors(path.read_text()):
                problems.append(f"{name}: no such heading: {target}")

    indexed = {path for _, path, _ in links("README.md", (ROOT / "README.md").read_text())}
    for name in files:
        if re.match(r"(patterns|design|architecture|skills)/.+\.md$", name):
            is_entry = not name.startswith("skills/") or name.endswith("/SKILL.md") or name.count("/") == 1
            if is_entry and (ROOT / name).resolve() not in indexed:
                problems.append(f"{name}: not in the README index")

    print("\n".join(problems) or f"Checked {len(files)} files: nothing found.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
