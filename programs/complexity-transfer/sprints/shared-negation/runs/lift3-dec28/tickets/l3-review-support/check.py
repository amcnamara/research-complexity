"""Finite audit of hidden replacements and cross-piece table transport.

All distribution calculations use integer numerators. The tiny laws test
the inequalities and signed directions only. They have no hardness property.
"""
from itertools import product


def required_support(g):
    """Smallest set needed to express F = 1-g by raw signed literals.

    Any upward jump of the rejection function needs the variable signed.
    Once these variables are pinned, each slice of F is increasing.
    """
    return sum(b for b in (1, 2, 4, 8)
               if any(not (x & b) and g[x] < g[x | b] for x in range(16)))


def experiment():
    # Two unrelated base laws. Bit zero of piece zero has negative drift.
    alpha = ((4, 4, 4, 0), (3, 4, 4, 1))
    beta = ((0, 1, 9, 2), (0, 3, 4, 5))
    edits = (0, 1, 2)
    w, scale, r = 2, 12, len(edits)
    local, pieces = range(4), range(2)
    outside = scale * r
    unit = scale * outside
    zeta, eps, drift = [], [], []
    for a, b in zip(alpha, beta):
        assert sum(a) == sum(b) == scale
        zeta.append([sum(a[x] for x in local for e in edits if (x | e) == y)
                     for y in local])
        eps.append(max(sum((a[x] - b[x]) * t[x] for x in local)
                       for t in product((0, 1), repeat=4)
                       if all(t[x] <= t[x | y] for x in local for y in local)))
        drift.append([sum((b[x] - a[x]) * (s & x).bit_count() for x in local)
                      for s in local])
    assert eps == [1, 0] and drift[0][1] == -1
    assert all(sum(z) == outside for z in zeta)

    def mixed(law):
        return [law[0][x & 3] * zeta[1][x >> 2] +
                law[1][x >> 2] * zeta[0][x & 3] for x in range(16)]

    mu, nu = mixed(alpha), mixed(beta)
    assert sum(mu) == sum(nu) == 2 * unit
    price = [sum((nu[x] - mu[x]) * (x & s).bit_count() for x in range(16))
             for s in range(16)]
    for s in range(16):
        assert price[s] == outside * (drift[0][s & 3] + drift[1][s >> 2])

    supports = {k: [s for s in range(16) if (s & k) == k] for k in range(16)}
    pairs = negative = collisions = gainful = 0
    for table in range(1 << 16):
        g = [(table >> x) & 1 for x in range(16)]
        need = required_support(g)
        gain = advance = 0
        signed = []
        for i in pieces:
            # Exact rejection counts for a common list of all outside draws.
            f = [sum(zeta[1-i][v] * g[(u << (2*i)) | (v << (2-2*i))]
                     for v in local) for u in local]
            best = [max(edits, key=lambda e: f[u | e]) for u in local]
            alt = sum(alpha[i][u] * f[u | best[u]] for u in local)
            base = sum(alpha[i][u] * f[u] for u in local)
            fail = sum(beta[i][u] * f[u] for u in local)
            advance += fail - base
            gain += alt - base
            shift = [r * sum(alpha[i][u] * (int((u | best[u]) == y) - int(u == y))
                             for u in local) for y in local]
            assert sum(shift) == 0
            signed.append(shift)
            collisions += int(any(e == 0 for e in best) and any(best))
            for s in local:
                k = (need >> (2*i)) & 3
                if (s & k) != k:
                    continue
                near = sum(alpha[i][u] * max(f[u | e] for e in edits if (e & s) == e)
                           for u in local)
                assert w * (fail - near) <= outside * (
                    drift[i][s] + (s.bit_count() + w) * eps[i])
                assert near <= alt

        # Compare signed changes of law against one global test. The
        # maximizer for each base row was chosen before the exterior draw.
        centered = sum((2*g[x]-1) * (signed[0][x & 3] * zeta[1][x >> 2] +
                                     zeta[0][x & 3] * signed[1][x >> 2]) for x in range(16))
        assert centered == 2 * r * gain and gain >= 0
        assert gain**2 <= r * unit**2
        assert advance == sum((nu[x] - mu[x]) * g[x] for x in range(16))
        gainful += int(advance > 0)
        for s in supports[need]:
            penalty = sum((((s >> (2*i)) & 3).bit_count() + w) * eps[i] for i in pieces)
            assert w * (advance - gain) <= price[s] + outside * penalty
            pairs += 1
            negative += int(price[s] < 0)

    assert negative and collisions and gainful
    print('65536 classifiers,', pairs, 'support pairs,', negative, 'negative support sums,',
          collisions, 'mixed edit choices,', gainful, 'positive advantages')


def transport():
    # Two triangles joined by a link fixed to label zero. The global
    # anchor is vertex 0. Place the sole failed column on either side.
    edges = [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (2, 3)]
    paths = {0: (), 1: (0,), 4: (2, 6, 3), 5: (2, 6, 5)}
    cases = enabled = 0
    for mark, path in paths.items():
        for bits in product(range(4), repeat=3):
            failed = mark // 3
            tables = [0] * len(edges)
            tables[3*failed:3*failed+3] = bits
            shifted = [v ^ (3 if i in path else 0) for i, v in enumerate(tables)]
            for u in range(6):
                incident = [i for i, e in enumerate(edges) if u in e]
                for word in product(*[(0,) if i == 6 else (0, 1) for i in incident]):
                    def parity(data):
                        return sum((data[i] >> z) & 1 for i, z in zip(incident, word)) % 2
                    if u // 3 == failed and parity(tables) != int(u == mark):
                        continue
                    assert parity(shifted) == int(u == 0)
                    enabled += 1
            cases += 1
    print(cases, 'transports,', enabled, 'enabled tuples')


if __name__ == '__main__':
    experiment()
    transport()
