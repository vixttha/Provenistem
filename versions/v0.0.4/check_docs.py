"""Check approved documentation roster, neutral presentation and local links."""
import json,re
from pathlib import Path
from urllib.parse import unquote
root=Path(__file__).resolve().parent
m=json.loads((root/"manifest.json").read_text(encoding="utf-8"))
assert len(set(m["technique_ids"]))==50
assert [len(m[k]) for k in ("decisions","logical_sections","work_packages","acceptance_criteria")]==[20,24,24,30]
assert m["brand_assets"]==[] and not (root/"assets").exists()
count=0
for path in root.rglob("*.md"):
    text=path.read_text(encoding="utf-8")
    assert not re.search(r"!\[|<img\b|<svg\b",text,re.I), path
    for dest in re.findall(r"\]\(([^)\s]+)\)",text):
        if dest.startswith(("https://","http://")): continue
        target,_,fragment=dest.partition("#")
        file=(path.parent/unquote(target)).resolve() if target else path
        assert file.is_file(), (path,dest)
        if fragment:
            headings=re.findall(r"^#+ (.+)$",file.read_text(encoding="utf-8"),re.M)
            anchors={re.sub(r"[^a-z0-9 _-]","",h.lower()).replace(" ","-") for h in headings}
            assert fragment in anchors,(path,dest)
        count+=1
print(f"README static checks passed: 50 techniques, 24 topics, {count} local links, no images")
