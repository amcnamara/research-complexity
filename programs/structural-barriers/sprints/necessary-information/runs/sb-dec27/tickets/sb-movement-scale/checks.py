"""Finite independent checks for separation.md. Run python3 -B checks.py."""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import ceil, floor, log2, sqrt
from random import Random


def bits(x, size):
    return tuple((x >> (size - 1 - i)) & 1 for i in range(size))


def parity(x):
    return x.bit_count() & 1


def torus(x, side, mode):
    """The eight permutations in the spectral premise and eight lazy copies."""
    a, b = divmod(x, side)
    if mode < 8:
        sign = 1 if mode < 4 else -1
        delta = mode // 2 % 2
        if mode % 2:
            b = (b + sign * (2 * a + delta)) % side
        else:
            a = (a + sign * (2 * b + delta)) % side
    return a * side + b


def model():
    # Toy dimensions chosen to exercise rebalancing, wraps and source lookup.
    a, h, d, t, b = 10, 2, 2, 2, 4
    m, n, w = 2**a, 2**(a-h), a*a
    side, shifts = 8, (1, 3)
    q, blocks = side**2, 4
    assert n == q * blocks == 2**(b+d+t)
    gen = Random(317)
    array = [gen.randrange(2) for _ in range(n)]
    mapping = [[((j//q + shifts[i]) % blocks)*q + torus(j % q, side, 2+i)
                for j in range(n)] for i in range(t)]
    assert all(sorted(f) == list(range(n)) for f in mapping)
    doubled = array + array
    buckets = defaultdict(list)
    for j in range(n):
        v = 2*array[mapping[0][j]] + array[mapping[1][j]]
        buckets[j >> (t+d), v].append(j)
    old = {j: v for (_, v), js in buckets.items() for j in js}
    for y in range(2**b):
        spare = []
        for v in range(2**t):
            block = buckets[y, v]
            while len(block) > 2**d:
                spare.append(block.pop())
        for v in range(2**t):
            block = buckets[y, v]
            while len(block) < 2**d:
                block.append(spare.pop())
        assert not spare
    corrected = {j: v for (_, v), js in buckets.items() for j in js}
    exceptions = {j for j in range(n) if old[j] != corrected[j]}
    assert exceptions and len(exceptions) < n
    # Compare a column-first walk in physical j order with the logical table.
    incoming = defaultdict(dict)
    for j in exceptions:
        for i in range(t):
            dest = (j//q + shifts[i]) % blocks
            incoming[dest, i][j % q] = bits(corrected[j], t)[i]
    forms = gen.sample(range(1, n), w//2)
    masks = []
    names = []
    for _ in range(2):
        name = {}
        for (y, v), block in buckets.items():
            red = set(gen.sample(block, len(block)//2))
            ordered = sorted(block, key=lambda j: (j in red, j))
            for r, j in enumerate(ordered):
                name[j] = ((y << t) + v) * 2**d + r
        assert sorted(name.values()) == list(range(n))
        masks.append({j for j in name if name[j] & (1 << (d-1))})
        names.append(name)
    assert len(masks[0] ^ masks[1]) >= n//8
    for name, red in zip(names, masks):
        columns_a = [0] * (a+1+w)
        columns_b = columns_a.copy()
        for j in range(m):
            x = name[j] if j < n else j
            base = list(bits(x, a)) + [0]
            src = base.copy()
            dest = base.copy()
            parity_indices = []
            for i in range(t):
                logical = base[h+b+i]
                p = (j//q + shifts[i]) if j < n else None
                if j < n:
                    read = doubled[p*q + torus(j % q, side, 2+i)]
                    read = incoming[p % blocks, i].get(j % q, read)
                    assert read == logical
                    y = j >> (t+d)
                    assert bits(y, b) == tuple(base[h:h+b])
                    masks0 = [1, *bits(y, b), parity(y)]
                    src.extend(read ^ u for u in masks0)
                    dest.extend(logical ^ u for u in masks0)
                    dest[-1] ^= int(j in red)
                    parity_indices.append(len(dest)-1)
                else:
                    src.append(logical)
                    for _ in range(b+1):
                        src.append(int(x == n + len(src)))
                    dest = src.copy()
            if j < n:
                code = [0 if j in red else parity(j & f) for f in forms]
                src += code
                dest += code
                src += [0] * (a+1+w-len(src))
                dest += [0] * (a+1+w-len(dest))
            else:
                while len(src) < a+1+w:
                    src.append(int(x == n + len(src)))
                dest = src.copy()
            assert len(dest) == len(src) == len(columns_a)
            assert [i for i, (u, v) in enumerate(zip(src, dest)) if u != v] == (
                parity_indices if j in red else [])
            for i, (u, v) in enumerate(zip(src, dest)):
                columns_a[i] |= (u << x)
                columns_b[i] |= (v << x)
            if j < n:
                for sign in range(2):
                    obs = [x ^ sign for x in dest]
                    for i in range(t):
                        start = a + 1 + (b+2)*i
                        ref = obs[h+b+i]
                        assert ref ^ obs[start] == 1
                        high = tuple(ref ^ w0 for w0 in obs[start+1:start+1+b])
                        assert high == bits(j >> (t+d), b)
                        assert (sum(high) ^ obs[start+1+b] ^ ref) % 2 == int(j in red)
        for cols in [columns_a, columns_b]:
            assert len(set(cols)) == len(cols)
            assert not (set(cols) & {x ^ (2**m-1) for x in cols})
        # Counts of simultaneous ones suffice by inclusion-exclusion.
        # Subsets with no changed column agree pointwise.
        changed = {i for i in range(len(columns_a)) if columns_a[i] != columns_b[i]}
        seen = set()
        for i in changed:
            for depth in range(b):
                for rest in combinations([z for z in range(len(columns_a)) if z != i], depth):
                    if any(z < i and z in changed for z in rest):
                        continue
                    ca, cb = columns_a[i], columns_b[i]
                    for z in rest:
                        ca &= columns_a[z]
                        cb &= columns_b[z]
                    assert ca.bit_count() == cb.bit_count()
                    seen.add(depth+1)
        assert seen == set(range(1, b+1))
    # At order b+3 one can also prescribe the red digit and all b high digits.
    # Include the reference digit too so it cannot average out the parity.
    witness = list(range(h, h+b+1)) + [h+b+t, a+1+b+1]
    def intersection(cols):
        z = (1 << m)-1
        for i in witness:
            z &= cols[i]
        return z.bit_count()
    assert intersection(columns_a) != intersection(columns_b)
    print("balanced", n, "positions, exceptions", len(exceptions), "columns", len(columns_a),
          "two mask distance", len(masks[0] ^ masks[1]), "named counts through", b,
          "higher witness", (intersection(columns_a), intersection(columns_b)))


def routes():
    # 2 windows in the distinguished partition, or no arrival (-1).
    tested = 0
    negative = set()
    for route in product([-1, 0, 1], repeat=2):
        for sample in [set(), {0}, {1}, {0, 1}]:
            reachable = any(z in sample for z in route)
            for x, y, u, v in product(range(2), repeat=4):
                left, right = x ^ u, y ^ v
                if min(route[left], route[right]) < 0:
                    continue
                def report(sign, r):
                    return {(r[sign], sign)} if r[sign] in sample else set()
                observed = report(left, route)
                other = report(right, route)
                if observed == other and reachable:
                    assert left == right
                    assert x ^ y == u ^ v
                    tested += 1
                if left != right:
                    if not reachable and observed == other:
                        negative.add("no selected route")
                    if reachable and observed and not other:
                        negative.add("incomplete first partition")
                    if reachable and not observed and not report(right, route[::-1]):
                        negative.add("different routes")
    assert len(negative) == 3
    print("valid route implications", tested, "failed variants", sorted(negative))


def graph_count():
    # Exhaust every simple graph and every consistent vector of edge values.
    n = 5
    edges = list(combinations(range(n), 2))
    systems = 0
    for mask in range(2 ** len(edges)):
        E = [e for i, e in enumerate(edges) if (mask >> i) & 1]
        active = {v for e in E for v in e}
        counts = Counter(tuple(((p >> x) ^ (p >> y)) & 1 for x, y in E)
                         for p in range(2**n))
        for count in counts.values():
            assert count**2 <= 2 ** (2*n-len(active))
            systems += 1
    print("consistent systems on five vertices", systems)


def geometry():
    for side in range(2, 12):
        for i in range(16):
            assert sorted(torus(x, side, i) for x in range(side**2)) == list(range(side**2))
            if i < 8:
                assert all(torus(torus(x, side, i), side, i ^ 4) == x for x in range(side**2))
    gap = -log2((1+5*sqrt(2)/8)/2)/32
    assert gap > 40/20000
    # Integer exponent inequalities, in units of log F.
    assert -40 + 26//2 < -9
    assert 1-12 < -9 and 1-3 < 0 and 2*12 + 1 < 26
    assert 1/4 < 3/8 - 1/20000
    # Check rounding of the spectral power on the log scale.
    for z in [2**i for i in range(16, 23)]:
        l = floor(z/32)
        assert l*log2((1+5*sqrt(2)/8)/2) <= -40*z/20000
        assert 2*(ceil(2*log2(z))) + 8*l < z
    print("torus permutations and exponents OK, normalized gap exponent", format(gap, ".7f"))


if __name__ == "__main__":
    geometry()
    routes()
    graph_count()
    model()
