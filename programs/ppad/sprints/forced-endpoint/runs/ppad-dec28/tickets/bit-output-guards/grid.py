"""Check the printed grid subcubes on a scaled finite layout."""
from itertools import combinations, product
from random import Random
from feedback import cases, p, Z, O

# Use w=7 and r=2 for the small layout (five prefix bits rather than four).
cases.width(7)
W, M, R, S = p.W, p.M, 2, 4
t, h = 1, 2
FB, MARK, MODE = range(24, 27), (27, 28), (29, 30)
H = range(32, 64)
BANKS = list(product(range(2), range(2), range(R)))
REPS = list(product(range(len(BANKS)), range(S), range(S)))
COPY, NEG = "01", "10"
OR, AND, DIFF = "0111", "0001", "0010"


def record(u):
    b, row, col = u
    side, slot, digit = BANKS[b]
    return side, H[2*(S*row+col)], slot, digit


def offset(u):
    side, j, slot, digit = record(u)
    return len(p.HEADER) + (M*side+j)*p.BITS + 2 + W*slot + W-1-digit


def controls(mode, reps):
    # 32 row and 32 column selection coordinates.
    if mode == 0:
        return set()
    if mode == 1:
        return {64 + S*b+i for b, i, _ in reps}
    return {96 + S*b+j for b, _, j in reps}


def test_print(mode, reps, data):
    lo = {u: 0 for u in REPS}
    if mode == 2:
        # Bottom OR has neutral 0. At the upper AND use both ones on
        # the sibling subtree. The two selected columns are distinct.
        for b, i, j in reps:
            for other in range(S):
                if i//2 != other//2:
                    lo[b, other, j] = 1
    lo.update(zip(reps, data))
    addr = {}
    for u, bit in lo.items():
        side, j, slot, digit = record(u)
        key = side, j, slot
        addr[key] = addr.get(key, 0) | (bit << digit)
    roles = {}
    for u in reps:
        side, j, slot, digit = record(u)
        roles.setdefault((side, j, slot), []).append(digit)
    tables = [[Z]*M, [Z]*M]
    s, r = tables
    s[t], s[h], s[0] = ((t,), NEG), ((t,), COPY), ((t,), NEG if mode == 0 else COPY)
    r[t] = ((h,), COPY)
    if mode == 0:
        r[0] = ((h,), COPY)
    for a in set(MARK) | controls(mode, reps) | ({MODE[mode-1]} if mode else set()):
        s[a], r[a] = O, ((h,), COPY)
    prefix = {key: j+1 for j, key in enumerate(sorted(roles))}
    for key, digits in roles.items():
        for low in range(2**R):
            a = (prefix[key] << R) | low
            fail = any(((low >> d) & 1) == (0 if mode else 1) for d in digits)
            if fail:
                if key[0]:
                    s[a] = ((t,), COPY)
                else:
                    s[a], r[a] = O, ((h,), COPY)
    for side, j in product((0, 1), H):
        args = []
        for slot in (0, 1):
            key = side, j, slot
            args.append((prefix.get(key, 4+slot) << R) | addr.get(key, 0))
        tables[side][j] = (tuple(args), OR)
    targets = sorted({(side, j) for side, j, _ in roles})
    for v, (side, j) in zip(FB, targets):
        if side:
            s[v], r[v] = ((j, v), DIFF), ((v,), COPY)
        else:
            s[v], r[v] = ((t, v), DIFF), ((j, v), AND)
    return p.pack(s, r)


def observed(word):
    # Ordinary evaluation of only the two aggregations and printed selectors.
    value = {u: int(word[offset(u)]) | int(word[offset(u)+p.BITS]) for u in REPS}
    rows = [any(value[b, i, j] for j in range(S)) for b in range(8) for i in range(S)]
    cols = [all(value[b, i, j] or value[b, i+1, j] for i in (0, 2))
            for b in range(8) for j in range(S)]
    def bit(i):
        return int(word[len(p.HEADER)+(i+1)*p.BITS-4])
    assert all(bit(i) for i in MARK)
    if bit(MODE[0]):
        return all(z or not bit(64+i) for i, z in enumerate(rows))
    if bit(MODE[1]):
        return all(z or not bit(96+i) for i, z in enumerate(cols))
    return any(rows)


def check_tails(word, answer):
    # Only for this template. Phase and the three auxiliary feedback bits
    # are the only unresolved coordinates. All others follow on one
    # substitution of P(S(x)) from the phase, independently of the guess.
    records = p.read(word)
    def apply(side, x):
        def out(names, table):
            pos = 0
            for j in names:
                pos = 2*pos+x[j]
            return int(table[pos])
        return tuple(out(*q) for q in side)
    def successor(x):
        return apply(records[:M], x)
    def predecessor(y):
        return apply(records[M:], y)
    zero = (0,)*M
    first = successor(zero)
    assert first != zero and predecessor(first) == predecessor(zero) == zero
    edges = {}
    for choice in product((0, 1), repeat=4):
        raw = [0]*M
        fixed = dict(zip([t, *FB], choice))
        for i, b in fixed.items():
            raw[i] = b
        x = predecessor(successor(raw))
        if any(x[i] != b for i, b in fixed.items()):
            # Keep the guessed feedback coordinates for the actual test.
            x = tuple(fixed.get(i, v) for i, v in enumerate(x))
        y = successor(x)
        if predecessor(y) == x:
            edges[x] = y
    assert edges[zero] == first
    assert set(edges) in ({zero}, {zero, first})
    last = edges.get(first, first)
    assert last not in edges and last[0] == answer


def check(mode, reps):
    base = None
    for data in product((0, 1), repeat=len(reps)):
        x = test_print(mode, reps, data)
        if base is None:
            base = x
        assert {j for j, (a, b) in enumerate(zip(x, base)) if a != b} == {
            offset(u) for u, value in zip(reps, data) if value}
        want = (all if mode else any)(data)
        assert observed(x) == want
        check_tails(x, want)
    return 2**len(reps)


def run():
    rng = Random(5371)
    # Cover every pair of banks, holding row and column indices aligned,
    # and same-bank tests both along and across row groups.
    pairs = [((b, 1, 0), (c, 1, 0)) for b, c in combinations(range(8), 2)]
    pairs += [((b, 0, 1), (b, i, 3)) for b in range(8) for i in (0, 1)]
    count = 0
    for u, v in pairs:
        count += check(0, (u, v))
        count += check(2 if u[:2] == v[:2] else 1, (u, v))
    triples = [((0, 2, 0), (1, 2, 0), (2, 2, 0))]
    while len(triples) < 32:
        test = rng.sample(REPS, 3)
        if len({u[:2] for u in test}) == 3:
            triples.append(test)
    for triple in triples:
        count += check(1, triple)
    print(f"m={M}, {len(pairs)} pairs in two modes, {len(triples)} movable triples, "
          f"{count} prints, every feedback choice and exact differing positions")


if __name__ == "__main__":
    run()
