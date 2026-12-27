"""Recover bypass groups without layout information. Python standard library."""
from collections import Counter
from itertools import product
from random import Random


def bits(w):
    while w:
        yield (w & -w).bit_length()-1
        w &= w-1


def xor(words):
    s = 0
    for v in words:
        s ^= v
    return s


def decode(cols, target, program=()):
    # Process the enabled program vectors first and discard their
    # coordinates in the resulting basis of program and switch columns.
    echelon = {}

    def reduce_column(x, ident):
        rep = 0
        while x:
            k = x.bit_length()-1
            if k not in echelon:
                if ident is None:
                    raise ValueError("target outside total span")
                echelon[k] = (x, rep ^ ident)
                return ident
            v, mask = echelon[k]
            x ^= v
            rep ^= mask
        return rep

    for a in program:
        reduce_column(a, 0)
    A = [reduce_column(a, 1 << i) for i, a in enumerate(cols)]
    t = reduce_column(target, None)
    assert t
    graph = A[:]
    for i, a in enumerate(A):
        for j in bits(a):
            graph[j] |= 1 << i
    active = []
    unseen = t
    while unseen:
        reach, nxt = 0, unseen & -unseen
        while reach != nxt:
            reach = nxt
            for j in bits(reach):
                nxt |= graph[j]
        marked = sum(1 << j for j in bits(reach) if A[j] == (t & reach))
        active.append((reach, marked))
        unseen &= ~reach
    return tuple(sorted(active))


def minimal(cols, t):
    reps = [m for m in range(1 << len(cols))
            if xor(cols[j] for j in bits(m)) == t]
    return tuple(r for r in reps if not any(s != r and (r & s) == s for s in reps))


def brute():
    # All labelled five-column representations over the three-bit space,
    # with fixed nonzero target. Change of coordinates covers other targets.
    functions = {}
    count = 0
    for cols in product(range(8), repeat=5):
        family = minimal(cols, 1)
        if not family:
            continue
        got = decode(cols, 1)
        assert functions.setdefault(family, got) == got
        assert sum(1 << i for i in range(5)
                   if any(s >> i & 1 for s in family)) == sum(a for a, _ in got)
        for a, j in got:
            assert all((s & a) != 0 for s in family)
            assert j == sum(1 << i for i in bits(a) if any(
                s & a == 1 << i for s in family))
        count += 1
    print("eligible representations", count, "functions", len(functions))


def layouts():
    # Includes zero columns, multiple singleton successes, mandatory
    # components splitting up and dependence hidden by the program quotient.
    rng = Random(1193)
    counts = Counter()
    for cols in product(range(4), repeat=3):
        for target in (1, 2, 3):
            family = minimal(cols, target)
            if not family:
                continue
            essential = [j for j in range(3) if any(s >> j & 1 for s in family)]
            for R in range(2, 7):
                raw = []
                t = 0
                expected = []
                for i in range(R):
                    k = len(raw)
                    t ^= target << (2*i)
                    raw.extend(v << (2*i) for v in cols)
                    if i < R-1:
                        raw.append(target << (2*i))
                        expected.append((essential + [3], [j for j in range(4)
                                         if raw[k+j] == target << (2*i)], k))
                raw.extend([0, 0])
                for _ in range(5):
                    # Extra variables unrelated to acceptance and eight
                    # program columns, random mixtures and coordinate order.
                    z = 2*R
                    raw[-1] = 1 << z
                    size = z+9
                    basis = [1 << j for j in range(size)]
                    for _ in range(10*size):
                        a,b = rng.sample(range(size),2)
                        basis[a] ^= basis[b]

                    def hide(v):
                        return xor(basis[i] for i in bits(v ^ (rng.randrange(256) << (z+1))))

                    perm = list(range(len(raw)))
                    rng.shuffle(perm)
                    encoded = [0]*len(raw)
                    for i,a in enumerate(raw):
                        encoded[perm[i]] = hide(a)
                    program = basis[z+1:] + [0, basis[-1] ^ basis[-2]]
                    rng.shuffle(program)
                    groups = decode(encoded, hide(t), program)
                    largest = max(a.bit_count() for a,_ in groups)
                    got = sorted((a,b) for a,b in groups if a.bit_count() == largest)

                    def mask(ids, start):
                        return sum(1 << perm[start+i] for i in ids)

                    want = sorted((mask(a,k), mask(b,k)) for a,b,k in expected)
                    assert got == want
                    counts["layouts"] += 1
                    counts["parallel"] += int(target in cols)
                    counts["split"] += int(len(groups) > R)
    print(dict(counts))


def layers():
    count = 0
    for H in range(1, 5):
        sizes = [1+2*j for j in range(H)]
        for R in range(2, 6):
            for c in range(2*H+1):
                for local in product(range(R), repeat=H):
                    code = [int(c>a or (c>=a and local[j]>=b))
                            for j,a in enumerate(sizes) for b in range(R)]
                    assert code == sorted(code, reverse=True)
                    if c in sizes:
                        j = sizes.index(c)
                        assert sum(code)-1 == j*R+local[j]
                    count += 1
    print("layer guards including rank-zero threshold", count)


if __name__ == "__main__":
    brute()
    layouts()
    layers()
