"""Bounded static check of the no-branding candidate, not visual certification."""
import json
import re
from pathlib import Path

root = Path(__file__).resolve().parent
text = (root / "README.md").read_text(encoding="utf-8")
manifest = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
assert text.startswith("# Provenistem\n")
assert not re.search(r"!\[|<img\b|<svg\b", text, re.I)
assert not (root / "assets").exists()
assert manifest["brand_identity"]["assets"] == []
assert manifest["provisional_visuals"] is False
assert len(set(manifest["technique_ids"])) == 48
assert len(manifest["logical_sections"]) == 22
assert len(manifest["work_packages"]) == 16
assert len(manifest["acceptance_criteria"]) == 15
assert len(manifest["technique_dispositions"]["deferred"]) == 2
for index, stage in enumerate(("Discuss", "Propose", "Review", "Record", "Explore"), 1):
    assert f"{index}. **{stage}**" in text
print("Neutral README checks passed: plain title, no images/assets, five text stages, inherited scope")
