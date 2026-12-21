"""Finite tests for a fixed-slot broadcast of retained prefix fingerprints."""
from itertools import product
from fractions import Fraction as F
from random import Random

rng = Random(1718)


def cells(cut, w):
    """Local dyadic cells for a strict digit prefix [0,cut)."""
    for a in range(1, w + 1):
        q = cut >> (w - a)
        if q & 1:
            yield a, q - 1


def pilot(p, b, w, t, noisy):
    retained = {()}
    children = {()}
    for j in range(1, b + 1):
        parents = children
        children = set()
        for u in sorted(parents):
            for digit in range(1 << w):
                v = u + (digit,)
                mass = sum(y for x, y in p.items() if x[:j] == v)
                delta = t * rng.choice([-1, 0, 1]) if noisy else F(0)
                if mass + delta > 2*t:
                    children.add(v)
                else:
                    assert mass <= 3*t
        assert len(children) <= 1/t
        retained.update(children)
    return retained


def route(x, accept):
    u = ()
    for digit in x:
        if not accept(u + (digit,)):
            return u, digit
        u += (digit,)
    return u, 0


def selection(retained, x, w):
    result = set()
    for u in retained:
        k = len(u)
        if u < x[:k] or u == x:
            result.add((u, 0, 0))
        elif u == x[:k]:
            result.update((u, a, z) for a, z in cells(x[k], w))
    assert len(result) <= len(retained) + len(x) * w
    return result


def decode(y, accept, w, selected):
    u, digit = route(y, accept)
    return sum((u, a, digit >> (w - a)) in selected for a in range(w+1))


def tests():
    count = routed = collisions = 0
    for w in range(1, 9):
        for x, y in product(range(1 << w), repeat=2):
            assert sum(y >> (w-a) == z for a, z in cells(x,w)) == (y < x)
            count += 1
    for w, b in [(1,4), (2,2), (2,3), (3,2)]:
        letters = list(product(range(1 << w), repeat=b))
        for mode in range(10):
            weights = [rng.randrange(7) for x in letters]
            if mode == 0:
                weights = [1] + [0]*(len(letters)-1)
            if mode == 1:
                weights = [0]*(len(letters)-1) + [1]
            if mode == 2:
                weights = [1]*len(letters)
            p = {x: F(v, sum(weights)) for x, v in zip(letters, weights)}
            t = F(1,16)
            kept = pilot(p,b,w,t,mode >= 3)
            for r in (1,3,6):
                # One public function of each entire prefix, with no false negatives.
                tags = {y[:i]: rng.randrange(1 << r) for y in letters
                        for i in range(1,b+1)}
                slots = {j: {tags[u] for u in kept if len(u)==j}
                         for j in range(1,b+1)}
                assert all(len(s) <= 16 for s in slots.values())
                def accept(v):
                    return tags[v] in slots[len(v)]
                bad = {y for y in letters if route(y, accept) != route(y, kept.__contains__)}
                collisions += len(bad)
                e = sum(p[y] for y in bad)
                for x in letters:
                    selected = selection(kept,x,w)
                    target = sum(p[y] for y in letters if y <= x)
                    mass = F(0)
                    for y in letters:
                        obs = decode(y, accept, w, selected)
                        assert obs in (0,1)
                        if y not in bad and obs != (y <= x):
                            u, digit = route(y, accept)
                            assert u + (digit,) == x[:len(u)+1]
                            assert u + (digit,) not in kept
                        mass += p[y]*obs
                        routed += 1
                    assert abs(mass - target) <= 3*t + e
                    assert (mass - target)**2 <= 18*t*t + 2*e
    print("dyadic, routed, false matches",count,routed,collisions)


if __name__ == "__main__":
    tests()
