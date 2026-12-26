"""Finite checks for proof.md. Exact probabilities, floating-point entropies."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import comb, fsum, log


BITS = tuple(product(range(2), repeat=3))
# A two-bit mask encodes which of the two possible addresses it includes.
OFF, ZERO, ONE, BOTH = range(4)
ALL_MASKS = tuple(product(range(4), repeat=3))
CHAIN = ((ONE, ZERO, OFF), (ZERO, ONE, OFF),
         (OFF, ONE, ZERO), (OFF, ZERO, ONE), (ONE, ONE, ONE))
TOL = 1e-10


def entropy(dist):
    return -fsum(float(a) * log(a) for a in dist if a)


def near(a, b):
    assert abs(a - b) < TOL, (a, b)


def norm(weights):
    return tuple(x / sum(weights) for x in weights)


def marginals(dist):
    return tuple(sum(w * x[i] for x, w in zip(BITS, dist)) for i in range(3))


def bit_entropy(p):
    return entropy((p, 1-p))


@cache
def channel(s, t):
    return tuple(comb(s, y) * t**y * (1-t)**(s-y) for y in range(s+1))


def reciprocal(t):
    for s in range(33):
        law = channel(s, t)
        assert sum(law) == 1
        assert sum(y * p for y, p in enumerate(law)) == t*s
        inv = sum(t * s * p / (y+1) for y, p in enumerate(law))
        assert inv == Q(s, s+1) * (1 - (1-t)**(s+1)) <= 1


def mask_bits(mask, x):
    return tuple((m >> b) & 1 for m, b in zip(mask, x))


def row(prior, mask, t):
    """Compute the joint table from scratch, including zero-probability states."""
    b = tuple(mask_bits(mask, x) for x in BITS)
    s = tuple(map(sum, b))
    mu = sum(w * a for w, a in zip(prior, s))
    joint = [[Q(0)] * len(BITS) for _ in range(max(s)+1)]
    for j, (w, a) in enumerate(zip(prior, s)):
        for y, r in enumerate(channel(a, t)):
            joint[y][j] = w * r
    q = tuple(map(sum, joint))
    assert sum(q) == 1 and sum(y * a for y, a in enumerate(q)) == t * mu
    posts = {y: norm(joint[y]) for y, a in enumerate(q) if a}
    info = entropy(q) - fsum(float(w) * entropy(channel(a, t)) for w, a in zip(prior, s))
    near(info, entropy(prior) - fsum(float(q[y]) * entropy(d) for y, d in posts.items()))
    p = marginals(prior)
    u = {y: marginals(d) for y, d in posts.items()}
    coords = tuple(bit_entropy(p[i]) - fsum(float(q[y]) * bit_entropy(u[y][i])
                   for y in posts) for i in range(3))
    extra = fsum(float(w*a) * log(a / mu) for w, a in zip(prior, s) if w*a)
    assert info <= -log(1-t) + float(t) * extra + TOL
    if mu:
        tilt = tuple((y+1) / (t*mu) for y in range(len(q)))
        penalty = sum(a * (r-1) for a, r in zip(q, tilt))
        assert mu * penalty == 1/t
        reward = 0.0
        for i, m in enumerate(mask):
            v = sum(w * a[i] for w, a in zip(prior, b))
            gain = fsum(float(sum(w * a[i] for w, a in zip(col, b))) * log(tilt[y])
                        for y, col in enumerate(joint))
            bit_info = coords[i] if m in (ZERO, ONE) else 0
            assert gain - float(v * penalty) <= bit_info + TOL
            reward += gain
        assert extra <= reward + TOL
        assert extra - float(1/t) <= sum(coords) + TOL
    else:
        near(info, 0)
    assert info <= 1 - log(1-t) + float(t) * sum(coords) + TOL
    return info, coords, {y: (q[y], d) for y, d in posts.items()}


def policy(h):
    if all(y == 1 for y in h) and len(h) < len(CHAIN):
        return CHAIN[len(h)]
    if h[-1] == 0 and len(h) < 3:
        return (BOTH, ONE, ZERO) if len(h) == 1 else (ZERO, OFF, ONE)
    return None


def stopping(t):
    """Continue through the equality branch, change masks or stop on other paths."""
    initial = (Q(1, len(BITS)),) * len(BITS)
    leaves = {(): (Q(1), initial)}
    tested = set()
    rows, info = Q(0), 0.0
    coords = [0.0] * 3
    for depth in range(len(CHAIN)+1):
        # Compute both joint and marginal information from the padded transcripts.
        assert sum(w for w, _ in leaves.values()) == 1
        assert rows == sum(w * len(h) for h, (w, _) in leaves.items())
        for j, mass in enumerate(initial):
            assert mass == sum(w * d[j] for w, d in leaves.values())
        final = entropy(initial) - fsum(float(w) * entropy(d) for w, d in leaves.values())
        near(info, final)
        for i, a in enumerate(coords):
            near(a, log(2) - fsum(float(w) * bit_entropy(marginals(d)[i])
                                  for w, d in leaves.values()))
        assert sum(coords) <= final + TOL
        assert final <= (1 - log(1-t)) * float(rows) + float(t) * sum(coords) + TOL
        assert final <= (1 - log(1-t)) * float(rows / (1-t)) + TOL
        if depth == 4:
            branch, d = leaves[(1,)*4]
            assert branch == t**4 / 4
            assert d[0] == d[-1] == Q(1, 2)
            mu = sum(w * sum(x) for w, x in zip(d, BITS))
            var = sum(w * (sum(x) - mu)**2 for w, x in zip(d, BITS))
            assert var / mu == Q(3, 2)
        if depth == len(CHAIN):
            break
        next_leaves = {}
        for h, (w, d) in leaves.items():
            mask = policy(h)
            if mask is None:
                next_leaves[h] = (w, d)
                continue
            if d not in tested:
                for probe in ALL_MASKS:
                    row(d, probe, t)
                tested.add(d)
            gain, marginal, children = row(d, mask, t)
            rows += w
            info += float(w) * gain
            for i in range(3):
                coords[i] += float(w) * marginal[i]
            for y, (prob, post) in children.items():
                next_leaves[h + (y,)] = w * prob, post
        leaves = next_leaves
    lengths = sorted(set(map(len, leaves)))
    assert lengths[0] == 1 and lengths[-1] == len(CHAIN)
    # At twice tolerance 1/10, different three-bit strings always disagree.
    disagreement = sum(w * (1 - sum(a*a for a in d)) for w, d in leaves.values())
    error = 1 - sum(w * max(d) for w, d in leaves.values())
    assert disagreement/2 <= error <= disagreement
    print(f"theta={t} probes={len(ALL_MASKS)*len(tested)} leaves={len(leaves)} "
          f"lengths={lengths} EN={float(rows):.6f} I={final:.6f} "
          f"marginal={sum(coords):.6f} disagreement={float(disagreement):.6f}")


def group_branch():
    """One legal positive-probability history beats the nonadaptive row bound."""
    k, t = 5*2**6, Q(1, 2)
    r = (k+1).bit_length() - 1
    sizes = tuple(2**i for i in range(r))
    m = 2**r
    assert sum(sizes) == m-1 <= k
    branch = (t**2/2)**(sum(sizes)-r)
    assert branch > 0
    occ = Counter(sum(a*b for a, b in zip(bits, sizes))
                  for bits in product(range(2), repeat=r))
    assert occ == Counter(range(m))
    out = [Q(0)] * m
    for s in occ:
        for y, p in enumerate(channel(s, t)):
            out[y] += p / m
    assert sum(out) == 1 and max(out) <= 1/(m*t)
    info = entropy(out) - fsum(entropy(channel(s, t)) for s in occ) / m
    old = -log(1-t) + float(t)
    assert info > old
    print(f"k={k} M={m} branch=2^-{branch.denominator.bit_length()-1} "
          f"conditional I={info:.6f} previous row cap={old:.6f}")


def partitions(b):
    """All legal site labels, fixed padding, every possible column distance."""
    k, a = 5 * 2**b, 2**b
    for j in range(b):
        cells = [set() for _ in range(2*k)]
        for i in range(k):
            for x in range(k):
                side = (x >> j) & 1 if x < a else int(x >= (k+a)//2)
                cells[2*i+side].add(i*k+x)
        assert all(len(cell) == k//2 for cell in cells)
        assert set.union(*cells) == set(range(k*k))
        ref = {i*k for i in range(k)}
        for h in range(k+1):
            alt = {i*k + ((1 << j) if i < h else 0) for i in range(k)}
            delta = [len(alt & c) - len(ref & c) for c in cells]
            assert sum(delta) == 0
            assert sum(max(v, 0) for v in delta) == h
            assert sum(map(abs, delta)) == 2*h
    return b * (k+1)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable assertions")
    for theta in (Q(1, 10), Q(1, 2), Q(9, 10)):
        reciprocal(theta)
        stopping(theta)
    group_branch()
    print("balanced column distances", sum(partitions(b) for b in range(1, 5)))
