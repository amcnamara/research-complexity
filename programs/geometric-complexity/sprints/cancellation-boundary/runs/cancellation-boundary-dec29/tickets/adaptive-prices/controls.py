"""Value and maximizing records only on the tractable bipartite summand."""
from fractions import Fraction as F
from itertools import product


def records(p):
    k = len(p)//3
    assert len(p) == 3*k and k >= 2
    for branch in (0, 1):
        for labels in product(range(4), repeat=k):
            val = 1-branch
            for i, j in enumerate(labels):
                val += p[3*i+j-1] if j else 2*branch
            yield val, (branch, labels)


def opt(scored):
    best = max(scored.values())
    return best, frozenset(s for s, value in scored.items() if value == best)


def adaptive(p):
    d = len(p)
    z = 2*d + sum(p)
    depth = 1
    if z <= 3:
        mode = "low"
        branch = 1
    elif z >= 6*d-2:
        mode = "high"
        branch = 0
    else:
        omitted = 0 if z < 3*d else d-1
        mode = "omit-first" if omitted == 0 else "omit-last"
        depth += d-1
        answers = [p[i] if i != omitted else 0 for i in range(d)]
        answers[omitted] = z-2*d-sum(answers)
        assert tuple(answers) == p
        # Each disabled star keeps only its own label at the optimum.
        assert all(t-8 < 0 for t in p)
        return mode, depth, opt({s: v for v, s in records(answers)})

    # Early path uses only star vertex slopes and transcript constants.
    # The idle bipartite graph has one zero-score designated path.
    options = []
    for j in range(0, d, 3):
        options.append(opt(dict(enumerate((2*branch,)+p[j:j+3]))))
    value = (1-branch) + sum(o[0] for o in options)
    words = frozenset((branch, labels) for labels in product(*(o[1] for o in options)))
    return mode, depth, (value, words)


def shear(p):
    return (p[0], p[0]-p[1]) + p[2:]


def check(p, counts):
    assert all(-2 < x < 4 for x in p)
    truth = opt({s: v for v, s in records(p)})
    mode, depth, answer = adaptive(p)
    assert answer == truth
    assert depth == (1 if mode in ("high", "low") else len(p))
    counts[mode] = counts.get(mode, 0) + 1
    # A(a,b)=(a+b,-b), so the contragredient price is (p0,p0-p1).
    q = shear(p)
    assert adaptive(shear(q)) == (mode, depth, answer)
    for a, b in product((0, 1), repeat=2):
        assert q[0]*(a+b) - q[1]*b == p[0]*a + p[1]*b


def main():
    counts = {}
    for p in product((F(-15, 8), 1, 2, F(31, 8)), repeat=6):
        check(p, counts)
    # Equality in both aggregate cutoffs and both sides of a branch tie.
    for x in (F(-3, 2), F(11, 3), F(3, 2), F(3, 2)-F(1, 32),
              F(3, 2)+F(1, 32), F(3, 2)-F(1, 64*2*6**2)):
        check((x,)*6, counts)
    assert counts["high"] and counts["low"] and len(counts) == 4
    for a, b, c, x, y in product(range(-2, 3), range(-2, 3), range(-2, 3),
                                 (0, 1), (0, 1)):
        assert a*x+b*y+c*x*y == (a+F(c, 2))*x+(b+F(c, 2))*y-F(c, 2)*(x ^ y)
    print("summand, tied records and contragredient probes", counts)
    print("product/XOR pointwise comparisons", 5**3*4)


if __name__ == "__main__":
    main()
