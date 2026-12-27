"""Exact finite controls for charge.md using rational means, no random trials."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod


def words(n):
    return tuple(product(range(2), repeat=n))


def project(table, live):
    """Uniform average, keeping the positions in the indicated order."""
    out = {}
    for x, v in table.items():
        u = tuple(x[i] for i in live)
        out[u] = out.get(u, 0) + v
    scale = F(len(out), len(table))
    return {x: y * scale for x, y in out.items()}


def extremes():
    spikes = forbidden = posterior = 0
    for b in range(2, 10):
        domain = words(b)
        for weight in (F(1, 2**b), 1 - F(1, 2**b)):
            f = {x: 1 - weight + weight * 2**b * (sum(x) == 0) for x in domain}
            assert min(f.values()) == 1-weight > 0 and sum(f.values()) == 2**b
            for a in range(b+1):
                avg = project(f, range(a))
                charge = 1-weight + weight * 2**a
                assert max(avg.values()) == charge
                newer = weight * 2**a / charge
                if a:
                    assert newer > weight
                    posterior += 1
                spikes += 1

        # Uniform law conditioned on not being constant.
        den = 1 - F(2, 2**b)
        g = {x: F(0 if len(set(x)) == 1 else 1, 1)/den for x in domain}
        assert sum(g.values()) == 2**b
        for a in range(1, b+1):
            avg = project(g, range(a))
            t = F(2**a, 2**b)
            for x, value in avg.items():
                assert value == (1-t*(len(set(x)) == 1))/den
                # Disjoint first-change cylinders summed on the visible word.
                change = sum(x[:j] == (v,)*j and x[j] != v
                             for j in range(1, a) for v in range(2))
                assert value == (1-t+t*change)/den
                if a == 1:
                    assert value == 1
                if a == 2:
                    beta = F(1, 2**(b-1)-1)
                    assert value == 1-beta + 2*beta*(x[0] != x[1])
                    assert 1+3*beta == 1-beta + 4*beta
                forbidden += 1
    # Revealing a gratuitous label can make even a constant cost more.
    b, k, a = 12, 3, 5
    prices = [2**sum(i < k for i in live) for live in combinations(range(b), a)]
    expected = F(sum(prices), len(prices))
    assert expected == sum(F(comb(k, j)*comb(b-k, a-j)*2**j, comb(b, a))
                           for j in range(k+1))
    assert 1 < expected <= (1+F(k, b))**a
    print("spike projections, posterior changes, nonconstant-law entries",
          spikes, posterior, forbidden)
    print("revealing the uniform label versus forgetting it", expected, 1)


def labels(raw):
    """Two allocated positions. A uniform component, a point, a dense pair,
    and the leftover dummy. The point and its mean use local selectors only.
    Fields are probability, density, common-block flag and dummy flag.
    """
    x = raw[0]
    y = raw[-1]
    p = F(x+1, 32)
    uniform = dict.fromkeys(words(2), F(1))
    point = {u: F(4*int(u == (x % 2, y // 2))) for u in uniform}
    dense = {u: F(3 if u[0] == u[1] else 1, 2) for u in uniform}
    return [(F(1, 4), uniform, False, False), (p, point, False, False),
            (F(1, 8), dense, True, False), (F(5, 8)-p, uniform, False, True)]


def table_of(ls):
    assert sum(t[0] for t in ls) == 1
    assert all(sum(t[1].values()) == 4 for t in ls)
    assert all(p*max(f.values()) <= 1 for p, f, _, _ in ls)
    out = {x: sum(p*f[x] for p, f, _, dummy in ls if not dummy) for x in words(2)}
    assert 0 < min(out.values()) <= max(out.values()) <= 1
    return out


def conditional():
    # Three roles with addresses (a,b,c). The left half reads c and
    # the right half reads a,b. Left hits by a,b and right hits by c are light.
    valid = label_checks = charge_checks = 0
    original = [F(0)] * 4
    relaxed = [F(0)] * 4
    for addr in product(range(4), repeat=3):
        ls = labels(addr[2:]), labels(addr[:2])
        left, right = map(table_of, ls)
        good = len(set(addr)) == 3
        if good:
            valid += 1
            target = project({x: left[x[:2]] * right[x[2:]] for x in words(4)}, addr)
            rebuilt = dict.fromkeys(target, F(0))
        mass = moment = tail = F(0)
        for l, r in product(*ls):
            p = l[0]*r[0]
            peak = max(l[1].values())*max(r[1].values())
            mass += p
            moment += p*peak
            if peak > 2:
                tail += p*8
            if addr[2] == 0 and l is ls[0][0]:
                # Retain only the left with its uniform label. The original
                # cutoff can still reveal a, the address read by the right.
                if peak <= 2:
                    original[addr[0]] += p
                if max(l[1].values()) <= 2:
                    relaxed[addr[0]] += p
            label_checks += 1
            if not good or l[3] or r[3]:
                continue
            term = project({x: l[1][x[:2]]*r[1][x[2:]] for x in words(4)}, addr)
            for x, v in term.items():
                rebuilt[x] += p*v
            # Compute the actual price of the specific fine-block list
            # versus 2^(2H + X + 2C), including a genuine light pair.
            charge = bound = F(1)
            for side, label in enumerate((l, r)):
                blocks = [(0, 1)] if label[2] else [(0,), (1,)]
                for block in blocks:
                    hits = [i for i, x in enumerate(addr)
                            if x//2 == side and x % 2 in block]
                    light = [i for i in hits if (i == 2) == (side == 1)]
                    h = len(hits)-len(light)
                    bound *= 4**(h + max(len(light)-1, 0))
                    for i in light:
                        bound *= max(project(label[1], (addr[i] % 2,)).values())
                    if len(hits) == len(light) == 1:
                        charge *= max(project(label[1], (addr[hits[0]] % 2,)).values())
                    else:
                        charge *= 2**len(hits)
            assert max(term.values()) <= charge <= bound
            charge_checks += 1
        assert mass == 1 and moment <= 4*4 and 2*tail <= 8*moment
        if good:
            assert target == rebuilt
    orig = original[0]/sum(original)
    relax = relaxed[0]/sum(relaxed)
    assert (orig, relax) == (F(31, 118), F(1, 4))
    print("valid slices, weighted labels, fine charge checks", valid, label_checks, charge_checks)
    print("unread address zero under full and retained-only thresholds", orig, relax)


if __name__ == "__main__":
    extremes()
    conditional()
