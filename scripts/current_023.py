"""Build and replay the distinct production revision using unchanged Veraphify v0.0.9."""
import base64
import hashlib
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROD = ROOT / "current-023"
VERSION = "v0.0.2.23"
SCOPES=("legacy","forward")
REVIEW_REF="review/veraphify-production-reconciliation-023"
PROJECT = "vixttha/Provenistem"

def load(p):
    return json.loads(p.read_text(encoding="utf-8"))

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def require(ok, msg):
    if not ok:
        raise RuntimeError(msg)

def run(args, cwd=None):
    return subprocess.check_output([str(x) for x in args], cwd=cwd)

def cli(action, options, reject=None):
    p = subprocess.run(["node", str(ROOT/"veraphifiy.mjs"), action, *options], capture_output=True, text=True, encoding="utf-8", timeout=60)
    if reject:
        require(p.returncode != 0 and reject in p.stderr, "negative control failed: "+p.stderr)
        return
    require(p.returncode == 0, p.stderr)
    return json.loads(p.stdout)

def build(kit, out):
    from reconcile_current_023 import reconcile, SOURCE
    source=SOURCE
    out.mkdir(parents=True, exist_ok=False)
    os.environ["GRAPHIFY_QUERY_LOG_DISABLE"]="1"
    os.environ["PYTHONHASHSEED"]="0"
    with tempfile.TemporaryDirectory() as tmp:
        run(["git","init","-q",tmp])
        run(["git","-C",tmp,"fetch","-q","--no-tags","--depth=1","https://github.com/"+PROJECT+".git",source])
        require(run(["git","-C",tmp,"rev-parse","FETCH_HEAD"]).decode().strip()==source,"source mismatch")
        reconcile(tmp,out/"derived")
        for scope in SCOPES:
            manifest_path=out/"derived"/(scope+".json")
            evidence=out/scope/"evidence"
            manifest=load(manifest_path)
            subprocess.run([sys.executable,str(kit/"evidence_map.py"),str(manifest_path),str(evidence)],cwd=tmp,check=True)
            subprocess.run([sys.executable,str(kit/"evidence_map.py"),str(manifest_path),str(evidence),"--check"],cwd=tmp,check=True)
            base=["--archive",str(out/scope/"archive"),"--project",PROJECT,"--version",VERSION,"--source",source]
            imported=cli("import",base+["--checkout",tmp,"--evidence",str(evidence)])
            pin={k:imported[k] for k in ("source","archive_sha256","graph_sha256","receipt_sha256")}
            expected={}
            for feature in manifest["features"]:
                if "implemented_in" not in feature:
                    continue
                locations=[]
                for ref in feature["implemented_in"]:
                    raw=run(["git","-C",tmp,"show",source+":"+ref["path"]]).decode("utf-8")
                    matches=[n for n,line in enumerate(raw.split("\n"),1) if line.strip()==ref["anchor"]]
                    require(len(matches)==1,"ambiguous physical location")
                    locations.append({"path":ref["path"],"line":matches[0]})
                expected["feature:"+feature["id"]]=sorted(locations,key=lambda r:(r["path"],r["line"]))
            pin["lookup_citations"]=expected
            (evidence/"pin.json").write_bytes((json.dumps(pin,indent=2)+"\n").encode())
    replay(out)
    if not strict_mode():
        for name,path in payloads(out).items():
            encoded=base64.b64encode(path.read_bytes()).decode("ascii")
            chunks=[encoded[i:i+4096] for i in range(0,len(encoded),4096)]
            for i,chunk in enumerate(chunks):
                print(f"CURRENT_PAYLOAD {name} {i+1}/{len(chunks)} {chunk}",flush=True)

def payloads(out):
    result={"reconciliation.json":out/"derived"/"reconciliation.json"}
    for scope in SCOPES:
        result[scope+"/manifest.json"]=out/"derived"/(scope+".json")
        for name in ("graph","receipt","pin"):
            result[scope+"/"+name+".json"]=out/scope/"evidence"/(name+".json")
    return result

def strict_mode():
    files=[PROD/name for name in payloads(Path(".")).keys()]
    present=[p.is_file() for p in files]
    if all(present): return True
    require(not any(present),"partial durable reconciliation inventory")
    require(os.environ.get("GITHUB_REF_NAME")==REVIEW_REF and os.environ.get("GITHUB_EVENT_NAME")=="push","collection mode only on isolated review push")
    return False

def replay_scope(out,scope):
    evidence=out/scope/"evidence"
    pin=load(evidence/"pin.json")
    manifest=load(out/"derived"/(scope+".json"))
    require(pin["source"]==manifest["source_commit"],"source pin mismatch")
    require(set(pin["lookup_citations"])=={"feature:"+f["id"] for f in manifest["features"] if "implemented_in" in f},"incomplete implementation coverage")
    archive=out/scope/"archive"
    before={p.name:digest(p) for p in archive.glob("*.json")}
    require(len(before)==1,"production archive must be isolated")
    for name in ("graph","receipt"):
        require(digest(evidence/(name+".json"))==pin[name+"_sha256"],"evidence hash mismatch")
    base=["--archive",str(archive),"--project",PROJECT,"--version",VERSION]
    options=base+["--source",pin["source"],"--archive-sha256",pin["archive_sha256"]]
    result=cli("verify",options)
    require(all(result[k]==pin[k] for k in ("source","graph_sha256","receipt_sha256","archive_sha256")),"verification pin mismatch")
    for feature,expected in pin["lookup_citations"].items():
        got=cli("lookup",options+["--feature",feature])
        require(got["source"]==pin["source"] and sorted(got["citations"],key=lambda r:(r["path"],r["line"]))==expected,"citation mismatch: "+feature)
    cli("verify",base+["--source",pin["source"],"--archive-sha256","0"*64],reject="Archive SHA-256 mismatch")
    cli("verify",base+["--source","0"*40,"--archive-sha256",pin["archive_sha256"]],reject="Archive source commit mismatch")
    require(before=={p.name:digest(p) for p in archive.glob("*.json")},"archive modified")
    print("CURRENT REPLAY PASS "+scope+": "+str(len(pin["lookup_citations"]))+" exact implementation lookups",flush=True)

def replay(out):
    report=load(out/"derived"/"reconciliation.json")
    from reconcile_current_023 import SOURCE
    require(report["source"]==SOURCE,"reconciliation source mismatch")
    expected={r["id"] for r in report["rows"] if r["status"]!="outside-production"}
    actual=set()
    for scope in SCOPES:
        manifest=load(out/"derived"/(scope+".json"))
        ids={f["id"] for f in manifest["features"]}
        require(not actual&ids and ids==set(report["partitions"][scope]),"partition mismatch")
        actual.update(ids)
        replay_scope(out,scope)
    require(actual==expected and len(actual)==39 and len(report["rows"])==40,"full identity coverage mismatch")
    strict=strict_mode()
    if strict:
        for name,path in payloads(out).items():
            require(path.read_bytes()==(PROD/name).read_bytes(),"durable current evidence mismatch: "+name)
    print("CURRENT ALL PASS: 39 product identities, 1 workspace exclusion; strict="+str(strict),flush=True)

if __name__=="__main__":
    mode=sys.argv[1]
    if mode=="build": build(Path(sys.argv[2]).resolve(),Path(sys.argv[3]).resolve())
    elif mode=="replay": replay(Path(sys.argv[2]).resolve())
    else: raise SystemExit("unknown mode")
