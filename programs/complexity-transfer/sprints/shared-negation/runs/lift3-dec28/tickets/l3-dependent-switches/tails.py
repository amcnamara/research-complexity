"""Exhaust small continuation probabilities, bad tail times and nested clipping."""
from fractions import Fraction
from itertools import combinations, permutations, product
from math import factorial

from dependent import at, reduced, spaces


def sample_test(n):
    full = (1 << n)-1
    trials = tails = 0
    for k in spaces(n):
        nullity = []
        for u in range(full+1):
            num = sum(not (w & ~u) for w in k)
            dim = num.bit_length()-1
            assert (1 << dim) == num
            nullity.append(dim)
        for s in range(full+1):
            # Inclusion probabilities are 1/5 and 1/2, with a=4 (edge equality).
            first = sum(4**(n-u.bit_count()+nullity[s | u]) for u in range(full+1))
            second = sum(4**(n-nullity[s | u]) for u in range(full+1))
            assert first*second <= 5**n * 2**n * 4**n
            trials += 1
        paths = []
        for perm in permutations(range(n)):
            p = [0]
            for i in perm:
                p.append(p[-1] | (1 << i))
            last = max(j for j, u in enumerate(p) if nullity[u] == 0)
            paths.append((p, last))
        for h in range(1, n+1):
            rho = []
            for s in range(full+1):
                ways = [not nullity[s | sum(1 << i for i in t)]
                        for t in combinations(at(n, full ^ s), h)]
                rho.append(Fraction(sum(ways), len(ways)) if ways else Fraction(0))
            for threshold in (Fraction(1, 8), Fraction(1, 2), Fraction(1)):
                misses = 0
                for p, last in paths:
                    assert all(rho[t] <= rho[s] for s, t in zip(p, p[1:]))
                    bad = next(j for j, s in enumerate(p) if rho[s] < threshold)
                    misses += bad+h <= last
                    tails += 1
                assert misses <= threshold*factorial(n)
    return trials, tails


def hierarchy_test():
    # Three levels at ranks 0,...,3. Visit only children of the active block.
    # An activation makes a nonterminal pair agree at an arbitrary internal rank.
    # Enumerate all thresholds, including agreement throughout or never.
    spans = (4, 2, 1)
    nodes = [(s, l) for s in spans for l in range(0, 4, s)]
    cases = edges = 0
    for truth in (0, 1):
        for limits in product(*(range(s+1) for s, _ in nodes)):
            times = dict(zip(nodes, limits))

            def block(s, l, r):
                # Last raw block encodes the sign and a unary rank, as a toy input.
                if s == 1:
                    payload = [truth] + [int(r >= j) for j in range(1, 4)]
                else:
                    payload = block(s//2, l, r) + block(s//2, l+s//2, r)
                on = int(r >= l+times[s, l])
                low, high = (on, 1) if truth else (0, on)
                guarded = [low, high] + [low | (high & bit) for bit in payload]
                return [int(r >= l)] + [int(r >= l+s or (r >= l and z)) for z in guarded]

            def decode(bits, width):
                assert bits[0] == 1
                if bits[1] == bits[2]:
                    assert all(x == truth for x in bits[3:])
                    return bits[1], 0
                if width == 1:
                    return bits[3], 1
                half = (len(bits)-3)//2
                start = 3+half*bits[3+half]
                ans, depth = decode(bits[start:start+half], width//2)
                return ans, depth+1

            prev = None
            for r in range(4):
                record = block(4, 0, r)
                ans, depth = decode(record, 4)
                assert ans == truth
                if prev:
                    earlier, prev_depth = prev
                    assert all(x <= y for x, y in zip(earlier, record))
                    if depth == prev_depth < 3 and r//spans[depth] == (r-1)//spans[depth]:
                        assert earlier == record
                    edges += 1
                prev = record, depth
                cases += 1
    return cases, edges


def examples():
    # One representative address from each of four independent copies,
    # repeated twice, plus their four-way sum.
    source = tuple(z | (z << 4) | ((z.bit_count() & 1) << 8) for z in range(16))
    tests = [c for j in (1, 2, 3) for c in combinations(range(9), j)]
    y = (1,)*8 + (3,)
    assert reduced(source, y, tests) == y
    assert [w for w in source if w & 255 == 0] == [0]
    # First-copy masks have full necessity, then two paired additions break it.
    count = 0
    for n in range(2, 9):
        q = tuple(z | (z << n) | ((z.bit_count() & 1) << (2*n)) for z in range(1 << n))
        free = (1 << n)-1
        for s in range(1 << n):
            assert sum(not (w & ~s) for w in q) == 1
            mask = free | (s << n)
            pts = {w & (s << n) for w in q if not (w & ~mask)}
            assert len(pts) == 1 << max(0, s.bit_count()-1)
            count += 1
    return count


if __name__ == "__main__":
    print("moment and first bad tails", sample_test(5))
    print("nested records and edges", hierarchy_test())
    print("repeated pair projections", examples())
