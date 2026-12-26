"""First selected term meeting a planted edge. Finite checks on abstract tests."""
from itertools import combinations, product
from math import prod
from random import Random

STAR = 2
edges = list(combinations(range(4), 2))
plants = [frozenset(i for i, (x, y) in enumerate(edges) if x in s and y in s)
          for k in [2, 3] for s in combinations(range(4), k)]
rng = Random(20261226)


def trees():
    # A DNF with literals of sign a selects the first term free of blockers.
    # Complementing the answer for a=0 represents a positive CNF.
    for _ in range(20):
        yield [(rng.randrange(2),
                [tuple(rng.sample(range(6), rng.randrange(1, 5)))
                 for _ in range(rng.randrange(1, 6))]) for _ in range(3)]


def process(tree, x, index=0, path=(), steps=0):
    if index >= len(tree):
        return
    bit, terms = tree[index]
    term = next((t for t in terms if all(x[j] in (STAR, bit) for j in t)), None)
    if term is not None:
        yield (path, steps), (index, bit, term)
    live = [] if term is None else [j for j in term if x[j] == STAR]
    if not live:
        ans = bit if term is not None else 1-bit
        yield from process(tree, x, 2*index+1+ans, path, steps+1)
        return
    for values in product((0, 1), repeat=len(live)):
        child = list(x)
        for j, v in zip(live, values):
            child[j] = v
        # Reconsidering a now satisfied term is harmless.
        yield from process(tree, child, index, path+values, steps+1)


def check_contact(tree, x):
    # The counter of visits on a path may include the satisfied term twice.
    ordinary = dict(process(tree, x))
    first = multi = deeper = 0
    for S in plants:
        live = tuple(STAR if i in S else v for i, v in enumerate(x))
        for key, rec in process(tree, live):
            _, bit, term = rec
            positions = tuple(j for j, e in enumerate(term) if e in S)
            if not positions:
                continue
            touch = [term[j] for j in positions]
            # Change exactly the touched coordinates to satisfying constants.
            image = tuple(bit if i in touch else v for i, v in enumerate(x))
            decoder = ordinary if image == x else dict(process(tree, image))
            assert decoder[key] == rec
            back = list(image)
            for j in positions:
                z = decoder[key][2][j]
                back[z] = x[z]
            assert tuple(back) == x
            # Product probabilities, scaled to integers, for p=1/8,1/4.
            for masses in ((21, 3, 8), (9, 3, 4)):
                prob = prod(masses[u] for u in x)
                target = prod(masses[u] for u in image)
                assert prob <= target*16**len(touch)
            first += 1
            multi += len(positions) > 1
            deeper += rec[0] != 0
            break
    return first, multi, deeper


def run():
    counts = [0, 0, 0]
    cases = 0
    for tree in trees():
        for x in product(range(3), repeat=6):
            cases += len(plants)
            counts = [x+y for x, y in zip(counts, check_contact(tree, x))]
    print("tree, mask and plant cases", cases)
    print("first contacts, several edges, later test", *counts)
    assert all(counts)


if __name__ == "__main__":
    run()
