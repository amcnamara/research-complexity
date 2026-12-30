"""Pure integer checks of the mixed-only lower bound at p=m=2.

Word indices are zero based. Probability numerators for one label use
denominators 16 for word events and 32 when including the target bit.
"""
from collections import Counter
from fractions import Fraction
from itertools import permutations, product

SIDE = range(2)
EDGES = tuple(product(SIDE, repeat=2))
WORDS = tuple(product(SIDE, repeat=2))
ATOMS = tuple(product(WORDS, repeat=2))
ALL = (1 << len(ATOMS)) - 1


def bitset(test):
    return sum(1 << i for i, (x, y) in enumerate(ATOMS) if test(x, y))


def groups(a, b):
    return tuple(bitset(lambda x, y: x[:a] == left and y[:b] == right)
                 for left in product(SIDE, repeat=a)
                 for right in product(SIDE, repeat=b))


GROUP = {(a, b): groups(a, b) for a, b in product(range(3), repeat=2)}
MASK = {(a, b): tuple(bitset(lambda x, y: x[a] == y[b] == u) for u in SIDE)
        for a, b in EDGES}


def inspect_faces():
    cross = tuple(tuple(s*(k == i) for k in range(4)) for s in (-1, 1) for i in range(4))
    perm = tuple(permutations(range(1, 5)))
    # Coupled face with a nontrivial tie after two priorities.
    other = ((0, 0, 2, 3), (0, 0, 1, 6), (0, 2, 0, -5), (1, -4, 2, 0))
    # A first difference of 1 competes with a much larger negative tail.
    thin = ((0, 0, 2, 3), (0, 0, 2, 5), (0, 1, -10**12, 4), (1, -4, 2, 0))
    for name, vertices in (("cross", cross), ("permutations", perm),
                           ("coupled", other), ("thin", thin)):
        v = min(vertices)
        span = max(abs(h[i]-v[i]) for h in vertices for i in range(4))
        base = 1 + len(EDGES)*span  # All nonzero first differences are at least 1.
        weights = tuple(base**i for i in range(len(EDGES)-1, -1, -1))
        survivors = [len(vertices)]
        tests = entries = eligible = excluded = 0
        for index, (a, b) in enumerate(EDGES):
            prefix = tuple(h for h in vertices if h[:index+1] == v[:index+1])
            survivors.append(len(prefix))
            options = tuple(product(product(SIDE, repeat=a), product(SIDE, repeat=b), SIDE))
            for rows in product(options, repeat=2):
                tests += 1
                best = v[:index+1]
                for left, right, u in rows:
                    zero = False
                    for x, y in ATOMS:
                        live = x[:a] == left and y[:b] == right
                        losses = []
                        for r, s in EDGES[:index+1]:
                            t = 1-left[r] if r < a else 1-right[s] if s < b else u
                            # Evaluate the visible even-mask row on a one-label atom.
                            f = x[r]*y[s] - (t == 0)*(x[r]+y[s]-1)
                            assert f == int(x[r] == y[s] == t)
                            losses.append(f)
                        if live:
                            assert not any(losses[:-1])
                            assert losses[-1] == (x[a] == y[b] == u)
                            zero |= not losses[-1]
                        for h in vertices:
                            objective = tuple(h[i]+w for i, w in enumerate(losses))
                            assert objective >= best
                            assert (objective == best) == (not any(losses) and h in prefix)
                            # Truncate ONE fixed vector at this target, including ties.
                            gap = sum(weights[i]*(u0-v[i]) for i, u0 in enumerate(objective))
                            assert gap >= 0 and (gap == 0) == (objective == best)
                            if h == v and live:
                                eligible += 1
                                excluded += objective != best
                                assert (objective != best) == (x[a] == y[b] == u)
                                assert gap == weights[index] * int(x[a] == y[b] == u)
                            entries += 1
                    assert zero
        assert 4*excluded == eligible
        print(name, "face sizes", survivors, "tests", tests, "entries", entries,
              "eligible", eligible, "excluded", excluded)


def forced(s, a, b):
    """Members of s whose next left bit is forced with the entire right known,
    or vice versa. Exactly one of a,b is 2.
    """
    out = 0
    ones = bitset(lambda x, y: x[a] if b == 2 else y[b])
    for group in GROUP[a, b]:
        subset = s & group
        if not (subset & ones and subset & ~ones):
            out |= subset
    return out


def record(s):
    """Sufficient statistics for one slot on one label."""
    q = {pos: sum(bool(z & s) for z in groups)*(16//len(groups))
         for pos, groups in GROUP.items()}
    left = [forced(s, a, 2) for a in SIDE]
    right = [forced(s, 2, b) for b in SIDE]
    for indicators, axis in ((left, 0), (right, 1)):
        for start in range(3):
            counts = [sum(v >> i & 1 for v in indicators[start:]) for i in range(16)]
            live = q[start, 2] if axis == 0 else q[2, start]
            assert sum(1 << n for i, n in enumerate(counts) if s >> i & 1) == live
            assert 8*sum(n*n for n in counts) <= 9*live
    score, bound = [], []
    for a, b in EDGES:
        groups = GROUP[a, b]
        safe = [s & z for z in groups for r in MASK[a, b] if not (s & z & ~r)]
        # Probability of survival on this label, and of covering its sampled word.
        survive = len(safe)*(16//len(groups))
        pay = sum(v.bit_count() for v in safe)
        both = left[a] & right[b]
        assert all(v & ~both == 0 for v in safe)
        assert survive <= 32-q[a, b] and pay <= both.bit_count()
        score.append((survive, pay))
        bound.append((q[a, b], both.bit_count()))
    return tuple(score), tuple(bound)


def inspect_supports():
    scores, bounds = Counter(), Counter()
    for s in range(ALL+1):
        score, bound = record(s)
        scores[score] += 1
        bounds[bound] += 1
    assert sum(scores.values())**2 == sum(bounds.values())**2 == 2**32
    best = max(sum(pa*sb+pb*sa for (sa, pa), (sb, pb) in zip(a, b))
               for a, b in product(scores, repeat=2))
    # Check the prefix threshold bound at every breakpoint for every pair.
    for a, b in product(bounds, repeat=2):
        joint = [(qa+qb, ma+mb) for (qa, ma), (qb, mb) in zip(a, b)]
        for t, _ in joint:
            assert 8*sum(m for q, m in joint if q <= t) <= 9*t
    print("support pairs", 2**32, "score types", len(scores),
          "threshold types", len(bounds), "max slot payment", Fraction(best, 32**2))
    assert Fraction(best, 32**2) == Fraction(7, 32)


if __name__ == "__main__":
    inspect_faces()
    inspect_supports()
