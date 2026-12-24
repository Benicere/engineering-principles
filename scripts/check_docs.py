"""Check the rule index and local documentation links without network access."""
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
rules = re.findall(r"^## (\d+) ·", (root / "00_RULES.md").read_text("utf-8"), re.M)
cases = re.findall(r"^\| (\d+) ·.*\]\(https://github.com/Benicere/[^/]+/blob/[a-f0-9]{40}/.+\) \|$",
                   (root / "CASOS.md").read_text("utf-8"), re.M)
if not rules or rules != cases or len(set(rules)) != len(rules):
    raise SystemExit(f"Rules and linked examples must match in order: {rules} vs {cases}")

for doc in root.glob("*.md"):
    # Templates contain example links that only exist in the consuming project.
    prose = re.sub(r"^```.*?^```\s*$", "", doc.read_text("utf-8"), flags=re.M | re.S)
    for link in re.findall(r"\]\(([^ )]+)\)", prose):
        if link.startswith(("https://", "http://", "#", "mailto:")):
            continue
        if not (root / link.split("#")[0]).exists():
            raise SystemExit(f"{doc.name}: missing target {link}")
print(f"{len(rules)} rules with linked examples. All local targets exist.")
