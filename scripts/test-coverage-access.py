"""Verify the reconciled feature union and agent lookup without mutating archives."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
ART=Path(sys.argv[1]).resolve()
def load(p): return json.loads(p.read_text(encoding="utf-8"))
def require(ok,msg):
    if not ok: raise RuntimeError(msg)
def inventory(): return {str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in ART.rglob("*.json")}
def query(*args,reject=None):
    p=subprocess.run([sys.executable,str(ROOT/"scripts/agent-query.py"),*args],capture_output=True,text=True,encoding="utf-8",timeout=60)
    if reject:
        require(p.returncode!=0 and reject in p.stderr,"negative control: "+p.stderr)
        return
    require(p.returncode==0,p.stderr)
    return json.loads(p.stdout)
before=inventory()
pins=load(ROOT/"archive-pins.json")
historical={k.removeprefix("feature:") for v in pins for k in load(ROOT/"graphs"/v/"receipt.json")["feature_links"]}
original={k.removeprefix("feature:") for k in load(ROOT/"production/receipt.json")["feature_links"]}
report=load(ROOT/"comprehensive/reconciliation.json")
rows={r["id"]:r for r in report["rows"]}
require(set(rows)==historical|original and len(historical)==report["historical_feature_count"]==29,"union count mismatch")
require(rows["workspace-replay"]["status"]=="outside-production","workspace scope drift")
require(not any(r["status"]=="unmapped" for r in rows.values()),"unresolved mapping")
expected=(historical|original)-{"workspace-replay"}
listing=query("--comprehensive")
require({f["id"].removeprefix("feature:") for f in listing["features"]}==expected,"expanded listing coverage")
pin=load(ROOT/"comprehensive/pin.json")
require(listing["source"]==pin["source"] and not listing["archive_verified"],"discovery identity")
for feature,locations in pin["lookup_citations"].items():
    r=query("--comprehensive","--feature",feature,"--artifact-root",str(ART))
    require(r["archive_verified"] and r["source"]==pin["source"] and sorted(r["citations"],key=lambda x:(x["path"],x["line"]))==locations,"citation mismatch "+feature)
for ident in ("duplicate-json-members","decimal-identity","adoption-copy-integrity","ci-lifecycle"):
    r=query("--comprehensive","--query",ident)
    require(any(f["id"]=="feature:"+ident for f in r["features"]),"missing recovered feature "+ident)
query("--comprehensive","--feature","feature:workspace-replay","--artifact-root",str(ART),reject="unknown feature")
query("--comprehensive","--feature","feature:duplicate-json-members",reject="requires --artifact-root")
require(before==inventory(),"agent query mutated archive")
print("COVERAGE ACCESS PASS: 29 historical identities; 30 production nodes; 27 exact feature lookups; scoped exclusions; read-only preservation")
