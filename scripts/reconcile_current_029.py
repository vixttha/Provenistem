"""Rebind the .23 capability union to the exact accepted .29 Git source."""
import hashlib
import json
from pathlib import Path
from current_023 import ROOT, PROJECT, load, require, run, digest

SOURCE = "52791f795f006661749ca348c0aa27d2808d6498"
PREVIOUS = "1b19e2b6f64cd93134a82fb0d599c450e9e62abf"
RELATIONS = ("documented_in", "changed_in", "tested_by", "implemented_in")
PKG = "packages/provenistem/"
REPLACEMENTS = {
    (PKG+"tools/library.py", "def record_link(ident):"):
        (PKG+"tools/library.py", "def record_link(ident, *, legacy=False):"),
    (PKG+"tools/library.py", "def index(kind, rows, *, linked=True):"):
        (PKG+"tools/library.py", "def index(kind, rows, *, linked=True, legacy=False):"),
    ("examples/check_walkthrough.py", "def main():"):
        ("examples/check_walkthrough.py", "def main(argv=None):"),
    ("examples/check_adoption.py", "def run(script, args, code=0, cwd=source, package=source):"):
        ("examples/check_adoption.py", "def run(script, args, code=0, cwd=None, package=None):"),
    ("README.md", "**Product checkpoint:** v0.0.2.16 | **Documentation:** README v0.0.5"):
        ("docs/VERSION-HISTORY.md", "## Product snapshot ledger"),
}
EXTRAS = {
    "production-documentation": {
        "documented_in": [(PKG+"README.md", "## Human quickstart"),
                          (PKG+"LIBRARY-AGENT-GUIDE.md", "## Agent quickstart"),
                          (PKG+"LIBRARY-AGENT-GUIDE.md", "## Command map")],
        "changed_in": [("docs/VERSION-HISTORY.md", "## Branch library — entering .29")],
        "tested_by": [(PKG+"tests/test_modularity_contract.py", "def test_028_quickstart_bounds_and_routes(self):"),
                      (PKG+"tests/test_library.py", "def test_028_action_help_discovery_is_read_only(self):")]},
    "adoption-preflight": {"documented_in": [(PKG+"docs/ADOPTION.md", "## Recovery")],
                           "tested_by": [(PKG+"tests/test_adopter_profiles.py", "def test_028_planner_help_explains_profiles_without_writes(self):")]},
    "record-validation": {"changed_in": [(PKG+"tools/library.py", "def _check_options(root, *, expect_empty=False, context=False):")],
                          "tested_by": [(PKG+"tests/test_library.py", "def test_027_one_validation_per_check_operation(self):")]},
    "bounded-validation": {"tested_by": [(PKG+"tests/test_hardening.py", "def test_027_schema_regex_overflow_controlled_cli(self):")]},
    "unicode-index-integrity": {"tested_by": [(PKG+"tests/test_hardening.py", "def test_027_untrusted_diagnostic_controls_are_visible_cli(self):")]},
    "ci-lifecycle": {"documented_in": [("audit/CI-LIFECYCLE.md", "## Current ordinary qualification")]},
    "production-examples": {"documented_in": [("examples/README.md", "## Routine .28 usability exercise")]},
}

def jsonbytes(obj):
    return (json.dumps(obj, indent=2, ensure_ascii=True, sort_keys=True)+"\n").encode("utf-8")

def reconcile(checkout, dest):
    old = ROOT/"current-023"
    prior = load(old/"reconciliation.json")
    require(prior["source"] == PREVIOUS and len(prior["rows"]) == 40, "prior union drift")
    cache = {}
    def resolve(pair):
        path, anchor = pair
        if path not in cache:
            raw = run(["git", "-C", checkout, "show", SOURCE+":"+path])
            cache[path] = (raw.decode("utf-8").splitlines(), hashlib.sha256(raw).hexdigest())
        lines, sha = cache[path]
        hits = [n for n, line in enumerate(lines, 1) if line.strip() == anchor]
        if len(hits) != 1:
            return None
        return {"path":path,"anchor":anchor,"line":hits[0],"sha256":sha}
    rows = []
    partitions = {}
    previous_rows = {r["id"]:r for r in prior["rows"]}
    dest.mkdir(parents=True, exist_ok=True)
    for scope in ("legacy", "forward"):
        folder = old/scope
        old_manifest, pin = load(folder/"manifest.json"), load(folder/"pin.json")
        require(old_manifest["source_commit"] == pin["source"] == PREVIOUS, "prior source drift")
        for name in ("graph","receipt"):
            require(digest(folder/(name+".json")) == pin[name+"_sha256"], "prior payload drift")
        mapped = []
        for original in old_manifest["features"]:
            ident = original["id"]
            previous = previous_rows[ident]
            row = {"id":ident,"label":original["label"],"historical_versions":previous["historical_versions"],
                   "previous_source":PREVIOUS,"previous_status":previous["status"],
                   "current_refs":{},"excluded_refs":[],"rebound_refs":[]}
            feature = {"id":ident,"label":original["label"]}
            for rel in RELATIONS:
                chosen = []
                valid = {}
                def add(pair, required=False):
                    hit = resolve(pair)
                    if hit is None and pair in REPLACEMENTS:
                        replacement = REPLACEMENTS[pair]
                        hit = resolve(replacement)
                        require(hit is not None, "replacement anchor invalid: "+str(replacement))
                        row["rebound_refs"].append({"relation":rel,"prior":{"path":pair[0],"anchor":pair[1]},"current":hit})
                    elif hit is None:
                        row["excluded_refs"].append({"relation":rel,"path":pair[0],"anchor":pair[1],
                                                     "reason":"prior anchor absent or ambiguous at exact .29 source"})
                    if required:
                        require(hit is not None, "required selected anchor missing: "+str(pair))
                    if hit is not None:
                        key = (hit["path"], hit["anchor"])
                        valid.setdefault(key, hit)
                        return key
                    return None
                for pair in EXTRAS.get(ident,{}).get(rel,[]):
                    key = add(pair, True)
                    if key not in chosen:
                        chosen.append(key)
                for ref in original.get(rel,[]):
                    key = add((ref["path"],ref["anchor"]), True)
                    if key not in chosen:
                        chosen.append(key)
                for ref in previous.get("current_refs",{}).get(rel,[]):
                    pair = (ref["path"],ref["anchor"])
                    if pair not in valid:
                        add(pair)
                row["current_refs"][rel] = list(valid.values())
                selected = chosen[:12]
                if selected:
                    feature[rel] = [{"path":p,"anchor":a} for p,a in selected]
                require(not original.get(rel) or selected, "lost relation: "+ident+" "+rel)
            row["status"] = "reconciled"
            row["graph_counts"] = {rel:len(feature.get(rel,[])) for rel in RELATIONS}
            rows.append(row)
            mapped.append(feature)
        partitions[scope] = [f["id"] for f in mapped]
        paths = sorted({ref["path"] for f in mapped for rel in RELATIONS for ref in f.get(rel,[])})
        require(len(mapped)<=32 and len(paths)<=64, "producer envelope")
        require(set(partitions[scope])==set(prior["partitions"][scope]), "partition identity drift")
        manifest = {"repository":PROJECT,"source_commit":SOURCE,
                    "title":"Provenistem v0.0.2.29 capability reconciliation — "+scope,
                    "source_files":paths,"features":mapped}
        (dest/(scope+".json")).write_bytes(jsonbytes(manifest))
    outside = previous_rows["workspace-replay"]
    require(outside["status"]=="outside-production", "workspace exclusion drift")
    rows.append(outside)
    require(len(rows)==40 and {r["id"] for r in rows}==set(previous_rows), "union identity drift")
    report = {"schema_version":1,"source":SOURCE,"previous_source":PREVIOUS,
              "scope":"reconciled .23 historical capability union and selected .24–.29 evidence; not exhaustive code or test execution coverage",
              "classification":"reconciled = exact current anchors and source bytes verified; old unavailable anchors listed, old .23 ledger preserved; workspace-only exclusion retained",
              "historical_snapshots":prior["historical_snapshots"],"partitions":partitions,
              "rows":sorted(rows,key=lambda r:r["id"])}
    (dest/"reconciliation.json").write_bytes(jsonbytes(report))
    print("CURRENT029_RECONCILIATION", len(rows), "identities", sum(len(x) for x in partitions.values()),
          "mapped", sum(len(r.get("rebound_refs",[])) for r in rows), "rebindings", flush=True)
