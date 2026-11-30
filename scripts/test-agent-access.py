"""Exercise the public read-only agent entry point with actual replay artifacts."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
ART=Path(sys.argv[1]).resolve()

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def inventory():
    return {str(p):digest(p) for p in sorted(ART.rglob("*.json"))}

def require(ok,msg):
    if not ok: raise RuntimeError(msg)

def query(*args, reject=None):
    p=subprocess.run([sys.executable,str(ROOT/"scripts/agent-query.py"),*args],
                     capture_output=True,text=True,encoding="utf-8",timeout=60)
    if reject:
        require(p.returncode!=0 and reject in p.stderr,"negative control: "+p.stderr)
        return
    require(p.returncode==0,p.stderr)
    return json.loads(p.stdout)

before=inventory()
pins=json.loads((ROOT/"archive-pins.json").read_text(encoding="utf-8"))
for v,pin in pins.items():
    selector=["--version",v]
    listing=query(*selector)
    receipt=json.loads((ROOT/"graphs"/v/"receipt.json").read_text(encoding="utf-8"))
    require(listing["source"]==pin["source"] and not listing["archive_verified"],v+": discovery identity")
    require({f["id"] for f in listing["features"]}==set(receipt["feature_links"]),v+": feature IDs")
    feature="feature:workspace-replay" if v=="v0.0.2.5" else "feature:generated-indexes"
    matches=query(*selector,"--query",feature.upper())
    require([f["id"] for f in matches["features"]]==[feature],v+": search")
    result=query(*selector,"--feature",feature,"--artifact-root",str(ART))
    expected=json.loads((ART/v/"lookup.json").read_text(encoding="utf-8"))["citations"]
    require(result["archive_verified"] and result["citations"]==expected,v+": lookup")
production_pin=json.loads((ROOT/"production/pin.json").read_text(encoding="utf-8"))
listing=query("--production","--query","documentation")
require(any(f["id"]=="feature:production-documentation" for f in listing["features"]),"production discovery")
for feature,expected in production_pin["lookup_citations"].items():
    result=query("--production","--feature",feature,"--artifact-root",str(ART))
    require(result["archive_verified"] and result["source"]==production_pin["source"] and result["citations"]==expected,"production lookup")
query("--version","v0.0.2.999",reject="unknown historical version")
query("--production","--feature","feature:missing","--artifact-root",str(ART),reject="unknown feature")
query("--production","--feature","feature:historical-intelligence",reject="requires --artifact-root")
require(before==inventory(),"query mutated artifacts")
print("AGENT ACCESS PASS: 18 historical graph listings/searches/lookups; production discovery and all implementation lookups; negative controls; read-only artifact preservation")
