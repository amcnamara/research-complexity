"""Finite controls for the block extension and its fixed observation."""

from collections import Counter
from itertools import combinations, product
from math import prod
from random import Random

from moments import mask, polynomial_images, splits


def unequal_density():
    # Each disclosed coordinate has its own reciprocal integer density.
    m, k, c = 7, 4, 3
    images = list(polynomial_images(m, k, c))
    cases = 0
    for coords in combinations(range(m), 3):
        pool = mask(coords)
        b = dict(zip(coords, (2, 3, 5), strict=True))
        mult = {s: prod(b[i] for i in coords if s >> i & 1) for s in splits(pool)}
        ref = {s: prod(b[i] - 1 for i in coords if not s >> i & 1)
               for s in splits(pool)}
        for t in range(m):
            if pool >> t & 1:
                continue
            counts = Counter(y & pool for y in images if y >> t & 1)
            mass = {o: sum(n * mult[v] for v, n in counts.items() if not v & ~o)
                    for o in ref}
            law = {0: 1}
            for q in range(1, 5):
                nxt = Counter()
                for u, state in law.items():
                    for v, n in counts.items():
                        nxt[u | v] += state * n * mult[u & v]
                law = nxt
                assert sum(law.values()) * mult[pool] == sum(
                    ref[o] * mass[o] ** q for o in ref)
                cases += 1
    print(f"{cases} unequal-density moments")


def repair(order, indices, p, core, protect):
    word = core | {order[i] for i in indices}
    t = len(word) - p
    if t > 0:
        for start in range(0, len(indices) - t + 1, t):
            block = sorted(indices)[start:start + t]
            if not {order[i] for i in block} & protect:
                indices.difference_update(block)
                break
        else:
            raise AssertionError("no safe block")
    elif t < 0:
        for i, pos in enumerate(order):
            if i not in indices:
                indices.add(i)
                word.add(pos)
                if len(word) == p:
                    break
    fixed = core | {order[i] for i in indices}
    assert len(fixed) == p and (word & protect) <= fixed
    return fixed, t


def refill():
    rng = Random(26123)
    changed = mixed = resets = 0
    for _ in range(200):
        groups = [list(range(1700)), list(range(1700, 3800)), list(range(3800, 5400))]
        goals = [326, 376, 320]
        observed = set(range(5400, 5490))
        active = set(range(5400))
        y = set(rng.sample(range(5490), 24))
        pattern = (y & observed) | set(rng.sample(sorted(observed), 17))
        orders = [rng.sample(g, 520) for g in groups]
        idx = [set() for _ in groups]
        x = set(pattern)
        for g, p, order, j in zip(groups, goals, orders, idx, strict=True):
            x |= repair(order, j, p, set(g) & y, y)[0]
        u, e = set(), set()
        for step in range(3):
            w = set(rng.sample(range(5490), 100))
            w |= set(rng.sample(sorted(y - observed), min(7, len(y - observed))))
            w.add(rng.choice(sorted(pattern)))
            z = x - w
            # Four fresh coordinates represent the possible terminal
            # extensions. The proof fixes them before the random draw.
            add = set(sorted(active - w - e)[0:4])
            if not add - x:
                continue
            witness = set(rng.sample(sorted(z), 23)) | {min(add - x)}
            u |= w - observed
            e |= add
            core = (y - u) | e
            trial = set(pattern)
            signs = []
            for g, p, order, j in zip(groups, goals, orders, idx, strict=True):
                part, t = repair(order, j, p, core & set(g), witness | core)
                trial |= part
                signs.append(t)
            assert trial & observed == pattern and witness <= trial
            mixed += int(max(signs) > 0 > min(signs))
            resets += int(bool(trial & observed & w))
            changed += int(x != trial)
            x = trial
    assert mixed > 0 and resets > 0
    print(f"{resets} pattern restorations, {changed} changed inputs, "
          f"{mixed} updates with opposite count adjustments")


def diagonal():
    checks = 0
    for u, g, d in product(range(1, 10), range(5), range(1, 11)):
        jump = 2*g + d
        last = (u+1)*jump
        # At the largest length that can avoid a flat jump, repeating
        # each value jump times is sharp. At one more point it fails.
        r = [x // jump for x in range(last)]
        assert all(r[x] < r[x + jump] for x in range(last - jump))
        for j in range(last):
            s = r[:j] + [r[j]] + r[j:]
            assert any(s[x] == s[x + jump] for x in range(last + 1 - jump))
            checks += 1
    print(f"{checks} tight diagonal extensions")


if __name__ == "__main__":
    unequal_density()
    refill()
    diagonal()
