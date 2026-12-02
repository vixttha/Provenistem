"""Reconcile every historical feature ID against pinned production Git blobs."""
import hashlib
import json
import re
from pathlib import Path
from collections import defaultdict
from production import ROOT, PROJECT, load, require, run, digest

SOURCE = "1b19e2b6f64cd93134a82fb0d599c450e9e62abf"
OLD_SOURCE = "1d61ae65da663ed9958ea400549aefecd1b19c3e"
RELATIONS=("documented_in","changed_in","tested_by","implemented_in")
PKG="packages/provenistem/"
FAMILIES={
 "clickable-navigation":"navigation", "reverse-relationships":"relationship",
 "contextual-dossiers":"context", "idea-prioritization":"priority",
 "conversation-capture":"capture", "advanced-search":"search",
 "catalog-comparison":"compare", "historical-intelligence":"history",
}

def jsonbytes(obj):
    return (json.dumps(obj,indent=2,ensure_ascii=True,sort_keys=True)+"\n").encode("utf-8")

def reconcile(checkout, dest):
    pins=load(ROOT/"archive-pins.json")
    hist=defaultdict(list)
    original=load(ROOT/"production/manifest.json")
    prod_pin=load(ROOT/"production/pin.json")
    require(original["source_commit"]==prod_pin["source"]==OLD_SOURCE,"historical production source drift")
    require(digest(ROOT/"production/graph.json")==prod_pin["graph_sha256"] and digest(ROOT/"production/receipt.json")==prod_pin["receipt_sha256"],"production input digest mismatch")
    forward={v: load(ROOT/"forward"/v/"pin.json") for v in ("v0.0.2."+str(n) for n in range(17,24))}
    require(not set(pins)&set(forward),"duplicate history")
    pins.update(forward)
    for version,pin in pins.items():
        folder=ROOT/"forward"/version if version in forward else ROOT/"graphs"/version
        m=load(folder/"manifest.json" if version in forward else ROOT/"manifests"/(version+".json"))
        receipt=load(folder/"receipt.json")
        require(digest(folder/"graph.json")==pin["graph_sha256"] and digest(folder/"receipt.json")==pin["receipt_sha256"],"historical input digest mismatch "+version)
        require(m["source_commit"]==receipt["source_commit"]==pin["source"],"history source mismatch "+version)
        require({"feature:"+f["id"] for f in m["features"]}==set(receipt["feature_links"]),"historical feature inventory mismatch "+version)
        for f in m["features"]:
            hist[f["id"]].append((version,f,receipt))
    prod={f["id"]:f for f in original["features"]}
    legacy={f["id"]:f for f in load(ROOT/"comprehensive/manifest.json")["features"]}
    prod_receipt=load(ROOT/"production/receipt.json")
    require({"feature:"+i for i in prod}==set(prod_receipt["feature_links"]),"original production inventory mismatch")
    entries=run(["git","-C",checkout,"ls-tree","-r","-z","-l",SOURCE]).decode().split("\0")
    available={}
    for entry in entries:
        if not entry: continue
        meta,path=entry.split("\t",1)
        mode,kind,blob,size=meta.split()
        if kind=="blob" and mode in ("100644","100755") and 0<int(size)<=1000000: available[path]=blob
    cache={}
    def read(path):
        if path not in available: return None
        if path not in cache:
            raw=run(["git","-C",checkout,"show",SOURCE+":"+path])
            cache[path]=(raw.decode("utf-8").splitlines(),hashlib.sha256(raw).hexdigest())
        return cache[path]
    def resolve(ref):
        p,a=ref["path"],ref["anchor"]
        data=read(p)
        if data is None: return None,"path absent or unsupported"
        lines,sha=data
        matches=[n for n,line in enumerate(lines,1) if line.strip()==a]
        if len(matches)!=1: return None,"anchor absent" if not matches else "anchor ambiguous"
        return {"path":p,"anchor":a,"line":matches[0],"sha256":sha},None
    features=[]
    rows=[]
    for ident in sorted(set(hist)|set(prod)):
        historical=hist.get(ident, [])
        versions=[v for v,_,_ in historical]
        if ident=="workspace-replay":
            rows.append({"id":ident,"label":historical[-1][1]["label"],"historical_versions":versions,"status":"outside-production","previously_mapped":False,"reason":"Workspace-only checkpoint; historical graph and strict replay remain in the canonical archive workflow. Not a product removal."})
            continue
        latest=historical[-1] if historical else None
        preferred=prod.get(ident) or latest[1]
        feature={"id":ident,"label":preferred["label"]}
        row={"id":ident,"label":preferred["label"],"historical_versions":versions,"previously_mapped":ident in prod,"current_refs":{},"excluded_refs":[]}
        if latest:
            row["last_historical_version"]=latest[0]
            row["last_historical_source"]=latest[2]["source_commit"]
        refs_by_relation={}
        for relation in RELATIONS:
            candidates={}
            # Preserve existing production selections, then recover newest historical anchors.
            for f in [f for _,f,_ in reversed(historical)]+([legacy[ident]] if ident in legacy else [])+([prod[ident]] if ident in prod else []):
                for ref in f.get(relation,[]):
                    candidates.setdefault((ref["path"],ref["anchor"]),ref)
            # Explicit replacement of the historical single-line PACKAGE_TOPLEVEL declaration.
            if ident=="adoption-copy-integrity" and relation=="changed_in":
                ref={"path":PKG+"tools/adopter.py","anchor":"PACKAGE_BASIC_FILES = ("}
                candidates.setdefault((ref["path"],ref["anchor"]),ref)
            # .23 centralizes the earlier destination and intermediate-path checks.
            # Keep obsolete anchors as excluded evidence; add exact replacements.
            if ident in ("adoption-destination-ancestor","adoption-intermediate-paths") and relation in ("changed_in","implemented_in"):
                replacements=[
                    {"path":PKG+"tools/library.py","anchor":"def inspect_managed_path(path, *, kind=\"file\", allow_missing=False):"},
                    {"path":PKG+"tools/adopter.py","anchor":"def verified_plan(source, destination, profile=\"auto\", expected_sha256=None):"},
                ]
                for ref in replacements:
                    candidates.setdefault((ref["path"],ref["anchor"]),ref)
            if ident in ("record-validation","duplicate-json-members","unicode-index-integrity") and relation=="implemented_in":
                ref={"path":PKG+"tools/library.py","anchor":"def read_records(root, section, schema, budget=None):"}
                candidates.setdefault((ref["path"],ref["anchor"]),ref)
            # The active-lane section was explicitly relabeled historical in .23.
            if ident=="ci-lifecycle" and relation=="documented_in":
                for anchor in ("## Historical lane","## Prior active-lane baseline — .21 (historical)","## .23 Engineering Hardening & Compatibility (PROV-EHC-023 r1)"):
                    ref={"path":"audit/CI-LIFECYCLE.md","anchor":anchor}
                    candidates.setdefault((ref["path"],ref["anchor"]),ref)
            # Named regression families supplement exact historical test references.
            if relation=="tested_by" and ident in FAMILIES:
                prefix="def test_"+FAMILIES[ident]+"_"
                for path in sorted(p for p in available if p.startswith(PKG+"tests/") and p.endswith(".py")):
                    for line in read(path)[0]:
                        anchor=line.strip()
                        if anchor.startswith(prefix):
                            candidates.setdefault((path,anchor),{"path":path,"anchor":anchor})
            valid=[]
            for ref in candidates.values():
                resolved,error=resolve(ref)
                if resolved: valid.append(resolved)
                else: row["excluded_refs"].append({"relation":relation,**ref,"reason":error})
            row["current_refs"][relation]=valid
            selected=valid[:12]
            if selected:
                feature[relation]=[{"path":r["path"],"anchor":r["anchor"]} for r in selected]
            refs_by_relation[relation]=len(selected)
        mandatory=("documented_in","changed_in","tested_by")
        if not all(feature.get(r) for r in mandatory) or (preferred.get("implemented_in") and not feature.get("implemented_in")):
            row["status"]="unmapped"
            row["reason"]="Required source or test anchor unavailable; no removal inferred."
        else:
            features.append(feature)
            row["graph_counts"]=refs_by_relation
            if not latest:
                row["status"]="production-only-identity"
            else:
                prior_refs=[r for rel in RELATIONS for r in latest[1].get(rel,[])]
                differences=[]
                for ref in prior_refs:
                    got,error=resolve(ref)
                    old=latest[2]["source_sha256"].get(ref["path"])
                    if error or not got or old!=got["sha256"]:
                        differences.append({"path":ref["path"],"anchor":ref["anchor"],"reason":error or "source blob changed"})
                row["status"]="changed" if differences else "retained"
                row["historical_evidence_differences"]=differences
                row["reason"]="Compared exact latest historical anchor and source file digest; changed describes evidence bytes, not a proven semantic change."
        rows.append(row)
    source_files=sorted(set(original["source_files"])|{ref["path"] for f in features for relation in RELATIONS for ref in f.get(relation,[])})
    require(len(rows)==40 and len(pins)==25,"historical union inventory drift")
    require(set(legacy)=={f["id"] for f in features if f["id"] in legacy},"unmapped legacy product identity: "+str([r["id"] for r in rows if r["status"]=="unmapped"]))
    partitions={"legacy":[f for f in features if f["id"] in legacy],"forward":[f for f in features if f["id"] not in legacy]}
    require(sum(map(len,partitions.values()))==len(features),"partition mismatch")
    for name,selected in partitions.items():
        paths=sorted({ref["path"] for f in selected for relation in RELATIONS for ref in f.get(relation,[])})
        require(len(selected)<=32 and len(paths)<=64,"producer envelope exceeded")
        manifest={"repository":PROJECT,"source_commit":SOURCE,"title":"Provenistem v0.0.2.23 capability reconciliation — "+name,"source_files":paths,"features":selected}
        dest.mkdir(parents=True,exist_ok=True)
        (dest/(name+".json")).write_bytes(jsonbytes(manifest))
    report={"schema_version":1,"source":SOURCE,"historical_snapshots":list(pins),"historical_feature_count":len(hist),"original_production_feature_count":len(prod),"scope":"historical feature-ID union plus original production features; not exhaustive code/test coverage","classification":"retained = latest historical referenced bytes unchanged; changed = referenced bytes or anchors changed; unmapped = insufficient evidence; outside-production = workspace-only; removed requires explicit removal evidence, never inferred from absence","rows":rows}
    require(len(rows)==len(set(hist)|set(prod)),"feature union mismatch")
    require(not any(r["status"]=="unmapped" for r in rows),"unmapped capability requires explicit review: "+str([r["id"] for r in rows if r["status"]=="unmapped"]))
    report["partitions"]={name:[f["id"] for f in selected] for name,selected in partitions.items()}
    report["historical_production_source"]=OLD_SOURCE
    report["classification"]+="; production-only-identity = present in original production evidence but not a version manifest; graph identities are not canonical feature IDs."
    (dest/"reconciliation.json").write_bytes(jsonbytes(report))
    print("RECONCILIATION "+json.dumps({"historical_ids":len(hist),"mapped":len(features),"statuses":{s:sum(r["status"]==s for r in rows) for s in sorted({r["status"] for r in rows})},"source_files":len(source_files),"test_refs_total":sum(len(r.get("current_refs",{}).get("tested_by",[])) for r in rows),"test_refs_graph":sum(len(f["tested_by"]) for f in features)}),flush=True)
