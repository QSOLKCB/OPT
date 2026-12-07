"""Bounded exact reference mechanisms from INVARIANT INV-004 and INV-005."""

def mirror_walk(sites, steps, a, b, *, reduced=False):
    """Return unnormalized integer amplitudes and scalar recurrence outputs."""
    if (type(sites) is not int or not 3 <= sites <= 63 or sites % 2 == 0
            or type(steps) is not int or not 0 <= steps <= 64
            or type(a) is not int or type(b) is not int
            or max(abs(a), abs(b)) > 16 or (a == b == 0)
            or type(reduced) is not bool):
        raise ValueError('outside exact walk domain')
    state = [(0, 0)] * sites
    state[sites//2] = (1, 0)
    imag = [(0, 0)] * sites
    imag[sites//2] = (0, 1)

    def step(field):
        return [(a*field[(i+1)%sites][0] + b*field[(i+1)%sites][1],
                 b*field[(i-1)%sites][0] - a*field[(i-1)%sites][1])
                for i in range(sites)]

    for _ in range(steps):
        state = step(state)
        if not reduced:
            imag = step(imag)
    if reduced:
        sign = (-1)**steps
        imag = [(-sign*y, sign*x) for x, y in reversed(state)]
    result = tuple((x, u, y, v) for (x, y), (u, v) in zip(state, imag))
    return result, (2 if reduced else 4)*sites*steps


def prefix_classes(items, block=4096):
    """Exact immutable-content groups and logical byte accesses; no file I/O."""
    if (type(items) is not tuple or len(items) > 128
            or type(block) is not int or not 1 <= block <= 65536
            or any(type(x) is not bytes or len(x) > 1048576 for x in items)):
        raise ValueError('outside immutable byte domain')
    sizes = {}
    for i, item in enumerate(items):
        sizes.setdefault(len(item), []).append(i)
    groups = []
    reads = 0
    for length, cohort in sizes.items():
        active = [cohort]
        for start in range(0, length, block):
            nxt = []
            for group in active:
                if len(group) == 1:
                    groups.append(group)
                    continue
                parts = {}
                for i in group:
                    value = items[i][start:start+block]
                    reads += len(value)
                    parts.setdefault(value, []).append(i)
                nxt.extend(parts.values())
                del parts, value
            active = nxt
            if not active:
                break
        groups.extend(active)
    return tuple(sorted(map(tuple, groups), key=lambda g: g[0])), reads
