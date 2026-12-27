"""Finite controls on the cut proof. Each inserted event has its own origin."""
from itertools import product, permutations, combinations
from math import isqrt


def turns(x):
    return sum(a != b for a, b in zip(x, x[1:]))


def selector():
    tests = 0
    for p in (1, 2, 3, 4):
        size = 1 << (2*p-1).bit_length()
        selected = list(range(2*p)) + [0]*(size-2*p)
        for bits in product(range(2), repeat=2*p):
            # Exactly one active positive and one active complementary unit.
            refutes = any(bits[a] == z == 1-bits[b]
                          for a, b, z in product(selected, selected, range(2)))
            assert refutes == (len(set(bits)) > 1)
            tests += 1
    return tests


def order():
    # Test a reduced balanced-set expansion target: three switches at K=12.
    k = 12
    bad = []
    for x in product(range(2), repeat=k):
        if k//4 <= sum(x) <= 3*k//4 and turns(x) < 3:
            bad.append(x)
    pi = tuple(range(0, k, 2))+tuple(range(1, k, 2))
    assert all(turns([x[j] for j in pi]) >= 3 for x in bad)
    return len(bad)


def chronologies():
    # Two accumulators, two donors. Include simultaneous pending streams.
    choices = [(op, i, None) for i in range(4) for op in ("front", "back")]
    choices += [("join", i, j) for i, j in product((0, 1), (2, 3))]
    tests = spanning = 0
    for ops in product(choices, repeat=4):
        words = [[], [], [], []]
        cuts = []
        for t, (op, i, j) in enumerate(ops, 1):
            if op == "join":
                words[i].extend(words[j])
                words[j] = []
            else:
                words[i].insert(0 if op == "front" else len(words[i]), t)
            cuts.append([x.copy() for x in words])
        raw = words[2]+words[1]+words[3]+words[0]
        # A decoder may pause on a cell, skip a cell, or print at either marker.
        decoded = [0]+[t for t in raw for _ in range(t % 3)]+[0]
        for u, regs in enumerate(cuts, 1):
            assert set(x for v in regs for x in v) == {x for x in raw if x <= u}
            for i, v in enumerate(regs):
                loc = [p for p, x in enumerate(raw) if x in v]
                assert not loc or max(loc)-min(loc)+1 == len(v)
                assert [raw[p] for p in loc] == v
                if v and i >= 2:
                    split = v.index(min(v))
                    assert v[:split] == sorted(v[:split], reverse=True)
                    assert v[split:] == sorted(v[split:])
                    for ids in (v[:split], v[split:]):
                        times = [x for x in decoded if x in ids]
                        for a in range(u+1):
                            assert turns([x <= a for x in times]) <= 1
            spanning += bool(regs[2] and regs[3])
            tests += 1
    return tests, spanning


def anchors():
    count = 0
    for copies in (1, 2, 3):
        b = 4
        for a in range(b):
            available = [i for i in range(copies*b) if i % b != a]
            for mask in product((False, True), repeat=len(available)):
                chosen = {i for i, on in zip(available, mask) if on}
                runs = sum(i-1 not in chosen for i in chosen)
                if runs >= copies:
                    continue
                for j in range(b):
                    if j != a:
                        assert any(b*i+j not in chosen for i in range(copies))
                        count += 1
    return count


def local_budget():
    count = 0
    for a in permutations(range(7)):
        # Only partition at sign changes. Both parts adjacent to an edge
        # are allowed opposite signs. Try a different time per subrange.
        boundary = {i for i in range(1, 6) if (a[i] > a[i-1]) != (a[i+1] > a[i])}
        for l, r in combinations(range(8), 2):
            z = sum(l <= i < r-1 for i in boundary)
            seq = a[l:r]
            assert max(turns([u <= t for u in seq]) for t in range(7)) <= 2*z+1
            count += 1
    return count


def scales():
    checks = 0
    for d in range(80, 801, 8):
        m = 2**d
        for r in (1, d+1):
            H = isqrt(isqrt(r*m-1))+1
            K = max(8192, 1 << (r-1).bit_length())
            b = 1 << ((H//K).bit_length()-1)
            for p in (1, 2, 5):
                n = 1 << ((H**3//(32*p*K)).bit_length()-1)
                assert 2*p*b*K*n <= m
                assert b*K <= H < 2*b*K
                assert n*32*p*K <= H**3 < n*64*p*K
                assert r*((H**3+r-1)//r) < H**3+r
                checks += 1
    return checks


if __name__ == "__main__":
    print(selector(), "selector cases,", order(), "low-switch balanced masks")
    print(*chronologies(), "cut checks and both donors occupied")
    print(anchors(), "anchor tests,", local_budget(), "interval tests,", scales(), "scales")
