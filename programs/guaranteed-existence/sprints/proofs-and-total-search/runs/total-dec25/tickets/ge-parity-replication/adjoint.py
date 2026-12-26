"""Exact adjoint and Walsh cross-checks for dual.md. Standard library only."""
from fractions import Fraction
from functools import cache
from itertools import combinations, permutations, product
from math import factorial


def walsh(values):
    """All unnormalized moments in the basis with sign 2*x-1."""
    z = list(values)
    bit = 1
    while bit < len(z):
        for x in range(len(z)):
            if not x & bit:
                lo, hi = z[x], z[x | bit]
                z[x], z[x | bit] = lo + hi, hi - lo
        bit *= 2
    return z


def moments(values):
    """Sum the signed weights on every subcube. Key = (fixed mask, true mask)."""
    all_bits = len(values)-1
    table = {(all_bits, x): value for x, value in enumerate(values)}
    for mask in range(all_bits-1, -1, -1):
        j = (mask+1) & ~mask
        sub = mask
        while True:
            table[mask, sub] = table[mask | j, sub] + table[mask | j, sub | j]
            if sub == 0:
                break
            sub = (sub-1) & mask
    assert len(table) == 3**all_bits.bit_count()
    return table


class Cube:
    def __init__(self, n):
        self.n = n
        self.labels = tuple(range(n))
        self.pairs = tuple(combinations(self.labels, 2))
        self.bits = {e: 1 << i for i, e in enumerate(self.pairs)}
        self.width = len(self.pairs)
        self.size = 1 << self.width
        self.rows = []
        self.stars = []
        self.cycles = []
        for v in self.labels:
            mask = sum(bit for e, bit in self.bits.items() if v in e)
            self.rows.append(mask)
            self.stars.append((mask, sum(j for (a, b), j in self.bits.items() if a == v)))
        for a, b, c in combinations(self.labels, 3):
            i, j, k = self.bits[a, b], self.bits[a, c], self.bits[b, c]
            self.cycles.extend(((i+j+k, i+k), (i+j+k, j)))
        self.winnerless = [not any(x & m == y for m, y in self.stars)
                           for x in range(self.size)]

    def beats(self, x, a, b):
        if a < b:
            return bool(x & self.bits[a, b])
        return not self.beats(x, b, a)

    def order(self, seq):
        return sum(self.bits[a, b] for a, b in combinations(seq, 2) if a < b)

    def measures(self):
        # Average a cyclic top triple above a chain, then subtract linear orders.
        # Factor 3*(n-3)! scales all cyclic cylinder values into [0,1].
        transitive = [0] * self.size
        centered = [0] * self.size
        for seq in permutations(self.labels):
            x = self.order(seq)
            transitive[x] += 1
            y = x ^ self.bits[tuple(sorted((seq[0], seq[2])))]
            assert not self.winnerless[x] and self.winnerless[y]
            centered[y] += 1
            centered[x] -= 1
        assert sum(centered) == 0
        return centered, transitive

    def pullback(self, test, centers):
        # Direct slot enumeration. Complete each tied slot in label order.
        # The only functions used on this table have no outside-outside edges.
        out = [0] * self.size
        outside = tuple(v for v in self.labels if v not in centers)
        for x, coeff in enumerate(test):
            if not coeff:
                continue
            for path in permutations(centers):
                if not all(self.beats(x, a, b) for a, b in zip(path, path[1:])):
                    continue
                options = []
                for v in outside:
                    bits = [1] + [int(self.beats(x, a, v)) for a in path] + [0]
                    options.append([(j, b-c) for j, (b, c) in enumerate(zip(bits, bits[1:]))
                                    if b != c])
                for slots in product(*options):
                    vals = [[] for _ in range(len(path)+1)]
                    times = coeff
                    for v, (j, factor) in zip(outside, slots):
                        vals[j].append(v)
                        times *= factor
                    seq = list(vals[0])
                    for a, slot in zip(path, vals[1:]):
                        seq.append(a)
                        seq.extend(slot)
                    out[self.order(seq)] += times
        return tuple(out)

    def tables(self, test):
        return {frozenset(c): self.pullback(test, c)
                for k in range(0, self.n+1, 2) for c in combinations(self.labels, k)}

    def slices(self, tables, order, cutoff):
        # Compose in reverse with the two signed slices. Numerators have
        # common denominator 2^width. Skips are accounted for by doubling.
        zero = (0,) * self.size

        @cache
        def visit(j, used):
            if len(used) > 2*cutoff:
                return zero
            if j == self.width:
                return tables[used]
            a, b = self.pairs[order[j]]
            lo = visit(j+1, used)
            if a in used or b in used:
                return tuple(2*w for w in lo)
            hi = visit(j+1, used | {a, b})
            bit = 1 << order[j]
            return tuple(lo[x]+lo[x ^ bit]+hi[x]-hi[x ^ bit] for x in range(self.size))

        result = visit(0, frozenset())
        visit.cache_clear()
        return result

    def scan(self, character, order, cutoff):
        # A second implementation chooses the cover directly on each character.
        used = set()
        for e in order:
            a, b = self.pairs[e]
            if (character >> e) & 1 and a not in used and b not in used:
                used.update((a, b))
        return frozenset(used) if len(used) <= 2*cutoff else None

    def compare(self, tables, order, cutoff, spectra, original):
        values = self.slices(tables, order, cutoff)
        moments_out = walsh(values)
        rejected = 0
        for char, answer in enumerate(moments_out):
            d = self.scan(char, order, cutoff)
            expected = 0 if d is None else spectra[d][char]
            assert answer == self.size * expected
            rejected += int(d is None)
            if any(char & row == char for row in self.rows):
                assert answer == self.size * original[char]
        return values, rejected

    def classify(self, mask, true):
        def includes(patterns):
            return any(m & mask == m and m & true == x for m, x in patterns)
        return includes(self.stars), includes(self.cycles)


def check_scan(n):
    cube = Cube(n)
    centered, transitive = cube.measures()
    tables = cube.tables(centered)
    spectra = {key: walsh(z) for key, z in tables.items()}
    base = walsh(centered)
    linear_tables = cube.tables(transitive)
    all_subcubes = moments(centered)
    cap = 3*factorial(n-3)
    triangular = [k for k in all_subcubes if cube.classify(*k)[1]]
    assert max(abs(all_subcubes[k]) for k in triangular) == cap
    order = tuple(range(cube.width))
    orders = (tuple(permutations(order)) if n == 4
              else (order, order[::-1], order[::2]+order[1::2]))
    for cutoff in (1, 2):
        rejects = 0
        for trial in orders:
            result, dropped = cube.compare(tables, trial, cutoff, spectra, base)
            assert sum(result[x] for x in range(cube.size) if cube.winnerless[x]) == (
                factorial(n) * cube.size)
            rejects += dropped
        residues = moments(cube.slices(linear_tables, order, cutoff))
        bad = [k for k in triangular if residues[k]]
        print(f"s={n} K={cutoff} orders={len(orders)} characters={len(orders)*cube.size} "
              f"rejected={rejects} cyclic={len(triangular)} residues={len(bad)}")
        if bad:
            mask, true = min(bad, key=lambda k: (k[0].bit_count(), k))
            edges = tuple(e if true & bit else e[::-1]
                          for e, bit in cube.bits.items() if mask & bit)
            print("  transitive mean", edges,
                  Fraction(residues[mask, true], factorial(n)*cube.size))
        if n == 4 and cutoff == 1:
            # 1 -> 0 -> 2 -> 1, and 3 beats both 0 and 1.
            selected = [(1, 0), (0, 2), (2, 1), (3, 0), (3, 1)]
            mask = sum(cube.bits[tuple(sorted(e))] for e in selected)
            true = sum(cube.bits[e] for e in selected if e in cube.bits)
            assert 96 * residues[mask, true] == factorial(n)*cube.size
        if n == 5 and cutoff == 1:
            assert bad
        if cutoff == 2:
            assert rejects == 0 and not bad
    return cube, tables


def check_guard(small, tables):
    # Pull the signed test back from four leaders to five labels, averaging
    # all orders of positions. Multiplication by F happens on the original cube.
    whole = Cube(small.n+1)
    base = tuple(range(small.width))
    scale = 3 * factorial(small.n-3) * small.size * factorial(whole.n)
    for cutoff in (1, 2):
        test = small.slices(tables, base, cutoff)
        lift = [0] * whole.size
        for seq in permutations(whole.labels):
            ref = whole.order(seq)
            bits = tuple(whole.bits[tuple(sorted((seq[a], seq[b])))] for a, b in small.pairs)
            for x, coeff in enumerate(test):
                if coeff:
                    y = ref ^ sum(bit for k, bit in enumerate(bits) if not (x >> k) & 1)
                    assert whole.winnerless[y] == small.winnerless[x]
                    if whole.winnerless[y]:
                        lift[y] += coeff
        table = moments(lift)
        assigned_stars = cycles = long_cycles = full = nonzero = 0
        high = 0
        for (mask, true), value in table.items():
            is_star, triangle = whole.classify(mask, true)
            if is_star:
                assigned_stars += 1
                assert value == 0
            if triangle:
                cycles += 1
                long_cycles += int(mask.bit_count() > whole.n)
                if mask == whole.size-1:
                    full += 1
                    nonzero += int(value != 0)
                high = max(high, abs(value))
        assert table[0, 0] == factorial(small.n) * small.size * factorial(whole.n)
        assert (full, nonzero) == (904, 160)
        assert assigned_stars == 3645 and cycles == 28514 and long_cycles == 26594
        # The signed test respects every one-bit split, regardless of legality.
        splits = 0
        for (mask, true), value in table.items():
            for e in whole.bits.values():
                if not mask & e:
                    assert value == table[mask | e, true] + table[mask | e, true | e]
                    splits += 1
        print(f"N={whole.n} K={cutoff} mass_on_one={Fraction(table[0, 0], scale)} "
              f"stars={assigned_stars} triangle={cycles} over_cap={long_cycles} "
              f"full_nonzero={nonzero}/{full} max_triangle={Fraction(high, scale)} "
              f"splits={splits}")


def check_mixed(cube):
    # In units of 1/3 use 5 times all singleton assignments minus 2
    # times the block list, plus 7 times a loser-matching split of zero.
    from collections import Counter
    from blocks import defect

    labels = cube.labels
    assert cube.n == 5
    full = cube.size-1
    terms = Counter({(full, x): 5 for x in range(cube.size)})
    for key in cube.stars:
        terms[key] -= 2
    for col, coeff in defect(labels).items():
        mask = sum(cube.bits[tuple(sorted(e))] for e in col)
        true = sum(cube.bits[e] for e in col if e in cube.bits)
        terms[mask, true] -= 2*coeff
    mask, true = cube.stars[0]
    first, second = cube.bits[1, 2], cube.bits[3, 4]
    for pattern in (0, first, second, first | second):
        terms[mask | first | second, true | pattern] += 7
    terms[mask, true] -= 7

    guarded = Counter()
    errors = 0
    values = [0]*cube.size
    for (m, y), w in terms.items():
        star, cycle = cube.classify(m, y)
        assert star or cycle
        if cycle:
            guarded[m, y] += w
            for sm, sy in cube.stars:
                if not ((y ^ sy) & m & sm):
                    guarded[m | sm, y | sy] -= w
        for x in range(cube.size):
            if x & m == y:
                values[x] += w
    assert set(values) == {3}
    for x in range(cube.size):
        before = sum(w for k, w in terms.items()
                     if x & k[0] == k[1] and cube.classify(*k)[1])
        errors += int(before != 3*cube.winnerless[x])
        after = sum(w for (m, y), w in guarded.items() if x & m == y)
        assert after == 3*cube.winnerless[x]
    assert errors == 200
    assert len(terms) == 1055 and sum(w != 0 for w in guarded.values()) == 726

    order = tuple(range(cube.width))
    linear = cube.tables(cube.measures()[1])
    for cutoff in (1, 2):
        residue = moments(cube.slices(linear, order, cutoff))
        priced = [w*residue[k] for k, w in guarded.items() if w*residue[k]]
        assert sum(priced) == 0
        assert len(priced) == (718 if cutoff == 1 else 0)
        print(f"mix K={cutoff} inputs={len(terms)} before_errors={errors} "
              f"guarded={sum(w != 0 for w in guarded.values())} "
              f"nonzero_scalars={len(priced)} sum=0")
    # Fresh point evaluations on every output, without symmetrizing,
    # centering or presuming row preservation for the slice operation.
    nonzero = [x for x in range(cube.size) if cube.winnerless[x]]
    for y in range(cube.size):
        delta = [0]*cube.size
        delta[y] = 1
        kernels = cube.tables(delta)
        for cutoff in (1, 2):
            adj = cube.slices(kernels, order, cutoff)
            assert sum(adj) == cube.size
            assert sum(adj[x] for x in nonzero) == cube.size * cube.winnerless[y]
    print(f"pointwise constant and guarded deficit: {2*cube.size} checks")


if __name__ == "__main__":
    four = check_scan(4)
    five, _ = check_scan(5)
    check_guard(*four)
    check_mixed(five)
