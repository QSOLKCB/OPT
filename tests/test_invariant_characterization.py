"""Characterization admission, accounting, parity and deterministic counts."""
import unittest
from unittest.mock import patch

from scripts import benchmark_invariant_elision as b


class InvariantCharacterizationTests(unittest.TestCase):
    def test_both_paths_charge_capture_and_retain_all_samples(self):
        result = b.characterize(records=3, units=4, repetitions=2)
        self.assertEqual(len(result["source_sha256"]), 2)
        for entry in result["fixtures"].values():
            for mode in ("baseline", "elided"):
                self.assertEqual(len(entry[mode]), 2)
                for index, row in enumerate(entry[mode]):
                    self.assertEqual(row["cold_wall_ns"],
                                     row["wall_ns"] + result["capture_wall_ns"][index])
                    self.assertGreaterEqual(row["wall_ns"], 0)
            self.assertTrue(all(probe["peak_traced_bytes"] > 0
                                for probe in entry["allocation_probes"]))
        first = result["fixtures"]["singletons"]
        self.assertEqual(first["baseline"][0]["operations"]["full_keys"], 3)
        self.assertEqual(first["elided"][0]["operations"]["full_keys"], 0)
        self.assertEqual(result["fixtures"]["duplicates"]["retained_records"], 3)

    def test_wrong_result_never_becomes_benchmark_evidence(self):
        report = {}
        with patch.object(b.e, "deduplicate", return_value=b.e.Result((), b.e.Operations(0, 0, 0))):
            with self.assertRaisesRegex(RuntimeError, "oracle mismatch"):
                b.characterize(records=2, units=1, repetitions=2, report=report)
        self.assertEqual(report["status"], "failed")
        self.assertEqual(report["fixtures"]["singletons"]["baseline"][0]["status"], "failed")
        self.assertGreaterEqual(report["fixtures"]["singletons"]["baseline"][0]["wall_ns"], 0)

    def test_later_failure_preserves_prior_rows_and_original_error(self):
        report = {}
        original = b.e.deduplicate
        error = RuntimeError("injected failure")
        calls = []

        def fail_later(*args, **kwargs):
            calls.append(kwargs["eliminate"])
            if len(calls) == 3:
                raise error
            return original(*args, **kwargs)

        with patch.object(b.e, "deduplicate", side_effect=fail_later):
            with self.assertRaises(RuntimeError) as observed:
                b.characterize(records=2, units=1, repetitions=2, report=report)
        self.assertIs(observed.exception, error)
        self.assertEqual(calls, [False, True, False])
        self.assertEqual(report["fixtures"]["singletons"]["elided"][0]["status"], "finished")
        self.assertEqual(report["fixtures"]["collisions"]["baseline"][0]["status"], "failed")

    def test_budget_rejection(self):
        for kwargs in ({"records": 129}, {"units": 4097}, {"repetitions": 9},
                       {"records": 128, "units": 4096}, {"records": True}):
            with self.assertRaises(ValueError):
                b.characterize(**kwargs)
