"""Exact tilted score transfers for two requests, three positions, binary outputs."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product


def bit(x, j):
    return (x >> j) & 1


def trial(k, common):
    # Uniform two-bit source. Observation is a noisy parity.
    # The single message retains alternating bits.
    n = 3
    mask = (0, 1, 0)
    requests = tuple(combinations(range(n), k))
    records = []
    counts = Counter()
    for x, y in product(product(range(4), repeat=n), product(range(2), repeat=n)):
        m = tuple(bit(a, j) for a, j in zip(x, mask))
        w = 1
        for a, obs in zip(x, y):
            w *= 3 if (bit(a, 0) ^ bit(a, 1)) == obs else 1
        for s in requests:
            req = [int(i in s) for i in range(n)]
            flip = common * ((sum(m)+sum(y)+sum(s)) % 2)
            z = [m[i] if mask[i] == req[i] else (m[i] ^ y[i] ^ flip)
                 for i in range(n)]
            if any(bit(a, j) != b for a, j, b in zip(x, req, z)):
                continue
            keys = [(m, x[:i], y, s) for i in range(n)]
            for i, key in enumerate(keys):
                counts[key, x[i]] += w
            records.append((x, m, y, req, z, keys, w))

    mass = sum(record[-1] for record in records)
    alpha = F(mass, len(requests)*16**n)
    assert 0 < alpha < 1
    for color, size in enumerate((n-k, k)):
        # Group the tilted atoms by actual decision and the two posteriors.
        groups = Counter()
        for x, m, y, req, z, keys, w in records:
            for i in range(n):
                # p depends only on m_i, y_i before the request.
                best = m[i]*(1 << mask[i]) + (m[i]^y[i])*(1 << (1-mask[i]))
                other = best ^ (1 << (1-mask[i]))
                p = tuple(F(3*(a == best)+(a == other), 4) for a in range(4))
                row = [counts[keys[i], a] for a in range(4)]
                q = tuple(F(v, sum(row)) for v in row)
                assert all(not r or t for r, t in zip(q, p))
                groups[p, q, z[i], req[i] == color] += w

        low, high = F(1), F(-1)
        for bits in range(256):
            def score(r, out):
                return sum(v*bit(bits, 2*a+out) for a, v in enumerate(r))
            actual = sampled = full = decoder = sel_tv = all_tv = F(0)
            for (p, q, answer, hit), w in groups.items():
                v = F(w*hit, mass*size)
                t = F(w, mass*n)
                tv = sum(abs(a-b) for a, b in zip(p, q))/2
                decision = int(score(p, 1) > score(p, 0))
                actual += v*score(q, answer)
                sampled += v*score(p, decision)
                full += t*score(p, decision)
                decoder += t*score(q, decision)
                sel_tv += v*tv
                all_tv += t*tv
            ideal = sum(bit(bits, 2*a+bit(a, color)) for a in range(4))/F(4)
            assert actual-sampled <= sel_tv and full-decoder <= all_tv
            drift = sampled-full
            assert ideal-decoder <= (ideal-actual)+sel_tv+drift+all_tv
            low, high = min(low, drift), max(high, drift)
        assert high > 0
        print(k, common, color, "overlap", alpha, "drift", low, high)


if __name__ == "__main__":
    for k, common in product((1, 2), (0, 1)):
        trial(k, common)
