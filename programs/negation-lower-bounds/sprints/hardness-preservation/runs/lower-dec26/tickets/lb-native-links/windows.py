"""Bit-parallel test of the positive circuit in slack.md and profiles.md.

Each bit in a wire is one input assignment. All operations on circuit wires
are AND and OR. Ordinary integer operations in the checks inspect truth tables.
"""
from functools import lru_cache, reduce
from itertools import combinations, permutations, product
from operator import and_, or_


def join(bits):
    return reduce(or_, bits, 0)


FULL = (1 << 512) - 1


def meet(bits):
    return reduce(and_, bits, FULL)


def table(pred):
    return sum(1 << x for x in range(512) if pred(x))


def count(bits, k):
    return join(meet(c) for c in combinations(bits, k))


X = [table(lambda x: x >> j & 1) for j in range(9)]
TERMS = [sum(1 << (3*i+j) for i, j in enumerate(p)) for p in permutations(range(3))]
PM = table(lambda x: any(x & term == term for term in TERMS))
DUAL = table(lambda x: all(x & term for term in TERMS))
# Row masks give the positive requirements for naming a local subset.
SUBSETS = [[meet(X[3*i+j] for j in range(3) if u >> j & 1)
            for u in range(8)] for i in range(3)]


def signed_gate(rails, dual):
    # Exact rails give matching or its dual. Include a redundant signed
    # branch for each clashing rail pair so any ambiguity can leak.
    scores = []
    for term in TERMS:
        a, b, c = [rails[j] for j in range(9) if term >> j & 1]
        if dual:
            a, b, c = [z[::-1] for z in (a, b, c)]
        passed = a[1] & b[1] & c[1]
        failed = a[0] | b[0] | c[0]
        clash = (a[1] & a[0]) | (b[1] & b[0]) | (c[1] & c[0])
        scores.append((failed if dual else passed) | clash)
    return (meet if dual else join)(scores)


def supports(opts, group, checksum, wanted):
    # For each option in 'wanted', allow precisely the supported XOR.
    state = [FULL] + [0]*7
    for i in group:
        if i != wanted:
            state = [join(state[j] & opts[i][j ^ k] for j in range(8))
                     for k in range(8)]
    return [o & state[checksum ^ u] for u, o in enumerate(opts[wanted])]


@lru_cache(None)
def row_test(opts, d, dual):
    # The first partition may collide on ambiguous rows. For d=2 the
    # other two partitions separate every pair in at least one map.
    maps = [((0, 1, 2),)]
    if d == 2:
        maps += [((0, 1), (2,)), ((0, 2), (1,))]
    ans = FULL
    for groups in maps:
        by_sum = []
        for group in groups:
            by_sum.append([{i: supports(opts, group, s, i) for i in group}
                           for s in range(8)])
        result = 0
        for checks in product(*by_sum):
            surv = {i: options for group in checks for i, options in group.items()}
            guard = meet(join(surv[i]) for i in range(3))
            if not guard:
                continue
            rails = [[join(q for u, q in enumerate(surv[i]) if u >> j & 1 == b)
                      for b in (0, 1)] for i in range(3) for j in range(3)]
            result |= guard & signed_gate(rails, dual)
        ans &= result
    return ans


def scenario(base, l, d, dual):
    tokens = [(i, j) for i, p in enumerate(base) for j in range(p+1, 4)]
    guard = meet(count(X[3*i:3*i+3], p) for i, p in enumerate(base))
    high = {a: count(X[3*a[0]:3*a[0]+3], a[1]) for a in tokens}
    target = DUAL if dual else PM
    yes = target & guard & table(lambda x: x.bit_count() >= sum(base)+l)
    no = FULL ^ target
    no &= table(lambda x: x.bit_count() <= sum(base)+l+d)
    # Include an injective map, an intermediate one and a constant map.
    out = guard
    states = 0
    for n in (len(tokens), 3, 1):
        f = {tok: a % n for a, tok in enumerate(tokens)}
        separated = meet(FULL ^ (high[a] & high[b])
                         for a, b in combinations(tokens, 2) if f[a] == f[b])

        @lru_cache(None)
        def state(mask):
            nonlocal states
            states += 1
            rest = [a for a in tokens if f[a] not in mask]
            neg = {}
            for a in rest:
                if len(mask) == d:
                    neg[a] = count([high[b] for b in rest if b != a], l)
                else:
                    neg[a] = join(high[b] for b in rest if b != a and f[b] == f[a])
                    neg[a] |= state(mask | {f[a]})
            opts = []
            for i in range(3):
                row = [a for a in rest if a[0] == i]
                exact = [0]*4
                for bits in product((0, 1), repeat=len(row)):
                    exact[base[i]+sum(bits)] |= meet(
                        high[a] if bit else neg[a] for a, bit in zip(row, bits))
                opts.append(tuple(exact[u.bit_count()] & SUBSETS[i][u] for u in range(8)))
            res = row_test(tuple(opts), d, dual)
            vacant = FULL ^ join(high[a] for a in tokens if f[a] in mask)
            occupied = meet(join(high[a] for a in tokens if f[a] == c) for c in mask)
            assert not (yes & vacant & (FULL ^ res))
            assert not (no & guard & separated & occupied & res)
            return res

        out &= state(frozenset())
    assert not (yes & (FULL ^ out)) and not (no & out)
    # The circuit must be monotone everywhere including outside both promises.
    assert all(not ((out & (FULL ^ bit)) << (1 << j) & (FULL ^ out))
               for j, bit in enumerate(X))
    return states, yes.bit_count(), no.bit_count()


def shifts():
    tests = 0
    for m in range(1, 36):
        for cap in range(m+1):
            for e in range(1, 9):
                for w in range(m+1):
                    # Ordinary threshold for all w, plus tailored test at
                    # each of the extra starts for a covered w.
                    for covered in (False, True):
                        mark = covered and w <= cap
                        total = sum(w >= t or (mark and t-e <= w < t)
                                    for t in range(1, m+e+1))
                        assert total == w + e*mark
                    partial = sum(w >= (t-e if t <= cap+e else t)
                                  for t in range(1, m+e+1))
                    assert partial >= w + e*(w <= cap)
                    tests += 1
    print("tail instances", tests)


if __name__ == "__main__":
    for baseline, dual_sign in (((1, 1, 1), False), ((0, 1, 2), False),
                                ((2, 0, 1), True), ((0, 0, 0), True)):
        runs = [scenario(baseline, offset, span, dual_sign)
                for offset in range(10-sum(baseline)) for span in (1, 2)]
        print("baseline", baseline, "dual", dual_sign, "windows", len(runs),
              "states, yes, no", tuple(map(sum, zip(*runs))))
    shifts()
