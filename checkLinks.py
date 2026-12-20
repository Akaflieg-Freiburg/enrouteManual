#!/usr/bin/env python3
"""Check the links of the manual: are they valid, and do they point to the current address?

Usage, from anywhere:

    python3 checkLinks.py [--report FILE]

The program lets Sphinx check all links in the directory src and prints the problems. It
ends with exit code 0 if all is well, and with exit code 1 if there are problems; it then
also writes them to FILE, in Markdown. Once a week, .github/workflows/links.yml runs it.

There are two kinds of problems.

- Broken links. A link counts as broken only if it fails twice, with a break in between.
- Links that are redirected permanently. The server asks to use the new address. Temporary
  redirections are normal, for instance to the visitor's language, and are only printed.
  Links that occur only in GENERATED are not reported either: that file is generated in
  the repository of the app, mostly from data that belongs to Qt.

Servers that refuse automatic requests say nothing about the link. These links are printed,
but do not count as problems. The options for Sphinx are found in src/conf.py.
"""

import argparse
import collections
import json
import pathlib
import re
import subprocess
import sys
import tempfile
import time

ROOT = pathlib.Path(__file__).resolve().parent
SOURCE = ROOT / "src"
GENERATED = "src/11-appendix/licenses_overview.rst"

# Waiting time, in seconds, before broken links are checked again
RETRY_AFTER = 120

PERMANENT_REDIRECTIONS = (301, 308)

# Answers of servers that do not like automatic requests, as reported by Sphinx
REFUSALS = re.compile(r"(401|403|429) |unauthorized")


def run_sphinx():
    """Returns a dictionary that maps every link to what Sphinx says about it"""
    with tempfile.TemporaryDirectory() as directory:
        output = pathlib.Path(directory, "output.json")
        # Sphinx ends with exit code 1 if there are broken links
        process = subprocess.run((sys.executable, "-m", "sphinx", "-q", "-b", "linkcheck", SOURCE, directory),
                                 stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True)
        if process.returncode not in (0, 1) or not output.exists():
            sys.exit(f"Sphinx failed\n{process.stderr}")
        results = [json.loads(line) for line in output.read_text(encoding="utf-8").splitlines()]
    if not results:
        sys.exit("Did not find any links")
    return {result["uri"]: result for result in results}


def is_broken(result):
    return result["status"] in ("broken", "timeout") and not REFUSALS.match(result["info"])


def find_usages(links):
    """Returns a dictionary that maps every link to the places where it is used

    Sphinx does not know the right place if the link is in an included file.
    """
    result = collections.defaultdict(list)
    for file in sorted(SOURCE.rglob("*.rst")):
        for number, line in enumerate(file.read_text(encoding="utf-8").splitlines(), 1):
            for link in links:
                if re.search(re.escape(link) + r"(?![\w/?#&=%-]|\.\w)", line):
                    result[link].append(f"`{file.relative_to(ROOT).as_posix()}:{number}`")
    return result


def main():
    parser = argparse.ArgumentParser(description="Check the links of the manual")
    parser.add_argument("--report", type=pathlib.Path, help="write the problems to this file, if there are any")
    parser.add_argument("--retry-after", type=int, default=RETRY_AFTER, metavar="SECONDS",
                        help="waiting time before broken links are checked again (default: %(default)s)")
    arguments = parser.parse_args()

    results = run_sphinx()
    if any(map(is_broken, results.values())):
        print(f"Some links are broken, checking again in {arguments.retry_after} seconds", flush=True)
        time.sleep(arguments.retry_after)
        second = run_sphinx()
        results = {link: second.get(link, result) if is_broken(result) else result
                   for link, result in results.items()}

    broken = {}
    moved = {}
    for link, result in sorted(results.items()):
        status, info = result["status"], result["info"]
        if is_broken(result):
            broken[link] = info or "the link lacks https://, or the file does not exist"
        elif status == "redirected" and result["code"] in PERMANENT_REDIRECTIONS:
            moved[link] = info
        elif status == "redirected":
            print(f"  Redirected temporarily: {link} to {info}")
        elif status in ("broken", "ignored"):
            print(f"  Not checked: {link} – {info}")

    usages = find_usages([*broken, *moved])
    for link in list(moved):
        if usages[link] and all(place.startswith(f"`{GENERATED}:") for place in usages[link]):
            print(f"  Moved, but only used in {GENERATED}: {link} to {moved.pop(link)}")
    print(f"Checked {len(results)} links, {len(broken)} broken, {len(moved)} moved")
    text = ""
    for title, problems, word in (("Broken links", broken, "–"), ("Links that have moved", moved, "is now")):
        if problems:
            text += f"### {title}\n\n"
            for link, info in problems.items():
                text += f"- {link} {word} {info}. Used in: {', '.join(usages[link]) or 'unknown'}\n"
            text += "\n"
    if not text:
        print("All is well")
        return 0
    print("\n" + text)
    if arguments.report:
        arguments.report.write_text(text, encoding="utf-8")
    return 1


if __name__ == "__main__":
    sys.exit(main())
