"""Finite tests for equations (2)-(5), (12)-(14), and (17)-(19). No -O."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations
from math import prod
from pathlib import Path
from subprocess import check_output


def matchings(items):
    if not items:
        yield ()
        return
    head, *tail = items
    for i, j in enumerate(tail):
        for rest in matchings(tail[:i]+tail[i+1:]):
            yield ((head, j),) + rest


def noise(vector, n, omit=None):
    """Independent crossover 1/8, multiplying each coordinate's mass by eight."""
    v = vector.copy()
    for j in range(n):
        if j == omit:
            continue
        bit = 1 << j
        for f in range(1 << n):
            if not f & bit:
                x, y = v[f], v[f+bit]
                v[f], v[f+bit] = 7*x+y, x+7*y
    return v


def test_cell(n, cell):
    """Cell entries: matching and integer relative mass. Crossover p=1/4."""
    size, denom = 1 << n, 8**n
    law = [0]*size
    partner_law = [defaultdict(int) for _ in range(n)]
    for m, a in cell:
        for bits in range(1 << len(m)):
            f = sum((1 << i)+(1 << j)
                    for h, (i, j) in enumerate(m) if bits >> h & 1)
            mass = a*3**(len(m)-bits.bit_count())
            law[f] += mass
            for i, j in m:
                partner_law[i][f, j] += mass
                partner_law[j][f, i] += mass
    total = sum(law)
    variation = 0
    captures = 0
    max_list = 0
    for i in range(n):
        # Signed numerator for the difference of the two conditional laws.
        bit = 1 << i
        assert 4*sum(w for f, w in enumerate(law) if f & bit) == total
        signed = [0]*size
        for f, w in enumerate(law):
            signed[f & ~bit] += w*(3 if f & bit else -1)
        diff = noise(signed, n, omit=i)
        assert sum(diff) == 0
        tv = Q(4*sum(max(x, 0) for x in diff), 3*total*8**(n-1))
        variation += tv
        # g is the positive region, ignoring the ith bit.
        g = [int(diff[f & ~bit] > 0) for f in range(size)]
        smooth = noise(g, n)
        # Delta equals (1-2*theta)*b times denom, theta=1/8.
        delta = []
        for f, value in enumerate(smooth):
            row = [smooth[f | (1 << j)]-smooth[f & ~(1 << j)] for j in range(n)]
            assert row[i] == 0
            assert 7*sum(x*x for x in row) <= 36*value*(denom-value)
            delta.append(row)
            # b >= 1/3, equivalently the integer difference is >= denom/4.
            max_list = max(max_list, sum(4*x >= denom for x in row))
        score = sum(w*delta[f][j] for (f, j), w in partner_law[i].items())
        assert Q(score, total*denom) == tv
        found = sum(w for (f, j), w in partner_law[i].items()
                    if 4*delta[f][j] >= denom)
        captures += Q(found, total)
        assert Q(found, total) >= tv-Q(1, 3)
    return variation/n, captures/n, max_list


def tests():
    four = list(matchings(range(4)))
    for length in (1, 2, 3):
        for cell in combinations(four, length):
            print("size", length, "four-ladder cell", test_cell(4, [(m, 1) for m in cell]))
    eight = list(matchings(range(8)))
    direct = defaultdict(list)
    for m in eight:
        direct[m[:2]].append((m, 1))
    assert len(direct) == 35 and {len(v) for v in direct.values()} == {3}
    print("all eight-ladder direct cells", {test_cell(8, v) for v in direct.values()})
    # Two labels of a stochastic matching-only channel with no impossible pairs.
    for z in (0, 1):
        def likelihood(m):
            k = sum(i < 4 <= j for i, j in m)
            return k+1 if z else 5-k
        print("stochastic cell", z, test_cell(8, [(m, likelihood(m)) for m in eight]))
    # Half of the vertices form one closed group, without any known partner.
    blocks = [(m, 1) for m in eight if all((i < 4) == (j < 4) for i, j in m)]
    print("two closed groups", test_cell(8, blocks))


def coverage(n):
    k = n//4
    pairs = list(matchings(range(n)))
    labels = {m[:k] for m in pairs}
    assert len(labels) == prod(n-1-2*j for j in range(k))
    assert len(labels) <= 1 << ((n**k).bit_length()-1)
    best, direct = [], []
    for r in range(n+1):
        w, u = 0, 0
        for m in pairs:
            weights = [(i < r)+(j < r) for i, j in m]
            # Optimal selection given a target prefix and the actual matching.
            a = r-sum(sorted(weights, reverse=True)[:k])
            b = r-sum(weights[:k])
            assert a <= b
            w += a
            u += b
        s = Q(r, n)
        assert Q(w, n*len(pairs)) >= max(0, s-s*s/2-Q(1, 4), s-Q(1, 2))
        best.append(s-2*Q(w, n*len(pairs)))
        direct.append(s-2*Q(u, n*len(pairs)))
    assert (1-max(best))**2 >= Q(1, 2)
    print("n, matchings, direct labels, optimal marking score, direct score:",
          n, len(pairs), len(labels), max(best), max(direct))


def constants():
    root = next(p for p in Path(__file__).resolve().parents if (p / "research/board.py").is_file())
    path = Path(__file__).resolve().parent.parent.relative_to(root) / "sb-shared-flip/control.py"
    pin = "15b4630b3f43ce363f7a0a2f74e4962d93e08242"
    source = check_output(["git", "show", f"{pin}:{path}"], cwd=root)
    env = {"__name__": "pinned"}
    exec(compile(source, str(path), "exec"), env)
    sign = env["sign"]
    assert sign(1, "-0.25", "0.285") == -1
    assert sign(1, "0.1", "0.09") == -1
    vi = Q("4.0996537743368")
    ii = Q("4.1724557697703")
    tol = Q(1, 10**13)
    y = Q("0.149549612556387")
    for v, j, wanted in [(vi, ii, -1), (vi+tol, ii+tol, 1)]:
        assert sign(2*v, Q("1.5")-y, "0.5") == wanted
        assert sign(2*v, y, 1) == wanted
        assert sign(2*j, "1.4", "0.5") == wanted
    low, high = Q("4.151132558991"), Q("4.151132558992")
    assert 0 < low-vi and 2*(low-vi)**2 < (ii-vi)**2
    assert 0 < high-vi-tol and 2*(high-vi-tol)**2 > (ii-vi)**2
    assert low > Q("4.13606")
    print("certified price in", float(low), float(high))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    constants()
    for n in (4, 8, 12):
        coverage(n)
    tests()
