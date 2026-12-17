"""Check selected local Markdown links without requests or reading media."""
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote, urlsplit

root = Path(__file__).resolve().parents[2]
paths = sys.argv[1:] or subprocess.check_output(
    ["git", "ls-files", "*.md"], cwd=root, text=True, encoding="utf-8"
).splitlines()
issues = []
links = 0
for name in paths:
    source = root / name
    if not source.is_file() or source.is_symlink():
        issues.append(f"{name}: expected regular Markdown file")
        continue
    text = source.read_text(encoding="utf-8")
    if not text.strip():
        issues.append(f"{name}: empty document")
    if name == "AGENTS.md" and len(text.splitlines()) > 80:
        issues.append("AGENTS.md: exceeds 80 lines")
    fence = None
    for line in text.splitlines():
        marker = re.match(r"^\s*(`{3,}|~{3,})", line)
        if marker:
            delimiter = marker.group(1)[0]
            if fence is None:
                fence = delimiter
            elif fence == delimiter:
                fence = None
            continue
        if fence:
            continue
        for href in re.findall(r"!?\[[^\]]*\]\(([^)]+)\)", line):
            href = href.strip().strip("<>")
            parsed = urlsplit(href)
            if parsed.scheme or parsed.netloc or not parsed.path:
                continue
            target = (source.parent / unquote(parsed.path)).resolve()
            if not target.is_relative_to(root) or not target.exists():
                issues.append(f"{name}: missing or external local link: {href}")
            links += 1
for issue in issues:
    print(issue)
print(f"Checked {len(paths)} Markdown documents and {links} local links; issues={len(issues)}")
raise SystemExit(bool(issues))
