"""Test the full three-use circuit on matched K4 and audit both saved libraries.

Numbers of ports, live gates and saved signals are physical counts.
Integers pack different input words. Only the DNF is streamed, one gate at a time.
"""

from itertools import combinations, product

N = 4
V = 2*N
P = 16*V
HARD = list(combinations(range(N), 2))
EXTERIOR = list(combinations(range(N, V), 2))
MATCH = [(i, i+N) for i in range(N)]
TREE = MATCH + [e for e in EXTERIOR if N in e]
TAGS = [e for e in EXTERIOR if e not in TREE]
T = len(TAGS)
LEAF = N+1
EDGES = HARD + EXTERIOR + MATCH
INC = [[i for i, e in enumerate(EDGES) if w in e] for w in range(V)]
assert T == 3 and len(TREE) == V-1


def port(w, chosen):
    return 16*w + sum(1 << j for j, i in enumerate(INC[w]) if EDGES[i] in chosen)


def marker(edge):
    # Orient away from the reserved leaf. Two markers share an endpoint.
    w = edge[1]
    assert w != LEAF
    return port(w, {edge}), port(w, {edge, (w-N, w)})


def square():
    a, b = [e for e in TAGS if LEAF in e]
    return [port(LEAF, chosen) for chosen in
            [set(), {a}, {b}, {a, b, (LEAF-N, LEAF)}]]


def pair_checks():
    for e in TREE:
        for w in e:
            toggle = 1 << INC[w].index(EDGES.index(e))
            for r in range(16):
                if not r & toggle:
                    yield 16*w+r, 16*w+r+toggle


def row_indices(address):
    return [16*w + sum(1 << j for j, i in enumerate(star) if (address >> i) & 1)
            for w, star in enumerate(INC)]


def column(table):
    word = 0
    for w, star in enumerate(INC):
        for r in range(16):
            parity = sum(table[i][(r >> j) & 1] for j, i in enumerate(star)) % 2
            if parity == (w == 0):
                word |= 1 << (16*w+r)
    return word


def samples():
    words, rows, cols = [], [], []
    for tag in TAGS:
        start = len(words)
        for address in range(1 << len(HARD)):
            z = address | (1 << EDGES.index(tag))
            words.append(sum(1 << i for i in row_indices(z)))
        rows.append((1 << len(words)) - (1 << start))
        start = len(words)
        fixed = tuple((0, int(e in TREE or e == tag)) for e in EXTERIOR + MATCH)
        for data in product(list(product(range(2), repeat=2)), repeat=len(HARD)):
            words.append(column(data + fixed))
        cols.append((1 << len(words)) - (1 << start))
    # Distinct table assignments can give the same column word.
    assert len(set(words)) == T*(64+512)
    # Live nonconstancy witnesses: zero, one, and one minus the four square ports.
    full = (1 << P) - 1
    special = full ^ sum(1 << i for i in square())
    assert all(special & ((1 << i) | (1 << j)) for i, j in pair_checks())
    words.extend([0, full, special])
    packed = [bytearray((len(words)+7)//8) for _ in range(P)]
    for j, w in enumerate(words):
        while w:
            bit = w & -w
            packed[bit.bit_length()-1][j//8] |= 1 << (j % 8)
            w ^= bit
    return [int.from_bytes(x, "little") for x in packed], rows, cols, (1 << len(words))-1


class Controls:
    def __init__(self, x, all_bits, cut=None):
        self.slots = list(x)

        def gate(value):
            self.slots.append(value)
            return value

        def fold(inputs, op):
            it = iter(inputs)
            w = next(it)
            for bit in it:
                w = gate(w & bit if op == "and" else w | bit)
            return w

        indices = [marker(tag) for tag in TAGS]
        self.p = [x[i] for i, _ in indices]
        d = [x[i] for _, i in indices]
        q = [fold((x[i] for i in range(P) if i//16 == j//16 and i != j), "or")
             for j, _ in indices]
        r = [gate(pi | qi) for pi, qi in zip(self.p, q)]
        check = fold((x[i] for i in square()), "or")
        h = fold([check] + q, "and")
        tree = fold((gate(x[i] | x[j]) for i, j in pair_checks()), "and")
        assert len(self.slots)-P == 32*V + 16*T - 30
        z = gate(all_bits ^ h if cut is None else cut[0])
        uses = [z]*T if cut is None else cut
        s = [gate(ri & zi) for ri, zi in zip(r, uses)]
        self.a = fold((gate(qi | si) for qi, si in zip(q, s)), "and")
        self.b = gate(tree & fold((gate(di & si) for di, si in zip(d, s)), "or"))
        self.masked = [gate(gate(self.a & bit) | self.b) for bit in x]
        assert len(self.slots)-P == 64*V + 21*T - 30


def dnf(inputs, check):
    # Rebuild the exact raw-row DNF, auditing every intermediate wire.
    count = 0
    out = 0
    for a in range(1 << len(EDGES)):
        indices = row_indices(a)
        value = inputs[indices[0]]
        for i in indices[1:]:
            value &= inputs[i]
            assert check(value)
            count += 1
        if a:
            out |= value
            assert check(out)
            count += 1
        else:
            out = value
    assert count == V*(1 << len(EDGES)) - 1
    return out, count


def main():
    x, rows, cols, all_bits = samples()
    pos, neg = sum(rows), sum(cols)
    assert pos.bit_count() == 64*T and neg.bit_count() == 4096*T

    def valid(value):
        return value & pos == pos and not value & neg

    def varies(value):
        return value != 0 and value != all_bits

    # Every possible affine pass pattern with the matching coordinate active.
    indices = [i % 16 for i in square()]
    for slope in range(8, 16):
        for intercept in range(2):
            assert sum(((r & slope).bit_count() + intercept) % 2 for r in indices) % 2

    live = Controls(x, all_bits)
    lo = Controls(x, all_bits, [0]*T)
    hi = Controls(x, all_bits, [all_bits]*T)
    cheap = Controls(x, all_bits, live.p)
    assert all(map(varies, live.slots))
    out, size = dnf(live.masked, varies)
    floor, _ = dnf(lo.masked, lambda w: not w & pos)
    ceil, _ = dnf(hi.masked, lambda w: w & neg == neg)
    restored, _ = dnf(cheap.masked, lambda w: True)
    raw, _ = dnf(x, lambda w: True)
    assert valid(out) and valid(restored) and valid(raw)
    assert not floor & pos and ceil & neg == neg
    # A uniform mask either saturates every input or passes the original word.
    for c, result in [(live, out), (lo, floor), (hi, ceil), (cheap, restored)]:
        assert result == ((c.a & raw) | c.b)

    leaves = {}
    for vec in product((0, all_bits), repeat=T):
        c = Controls(x, all_bits, vec)
        result = (c.a & raw) | c.b
        leaves[vec] = result
        for i in range(T):
            assert not (result ^ vec[i]) & (rows[i] | cols[i])
        low = sum(rows[i] for i in range(T) if not vec[i])
        high = sum(cols[i] for i in range(T) if vec[i])
        assert not any(w & low for w in c.masked)
        assert all(w & high == high for w in c.masked)
        for i, j in product(range(T), repeat=2):
            if i == j or vec[i] > vec[j]:
                continue
            pair = rows[i] | cols[j]
            active = {x[16*w + u] & pair for w in range(N) for u in range(8)}
            assert len(active) == 8*N
            for w in c.slots:
                if not w & rows[i] or w & cols[j] == cols[j]:
                    continue
                assert w & pair in active
            # All DNF slots inherit zero on rows[i] or one on cols[j].
            # The two uniform DNF runs also check those slots directly.

    def interpolate(prefix):
        if len(prefix) == T:
            return leaves[prefix]
        left = interpolate(prefix + (0,))
        right = interpolate(prefix + (all_bits,))
        assert not left & ~right
        return left | (live.p[len(prefix)] & right)

    assert interpolate(()) == restored

    clear = list(pair_checks())[:2]
    assert len(set(clear[0] + clear[1])) == 4
    assert len({i//16 for i in clear[0] + clear[1]}) == 1
    recovered = 0
    for a, b in clear:
        projected = x.copy()
        projected[a] = projected[b] = 0
        c = Controls(projected, all_bits, [all_bits]*T)
        value, _ = dnf(c.masked, lambda w: True)
        assert not value & neg
        recovered |= value
    assert valid(recovered)
    print(f"{pos.bit_count()} tagged rows, {neg.bit_count()} table assignments "
          f"({512*T} distinct tagged column words), "
          f"{1 << T} settings, {T*(T-1)} ordered collisions")
    print(f"{size} DNF gates, {size + len(live.slots)-P} live gates, "
          f"{2*(size+len(lo.slots))} saved slots per collision")
    print("Both rewiring and two-projection recovery passed on every tagged case.")


if __name__ == "__main__":
    main()
