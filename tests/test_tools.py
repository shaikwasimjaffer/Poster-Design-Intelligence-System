#!/usr/bin/env python3
"""Unit and routing regression tests for PDIS v2.0 CLI tools (stdlib only)."""

from __future__ import annotations

import contextlib
import io
import json
import unittest
from pathlib import Path

import contrast
import router

ROOT = Path(__file__).resolve().parent.parent
EVALS_PATH = ROOT / "evals" / "cases.json"


class RouterTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.registry = router.load_registry()
        cls.cases = json.loads(EVALS_PATH.read_text(encoding="utf-8"))

    def test_validate_registry_passes(self) -> None:
        self.assertEqual(len(self.registry), 50)
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(router.validate_registry(self.registry), 0)

    def test_eval_fresh_cases_route_to_expected(self) -> None:
        fresh_cases = [c for c in self.cases if c["mode"] == "fresh"]
        self.assertEqual(len(fresh_cases), 8)
        for case in fresh_cases:
            with self.subTest(case=case["id"]):
                res = router.route_fresh(case["prompt"], self.registry)
                self.assertEqual(res["route"], case["expected_route"])

    def test_eval_existing_image_cases_route_to_expected(self) -> None:
        res_e09 = router.route_image(
            elements=[("anniversary emblem", 35.0), ("carnival fair banner", 40.0)],
            legible_text="Annual Fair Festival",
            user_request="Redesign this with poster.md.",
            registry=self.registry,
        )
        self.assertEqual(res_e09["route"], "C24 festival.md")

        res_e10 = router.route_image(
            elements=[("person standing outdoors", 65.0), ("trash bin in corner", 10.0)],
            legible_text="",
            user_request="Brighten the shadow slightly and remove the trash bin. Keep the exact same look.",
            registry=self.registry,
        )
        self.assertEqual(res_e10["route"], "BASE")

    def test_phrase_with_stopwords_matches(self) -> None:
        res = router.route_fresh("Save the date for our autumn celebration", self.registry)
        self.assertEqual(res["route"], "C22 wedding.md")
        self.assertGreaterEqual(res["score"], 4.0)

    def test_hyphenated_phrase_matches(self) -> None:
        res = router.route_fresh("Thursday night open-mic showcase", self.registry)
        self.assertEqual(res["route"], "C04 music.md")
        self.assertGreaterEqual(res["score"], 4.0)

    def test_tie_prefers_live_even_beyond_three_candidates(self) -> None:
        # Four PLANNED/LIVE single-keyword ties at score=2.0 should keep LIVE packs ahead of PLANNED.
        res = router.route_fresh("tax charity legal workshop", self.registry)
        self.assertEqual(res["route"], "C03 education.md")
        self.assertEqual(res["status"], "LIVE loaded")

    def test_anti_trigger_defers_once(self) -> None:
        res = router.route_fresh("Standup comedy open mic night", self.registry)
        self.assertEqual(res["route"], "C16 comedy.md")


class ContrastTests(unittest.TestCase):
    def test_all_chr_palettes_pass_aaa(self) -> None:
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(contrast.check_all(as_json=True), 0)

    def test_normalize_and_ratio(self) -> None:
        self.assertEqual(contrast.normalize_hex("fff"), "#FFFFFF")
        self.assertEqual(contrast.normalize_hex("#0a0a0a"), "#0A0A0A")
        self.assertAlmostEqual(contrast.contrast_ratio("#FFFFFF", "#000000"), 21.0, places=2)
        self.assertEqual(contrast.grade(7.0), "AAA")
        self.assertEqual(contrast.grade(4.5), "AA")
        self.assertEqual(contrast.grade(3.0), "AA-Large")
        self.assertEqual(contrast.grade(2.9), "FAIL")
        with self.assertRaises(ValueError):
            contrast.normalize_hex("not-a-color")

    def test_check_pair_status_codes(self) -> None:
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(contrast.check_pair("#F3EFE6", "#181818", as_json=True), 0)
            self.assertEqual(contrast.check_pair("#FAFAFA", "#C8F902", as_json=True), 1)


if __name__ == "__main__":
    unittest.main()
