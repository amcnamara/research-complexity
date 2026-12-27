"""Arithmetic checks for types.md. Python 3, no optional dependencies."""
from collections import Counter
from itertools import combinations, product
from math import comb


def profile(r):
    # Degree sums of r pivot edges ignoring isolated vertices.
    best = profiles = 0
    for a, b, c in product(range(r//2+1), range(2*r//3+1), range(r+1)):
        d = 2*r - 4*a - 3*b - 2*c
        if d < 0 or (r == 4 and a):  # exchange argument or one-star case
            continue
        ds = [4]*a + [3]*b + [2]*c + [1]*d
        if any(sum(ds[:j]) > j*(j-1)+sum(min(x, j) for x in ds[j:])
               for j in range(1, len(ds)+1)):
            continue
        for f, g in product(range(a+1), range(b+1)):
            profiles += 1
            loss = max(4*f-comb(f, 2), 4*f+3*g-r, 0)
            k = min(2**r-1, r+11*f+7*(a-f)+4*g+3*(b-g)+c-loss)
            best = max(best, k)
            assert 808*k <= 11*(528+17*2**r)
            assert 8*k <= 7*2**r
    print("rank", r, "profiles", profiles, "upper", best)
    return best


def triangle():
    # Three internal edge masks followed by two external masks per vertex.
    # Signs are translated by the generating assignment. At a flipped vertex
    # the required sum becomes 1. Any active external bit can meet one demand.
    samples = list(product(range(2), repeat=9))
    conditioned = [s for s in samples if sum(s[3:]) % 2]
    for u in range(3):
        blocked = []
        for s in samples:
            if s[u]+s[(u+1) % 3]+sum(s[3+2*u:5+2*u]) < 2:
                continue
            def good(bits):
                for w in range(3):
                    if any(s[3+2*w:5+2*w]):
                        continue
                    j = (w+1) % 3
                    if (s[w]*bits[w] ^ s[j]*bits[j]) != (w == u):
                        return False
                return True
            if not any(good(bits) for bits in product(range(2), repeat=3)):
                blocked.append(s)
        assert len(blocked) == 2 and not set(conditioned).intersection(blocked)
    # Two incident boundary edges at each of three vertices with distinct
    # outside neighbours. Also test a repeated neighbour across vertices.
    for outer in [(3, 4, 5, 6, 7, 8), (3, 4, 4, 5, 5, 3)]:
        edges = [(2, 0), (0, 1), (1, 2)]+[(i//2, x) for i, x in enumerate(outer)]
        for u, v in combinations(range(max(outer)+1), 2):
            def project(s):
                return tuple(bit for bit, edge in zip(s, edges) if u in edge or v in edge)
            full = Counter(map(project, samples))
            odd = Counter(map(project, conditioned))
            assert full == odd + odd
    print("triangle masks", len(samples), "blocked per eligible center", len(blocked),
          "of which conditioned", 0, "conditioned sample", len(conditioned))


if __name__ == "__main__":
    assert [profile(r) for r in range(1, 8)] == [1, 3, 7, 10, 14, 20, 25]
    triangle()
