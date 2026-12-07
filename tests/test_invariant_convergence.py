import itertools
import unittest

from examples.invariant_convergence import mirror_walk, prefix_classes


class ConvergenceTests(unittest.TestCase):
    def test_mirror_exact(self):
        for n, steps, (a, b) in itertools.product(
                (3, 5, 9, 63), range(17), ((1, 1), (3, 4), (4, -3), (0, 1), (1, 0))):
            full, old = mirror_walk(n, steps, a, b)
            reduced, new = mirror_walk(n, steps, a, b, reduced=True)
            self.assertEqual(full, reduced)
            self.assertEqual(old, 2*new)
            self.assertEqual(sum(v*v for row in full for v in row), 2*(a*a+b*b)**steps)

    def test_mirror_boundary(self):
        self.assertEqual(mirror_walk(63, 64, 16, -16)[0],
                         mirror_walk(63, 64, 16, -16, reduced=True)[0])
        for args in ((4, 1, 1, 1), (3, 65, 1, 1), (3, 0, 0, 0), (3, True, 1, 1), (3, 1, 17, 1)):
            with self.assertRaises(ValueError):
                mirror_walk(*args)

    def test_prefix_oracle(self):
        values = (b'', b'a', b'b', b'aa', b'ab', b'ba', b'bb')
        count = 0
        for n in range(5):
            for items in itertools.product(values, repeat=n):
                oracle = tuple(tuple(j for j, v in enumerate(items) if v == x)
                               for i, x in enumerate(items) if x not in items[:i])
                for block in (1, 2, 3):
                    groups, _ = prefix_classes(items, block)
                    self.assertEqual(groups, oracle)
                    count += 1
        self.assertEqual(count, 8403)

    def test_prefix_work_and_boundaries(self):
        size = 1048576
        items = (b'x'*size,)*64
        self.assertEqual(prefix_classes(items)[1], 64*size)
        self.assertEqual(prefix_classes((b'axxx', b'byyy', b'azzz', b'azzz', b'q'), 1),
                         (((0,), (1,), (2, 3), (4,)), 11))
        self.assertEqual(prefix_classes((b'', b'')), (((0, 1),), 0))
        for items, block in (([], 1), ((bytearray(b'a'),), 1), ((b'a',), True), ((b'a',)*129, 1)):
            with self.assertRaises(ValueError):
                prefix_classes(items, block)
