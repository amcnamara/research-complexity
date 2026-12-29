"""Check the two incoming bounds for small adaptive targets with failed seeds."""
from collections import Counter


def test(d, p, e, rotate, detach):
    # One proposal reads at most one new bit. All vertices are three-bit.
    # The path from zero ends at 1 or 4. 2 -> 6 is mutually present
    # only if both its tail and its head cooperate.
    B = p + 4 + e
    assert B < d and p in (0, 1)
    r = d-B
    order = [(i+rotate) % d for i in range(d)]

    def proposals(x, reads):
        def ask(i):
            reads.add(i)
            return (x >> i) & 1

        shift = ask(0) if p else 0

        def sel(j):
            return p + ((j+shift) % (d-p))

        def f(v, forward):
            if v in (0, 1, 4):
                if forward and v == 0:
                    return 4 if ask(sel(0)) else 1
                if not forward and v:
                    return 0 if v == (4 if ask(sel(0)) else 1) else v
            if detach and forward and v == 2 and ask(sel(1)):
                return 6
            if detach and not forward and v == 6 and ask(sel(2)):
                return 2
            return v
        return f, ask, sel

    def inspect(x):
        f, _, _ = proposals(x, set())
        s = [f(v, True) for v in range(8)]
        t = [f(v, False) for v in range(8)]
        assert t[0] == 0 and s[0] and t[s[0]] == 0
        extra = [v for v in range(1, 8) if t[s[v]] == v != s[t[v]]]
        sinks = [v for v in range(1, 8) if s[t[v]] == v != t[s[v]]]
        assert len(sinks) == len(extra)+1
        if extra:
            # Certificate for an extra source, omitting the shared setup reads.
            reads = set()
            op, _, _ = proposals(x, reads)
            reads.clear()
            v = extra[0]
            assert op(op(v, True), False) == v != op(op(v, False), True)
            assert len(reads) <= 4
            return 'multiple', reads
        reads = set()
        op, ask, sel = proposals(x, reads)
        v = sinks[0]
        assert op(op(v, False), True) == v != op(op(v, True), False)
        bit = v >> 2
        if e:
            bit ^= ask(sel(3+bit))
        assert len(reads) <= B
        omitted = [i for i in order if i not in reads]
        status = 'good' if (x.bit_count() & 1) == bit else 'wrong'
        return status, set(omitted[:r])

    cases = [inspect(x) for x in range(1 << d)]
    hits = [set() for _ in cases]
    g = 0
    for x, (status, free) in enumerate(cases):
        if status == 'good':
            g += 1
            assert len(free) == r
            for i in free:
                y = x ^ (1 << i)
                typ, allowed = cases[y]
                assert typ != 'good' and i in allowed
                if typ == 'wrong':
                    assert free == allowed
                hits[y].add(i)
    totals = Counter()
    for (typ, _), positions in zip(cases, hits, strict=True):
        totals[typ] += len(positions)
        assert len(positions) <= dict(good=0, wrong=r, multiple=4)[typ]
    assert sum(totals.values()) == r*g <= max(r, 4)*((1 << d)-g)
    if not detach:
        assert 2*g == len(cases)
    return totals


def main():
    n = words = 0
    totals = Counter()
    for p in (0,1):
        for e in (0,1):
            for d in range(5+p+e,12):
                for rot in range(d):
                    for detach in (False,True):
                        totals.update(test(d,p,e,rot,detach))
                        n += 1
                        words += 1 << d
    assert totals['multiple'] and totals['wrong'] and not totals['good']
    print(f"direction cases={n} inputs={words} incoming={dict(totals)}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    main()
