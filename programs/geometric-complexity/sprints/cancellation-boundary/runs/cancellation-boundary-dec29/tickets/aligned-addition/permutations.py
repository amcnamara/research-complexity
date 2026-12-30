"""Check the two complementary families of forced pairs and the relabeling count."""
from collections import Counter
from itertools import combinations, permutations, product
from math import factorial
from random import Random

from layout import sizes


def select(word):
    n = len(word)
    a, q, _, m = sizes(n)
    assert 9*m//2 - 3*m >= 2*q
    false = []
    for i, x in enumerate(word):
        if not x:
            false.extend((a*i+j, a*i+j+1) for j in range(0, a, 2))
    active = (1, *word)
    true = [(2*l, 2*l+1) for l, (i, j) in enumerate(combinations(range(n+1), 2))
            if active[i] and active[j]]
    t = sum(word)
    assert len(false)*2 == (n-t)*a and len(true)*2 == t*(t+1)
    slot_pairs = max((false, true), key=len)
    assert len(slot_pairs)*8 >= n*n
    assert len(set(p for pair in slot_pairs for p in pair)) == 2*len(slot_pairs)
    return slot_pairs


def image(order):
    return tuple(sorted(tuple(sorted(pair)) for pair in zip(order[::2], order[1::2],
                                                           strict=True)))


def all_permutations(n):
    mult = Counter(map(image, permutations(range(n))))
    assert set(mult.values()) == {2**(n//2) * factorial(n//2)}
    assert len(mult) * next(iter(mult.values())) == factorial(n)
    return len(mult)


def restricted_fibers():
    # Mimic a choice that depends on the layout. Freeze the unused positions
    # only after choosing the most frequent color among the successes.
    rng = Random(17319)
    trials = 0
    for n in (4, 6):
        all_orders = list(permutations(range(n)))
        for _ in range(60):
            slots = n-2
            chosen = [rng.randrange(7) for _ in all_orders]
            colored = Counter(x for x in chosen if x < 4)
            color, freq = colored.most_common(1)[0]
            assert 4*freq >= sum(colored.values())
            fibers = {}
            for order, label in zip(all_orders, chosen, strict=True):
                if label == color:
                    fibers.setdefault(order[slots:], []).append(order[:slots])
            best = max(fibers.values(), key=len)
            assert len(best)*len(all_orders) >= freq*factorial(slots)
            matched = set(map(image, best))
            assert len(matched)*2**(slots//2)*factorial(slots//2) >= len(best)
            trials += 1
    return trials


if __name__ == "__main__":
    cases = 0
    for n in range(3, 14):
        for word in product((0, 1), repeat=n):
            select(word)
            cases += 1
    print("bit words", cases)
    print("matching counts", [(s, all_permutations(s)) for s in (2, 4, 6, 8)])
    print("dependent-selection tests", restricted_fibers())
