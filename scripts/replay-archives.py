"""Replay committed archive pins without a producer or product checkout."""
import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VERSIONS = ("v0.0.1", "v0.0.2", "v0.0.2.1", "v0.0.2.2", "v0.0.2.3", "v0.0.2.4", "v0.0.2.5", "v0.0.2.6", "v0.0.2.7", "v0.0.2.8", "v0.0.2.9", "v0.0.2.10", "v0.0.2.11", "v0.0.2.12", "v0.0.2.13", "v0.0.2.14", "v0.0.2.15", "v0.0.2.16")
PROJECT = "vixttha/Provenistem"


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def invoke(action, options, *, reject=None):
    result = subprocess.run(["node", str(ROOT / "veraphifiy.mjs"), action, *options],
                            capture_output=True, text=True, encoding="utf-8", timeout=60)
    if reject is not None:
        require(result.returncode != 0 and reject in result.stderr,
                f"negative control failed: {reject}: {result.stderr}")
        return
    require(result.returncode == 0, result.stderr)
    return json.loads(result.stdout)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    root = args.output.resolve()
    committed = load(ROOT / "archive-pins.json")
    require(set(committed) <= set(VERSIONS), "unknown committed version")
    require(set(committed) == set(VERSIONS), "incomplete committed pins")
    require(set(VERSIONS[:2]) <= set(committed), "historical pins required")
    before = {p.name: digest(p) for p in (root / "archive").glob("*.json")}
    require(len(before) == len(VERSIONS), "archive inventory mismatch")
    for version in VERSIONS:
        manifest = load(ROOT / "manifests" / (version + ".json"))
        imported = load(root / version / "import.json")
        lookup = load(root / version / "lookup.json")
        row = {k: imported[k] for k in ("source", "graph_sha256", "receipt_sha256", "archive_sha256")}
        lookup_id = "workspace-replay" if version == "v0.0.2.5" else "generated-indexes"
        line_key = "lookup_line" if version == "v0.0.2.5" else "index_line"
        implementation = next(f for f in manifest["features"] if f["id"] == lookup_id)["implemented_in"][0]
        row[line_key] = lookup["citations"][0]["line"]
        require(row["source"] == manifest["source_commit"], f"{version}: source mismatch")
        require(all(re.fullmatch("[a-f0-9]{64}", row[k]) for k in
                    ("graph_sha256", "receipt_sha256", "archive_sha256")), "invalid digest")
        require(row == committed[version], f"{version}: durable pin mismatch")
        for name in ("graph", "receipt"):
            path = root / version / (name + ".json")
            require(digest(path) == row[name + "_sha256"], f"{version}: {name} mismatch")
            checked = ROOT / "graphs" / version / (name + ".json")
            require(checked.is_file(), f"{version}: committed map absent")
            require(path.read_bytes() == checked.read_bytes(), f"{version}: committed map mismatch")
        base = ["--archive", str(root / "archive"), "--project", PROJECT,
                "--version", version]
        options = base + ["--source", row["source"], "--archive-sha256", row["archive_sha256"]]
        verified = invoke("verify", options)
        located = invoke("lookup", options + ["--feature", "feature:" + lookup_id])
        require(all(verified[k] == row[k] for k in ("source", "graph_sha256", "receipt_sha256", "archive_sha256")),
                f"{version}: replay digest mismatch")
        require(located["citations"] == [{"path": implementation["path"], "line": row[line_key]}],
                f"{version}: replay location mismatch")
        wrong = "0" * 64
        require(wrong != row["archive_sha256"], "negative control collision")
        invoke("verify", base + ["--source", row["source"], "--archive-sha256", wrong],
               reject="Archive SHA-256 mismatch")
        invoke("verify", base + ["--source", "0" * 40, "--archive-sha256", row["archive_sha256"]],
               reject="Archive source commit mismatch")
        print("ARCHIVE_PIN " + json.dumps({"version": version, **row}, sort_keys=True))
    require(before == {p.name: digest(p) for p in (root / "archive").glob("*.json")},
            "read-only replay changed archive")
    print("REPLAY PASS: eighteen archives; exact digests, citations, negative controls and read-only preservation")


if __name__ == "__main__":
    main()
