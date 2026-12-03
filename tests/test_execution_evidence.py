"""Counterexamples for identity, capability, completion, observation and trust."""
from dataclasses import fields, replace
from hashlib import sha256
import unittest
from unittest.mock import patch

from examples import execution_evidence as e


def digest(text):
    return sha256(text.encode()).hexdigest()


class ExecutionEvidenceTests(unittest.TestCase):
    def binding(self):
        return e.Binding(*(digest(field.name) for field in fields(e.Binding)))

    def test_same_collection_different_execution_capabilities(self):
        first = self.binding()
        second = replace(first, capabilities=digest("network disabled; no optional backend"))
        self.assertEqual(first.workload, second.workload)
        self.assertNotEqual(e.execution_identity(first), e.execution_identity(second))

    def test_every_effective_identity_component_invalidates(self):
        binding = self.binding()
        identity = e.execution_identity(binding)
        for field in fields(binding):
            with self.subTest(field=field.name):
                self.assertNotEqual(identity, e.execution_identity(
                    replace(binding, **{field.name: digest("changed " + field.name)})))
                with self.assertRaises(ValueError):
                    e.execution_identity(replace(binding, **{field.name: "label"}))
        with self.assertRaises(ValueError):
            e.execution_identity(vars(binding))

    def test_process_success_is_not_workload_completion(self):
        passed = e.Outcome("a", "passed", digest("result a"))
        result = e.assess_completion(("a", "b"), (passed,), exit_code=0, teardown_complete=True)
        self.assertEqual(result, e.Completion("incomplete", ("b",), ()))
        for exit_code, teardown in ((None, True), (0, False)):
            self.assertEqual(e.assess_completion(("a",), (passed,), exit_code=exit_code,
                                                teardown_complete=teardown).state, "incomplete")
        self.assertEqual(e.assess_completion(("a",), (passed,), exit_code=0,
                                            teardown_complete=True).state, "complete")

    def test_failures_cancellation_and_skip_permissions(self):
        for state, expected in (("failed", "failed"), ("cancelled", "incomplete"),
                                ("skipped", "failed")):
            result = e.assess_completion(("a",), (e.Outcome("a", state),), exit_code=0,
                                         teardown_complete=True)
            self.assertEqual(result, e.Completion(expected, (), ("a",)))
        skipped = (e.Outcome("a", "skipped"),)
        self.assertEqual(e.assess_completion(("a",), skipped, exit_code=0,
                                            teardown_complete=True, allowed_skips=("a",)).state,
                         "complete")
        for code in (-9, 1):
            self.assertEqual(e.assess_completion((), (), exit_code=code,
                                                teardown_complete=True).state, "failed")

    def test_completion_requires_exact_coverage_not_equal_counts(self):
        passed = e.Outcome("a", "passed", digest("a"))
        invalid = ((passed, passed), (passed, e.Outcome("c", "passed", digest("c"))),
                   (e.Outcome("a", "passed"),), (e.Outcome("a", "unknown"),))
        for outcomes in invalid:
            with self.assertRaises(ValueError):
                e.assess_completion(("a", "b"), outcomes, exit_code=0, teardown_complete=True)
        for expected in (("a", "a"), ["a"], (True,), ("a",) * 257):
            with self.assertRaises(ValueError):
                e.assess_completion(expected, (), exit_code=0, teardown_complete=True)
        with self.assertRaises(ValueError):
            e.assess_completion((), (), exit_code=True, teardown_complete=True)

    def test_out_of_order_observations_keep_canonical_missing_order(self):
        result = e.assess_completion(("a", "b", "c"),
                                     (e.Outcome("c", "passed", digest("c")),),
                                     exit_code=0, teardown_complete=True)
        self.assertEqual(result.missing, ("a", "b"))

    def test_success_failure_and_interrupt_timings_survive_without_retry(self):
        ledger = e.AttemptLedger(3)
        key = e.execution_identity(self.binding())
        clock = [10, 25, 30, 70, 80, 95]
        with patch.object(e, "monotonic_ns", side_effect=clock), \
                patch.object(e, "process_time_ns", side_effect=clock):
            with ledger.measure(key):
                self.assertEqual(ledger.snapshot()[0].status, "running")
            failure = RuntimeError("injected worker failure")
            with self.assertRaises(RuntimeError) as observed:
                with ledger.measure(key):
                    raise failure
            self.assertIs(observed.exception, failure)
            with self.assertRaises(KeyboardInterrupt):
                with ledger.measure(key):
                    raise KeyboardInterrupt()
        rows = ledger.snapshot()
        self.assertEqual(tuple(r.status for r in rows), ("finished", "failed", "interrupted"))
        self.assertEqual(tuple(r.wall_ns for r in rows), (15, 40, 15))
        self.assertEqual(tuple(r.cpu_ns for r in rows), (15, 40, 15))
        self.assertEqual(rows[1].error_type, "RuntimeError")
        with self.assertRaises(ValueError):
            with ledger.measure(key):
                self.fail("budget rejection must happen before execution")
        self.assertEqual(ledger.snapshot(), rows)

    def test_nested_measurements_do_not_overwrite_each_other(self):
        ledger = e.AttemptLedger(2)
        key = e.execution_identity(self.binding())
        with ledger.measure(key):
            with ledger.measure(key):
                pass
        self.assertEqual(tuple(r.sequence for r in ledger.snapshot()), (1, 2))
        self.assertTrue(all(r.status == "finished" for r in ledger.snapshot()))

    def test_integrity_does_not_authenticate_forged_receipt(self):
        original, forged = b"producer: passed", b"attacker: passed"
        good = sha256(original).hexdigest()
        self.assertTrue(e.assess_integrity(original, good).bytes_match)
        self.assertFalse(e.assess_integrity(forged, good).bytes_match)
        replaced_checksum = e.assess_integrity(forged, sha256(forged).hexdigest())
        self.assertTrue(replaced_checksum.bytes_match)
        self.assertEqual(replaced_checksum.authenticity, "not_established")
        for payload in (bytearray(b"mutable"), b"x" * (e.MAX_PAYLOAD_BYTES + 1)):
            with self.assertRaises(ValueError):
                e.assess_integrity(payload, good)
