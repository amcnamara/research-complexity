"""Local phase recognition for tree supports. Exact integer controls, stdlib.

Run python3 -B tree.py. A node is (children, allowed entries). An entry is
(parent state, observed letter or None, tuple of child states). The root has
dummy parent state 0. Number children before parents, one coordinate per entry.
"""

from collections import defaultdict
from itertools import combinations, product
from random import Random


def reduce_rows(rows, cols, modulus):
    """Elementary row operations over Z/2^b, without dividing by a nonunit.

    If cols omits a final right hand side, preserve any inconsistent row.
    Periodically used for module compression, then for solving a system.
    """
    rows = [[v % modulus for v in row] for row in rows]
    pivots = []
    while rows:
        best = min(((a & -a, i, j) for i, row in enumerate(rows)
                    for j, a in enumerate(row[:cols]) if a), default=None)
        if best is None:
            if any(any(row) for row in rows):
                return None
            break
        power, i, j = best
        pivot = rows.pop(i)
        scale = pow(pivot[j] // power, -1, modulus)
        pivot = [(scale*v) % modulus for v in pivot]
        assert pivot[j] == power
        pivots.append((j, pivot))
        for i, row in enumerate(rows):
            if row[j]:
                factor = row[j] // power
                rows[i] = [(x - factor*y) % modulus for x, y in zip(row, pivot)]
    return pivots


def solve(rows, cols, modulus):
    pivots = reduce_rows(rows, cols, modulus)
    if pivots is None:
        return None
    x = [0]*cols
    for j, row in reversed(pivots):
        if row[-1] % row[j]:
            return None
        x[j] = ((row[-1] - sum(a*b for a, b in zip(row, x))) % modulus) // row[j]
    assert all((sum(a*b for a, b in zip(row, x)) - row[-1]) % modulus == 0
               for row in rows)
    return x


def width(nodes):
    return sum(len(entries) for _, entries in nodes)


def combine(u, v, modulus):
    """Bilinear extension of (a,1),(b,1) -> (a+b,1)."""
    a, b = u[-1], v[-1]
    return tuple((b*x+a*y) % modulus for x, y in zip(u[:-1], v[:-1])) + (a*b % modulus,)


def connected_rows(nodes, modulus):
    """Compute generators. Modes 0 empty, 1 open to parent, 2 closed below."""
    m = width(nodes)
    blocks = []
    offset = 0
    for children, entries in nodes:
        pool = defaultdict(set)
        for i, (s, x, left) in enumerate(entries):
            for j, (t, y, right) in enumerate(entries):
                if x != y:
                    continue
                local = [0]*m + [1]
                local[offset+i] += 1
                local[offset+j] -= 1
                options = [[(mode, block[a, b, mode]) for mode in range(3)
                            if (a, b, mode) in block]
                           for block, a, b in zip((blocks[c] for c in children), left, right)]
                for choice in product(*options):
                    modes = [mode for mode, _ in choice] + [int(s != t)]
                    if 2 in modes and sum(modes) != 2:
                        continue  # a buried component cannot meet any other
                    mode = 1 if s != t else 2 if any(modes) else 0
                    for generators in product(*(rows for _, rows in choice)):
                        v = tuple(local)
                        for w in generators:
                            v = combine(v, w, modulus)
                        pool[s, t, mode].add(v)
        blocks.append({state: [row for _, row in reduce_rows(vs, m+1, modulus)]
                       for state, vs in pool.items()})
        offset += len(entries)
    return blocks[-1].get((0, 0, 2), [])


def recognize(nodes, bits=None):
    """Return phases as integer multiples of pi/2^bits modulo pi, or None."""
    m = width(nodes)
    if bits is None:
        bits = 1 + m * max(1, m.bit_length())
    modulus = 1 << bits
    rows = [row[:-1] + [(modulus // 2)*row[-1] % modulus]
            for row in connected_rows(nodes, modulus)]
    return solve(rows, m, modulus)


def runs(nodes):
    """Test oracle. Expand every labeling, grouped by the visible word."""
    table = []
    k = 0
    for children, entries in nodes:
        rows = defaultdict(list)
        for s, x, edge in entries:
            for pick in product(*(table[c][state] for c, state in zip(children, edge))):
                word = sum((v[0] for v in pick), ()) + (() if x is None else (x,))
                choices = sum((v[1] for v in pick), ()) + (k,)
                hidden = sum((v[2] for v in pick), ()) + ((len(table), s),)
                rows[s].append((word, choices, hidden))
            k += 1
        table.append(rows)
    fibers = defaultdict(list)
    for word, choices, hidden in table[-1][0]:
        fibers[word].append((choices, tuple(s for _, s in sorted(hidden))))
    return fibers


def slow_rows(nodes, modulus):
    """Explicit component counting by number of incident vertices minus edges."""
    edges = {c: i for i, (children, _) in enumerate(nodes) for c in children}
    for fiber in runs(nodes).values():
        for (a, p), (b, q) in combinations(fiber, 2):
            changed = {i for i, (s, t) in enumerate(zip(p, q)) if s != t}
            if len(changed | {edges[i] for i in changed}) != len(changed) + 1:
                continue
            row = [0]*width(nodes) + [modulus // 2]
            for i, j in zip(a, b):
                row[i] += 1
                row[j] -= 1
            yield row


def check_energy(nodes, phases, bits):
    """Check every word over exact roots of unity via the cyclotomic basis."""
    order = 1 << bits
    for fiber in runs(nodes).values():
        terms = []
        for row, _ in fiber:
            coeff = 1
            for i in row:
                coeff *= 1 + i % 5
            terms.append((coeff, sum(phases[i] for i in row)))
        residual = [0]*order
        for (a, x), (b, y) in product(terms, repeat=2):
            sign, exp = divmod(x-y, order)
            residual[exp] += (-1 if sign % 2 else 1)*a*b
        residual[0] -= sum(a*a for a, _ in terms)
        assert not any(residual)


def diagonal(planes):
    leaves = [((), [(s, line, ()) for line in plane for s in line]) for plane in planes]
    return leaves + [((0, 1), [(s, None, (s, s)) for s in range(7)]),
                     ((3, 2), [(0, None, (s, s)) for s in range(7)])]


def fano():
    f = sorted(tuple(sorted((x+y) % 7 for y in (0, 1, 3))) for x in range(7))
    g = sorted(tuple(sorted((x-y) % 7 for y in (0, 1, 3))) for x in range(7))
    h = sorted(tuple(sorted(1-i if i < 2 else i for i in line)) for line in f)
    good = diagonal([f, g, h])
    bad = diagonal([f, g, f])
    for plane in (f, g, h):
        assert len(plane) == 7 and all(len(l) == 3 for l in plane)
        for a, b in product(range(7), repeat=2):
            assert sum(a in l and b in l for l in plane) == (3 if a == b else 1)
    for case in (good, bad):
        counts = list(map(len, runs(case).values()))
        assert sorted(counts) == [1]*147 + [2]*21
        assert len(list(slow_rows(case, 2))) == 21
        assert recognize(case, 1) is None
    assert recognize(bad) is None
    assert recognize(good) is not None
    explicit = list(map(int, '120220320220020220200' '300120020200000000000'
                             '000300000000000000000')) + [0]*14
    for solution in (recognize(good, 2), explicit):
        assert solution is not None
        check_energy(good, solution, 2)
    print("21 overlaps each. F,G,F impossible. F,G,H requires and admits eighth roots.")


def independent_pair():
    leaves = [((), [(s, x, ()) for s in (0, 1) for x in (0, 1)]) for _ in range(2)]
    return leaves + [((0, 1), [(0, None, (i, i)) for i in (0, 1)])]


def join(a, b):
    return a + [(tuple(c + len(a) for c in ch), rows) for ch, rows in b] + [
        ((len(a)-1, len(a)+len(b)-1), [(0, None, (0, 0))])]


def random_tree(rng):
    leaves = [((), [(s, x, ()) for s in range(2) for x in range(2)
                    if rng.randrange(5)]) for _ in range(4)]
    for a, b in ((0, 1), (2, 3), (4, 5)):
        rows = [(p, None, (i, j)) for p in range(1 if b == 5 else 2)
                for i, j in product(range(2), repeat=2) if rng.randrange(2)]
        leaves.append(((a, b), rows))
    return leaves


def noncommuting():
    # Signed basis elements 1, i, j, k are coded as 1,2,3,4.
    mult = [[1, 2, 3, 4], [2, -1, 4, -3], [3, -4, -1, 2], [4, 3, -2, -1]]

    def mul(a, b):
        return (1 if a*b > 0 else -1) * mult[abs(a)-1][abs(b)-1]

    val = {(c, d): mul(mul(3 if c else 1, 2 if d else 1), 4 if c else 1)
           for c, d in product(range(2), repeat=2)}
    for c, d in val:
        for other in [(1-c, d), (c, 1-d)]:
            assert abs(val[c, d]) != abs(val[other])
    coords = [sum(int(v == i) - int(v == -i) for v in val.values()) for i in range(1, 5)]
    assert sum(x*x for x in coords) == 8
    print("Nested quaternion failure: mass 4, squared norm 8.")


def check():
    noncommuting()
    fano()
    base = independent_pair()
    double = join(base, base)
    # A single-component test suffices despite pairs with several differences.
    check_energy(double, recognize(double, 1), 1)
    assert max(map(len, runs(double).values())) == 4
    big = base
    for _ in range(5):
        big = join(big, big)
    assert recognize(big, 1) is not None
    print("Products: exact two-copy energy and 32-copy recognition, 2^32 runs per word.")
    rng = Random(803215)
    stats = defaultdict(int)
    for _ in range(200):
        t = random_tree(rng)
        for bits in (1, 2, 4):
            solution = recognize(t, bits)
            oracle = solve(list(slow_rows(t, 1 << bits)), width(t), 1 << bits)
            assert (solution is None) == (oracle is None)
            if solution is not None:
                check_energy(t, solution, bits)
            stats[bits, solution is not None] += 1
    print("200 four-leaf supports (bits, feasible):", sorted(stats.items()))
    # Independent exhaustive check of the modular solver, including nonunit pivots.
    for b in (1, 2, 3):
        m = 1 << b
        for _ in range(100):
            rows = [[rng.randrange(m) for _ in range(4)] for _ in range(4)]
            exists = any(all((sum(a*z for a, z in zip(row, x))-row[-1]) % m == 0
                             for row in rows) for x in product(range(m), repeat=3))
            assert (solve(rows, 3, m) is not None) == exists
    print("300 modular systems checked against exhaustive search.")


if __name__ == "__main__":
    check()
