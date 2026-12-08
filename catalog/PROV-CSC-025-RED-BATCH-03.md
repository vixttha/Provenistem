# PROV-CSC-025 — batch 03 provisional RED fixtures
Source pinned to 3e72160437cd8d0d1321f01dd1816c86a04b97a1. Apply after batch 02 exact-head qualification (48169561633), not before. Existing test modules only; rebind their manifest rows. No runtime changes in RED. Tests preserve legacy custom IDs, explicit context, read-only capture, normal internal spaces, and the original regression methods. No executed result claimed.

## HardeningTests (test_hardening.py)
```python
    def test_rt030_string_root_api_parity(self):
        self.assertEqual(library.validate(str(self.root)), library.validate(self.root))
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(library.run(str(self.root), "check"), 0)

    def test_rt016_all_commands_discoverable_and_root_first(self):
        import subprocess
        tool = [sys.executable, "-B", str(ROOT / "tools/library.py")]
        help_result = subprocess.run(tool + ["--help"], capture_output=True, timeout=30)
        self.assertEqual(help_result.returncode, 0)
        for name in ("check", "build", "reconcile", "relationships", "prioritize",
                     "capture", "search", "compare", "history", "traceability",
                     "record-page", "project-map"):
            self.assertIn(name.encode("ascii"), help_result.stdout)
        first = subprocess.run(tool + ["--root", str(self.root), "project-map", "--format", "json"],
                               capture_output=True, timeout=30)
        last = subprocess.run(tool + ["project-map", "--root", str(self.root), "--format", "json"],
                              capture_output=True, timeout=30)
        self.assertEqual((first.returncode, last.returncode), (0, 0), first.stderr)
        self.assertEqual(json.loads(first.stdout), json.loads(last.stdout))

    def test_rt025_abbreviated_flags_refused(self):
        import subprocess
        paths = [self.root / section / "INDEX.md" for section in ("ideas", "features")]
        before = [p.read_bytes() for p in paths]
        for args in (
            [str(ROOT / "tools/library.py"), "search", "--root", str(self.root), "--for", "json"],
            [str(ROOT / "tools/adopter.py"), str(self.root / "absent"), "--source", str(ROOT),
             "--prof", "full"],
        ):
            with self.subTest(tool=args[0]):
                result = subprocess.run([sys.executable, "-B", *args], capture_output=True, timeout=30)
                self.assertEqual(result.returncode, 2, result.stdout)
        self.assertEqual([p.read_bytes() for p in paths], before)
        self.assertFalse((self.root / "absent").exists())

    def test_rt011_bare_cr_json_rejected_consistently(self):
        row = self.example("idea")
        path = self.root / "ideas/records/IDEA-000001.json"
        path.write_bytes(json.dumps(row, indent=2).replace("\n", "\r").encode("utf-8"))
        self.assertTrue(library.validate(self.root)[0])
        with self.assertRaises(ValueError):
            library.priority_catalog(self.root)
        path.write_bytes(json.dumps(row, indent=2).replace("\n", "\r\n").encode("utf-8"))
        self.assertEqual(library.validate(self.root)[0], [])
        library.priority_catalog(self.root)

    def test_rt008_index_bare_autolinks_and_controls_inert(self):
        row = self.example("idea")
        row["title"] = "https://example.invalid www.example.invalid user@example.invalid \x00\x1b\u202e\u2066"
        rendered = library.index("ideas", {row["id"]: row})
        for token in ("https://example.invalid", "www.example.invalid", "user@example.invalid",
                      "\x00", "\x1b", "\u202e", "\u2066"):
            self.assertNotIn(token, rendered)
        self.assertIn("[IDEA-000001](records/IDEA-000001.json)", rendered)

```

## LibraryTemplateTests (test_library.py)
```python
    def test_rt012_capture_casefold_creation_collision(self):
        schema_path = self.root / "ideas/schema/v1/idea.schema.json"
        schema = json.loads(schema_path.read_bytes())
        schema["properties"]["id"]["pattern"] = "^(?:IDEA|idea)-[0-9]{6}$"
        schema_path.write_text(json.dumps(schema), encoding="utf-8")
        row = example("idea")
        row["id"] = "idea-000001"
        self.write("ideas", row)
        doc = self.capture_document()
        candidate = example("idea")
        doc["items"] = [self.capture_item(1, "create_idea", candidate["id"], {"record": candidate})]
        report = self.capture_result(doc, expected=1)
        self.assertIn("collision", str(report["diagnostics"]).lower())

    def test_rt026_capture_refines_decimal_extension_losslessly(self):
        schema_path = self.root / "ideas/schema/v1/idea.schema.json"
        schema = json.loads(schema_path.read_bytes())
        schema["properties"]["ext_metrics"] = {}
        schema_path.write_text(json.dumps(schema), encoding="utf-8")
        row = example("idea")
        row["ext_metrics"] = ["DECIMAL_PLACEHOLDER"]
        path = self.root / "ideas/records/IDEA-000001.json"
        raw = json.dumps(row).replace('"DECIMAL_PLACEHOLDER"', "1.234567890123456789012345678901")
        path.write_text(raw, encoding="utf-8")
        doc = self.capture_document()
        doc["items"] = [self.capture_item(
            1, "refine_record", row["id"], {"fields": {"summary": "An exact synthetic refinement."}},
            disposition="refinement", candidates=[row["id"]], classification="idea_refinement")]
        report = self.capture_result(doc)
        self.assertEqual(report["diagnostics"], [])
        self.assertEqual(report["items"][0]["proposed_change"]["after"]["summary"],
                         "An exact synthetic refinement.")
        self.assertEqual(path.read_text(encoding="utf-8"), raw)

    def test_rt029_requested_search_excerpt_visible(self):
        self.search_fixture()
        flags = ("--phrase", "alternative approach", "--field", "context",
                 "--include-context", "--excerpt")
        report = self.search_cli(*flags)
        self.assertIn("alternative approach", report["results"][0]["excerpt"]["text"])
        md = self.search_cli(*flags, fmt="markdown")
        visible = md.split("Complete structured report (inert data):", 1)[0]
        self.assertIn("local", visible.lower())
        self.assertIn("exploration", visible.lower())

    def test_rt029_requested_compare_and_history_excerpts_visible(self):
        a, b = self.compare_fixture()
        row = example("idea")
        for root, body in ((a, "Original witnesswordalpha."), (b, "Updated witnesswordbeta.")):
            self.compare_put(root, row)
            path = root / "context/ideas/IDEA-000001.md"
            path.parent.mkdir(parents=True)
            path.write_text("# IDEA-000001 \u2014 Context\n\n"
                            "[Canonical record](../../ideas/records/IDEA-000001.json)\n\n"
                            + body + "\n", encoding="utf-8")
        report = self.compare_cli(a, b, "--details", "--context-excerpts")
        self.assertIn("witnesswordbeta", report["results"][0]["dossier"]["excerpts"]["after"]["text"])
        md = self.compare_cli(a, b, "--details", "--context-excerpts", fmt="markdown")
        visible = md.split("Complete structured report (inert data):", 1)[0]
        self.assertIn("witnesswordalpha", visible)
        self.assertIn("witnesswordbeta", visible)
        run = self.history_cli([a, b], "--details", "--context-excerpts")
        self.assertEqual(run.returncode, 0, run.stderr)
        visible = run.stdout.decode("utf-8").split("Complete structured report (inert data):", 1)[0]
        self.assertIn("witnesswordalpha", visible)
        self.assertIn("witnesswordbeta", visible)

    def test_rt008_relationship_bare_autolinks_and_bidi_inert(self):
        row = example("idea")
        row["title"] = "https://example.invalid www.example.invalid user@example.invalid \u202e\u2066\u0085"
        self.write("ideas", row)
        result = self.relationship_query()
        self.assertEqual(result.returncode, 0, result.stderr)
        visible = result.stdout.decode("utf-8")
        for token in ("https://example.invalid", "www.example.invalid", "user@example.invalid",
                      "\u202e", "\u2066", "\u0085"):
            self.assertNotIn(token, visible)
        self.assertIn("[IDEA-000001](ideas/records/IDEA-000001.json)", visible)

```

## Review boundaries
- 10 independent methods cover RT-008/011/012/016/025/026/029/030. Apply only after batch 02 accepted; split combined CLI and compare/history subcases where useful so first failure cannot mask the remaining proof. Verify relation link format and default search case normalization before application.
- RT-008: preserve inherited index escape assertions (including escaped explicit link syntax), valid legacy index check and ordinary output. If byte contract conflicts with inert rendering, establish a reviewed legacy compatibility migration; no blanket suppression or deletion of assertions. Priority renderer remains a distinct witness.
- RT-011: reject bare CR in JSON only, retain LF/CRLF and documented index legacy text normalization; compare stricter canonical schema requirements are intentionally distinct from core custom-schema support. Other casefold/loader discrepancies need independent replay.
- RT-026: prove exact Decimal serialization and byte budget, not a float cast or string coercion. Host-owned extensions must not be overwritten or leaked in advisory output. Add numeric boundary tests at correction.
- RT-029: requested excerpts need visible escaped prose with truncation disclosure; JSON block parity remains unchanged; compare and history are distinct witnesses.
- RT-024: current priority Markdown already has an External blockers line; distinguish missing summary-row presentation from missing data. Review traceability empty criteria and global retained projection diagnostics before adding tests.
- RT-031 context placeholder contract still needs adjudication (not silently accept arbitrary files).
- No frozen rights, workflow law, or history edits. Preserve 333 methods plus additive tests; no .25 merge/publication.