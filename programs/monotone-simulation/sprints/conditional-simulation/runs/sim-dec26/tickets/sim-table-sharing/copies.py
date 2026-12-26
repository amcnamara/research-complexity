"""Exhaustive four-coordinate comparison and gate-level tests for copies.md."""

from collections import Counter
from itertools import combinations, permutations, product
from math import comb

from blocks import Positive, compile_proofs, cube


def eligible_families():
    """No sampling or isomorphism heuristics. A family is a 16-bit mask."""
    literals = [sum(1 << s for s in range(16) if (s >> i & 1) == b)
                for i in range(4) for b in range(2)]
    big = []
    for h in range(1 << 16):
        if h.bit_count() < 8:
            continue
        # The distinct column supports form an antichain, hence all prime.
        rows = {h & l for l in literals}
        count = 0
        for u in rows:
            generated = 0
            for v in rows:
                if v != u and u | v == u:
                    generated |= v
            count += u != generated
        if count <= 6:
            big.append(h)
    assert len(big) == 20 and all(h.bit_count() == 8 for h in big)
    expected = set(literals)
    for i, j in combinations(range(4), 2):
        unequal = literals[2*i+1] ^ literals[2*j+1]
        expected.update((unequal, unequal ^ 65535))
    assert set(big) == expected
    orbits = Counter()
    for h in big:
        words = [s for s in range(16) if (h >> s) & 1]
        images = {frozenset(tuple(s >> j & 1 for j in order) for s in words)
                  for order in permutations(range(4))}
        orbits[len(images)] += 1
    assert orbits == {4: 8, 6: 12}
    print("Eligible large four-coordinate families by orbit size:", orbits)


def switches(p, move):
    # Optional swaps in the reverse of bubble-sort order.
    return [j if move else None for n in range(2, p+1) for j in reversed(range(n-1))]


def swap(i, j):
    return 2*j+1-i if j is not None and i in (j, j+1) else i


def transports(p, steps):
    reached = {tuple(range(p))}
    for j in steps:
        reached |= {tuple(swap(i, j) for i in perm) for perm in reached}
    assert reached == set(permutations(range(p)))


def producer(p, steps, split):
    """Construct a copy graph from its root. 'pair' uses one parity constraint."""
    d = len(steps)
    length = d+p
    x = [[2+2*j+b for b in range(2)] for j in range(p)]
    tags = [[2+2*p+2*i+b for b in range(2)] for i in range(length)]
    q = Positive(4*p+2*d)
    copies, cuts = {}, {}

    def previous(i, name, bit):
        if split == "none":
            return ()
        names = dict(name)
        if i > d:
            if i-d > p-(2 if split == "pair" else 1):
                names[i-d-1] = bit
            if i == d+1 and split == "pair":
                names = {(p-2, p-1): names[p-2] ^ names[p-1]}
        elif bit:
            j = steps[i-1]
            if split == "pair":
                names = {tuple(sorted(swap(k, j) for k in pair)): val
                         for pair, val in names.items()}
            else:
                names = {swap(k, j): val for k, val in names.items()}
        return tuple(sorted(names.items()))

    def build(i, name):
        if (i, name) not in copies:
            if i == 0:
                v = q.fold("|", (wire for pair in x for wire in pair))
            else:
                arms = []
                for b in range(2):
                    child = build(i-1, previous(i, name, b))
                    arm = q.add("&", child, tags[i-1][b])
                    cuts[arm] = i
                    arms.append(arm)
                v = q.add("|", *arms)
                cuts[v] = i
            copies[i, name] = v
        return copies[i, name]

    root = build(length, ())
    howmany = Counter(i for i, _ in copies)
    assert len(q.gates) == (2*p-1)*howmany[0]+3*(len(copies)-howmany[0])
    return q, root, howmany, cuts


def direct(p, steps, inputs, ones):
    """Use the same gate count in the guarded and redesigned implementations."""
    d = len(steps)
    q, root, _, _ = producer(p, steps, "none")
    probe = list(range(2, 2+2*p))
    tags = [[2+2*p+2*i+b for b in range(2)] for i in range(d+p)]
    pairs = list(combinations(probe, 2))+tags
    collision = q.fold("|", (q.add("&", a, b) for a, b in pairs))
    state = probe
    for j, (a, b) in zip(steps, tags):
        state = [q.add("|", q.add("&", a, state[2*k+sign]),
                       q.add("&", b, state[2*swap(k, j)+sign]))
                 for k in range(p) for sign in range(2)]
    pos, neg = [], []
    for inv, terms in enumerate((pos, neg)):
        for k in range(p):
            for sign in range(2):
                terms.append(q.add("&", state[2*k+sign], tags[d+k][sign ^ inv]))
    e, g = q.fold("|", pos), q.fold("|", neg)
    ans = q.add("&", root, q.add("|", collision, e))
    # Both tests were built here. Only one appears in either output circuit.
    assert len(q.gates)-(4*p-1) == (2*p-1+3*(d+p)
        + 2*(comb(2*p, 2)+d+p)-1 + 6*p*d+4*p-1 + 2)
    v = q.evaluate(inputs, ones)
    assert v[ans] == v[root] & (v[collision] | (ones ^ v[g]))
    return v[root] & v[e]


def semantics(p, steps):
    d = len(steps)
    y = 2*(p+d)

    def move_probe(s, length):
        pos = (s & ((1 << (2*p))-1)).bit_length()-1
        assert pos >= 0
        j, b = divmod(pos, 2)
        for i, trans in enumerate(steps[:length]):
            if s >> (2*(p+i)+1) & 1:
                j = swap(j, trans)
        return s ^ (1 << pos) ^ (1 << (2*j+b))

    def move_data(s, length):
        for i in reversed(range(length, d)):
            j = steps[i]
            if j is not None and s >> (2*(p+i)+1) & 1:
                k = y+2*j
                t = (s >> k ^ s >> (k+2)) & 3
                s ^= (t | (t << 2)) << k
        return s

    def keep(s):
        after = move_probe(s, d)
        pos = (after & ((1 << (2*p))-1)).bit_length()-1
        return bool(s >> (y+pos) & 1)

    return keep, move_probe, move_data


def check_bijections(p, steps, cuts, tables, identity):
    """Map the rows and columns at EVERY physical gate, including the literals."""
    _, move_probe, move_data = semantics(p, steps)
    d = len(steps)
    for v, t in tables.items():
        u = identity[v]
        if v in cuts:
            k = min(cuts[v], d)
            rows = {a: move_probe(a, k) for a in t.rows}
            cols = {s: move_data(s, k) if k < d else s for s in t.cols}
        elif 2+2*p <= v < 2+4*p+2*d:
            literal = 1 << (v-2)
            rows = {a: a for a in t.rows}
            cols = {s: move_probe(s | literal, d) ^ literal for s in t.cols}
        else:
            rows = {a: a for a in t.rows}
            cols = {s: move_data(s, 0) for s in t.cols}
        assert len(rows) == len(u.rows) and set(rows.values()) == u.rows.keys()
        assert len(cols) == len(u.cols) and set(cols.values()) == u.cols.keys()
        for a, hits in t.rows.items():
            assert {cols[s] for s in hits} == u.rows[rows[a]]


def check(p):
    d = comb(p, 2)
    n = 4*p+2*d
    if p == 3:
        inputs, ones = cube(n)
    else:
        # All single-occupancy words, empty and all-ports endpoints, and
        # every one-port deletion or addition from one fixed orientation.
        words = [sum(1 << (2*p+2*i+b) for i, b in enumerate(bits)) | (1 << j)
                 for bits in product(range(2), repeat=d+p) for j in range(2*p)]
        words.extend([0, (1 << n)-1]+[words[0] ^ (1 << i) for i in range(n)])
        ones = (1 << len(words))-1
        inputs = [sum(((s >> i) & 1) << j for j, s in enumerate(words)) for i in range(n)]
    for move in (False, True):
        steps = switches(p, move)
        if move:
            transports(p, steps)
        keep, _, _ = semantics(p, steps)
        target = direct(p, steps, inputs, ones)
        for split in ("none", "fixed", "pair"):
            q, root, count, cuts = producer(p, steps, split)
            out, j, tables, width = compile_proofs(q, root, keep, set())
            assert out.evaluate(inputs, ones)[j] == target
            if split == "none":
                assert width == 2*p
                if move:
                    check_bijections(p, steps, cuts, tables, identity)
                else:
                    identity = tables
            else:
                assert width <= 2*(p-1)
                if split == "fixed":
                    assert count[d] == 2 and count[0] == (2*p if move else 2)
                else:
                    assert count[d] == 2 and count[0] == (2*comb(p, 2) if move else 2)
            print(p, "swaps" if move else "identity", split, "width", width,
                  "copies at ends", count[0], count[d], "inputs", ones.bit_length())


if __name__ == "__main__":
    eligible_families()
    for size in (3, 4):
        check(size)
