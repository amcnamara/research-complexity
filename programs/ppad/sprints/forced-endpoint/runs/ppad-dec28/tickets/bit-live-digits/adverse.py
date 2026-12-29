"""Check single-digit rerouting and the need to count changing G inputs."""
from itertools import combinations, product
from random import Random

from arms import printer, labels, q, t, b, r, helpers, copy, xor, gate, delta


def square(pair, kind, mode):
    # On the switching side the four helpers now give 0, r, t XOR r,
    # t XOR r, so comparing modes 1 and 3 needs one digit change.
    i, j = pair
    S, P = printer([pair], [kind], [mode])
    flipbase = helpers[1-pair[1-kind]//32]
    S[flipbase+3] = P[flipbase+3] = gate(t, r, xor)
    # Move the fixed tag helper to separate addresses in each half.
    for start in (22, 54):
        S[start] = P[start] = gate(t, r, copy)
    if not kind:
        P[j] = gate(i, 22+32*(1-i//32), lambda x, y: x & y)
    else:
        S[i] = gate(j, 22+32*(1-j//32), xor)
    return S, P


def apply(rows, x):
    return sum(table[(x >> i & 1)+2*(x >> j & 1)] << a
               for a, (i, j, table) in enumerate(rows))


def single_tests():
    tests = 0
    for a, c, kind in product((0, 1), repeat=3):
        (i, j), _, _ = labels([(a, c)]*3)
        # Vary the recipient over unused ordinary indices in the two halves.
        for ii in (i, i+1, i+2):
            for jj in (j, j+1, j+2):
                pair = (ii, jj)
                first = square(pair, kind, 1)
                second = square(pair, kind, 3)
                base = helpers[1-pair[1-kind]//32]
                assert delta(first, second) == {(kind, pair[kind], 1-pair[1-kind]//32, 1)}
                for bit in (0, 1):
                    x = (1 << t) | (bit << r)
                    # Both slots are independently prescribed helper values.
                    for d, h in ((base+1, bit), (base+3, 1-bit)):
                        x |= h << d
                    if kind:
                        x |= 1 << ii
                    assert (apply(first[kind], x) ^ apply(second[kind], x)) == 1 << pair[kind]
                    tests += 1
                # On mutual incidences mode 1 requires witness zero,
                # mode 3 requires one. Only P_j can vary in the ordinary tail.
                for needed, (S, P) in enumerate((first, second)):
                    witnesses = set()
                    for bit, free in product((0, 1), repeat=2):
                        x = (1 << t) | (bit << r) | (free << jj) | (1 << 22) | (1 << 54)
                        for h in helpers:
                            x |= (bit << (h+1)) | ((1-bit) << (h+2))
                            x |= (1-bit if h == base else 1) << (h+3)
                        y = apply(S, x)
                        if apply(P, y) == x:
                            assert y >> q & 1 and not (y >> b & 1)
                            witnesses.add(bit)
                    assert witnesses == {needed}
    print('single changed proposal bits', tests)


def footprints():
    rng = Random(472)
    # Each row is a list of (arm, switch bit, sign) triples, two names
    # and four truth bits. Arm -1 gives a constant. Test every pair of arms.
    w = 6
    count = 1 << w
    arms = 16
    region = list(range(arms)) + [-1]*(count-arms)
    def names(owner, a, c):
        return [(-1, 0, a >> j & 1) if (a >> j & 1) == (c >> j & 1)
                else (owner, 0, a >> j & 1) for j in range(w)]

    def read(row, active):
        def decode(segment):
            return sum((sign ^ int(s >= 0 and active.get(s, 0) == bit+1)) << j
                       for j, (s, bit, sign) in enumerate(segment))
        return decode(row[:w]), decode(row[w:2*w]), decode(row[2*w:])

    def observed(j, inputs):
        return {region[x] for x in (j, *inputs[:2]) if region[x] >= 0}

    # This record reads the second region only when the first arm changes.
    bad = names(0, 16, 1)+names(-1, 40, 40)+[(-1, 0, 0)]*4
    assert observed(31, read(bad, {})) == set()
    assert observed(31, read(bad, {0: 1})) == {1}

    checks = escapes = 0
    for j in range(count):
        owners = rng.sample(range(arms), rng.randrange(1, 6))
        row = (bad if j == 31 else
               [(rng.choice(owners+[-1]), rng.randrange(2), rng.randrange(2))
                for _ in range(2*w+4)])
        changing = {s for s, _, _ in row if s >= 0}
        seen = changing | observed(j, read(row, {}))
        for s in changing:
            for mode in (1, 2):
                seen.update(observed(j, read(row, {s: mode})))
        assert len(seen) <= 3+5*len(changing)
        for x, y in combinations(range(arms), 2):
            if {x, y} <= seen:
                continue
            avoid = x if x not in seen else y
            escapes += 1
            for l, h in product(range(3), repeat=2):
                actual = {x: l, y: h}
                result = read(row, actual)
                assert avoid not in observed(j, result)
                actual.pop(avoid)
                assert result == read(row, actual)
                checks += 1
    print('record and pair combinations', escapes, 'checks', checks)


if __name__ == '__main__':
    single_tests()
    footprints()
