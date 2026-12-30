"""Exact local support, strictness and private backward checks for shared.md."""
from itertools import combinations, product
from random import Random
from routing import routed, split


def value2(a, w, forced):
    # Optimize pairs at fixed singles. Compare on the half-grid, scaled by two.
    return max(sum(t * u for t, u in zip(bits, a))
               + sum(v * (min(bits[j], bits[k]) if v >= 0
                          else max(0, bits[j] + bits[k] - 2))
                     for (j, k), v in w.items())
               for bits in product(range(3), repeat=len(a))
               if forced is None or bits[forced] == 2)


def upper(p, a, w, queries, forced, left):
    n = len(a)
    ks, js = list(range(p)), range(p, n)
    move = forced if forced is not None and forced < p else None
    if move is not None:
        ks.insert(0, ks.pop(move))
    anchor = set(ks) if not left else set(ks[:1] if move is not None else [])
    al = a.copy()
    data = {}
    for j in js:
        x = [max(0, w[k, j]) for k in range(p)]
        r, = routed(x, [(move, queries[j])])
        sorted_x = [x[k] for k in ks]
        al[j] += r
        slices = split(sorted_x, r)
        for k, v in zip(ks, slices):
            al[k] += x[k] - v
        data[j] = (r, sorted_x)
    tests = [abs(u) for u in al] + [w[k, j] for k in ks for j in js]
    if forced is not None:
        tests.append(al[forced])
    h = sum(max(0, al[j]) for j in js)
    h += sum(al[k] for k in anchor)
    h += sum(max(0, -al[k] if k in anchor else al[k]) for k in ks)
    for (k, j), v in w.items():
        if k < p <= j:
            continue
        h += max(0, v)
        tests.append(max(min(v, al[k], al[j]), min(-v, max(-al[k], -al[j]))))
    for j, (_, x) in data.items():
        options = []
        for l in range(int(move is not None), p + 1):
            near = min(x) // 8 - abs(queries[j] - sum(x[:l]))
            tests_l = [near] + [max(-al[j], al[k]) for k in ks[:l]]
            tests_l += [max(al[j], -al[k]) for k in ks[l:]]
            options.append(min(tests_l))
        tests.append(max(options))
    return h, max(0, min(tests)), al, data, anchor, ks


def varied():
    # A general upper certificate can fail. Test the exact guard on signed prices.
    rand = Random(633)
    fallback = strict = 0
    for p in (1, 2):
        for _ in range(3000):
            a = [rand.randrange(-12, 13) for _ in range(3)]
            w = {e: 8 * rand.randrange(-2, 4) for e in combinations(range(3), 2)}
            q = {j: 8 * rand.randrange(5) for j in range(p, 3)}
            f = rand.choice([None, 0, 1, 2])
            u, rho, *_ = upper(p, a, w, q, f, True)
            h = value2(a, w, f)
            assert min(2 * u, h + 2 * rho) == h
            fallback += 2 * u > h
            strict += rho > 0
    assert fallback and strict
    print("6000 signed tests,", fallback, "strict fallbacks,", strict, "strict shortcuts")


def endpoints():
    p, n = 3, 6
    targets = range(p, n)
    cases = through = dummy = seams = 0
    for left, f in [(False, None)] + [(True, k) for k in [None, *range(n)]]:
        order = list(range(p))
        if f is not None and f < p:
            order.insert(0, order.pop(f))
        anchor = set(range(p)) if not left else {k for k in order if k == f}
        is_target = f in targets
        for special in (False, True):
            if special and is_target:
                continue
            levels = [[int(f is not None)] if special else
                      ([0] if f == j else range(1, p + 1)) for j in targets]
            for lam in product(*levels):
                w0 = {(k, j): 8 * (2 + (k + 2 * j) % 3) for k in order for j in targets}
                a0 = [0] * n
                for j, l in zip(targets, lam):
                    for ix, k in enumerate(order):
                        a0[j if ix < l else k] -= w0[k, j]
                q = {j: -a0[j] for j in targets}

                def execute(chosen):
                    nonlocal cases, seams
                    cases += 1
                    a = [u + (1 if j in chosen else -1) for j, u in enumerate(a0)]
                    w = {e: w0.get(e, 1 if set(e) <= chosen else -1)
                         for e in combinations(range(n), 2)}
                    u, rho, al, data, base, ks = upper(p, a, w, q, f, left)
                    assert base == anchor and ks == order
                    assert rho > 0 and {k for k, v in enumerate(al) if v > 0} == chosen
                    actual = sum(a[j] for j in chosen) + sum(
                        v for e, v in w.items() if set(e) <= chosen)
                    assert actual == u
                    # Private hinges. r = d - [d-x]+ with d=[R-Pprev]+.
                    record = []
                    for ix, k in enumerate(ks):
                        sign = -1 if k in anchor else 1
                        active = int(sign * al[k] > 0)
                        record.append(active)
                        for j, (r, x) in data.items():
                            gap = r - sum(x[:ix])
                            incoming = -sign * active
                            passed = -incoming * int(max(0, gap) > x[ix])
                            record.extend([passed, (incoming + passed) * int(gap > 0)])
                    if chosen.intersection(ks) == anchor:
                        seams += 1
                        assert not any(record)
                    return tuple(record)

                if special:
                    for j, v in combinations(targets, 2):
                        fixed = {f} if f is not None else set()
                        rows = [execute(fixed | extra)
                                for extra in (set(), {j}, {v}, {j, v})]
                        assert len(set(rows)) == 1
                        dummy += 1
                else:
                    for reverse in (False, True):
                        earlier = set()
                        for l, j in sorted((l, -j if reverse else j)
                                           for j, l in zip(targets, lam)):
                            j = abs(j)
                            if j != f:
                                before = set(order[:l]) | earlier
                                assert execute(before) == execute(before | {j})
                                through += 1
                            earlier.add(j)
    print(cases, "strict endpoints,", through, "increments,", dummy, "dummy tests,",
          seams, "anchor checks")


if __name__ == "__main__":
    varied()
    endpoints()
