"""Finite activation paths, dummy replies, and a guarded circuit switch."""
from itertools import product


def gadget(n, a, opened, loose):
    # n core vertices after an anchor. The other neighbor of the anchor
    # is the permission leaf. Coordinates are on a single line in order.
    edges = n+1
    stars = [{(0,), (1,)} if a else {(0,)},
             {(1, 0), (0, 1)} if opened else {(1, 0)}]
    stars += [{(0, 0), (1, 1)} for _ in range(n-1)]
    stars += [{(0,), (1,)} if loose else {(0,)}]
    V = n+2
    dirs = [{tuple(x ^ y for x, y in zip(s, t)) for s in A for t in A}
            for A in stars]
    # Check affine closure explicitly.
    for A, D in zip(stars, dirs):
        assert all(tuple(x ^ y for x, y in zip(s, d)) in A for s in A for d in D)
    answers, responses, local = [], 0, True
    tests = 0
    for bits in product(range(2), repeat=edges):
        rows = [(bits[0],)]+[bits[i:i+2] for i in range(n)]+[(bits[-1],)]
        ok = sum((s in A) << i for i, (s, A) in enumerate(zip(rows, stars)))
        dir_ok = sum((s in A) << i for i, (s, A) in enumerate(zip(rows, dirs)))
        support = sum(b << i for i, b in enumerate(bits))
        answers.append((ok, dir_ok, support | (support << 1)))
    for B in range(1, 1 << V):
        if B.bit_count() > n:
            continue
        tests += 1
        local &= any((ok & B) == B for ok, _, _ in answers)
        for ok, dr, support in answers:
            if support & ~B:
                continue
            for i in range(V):
                if (ok & B & (1 << i)) and not (B & ~dr & ~(1 << i)):
                    responses |= 1 << i
    full = (1 << V)-1
    yes = any(ok == full for ok, _, _ in answers)
    assert (yes, local, responses == full) == (a or (opened and loose), a or opened, a)
    return tests


def contradiction(n):
    # n+1 vertices, opposite endpoint conditions, n consecutive equal bits.
    full = (1 << (n+1))-1
    valid = []
    for bits in product(range(2), repeat=n):
        ok = [bits[0] == 0]+[x == y for x, y in zip(bits, bits[1:])]+[bits[-1] == 1]
        valid.append(sum(x << i for i, x in enumerate(ok)))
    assert full not in valid
    assert all(any((x & B) == B for x in valid) for B in range(full))


def controls():
    # Four policies on a single Boolean reply from each branch. The
    # actual local pair is (AB,1). Its varying bit suffices on this face.
    good = 0
    for pick, g0, g1, f0, f1 in product(range(2), repeat=5):
        def run(left, right):
            all_ok = left & right
            residual = left & (1-all_ok)
            return (g0, g1)[residual] if pick else (f0, f1)[all_ok]
        if run(1, 1) != 1:
            continue
        good += 1
        dummy = g0 if pick else f0
        left, right = 1-dummy, dummy
        # Even if the postprocessor changes on the other reply, the
        # selected message here is the dummy and the output is wrong.
        assert run(left, right) != left
    return good


def conditional():
    # Four raw ports with one fixed high and one fixed low on the face.
    # Two producer positions on each branch, every subsequent truth table
    # of the earlier supply and an exterior bit (even allowing signed ones).
    cases = 0
    for x, y, left, right in product(range(2), repeat=4):
        J, notJ = x & (1-y), (1-x) | y
        for a, b in product(range(16), repeat=2):
            first = 1-((J & left) | (notJ & x))
            def entry(z, u):
                return (z >> (2*u + right)) & 1
            out = 1-((J & entry(a, first)) | (notJ & entry(b, first)))
            assert out == 1-entry(a, 1-left) if J else out == 1-entry(b, 1-x)
            cases += 1
    return cases


if __name__ == "__main__":
    count = 0
    for n in range(2, 8):
        contradiction(n)
        for config in product(range(2), repeat=3):
            count += gadget(n, *config)
    print("local sets", count, "valid top choices", controls(), "switch cases", conditional())
