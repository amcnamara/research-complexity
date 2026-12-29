"""Audit the weighted certificate recurrence and charging of exterior types."""

from fractions import Fraction as Q
from functools import cache
from itertools import product


def ones(mask):
    return [1 << i for i in range(mask.bit_length()) if mask >> i & 1]


def increasing(n):
    for f in product((0, 1), repeat=1 << n):
        if 0 < sum(f) < 1 << n and all(
            f[z ^ i] <= f[z] for z in range(1 << n) for i in ones(z)
        ):
            yield f


def audit(n, fs, table, w):
    words = range(1 << n)
    certs = [[u for u in words if f[u] and all(not f[u ^ i] for i in ones(u))]
             for f in fs]
    weights = [min(w, max(map(int.bit_count, cs))) for cs in certs]
    r = [sum(b * f[x] for f, b in zip(fs, weights)) for x in words]
    top = sum(weights) + w
    indices = range(len(fs))
    live = [[j for j in indices if not fs[j][x]] for x in words]

    @cache
    def chain(x, d):
        rails = []
        for j in indices:
            b = weights[j]
            if d <= b:
                t = b + sum(weights[k] * fs[k][x] for k in indices if k != j)
            else:
                t = min(chain(x | c, d - b) for c in certs[j])
            rails.append(t)
        # DNF with one term per accepted feature mask.
        out = max((min((rails[i] for i in live[z]), default=top)
                   for z in words if table[z] and
                   all(k in live[z] for k in live[x])), default=0)
        return max(r[x], min(r[x]+d, out))

    # Same feature pattern can represent multiple inputs. The predicate
    # here is their OR, evaluated by the full positive and negative terms.
    T = [any(table[z] and live[z] == live[x] for z in words) for x in words]
    count = 0
    for x, d in product(words, range(1, w+1)):
        actual = min([r[x]+d]+[r[z] for z in words if not T[z] and x | z == z])
        assert chain(x, d) == actual, (fs, table, x, d, chain(x, d), actual)
        count += 1
    return count


def main():
    n = 2
    tests = list(increasing(n))
    checked = sum(audit(n, fs, t, w) for fs in product(tests, repeat=3)
                  for t in product((0, 1), repeat=4) for w in range(1, 5))
    n = 3
    all_tests = list(increasing(n))
    # Force three new bits in one step and include mixed sizes and overlap.
    for i in range(len(all_tests)):
        fs = [all_tests[i], all_tests[(i+5) % len(all_tests)], all_tests[0]]
        for t in product((0, 1), repeat=8):
            checked += audit(n, fs, t, 5)
    print(checked, "weighted extension cuts and caps")
    projections = 0
    for p, k, N in product((Q(i, 7) for i in range(1, 7)), range(1, 6), range(1, 7)):
        for d in (Q(i, 7) for i in range(-1, 8)):
            eps = Q(1, 7)
            charged = (1 - (1-p)**N) * k * d
            assert charged <= k * min(N, 1/p) * p * (d + eps)
            projections += 1
    print(projections, "sampled type charges")


if __name__ == "__main__":
    main()
