# PROV-CSC-025 — second RED batch, prepared (not executed)
Source inspected at 50b015ce5e49cac3f546a216e4274325c9cc832f; first batch public run 48167399311 must finish successfully before moving development head. This record stages test methods for existing HardeningTests in packages/provenistem/tests/test_hardening.py. No source or test execution claim. Apply only after first batch acceptance and rebind changed test manifest row; retain all 325 inherited/current methods. Seven additive methods independently cover RT-006/007/009/010/013/015/027. No new file in shipped inventory. Runtime identity remains provisional .24 until coordinated .25 binding.

```python
    def test_rt006_core_schema_semantics_fail_closed(self):
        idea_path = self.root / "ideas/schema/v1/idea.schema.json"
        original = idea_path.read_bytes()
        spec = json.loads(original)
        spec["properties"]["testing"] = {"type": "array"}
        idea_path.write_text(json.dumps(spec), encoding="utf-8")
        idea = self.example("idea")
        idea["testing"] = ["synthetic-invalid-testing"]
        self.write("ideas", idea)
        errors, _, _ = library.validate(self.root)
        self.assertTrue(errors, "incompatible canonical testing shape accepted")
    def test_rt013_cross_library_identity_collision_refused(self):
        self.write("ideas", self.example("idea"))
        feature_path = self.root / "features/schema/v1/feature.schema.json"
        spec = json.loads(feature_path.read_bytes())
        spec["properties"]["id"]["pattern"] = "^IDEA-[0-9]{6}$"
        feature_path.write_text(json.dumps(spec), encoding="utf-8")
        feature = self.example("feature")
        feature["id"] = "IDEA-000001"
        self.write("features", feature)
        before = {p: p.read_bytes() for p in self.root.rglob("*.json")}
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertNotEqual(library.reconcile(self.root, "Example"), 0)
        self.assertEqual({p: p.read_bytes() for p in before}, before)

    def test_rt007_canonical_evidence_sha_rejects_terminal_newline(self):
        feature = self.example("feature")
        feature["evidence"] = [{"kind": "other", "claim": "synthetic",
                                "source_sha": "a" * 40 + "\n",
                                "source_path": "src/example.py",
                                "receipt": "synthetic"}]
        self.write("features", feature)
        self.assertTrue(library.validate(self.root)[0])
        feature["evidence"][0]["source_sha"] = "a" * 40
        self.write("features", feature)
        self.assertEqual(library.validate(self.root)[0], [])

    def test_rt009_enum_and_const_json_identity(self):
        for keyword in ("enum", "const"):
            for good, bad in ((1, True), (0, False), ({"value": 1}, {"value": True})):
                with self.subTest(keyword=keyword, good=good):
                    schema = {keyword: [good] if keyword == "enum" else good}
                    self.assertEqual(library.shape(good, schema, "value"), [])
                    self.assertTrue(library.shape(bad, schema, "value"))
        # Retain the existing concrete-type const contract; enum follows
        # JSON number equality. Do not weaken the standard schema drift gate.
        from decimal import Decimal
        self.assertEqual(library.shape(Decimal("1.0"), {"enum": [1]}, "value"), [])
        self.assertTrue(library.shape(Decimal("1.0"), {"const": 1}, "value"))

    def test_rt010_core_schema_rejects_lone_surrogate(self):
        path = self.root / "ideas/schema/v1/idea.schema.json"
        spec = json.loads(path.read_bytes())
        spec["title"] = "\ud800"
        path.write_text(json.dumps(spec), encoding="utf-8")
        self.assertIn("Unicode", " ".join(library.validate(self.root)[0]))

    def test_rt015_build_expect_empty_never_writes(self):
        import subprocess
        paths = [self.root / section / "INDEX.md" for section in ("ideas", "features")]
        for p in paths:
            p.write_bytes(b"STALE SYNTHETIC INDEX\n")
        before = [p.read_bytes() for p in paths]
        result = subprocess.run([sys.executable, "-B", str(ROOT / "tools/library.py"),
                                 "build", "--root", str(self.root), "--expect-empty"],
                                capture_output=True, timeout=30)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual([p.read_bytes() for p in paths], before)

    def test_rt027_portable_evidence_path_components(self):
        for path in (" ", "src/ /file.py", "src/CON.txt", "src/nul",
                     "src/COM1.txt", "src/LPT9", "src/name.", "src/name ",
                     "src/ab\u202ename.py", "src/ab\u2066name.py"):
            with self.subTest(path=path):
                self.assertFalse(library.safe_repo_path(path))
        for path in ("src/Example File.md", "src/console.txt", "src/COM10.txt"):
            with self.subTest(path=path):
                self.assertTrue(library.safe_repo_path(path))
```

## Review notes
- RT-006: schema type interpreter alone permits host schema to relax canonical nested types, after which semantic validation assumes dictionary/list/hashable types. Need controlled diagnostics, not catch-all exceptions masking problems. Separate canonical invariants from host extension types. Independent fixtures keep the first failure from hiding the collision check. Preserve valid extension contract.
- RT-007: Python regex search honors dollar before final newline. Preserve host regex search semantics; add precise canonical-format validation independent of host schema, including ASCII UTC timestamp checks. Further timestamp tests required before RT-007 final disposition.
- RT-009: reuse existing json_identity for deeply typed JSON equality; preserve enum number identity, bool separation, and existing concrete-type const semantics. Check inherited schema-representation drift tests independently; schema exact compatibility is not identical to JSON instance equality. Existing const drift regression explicitly protects concrete type; no broad semantic weakening.
- RT-010: .23 already introduced 64 KiB schema limit; verify retained regression and add Unicode validation before schema traversal or diagnostics. Avoid printing lone surrogates.
- RT-013: cross-library identity collision must not silently overwrite in any combined view. Preserve explicit valid host extensions; reject ambiguous canonical identities rather than clobber.
- RT-015: require --expect-empty only with check before any mutation; preserve normal build behavior.
- RT-027: portable path segments and bidi controls, no blanket restriction on normal internal spaces or unrelated host extension text. Decide leading whitespace/non-ASCII device aliases and legacy policy after reproductions.
- These tests are preliminary source-derived fixtures; no closure or pass claimed. RT-008, RT-012, RT-014 and other issues remain separate. Do not weaken existing regressions or change pinned legal policy.
