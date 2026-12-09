"""Read-only discovery and exact lookup for one pinned Provenistem graph."""
import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROJECT = "vixttha/Provenistem"

def require(ok, msg):
    if not ok:
        raise ValueError(msg)

def load(p):
    return json.loads(p.read_text(encoding="utf-8"))

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def select(version, production, comprehensive=False, current=None, current_029=None):
    if current_029 is not None:
        require(current is None and version is None and not production and not comprehensive and current_029 in ('legacy','forward'), 'select one scope')
        version = 'v0.0.2.29'
        folder = ROOT/'current-029'/current_029
        pin = load(folder/'pin.json')
        manifest = load(folder/'manifest.json')
        scope = 'current-029-'+current_029
    elif current is not None:
        require(version is None and not production and not comprehensive and current in ('legacy','forward'), 'select one scope')
        version = 'v0.0.2.23'
        folder = ROOT/'current-023'/current
        pin = load(folder/'pin.json')
        manifest = load(folder/'manifest.json')
        scope = 'current-023-'+current
    elif comprehensive:
        require(version is None and not production,"select one scope")
        version = "v0.0.2.16"
        folder = ROOT/"comprehensive"
        pin = load(folder/"pin.json")
        manifest = load(folder/"manifest.json")
        scope = "comprehensive"
    elif production:
        require(version is None,"select one scope")
        version = "v0.0.2.16"
        folder = ROOT/"production"
        pin = load(folder/"pin.json")
        manifest = load(folder/"manifest.json")
        scope = "production"
    else:
        pins = load(ROOT/"archive-pins.json")
        if version in pins:
            folder = ROOT/"graphs"/version
            pin = pins[version]
            manifest = load(ROOT/"manifests"/(version+".json"))
            scope = "historical"
        else:
            require(version in tuple("v0.0.2."+str(n) for n in range(17,24)),
                    "unknown historical version")
            folder = ROOT/"forward"/version
            pin = load(folder/"pin.json")
            manifest = load(folder/"manifest.json")
            scope = "forward"
    require(manifest["repository"]==PROJECT and manifest["source_commit"]==pin["source"],"manifest identity mismatch")
    for name in ("graph","receipt"):
        require(digest(folder/(name+".json"))==pin[name+"_sha256"],"committed "+name+" digest mismatch")
    graph, receipt = load(folder/"graph.json"), load(folder/"receipt.json")
    require(graph["built_at_commit"]==receipt["source_commit"]==pin["source"] and receipt["repository"]==PROJECT,"graph identity mismatch")
    require(receipt["graph_sha256"]==pin["graph_sha256"] and receipt["mcp_verified"] is True,"receipt mismatch")
    features = {n["id"]:n["label"] for n in graph["nodes"] if n["id"].startswith("feature:")}
    require(set(features)==set(receipt["feature_links"]),"feature inventory mismatch")
    return version,scope,pin,features,receipt,manifest

def lookup(version, scope, pin, feature, artifact_root):
    archive = artifact_root/(scope.removeprefix("current-029-")+"/archive") if scope.startswith("current-029-") else artifact_root/(scope.removeprefix("current-023-")+"/archive") if scope.startswith("current-023-") else artifact_root/((version+"/archive") if scope == "forward" else (scope+"/archive") if scope in ("production","comprehensive") else "archive")
    base=["--archive",str(archive),"--project",PROJECT,"--version",version,
          "--source",pin["source"],"--archive-sha256",pin["archive_sha256"]]
    def invoke(action, extra):
        p=subprocess.run(["node",str(ROOT/"veraphifiy.mjs"),action,*base,*extra],
                         capture_output=True,text=True,encoding="utf-8",timeout=60)
        require(p.returncode==0,p.stderr.strip())
        result=json.loads(p.stdout)
        require(all(result[k]==pin[k] for k in ("source","graph_sha256","receipt_sha256","archive_sha256")),"runtime pin mismatch")
        return result
    invoke("verify",[])
    result=invoke("lookup",["--feature",feature])
    return result["citations"]

def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__)
    scope=parser.add_mutually_exclusive_group(required=True)
    scope.add_argument("--version",help="explicit historical version")
    scope.add_argument("--production",action="store_true",help="separate pinned production revision")
    scope.add_argument("--comprehensive",action="store_true",help="reconciled current production feature union")
    scope.add_argument("--current-023",choices=("legacy","forward"),help="exact .23 production reconciliation partition")
    scope.add_argument("--current-029",choices=("legacy","forward"),help="exact .29 production reconciliation partition")
    action=parser.add_mutually_exclusive_group()
    action.add_argument("--query",help="literal case-insensitive feature ID or label substring")
    action.add_argument("--feature",help="exact feature:ID; requires --artifact-root")
    parser.add_argument("--artifact-root",type=Path,help="extracted or rebuilt workflow output root")
    args=parser.parse_args(argv)
    try:
        version,scope,pin,features,receipt,manifest=select(args.version,args.production,args.comprehensive,args.current_023,args.current_029)
        output={"project":PROJECT,"scope":scope,"version":version,"source":pin["source"],
                "graph_sha256":pin["graph_sha256"],"receipt_sha256":pin["receipt_sha256"],
                "archive_sha256":pin["archive_sha256"],"archive_verified":False}
        if args.feature is not None:
            require(args.feature in features,"unknown feature in selected graph")
            require(args.artifact_root is not None,"exact lookup requires --artifact-root")
            output.update(feature=args.feature,label=features[args.feature],
                          citations=lookup(version,scope,pin,args.feature,args.artifact_root.resolve()),
                          archive_verified=True)
        else:
            require(args.artifact_root is None,"--artifact-root requires --feature")
            q=(args.query or "").casefold()
            output["features"]=[{"id":k,"label":v,"relations":receipt["feature_links"][k]}
                for k,v in sorted(features.items()) if q in k.casefold() or q in v.casefold()]
        print(json.dumps(output,indent=2,ensure_ascii=True))
    except (ValueError,KeyError,OSError,subprocess.SubprocessError) as e:
        parser.exit(1,"Agent query: "+str(e)+"\n")

if __name__=="__main__":
    main()
