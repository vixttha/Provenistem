"""Build and replay seven forward checkpoint maps using the unchanged native Veraphify CLI."""
import base64
import hashlib
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROD = None
VERSION = None
VERSIONS = tuple("v0.0.2." + str(n) for n in range(17, 24))
REVIEW_REF = "review/veraphify-history-through-023"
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

def build(kit, out, strict):
    manifest_path=PROD/"manifest.json"
    manifest=load(manifest_path)
    source=manifest["source_commit"]
    out.mkdir(parents=True, exist_ok=False)
    evidence=out/"evidence"
    os.environ["GRAPHIFY_QUERY_LOG_DISABLE"]="1"
    os.environ["PYTHONHASHSEED"]="0"
    with tempfile.TemporaryDirectory() as tmp:
        run(["git","init","-q",tmp])
        run(["git","-C",tmp,"fetch","-q","--no-tags","--depth=1","https://github.com/"+PROJECT+".git",source])
        require(run(["git","-C",tmp,"rev-parse","FETCH_HEAD"]).decode().strip()==source,"source mismatch")
        subprocess.run([sys.executable,str(kit/"evidence_map.py"),str(manifest_path),str(evidence)],cwd=tmp,check=True)
        subprocess.run([sys.executable,str(kit/"evidence_map.py"),str(manifest_path),str(evidence),"--check"],cwd=tmp,check=True)
        base=["--archive",str(out/"archive"),"--project",PROJECT,"--version",VERSION,"--source",source]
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
            expected["feature:"+feature["id"]]=locations
        pin["lookup_citations"]=expected
        (evidence/"pin.json").write_bytes((json.dumps(pin,indent=2)+"\n").encode())
    replay(out, strict)

def replay(out, strict):
    evidence=out/"evidence"
    pin=load(evidence/"pin.json")
    if strict:
        require(pin==load(PROD/"pin.json"),"durable forward pin mismatch")
    manifest=load(PROD/"manifest.json")
    require(pin["source"]==manifest["source_commit"],"source pin mismatch")
    require(set(pin["lookup_citations"])=={"feature:"+f["id"] for f in manifest["features"] if "implemented_in" in f},"incomplete implementation coverage")
    archive=out/"archive"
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
        require(got["source"]==pin["source"] and got["citations"]==expected,"citation mismatch: "+feature)
    cli("verify",base+["--source",pin["source"],"--archive-sha256","0"*64],reject="Archive SHA-256 mismatch")
    cli("verify",base+["--source","0"*40,"--archive-sha256",pin["archive_sha256"]],reject="Archive source commit mismatch")
    require(before=={p.name:digest(p) for p in archive.glob("*.json")},"archive modified")
    if strict:
        for name in ("graph","receipt","pin"):
            require((PROD/(name+".json")).is_file(),"committed forward evidence absent: "+name)
            require((PROD/(name+".json")).read_bytes()==(evidence/(name+".json")).read_bytes(),"committed forward bytes mismatch: "+name)
    print("FORWARD REPLAY PASS "+VERSION+": "+str(len(pin["lookup_citations"]))+" exact implementation lookups; strict="+str(strict),flush=True)

def strict_mode():
    states = [(ROOT/"forward"/version/(name+".json")).is_file()
              for version in VERSIONS for name in ("graph","receipt","pin")]
    if all(states):
        return True
    require(not any(states), "partial durable forward evidence inventory")
    require(os.environ.get("GITHUB_REF_NAME") == REVIEW_REF
            and os.environ.get("GITHUB_EVENT_NAME") == "push",
            "collection mode only allowed on isolated review push")
    return False

def main():
    global PROD, VERSION
    mode = sys.argv[1]
    if mode == "build":
        kit, output = Path(sys.argv[2]).resolve(), Path(sys.argv[3]).resolve()
    elif mode == "replay":
        output = Path(sys.argv[2]).resolve()
    else:
        raise SystemExit("unknown mode")
    strict = strict_mode()
    for version in VERSIONS:
        VERSION = version
        PROD = ROOT/"forward"/version
        if mode == "build":
            build(kit, output/version, strict)
            if not strict:
                # Exact public graph, receipt and pin bytes for connector readback;
                # the workflow artifact remains the authoritative replay payload.
                for name in ("graph","receipt","pin"):
                    data = (output/version/"evidence"/(name+".json")).read_bytes()
                    encoded = base64.b64encode(data).decode("ascii")
                    chunks = [encoded[i:i+4096] for i in range(0,len(encoded),4096)]
                    for index,chunk in enumerate(chunks):
                        print(f"FORWARD_PAYLOAD {version} {name} {index+1}/{len(chunks)} {chunk}", flush=True)
        else:
            replay(output/version, strict)
    print("FORWARD ALL PASS: seven exact checkpoint archives; strict="+str(strict),flush=True)

if __name__=="__main__":
    main()
