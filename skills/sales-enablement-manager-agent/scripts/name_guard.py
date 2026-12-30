#!/usr/bin/env python3
"""Flag names that must not appear in written sales material. Standard library only.

usage: name_guard.py --names customers.txt [--consent consented.txt] FILE [FILE ...]

customers.txt: one customer or person name per line (keep it private, out of version control).
consented.txt: names with written consent for written use.
Also flags greetings with a personal name and unfilled placeholders. Exit 1 when anything is found.
"""
import pathlib
import re
import sys

GREETING = re.compile(r"\b(Hi|Hello|Dear|Hey)\s+(Mr\.?|Mrs\.?|Ms\.?|Dr\.?\s+)?([A-Z][a-z]+)\b")
POLITE = {"Team", "There", "All", "Everyone", "Sir", "Madam", "Friend", "Friends"}
PLACEHOLDER = re.compile(r"<[^<>\n]{2,120}>|\[[A-Z_ ]{3,30}\]|\{\{[^}]+\}\}")


def load_list(path):
    if not path:
        return []
    return [l.strip() for l in pathlib.Path(path).read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")]


def scan(text, names, consented=()):
    ok = {c.lower() for c in consented}
    hits = []
    for i, line in enumerate(text.splitlines(), 1):
        for n in names:
            if n.lower() in ok:
                continue
            if re.search(r"(?<![\w])" + re.escape(n) + r"(?![\w])", line, re.I):
                hits.append((i, f"customer or person name without written consent: {n}"))
        m = GREETING.search(line)
        if m and m.group(3) not in POLITE:
            hits.append((i, f"greeting uses a personal name: {m.group(0)}"))
        for p in PLACEHOLDER.findall(line):
            hits.append((i, f"unfilled placeholder: {p}"))
    return hits


# Self-setup: project facts from .crew/ (a flag you type wins, then the saved key, then the built-in default).
CREW_SLUG = "sales-enablement-manager-agent"
CREW_KEYS = {'consent_file': ('--consent', None), 'names_file': ('--names', None)}


def _read_crew_keys(path):
    """Read `key: value` lines above the first `## ` heading of a .crew/ file. Missing file: no keys."""
    import re as _re
    keys = {}
    try:
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
    except OSError:
        return keys
    for line in text.splitlines():
        if line.startswith("## "):
            break
        m = _re.match(r"^\s*(?:[-*]\s+)?([A-Za-z0-9_]+):\s*(.+?)\s*$", line)
        if m:
            keys[m.group(1).lower()] = m.group(2)
    return keys


def _with_crew_profile(argv):
    """Take out --profile PATH (default .crew/profile.md) and fill flags the user did not type from the saved keys."""
    import os as _os
    path, rest, i = _os.path.join(".crew", "profile.md"), [], 0
    while i < len(argv):
        a = argv[i]
        if a == "--profile" and i + 1 < len(argv):
            path, i = argv[i + 1], i + 2
            continue
        if a.startswith("--profile="):
            path, i = a.split("=", 1)[1], i + 1
            continue
        rest.append(a)
        i += 1
    keys = _read_crew_keys(path)
    keys.update(_read_crew_keys(_os.path.join(_os.path.dirname(path) or ".", CREW_SLUG + ".md")))
    for key, (flag, sub) in CREW_KEYS.items():
        subs = (sub,) if isinstance(sub, str) else tuple(sub or ())
        if key not in keys or (subs and not any(x in rest for x in subs)) or "-h" in rest or "--help" in rest:
            continue
        if any(x == flag or x.startswith(flag + "=") for x in rest):
            continue
        rest += [flag, keys[key]]
    return rest


def main(argv):
    argv = _with_crew_profile(sys.argv[1:] if argv is None else list(argv))
    if "--names" not in argv:
        print(__doc__)
        return 2
    names = load_list(argv[argv.index("--names") + 1])
    consented = load_list(argv[argv.index("--consent") + 1]) if "--consent" in argv else []
    skip = {argv.index("--names"), argv.index("--names") + 1}
    if "--consent" in argv:
        skip |= {argv.index("--consent"), argv.index("--consent") + 1}
    files = [a for i, a in enumerate(argv) if i not in skip]
    total = 0
    for f in files:
        for line, msg in scan(pathlib.Path(f).read_text(encoding="utf-8"), names, consented):
            total += 1
            print(f"{f}:{line}: {msg}")
    print(f"name_guard: {total} finding(s)")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
