"""Verify forward agent discovery, all exact implementation lookups, and artifact preservation."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
artifact = Path(sys.argv[1]).resolve()
def snapshot():
    return {str(p.relative_to(artifact)): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in artifact.rglob("*") if p.is_file()}
def query(*args):
    return json.loads(subprocess.check_output([sys.executable, str(ROOT/"scripts/agent-query.py"), *args]))
before = snapshot()
for n in range(17,24):
    version = "v0.0.2."+str(n)
    folder = ROOT/"forward"/version
    pin = json.loads((folder/"pin.json").read_text(encoding="utf-8"))
    listing = query("--version", version)
    assert listing["scope"] == "forward" and listing["source"] == pin["source"]
    assert listing["graph_sha256"] == pin["graph_sha256"]
    for feature, locations in pin["lookup_citations"].items():
        got = query("--version", version, "--feature", feature, "--artifact-root", str(artifact))
        assert got["archive_verified"] is True and got["citations"] == locations
    print("FORWARD AGENT ACCESS PASS "+version, flush=True)
assert snapshot() == before
