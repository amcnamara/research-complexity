"""Exact finite checks for pins, sparse disclosure and repeated block removal."""

from collections import Counter
from itertools import combinations, product
from random import Random


def subsets(xs, k):
    return map(frozenset, combinations(xs, k))


def check_disclosure():
    cases = identities = strict = 0
    for m in (5, 7):
        domain = frozenset(range(m))
        k = 3 if m == 5 else 4
        images = [frozenset((a + b*i) % m for i in range(k))
                  for a, b in product(domain, repeat=2)]
        for fixed in subsets(domain, 1):
            free = domain - fixed
            for pool in subsets(free, 2):
                # Only on the free coordinates. Denominator = base^2.
                for base in (3, 5, 17):
                    for target in subsets(free - pool, 1):
                        refs = Counter()
                        planted = Counter()
                        traces = Counter()
                        for size in range(3):
                            for obs in subsets(pool, size):
                                refs[obs] = (base - 1)**(2 - size)
                        for y in images:
                            if target <= y:
                                trace = pool & y
                                traces[trace] += 1
                                for obs, wt in refs.items():
                                    planted[obs | trace] += wt
                        for obs, wt in refs.items():
                            score = sum(n * base**len(trace)
                                        for trace, n in traces.items()
                                        if trace <= obs)
                            assert planted[obs] == wt * score
                            identities += 1
                        for order in (2, 3):
                            left = sum(planted[obs]**order // wt**(order-1)
                                       for obs, wt in refs.items())
                            right = 0
                            for seq in product(traces, repeat=order):
                                union = set()
                                mass = base**2
                                for trace in seq:
                                    mass *= traces[trace] * base**len(union & trace)
                                    union.update(trace)
                                right += mass
                            assert left == right
                            strict += left > base**2 * sum(traces.values())**order
                            cases += 1
    return cases, identities, strict


def check_repairs():
    rng = Random(78471)
    calls = multiple = skipped = 0
    for k, c, h0 in ((24, 3, 1), (32, 5, 2), (64, 8, 3)):
        t = h0 * 16 * k
        free = list(range(t * 3))
        for _ in range(300):
            order = rng.sample(free, t * 2)
            j = order[:t]
            spare = set(order[t * 3 // 2:])
            image = set(rng.sample(free, k))
            extra = set(rng.sample(sorted(spare - image), rng.randrange(4*c + 1)))
            witness = set(rng.sample(j, k))
            # Protect the three sets, then choose just enough ordinary
            # filler indices to give a temporary excess at most 4c.
            protected = witness | image | extra
            outside = len((image | extra) - set(j))
            gap = rng.randint(1, min(4*c, outside))
            remove = set([i for i in j if i not in protected][:outside - gap])
            j = [i for i in j if i not in remove]
            initial = set(j) | image | extra
            assert len(initial) == t + gap and witness <= initial
            moves = 0
            while gap:
                step = min(h0, gap)
                for off in range(0, len(j) - step + 1, step):
                    if not protected.intersection(j[off:off + step]):
                        skipped += off > 0
                        del j[off:off + step]
                        break
                else:
                    raise AssertionError("no available block")
                gap -= step
                moves += 1
                current = set(j) | image | extra
                assert witness <= current <= initial
                assert len(current) == t + gap and len(j) >= t // 2
            multiple += moves > 1
            calls += 1
    return calls, multiple, skipped


if __name__ == "__main__":
    print("moment comparisons, likelihood identities, strict cases", check_disclosure())
    print("repairs, multi-block repairs, skipped first blocks", check_repairs())
