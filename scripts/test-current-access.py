"""Independent current-production query and scope checks."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
ART=Path(sys.argv[1]).resolve()
def load(p): return json.loads(p.read_text(encoding="utf-8"))
def inventory(): return {str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in ART.rglob("*.json")}
def query(*args, reject=None):
    p=subprocess.run([sys.executable,str(ROOT/"scripts/agent-query.py"),*args],capture_output=True,text=True,encoding="utf-8",timeout=60)
    if reject:
        assert p.returncode!=0 and reject in p.stderr, p.stderr
        return
    assert p.returncode==0,p.stderr
    return json.loads(p.stdout)
before=inventory()
report=load(ROOT/"current-023/reconciliation.json")
seen=set()
for scope in ("legacy","forward"):
    folder=ROOT/"current-023"/scope
    pin=load(folder/"pin.json")
    listing=query("--current-023",scope)
    ids={f["id"].removeprefix("feature:") for f in listing["features"]}
    assert not seen&ids and ids==set(report["partitions"][scope])
    seen.update(ids)
    assert listing["source"]==pin["source"]==report["source"] and not listing["archive_verified"]
    for feature,locations in pin["lookup_citations"].items():
        got=query("--current-023",scope,"--feature",feature,"--artifact-root",str(ART))
        assert got["archive_verified"] and sorted(got["citations"],key=lambda r:(r["path"],r["line"]))==locations
    query("--current-023",scope,"--feature","feature:workspace-replay","--artifact-root",str(ART),reject="unknown feature")
    print("CURRENT AGENT ACCESS PASS "+scope,flush=True)
assert seen=={r["id"] for r in report["rows"] if r["status"]!="outside-production"} and len(seen)==39
assert inventory()==before
