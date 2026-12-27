"""Check the split readouts and product count on small terminal sets."""
from itertools import combinations, product


def assignments(k, s, a=0, b=0):
    for x in product((0, 1), repeat=k):
        y = tuple(bit ^ b for bit in x)
        for h in product((0, 1), repeat=s):
            z = tuple(v ^ u ^ a for v in x for u in h)
            yield x+y+h+z


def mix(u, v, mask):
    return tuple(x if left else y for x, y, left in zip(u, v, mask))


def matching(k, s):
    cases = 0
    for a, b in product((0, 1), repeat=2):
        rows = set(assignments(k, s, a, b))
        width = len(next(iter(rows)))
        # Check all assignments of a side per X and H.
        for sides in product((0, 1), repeat=k+s):
            if min(sum(sides[:k]), k-sum(sides[:k])) < s:
                continue
            avail = [[i for i in range(k) if sides[i] == j] for j in (0,1)]
            pairs = [(avail[1-sides[k+j]].pop(), j) for j in range(s)]
            tests = [v for v in rows
                     if all(v[i] == v[2*k+j] for i, j in pairs)
                     and all(v[i] == 0 for group in avail for i in group)]
            assert len(tests) == 2**s
            for u, v in combinations(tests, 2):
                # At one differing pair its check is fixed on both sides.
                assert any(u[i] != v[i] and u[2*k+s+i*s+j] == v[2*k+s+i*s+j]
                           for i, j in pairs)
                for extra in (0, 1):
                    mask = sides[:k]+(extra,)*k+sides[k:]+(extra,)*(k*s)
                    assert len(mask) == width
                    assert mix(u, v, mask) not in rows
                    assert mix(v, u, mask) not in rows
                cases += 1
    return cases


def products():
    k, s, B = 2, 1, 1
    rows = list(assignments(k, s))
    choices = [subset for i in range(1, len(rows)+1)
               for subset in combinations(rows, i)]
    count = passed = 0
    for side in product((0, 1), repeat=len(rows[0])):
        for subset in choices:
            count += 1
            # One product after fixing the boundary of the two sweeps.
            if not all(mix(u, v, side) in subset for u in subset for v in subset):
                continue
            hubs = {v[2*k] for v in subset}
            varying = [i for i in range(k) if len({v[i] for v in subset}) > 1]
            assert all(side[i] == side[i+k] for i in varying)
            if len(hubs) > 1:
                assert all(side[i] == side[2*k] for i in varying)
                # A cut separating these pairs has at most 2**B options.
                if len({v[:k] for v in subset}) > 2**B:
                    continue
            assert len(subset) <= 2**k
            passed += 1
    return count, passed


def increments():
    runs = 0
    for p in range(1, 6):
        for jump in product(range(6), repeat=p):
            k = sum(jump)
            c = max(jump)
            for s in range(1, k//2+1):
                u = sum(s <= sum(jump[:j]) <= k-s for j in range(1, p))
                assert k-2*s <= c*(u+1)
                runs += 1
    return runs


if __name__ == "__main__":
    print(matching(4, 2), "opposite hub pair tests")
    print(*products(), "candidate subsets and admissible products")
    print(increments(), "pass counts")
