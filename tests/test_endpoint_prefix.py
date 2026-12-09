import itertools
import unittest
from unittest.mock import patch

from examples.endpoint_prefix import Plan, full, prefix, qualify


class EndpointPrefixTests(unittest.TestCase):
    def test_independent_table_composition(self):
        maps = tuple((a, b, 2, 3) for a, b in itertools.product(range(2), repeat=2))
        cases = 0
        for n in range(5):
            for stages in itertools.product(maps, repeat=n):
                composed = (0, 1, 2, 3)
                for depth in range(n + 1):
                    plan = Plan(stages, depth, (3, 1, 1, 0))
                    expected = tuple(plan.readout[v] for v in composed)
                    for initial in range(4):
                        self.assertEqual(full(plan, initial), (expected[initial], n))
                        self.assertEqual(prefix(plan, initial), (expected[initial], depth))
                        cases += 1
                    if depth < n:
                        composed = tuple(stages[depth][v] for v in composed)
        self.assertEqual(cases, 6372)

    def test_work_counts_and_boundaries(self):
        stages = ((1, 2, 3, 0),) * 24
        for depth in (0, 11, 24):
            self.assertEqual(qualify(Plan(stages, depth, (0, 1, 2, 3))),
                             {"states": 4, "reference_transitions": 96,
                              "prefix_transitions": 4 * depth,
                              "elided_transitions": 96 - 4 * depth})
        self.assertEqual(qualify(Plan((), 0, (0, 1, 2, 3)))["elided_transitions"], 0)

    def test_distinct_final_contract(self):
        stages = ((1, 2, 3, 0), (0, 0, 0, 0))
        self.assertEqual(prefix(Plan(stages, 1, (0, 1, 2, 3)), 0), (1, 1))
        self.assertEqual(full(Plan(stages, 2, (0, 1, 2, 3)), 0), (0, 2))

    def test_reject_invalid_plan_and_state(self):
        for args in (((), True, (0, 1, 2, 3)), ((), 1, (0, 1, 2, 3)),
                     (((0, 1, 2, 4),), 0, (0, 1, 2, 3)), ([], 0, (0, 1, 2, 3)),
                     ((), 0, (0, 1, 2, False))):
            with self.assertRaises(ValueError):
                Plan(*args)
        with self.assertRaises(ValueError):
            prefix(Plan((), 0, (0, 1, 2, 3)), True)

    def test_qualification_rejects_mutated_result_or_work(self):
        plan = Plan(((1, 2, 3, 0),), 0, (0, 1, 2, 3))
        for bad in ((3, 0), (0, 1)):
            with patch("examples.endpoint_prefix.prefix", return_value=bad):
                with self.assertRaises(ValueError):
                    qualify(plan)
