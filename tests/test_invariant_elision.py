"""Independent finite oracle, discriminator soundness and operation evidence."""
from dataclasses import replace
from itertools import product
import random
import unittest
from unittest.mock import patch

from examples import invariant_elision as e


def equivalent(left, right):
    # Separate from discriminator/full_identity and all implementation hashes.
    return (left.namespace == right.namespace and left.kind == right.kind and
            left.metadata == right.metadata and left.units == right.units)


def oracle(records):
    retained = []
    for record in records:
        if not any(equivalent(record, prior) for prior in retained):
            retained.append(record)
    return tuple(retained)


class InvariantElisionTests(unittest.TestCase):
    def record(self, label="display", namespace="n", kind="k", metadata=(), units=(1, 2)):
        return e.Record(label, namespace, kind, metadata, units)

    def check(self, records):
        expected = oracle(records)
        for eliminate in (False, True):
            actual = e.deduplicate(records, eliminate=eliminate).records
            self.assertEqual(len(actual), len(expected))
            self.assertTrue(all(a is b for a, b in zip(actual, expected)))

    def test_equal_presentation_is_not_semantic_identity(self):
        left = self.record()
        right = replace(left, units=(2, 1))
        alias = replace(left, label="different display")
        self.check((left, right, alias))
        self.assertEqual(len(e.deduplicate((left, right, alias)).records), 2)

    def test_singletons_never_construct_full_identity(self):
        records = tuple(self.record(namespace=str(i), units=(1,) * 4096) for i in range(7))
        baseline = e.deduplicate(records, eliminate=False)
        with patch.object(e, "full_identity", side_effect=AssertionError("unnecessary work")):
            result = e.deduplicate(records)
        self.assertIs(result.records, records)
        self.assertEqual(result.operations, e.Operations(7, 0, 0))
        self.assertEqual(baseline.operations, e.Operations(0, 7, 28672))

    def test_collisions_require_complete_ordered_identity(self):
        records = tuple(self.record(units=units, metadata=metadata)
                        for units, metadata in product(
                            ((), (1,), (1, 1), (1, 2), (2, 1)),
                            ((), (("x", "a"),), (("x", "b"),),
                             (("x", "a"), ("x", "b")), (("x", "b"), ("x", "a")))))
        self.check(records + tuple(replace(r, label="alias") for r in records))

    def test_named_necessary_condition_directly(self):
        records = tuple(self.record(namespace=namespace, kind=kind, units=units)
                        for namespace, kind, units in product(
                            (None, "", "a", "A"), (None, "", "b"), ((), (1,), (1, 1))))
        for left, right in product(records, repeat=2):
            if equivalent(left, right):
                self.assertEqual(e.discriminator(left), e.discriminator(right))
        # Equal discriminators do not imply equal semantic identities.
        self.assertEqual(e.discriminator(records[0]), e.discriminator(records[1]))
        self.assertFalse(equivalent(records[0], records[1]))

    def test_unknown_discriminators_share_fallback(self):
        a = self.record(namespace=None)
        b = self.record(kind=None)
        values = (a, b, replace(a, label="alias-a"), replace(b, label="alias-b"))
        result = e.deduplicate(values)
        self.check(values)
        self.assertEqual(result.operations.full_keys, 4)

    def test_exhaustive_small_ordered_ledgers(self):
        pool = (self.record(), self.record(label="alias"),
                self.record(units=(2, 1)), self.record(namespace="other"),
                self.record(namespace=None))
        for length in range(5):
            for values in product(pool, repeat=length):
                self.check(values)

    def test_seeded_mixed_inputs_and_no_cross_call_cache(self):
        rng = random.Random(13010)
        values = tuple(self.record(label=str(i), namespace=rng.choice((None, "a", "b")),
                                   units=tuple(rng.randrange(3) for _ in range(4)))
                       for i in range(128))
        self.check(values)
        self.assertEqual(e.deduplicate(values), e.deduplicate(values))

    def test_rejects_mutable_custom_and_oversized_inputs(self):
        class Text(str):
            pass
        class Custom(e.Record):
            pass
        for kwargs in ({"namespace": Text("n")}, {"units": [1]}, {"units": (True,)},
                       {"units": (2**63,)}, {"units": (1,) * 4097},
                       {"metadata": (("x", Text("v")),)}, {"label": "x" * 257}):
            with self.subTest(kwargs=str(kwargs)[:80]), self.assertRaises(ValueError):
                self.record(**kwargs)
        for values in ([self.record()], (Custom("x", "n", "k", (), ()),),
                       (self.record(),) * 257, (self.record(units=(1,) * 4096),) * 65):
            with self.assertRaises(ValueError):
                e.deduplicate(values)
        with self.assertRaises(ValueError):
            e.deduplicate((), eliminate=1)
