"""Exact finite controls for proof.md. Run with python3 -B check.py."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, factorial, prod


def shapes(n, cap):
    if n == 0:
        yield ()
    for i in range(1, min(n, cap)+1):
        for rest in shapes(n-i, i):
            yield (i,) + rest


def repeat_test():
    """An actual linear regular geometry. A fixed-radius error set can fail."""
    d, h = 17, 17**2
    lines = [tuple(i*d + (s*i+b) % d for i in range(d))
             for s, b in product(range(d), repeat=2)]
    assert len(set(lines)) == h
    assert Counter(u for line in lines for u in line) == {u: d for u in range(h)}
    assert len({uv for line in lines for uv in combinations(line, 2)}) == h*comb(d, 2)
    radius = h//16
    # Eight distinct indices occur twice each. A ninth occurs once.
    # The number of erroneous rows has mean strictly below the threshold d/16.
    failure = 1 - F(comb(h-8, radius), comb(h, radius))
    assert d * F(radius, h) < F(d, 16)
    assert failure > F(2, 5)
    print(f"17 rows, 8 pairs plus one: uniform sphere failure {failure}")

    # Test independent errors on light positions, exact on heavier ones.
    threshold = 4
    total = 0
    for counts in shapes(d, d):
        light = [c for c in counts if c <= threshold]
        # Coefficients of product (15 + X^multiplicity) give exact loss counts.
        poly = [1]
        for c in light:
            nxt = [0]*(len(poly)+c)
            for j, value in enumerate(poly):
                nxt[j] += value*15
                nxt[j+c] += value
            poly = nxt
        assert sum(poly) == 16**len(light)
        mean = F(sum(i*w for i, w in enumerate(poly)), sum(poly))
        var = sum((i-mean)**2*w for i, w in enumerate(poly))/sum(poly)
        assert mean == F(sum(light), 16)
        assert var == F(15, 256)*sum(c*c for c in light) <= F(15, 256)*threshold*d
        total += 1
    assert total == 297
    print(f"weighted mean and variance verified for {total} multiplicity shapes")

def tuples_test():
    """Three free table bits, all length-17 query tuples, one allowed error."""
    d, k = 17, 3
    tables = range(8)
    rows = []
    volumes = Counter()
    for m0 in range(d+1):
        for m1 in range(d-m0+1):
            m = (m0, m1, d-m0-m1)
            weight = factorial(d)//prod(factorial(c) for c in m)
            # g[i] of the m[i] occurrences predict one. Include split answers.
            masks = set()
            for g in product(*(range(c+1) for c in m)):
                losses = [sum(c-t if v >> i & 1 else t
                              for i, (c, t) in enumerate(zip(m, g))) for v in tables]
                masks.add(sum(1 << v for v in tables if losses[v] <= 1))
            for triple in product(tables, repeat=k):
                distinct = (triple[0] ^ triple[1]) | (triple[0] ^ triple[2])
                minority = sum(c for i, c in enumerate(m) if distinct >> i & 1)
                if minority <= k:
                    volumes[triple] += weight
                else:
                    assert not any(all(mask >> v & 1 for v in triple) for mask in masks)
            rows.append((weight, masks))
    assert sum(w for w, _ in rows) == 3**d
    # All one-bit report maps up to swapping the names, including a constant.
    nonempty, maximum = 0, 0
    for split in range(128):
        parts = [part for part in (split, 255 ^ split) if part]
        good = 0
        for weight, masks in rows:
            best = sum(max((part & mask).bit_count() for mask in masks) for part in parts)
            if best >= 6:  # >=2/3 for a uniform three-bit table
                good += weight
        nonempty += bool(good)
        maximum = max(maximum, good)
        # Discard singleton classes and compare both orders of averaging.
        lost = sum(part.bit_count() for part in parts if part.bit_count() < 2)
        bound = F(0)
        for part in parts:
            indices = [v for v in tables if part >> v & 1]
            if len(indices) >= 2:
                bound += F(sum(volumes[z] for z in product(indices, repeat=k)),
                           8*len(indices)**(k-1))
        assert good*F(6-lost, 8)**k <= bound
    assert 0 < maximum < 3**d
    print(f"128 reports on {3**d} tuples, {nonempty} with good tuples, max {maximum}")
    # Pairwise distance two is compatible with no common radius-one answer.
    even = [0, 3, 5, 6]
    assert all((a ^ b).bit_count() == 2 for a, b in combinations(even, 2))
    assert min(max((a ^ v).bit_count() for a in even) for v in tables) == 2
    assert sum(min(sum(t >> i & 1 for t in even), sum(1-(t >> i & 1) for t in even))
               for i in range(3)) == 6 > len(even)
    print("four-table minority control passed (14 constant rows may be appended)")


def permutation_test():
    """Exact available masses for the random exposure proof of (8)-(9)."""
    h, d = 5, 2
    slots = [(j, (j+1) % h) for j in range(h)]
    words = list(permutations(range(h)))
    checks = 0
    for signal in (lambda x: 0, lambda x: tuple(i < 2 for i in x)):
        cells = defaultdict(list)
        for x in words:
            cells[signal(x)].append(x)
        assert len(cells) <= 2**h
        for cell in cells.values():
            for slot in slots:
                for u in slot:
                    for order in permutations(slot):
                        earlier = order[:order.index(u)]
                        rank = 1 + len(earlier)
                        local = defaultdict(Counter)
                        for x in cell:
                            local[tuple(x[w] for w in earlier)][x[u]] += 1
                        orders = [perm for perm in words if tuple(w for w in perm if w in slot) == order]
                        for x in cell:
                            counts = local[tuple(x[w] for w in earlier)]
                            z = sum(counts[x[w]] for w in slot)
                            mass = 0
                            for perm in orders:
                                past = perm[:perm.index(u)]
                                remaining = counts.total() - sum(counts[x[w]] for w in past)
                                assert remaining >= counts[x[u]] > 0
                                mass += remaining
                            assert (d+1)*mass == len(orders)*((d+1-rank)*counts.total() + rank*z)
                            checks += len(orders)
    print(f"{checks} exact permutation, history and incidence tests")

def check_sampler(proposal, target, limit, names):
    """Compare a finite list with exact geometric probabilities, default first."""
    assert sum(proposal) == sum(target) == 1
    accepted = [v/limit if v <= limit*u else F(0) for u, v in zip(proposal, target)]
    hit = sum(accepted)
    assert 0 < hit < 1
    missing = 1-limit*hit
    # A nonaccepted first draw has mass proposal[i]-accepted[i].
    # If all later trials also fail we return precisely that proposal.
    fail = (1-hit)**names
    selected = [v*(1-fail)/hit + (u-v)*(1-hit)**(names-1) for u, v in zip(proposal, accepted)]
    assert sum(selected) == 1
    tv = sum(abs(u-v) for u, v in zip(selected, target))/2
    assert tv <= missing + fail
    return missing > 0


def sampling_test():
    colors = list(product(range(2), repeat=3))
    p = [F(1, 4), F(3, 4)]
    q = [F(7, 8), F(1, 8)]
    rates = [F(0), F(3, 8)]
    assert sum(a*b for a, b in zip(q, rates)) < F(1, 16)
    cases = trimmed = 0
    for word in product(range(3), repeat=2):
        proposal = [prod(p[t] for t in c) for c in colors]
        target = [prod((q if i in word else p)[t] for i, t in enumerate(c)) for c in colors]
        for limit in (4, 16):
            trimmed += check_sampler(proposal, target, limit, 16)
            cases += 1
    for c in colors:
        for table in colors:
            target = [prod(rates[t] if b != v else 1-rates[t]
                           for t, b, v in zip(c, guess, table)) for guess in colors]
            trimmed += check_sampler([F(1, 8)]*8, target, 8, 32)
            cases += 1
    assert 0 < trimmed < cases
    print(f"{cases} exact sampling laws, {trimmed} with a truncated tail")


if __name__ == "__main__":
    repeat_test()
    tuples_test()
    permutation_test()
    sampling_test()
