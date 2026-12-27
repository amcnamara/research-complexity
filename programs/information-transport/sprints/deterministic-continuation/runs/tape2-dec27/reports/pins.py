"""Stress the local counting and replay steps, with no circuit assumptions."""
from collections import defaultdict
from itertools import combinations, product
from math import comb
from stopped import cost, run, visit_logs


def masks(bits, cap):
    for k in range(cap + 1):
        for pins in combinations(range(bits), k):
            yield sum(1 << i for i in pins)


def rare(menu, bits, cap, limit):
    """The mask may be different on each word in the menu."""
    exposed = set()
    for mask in masks(bits, cap):
        fibres = defaultdict(list)
        for x in menu:
            fibres[x & mask].append(x)
        for group in fibres.values():
            if len(group) < limit:
                exposed.update(group)
    assert len(exposed) <= (limit-1)*sum(comb(bits,j)*2**j for j in range(cap+1))
    return len(exposed)


def hostile():
    # Every unit vector is singled out by some one-bit choice. A fixed
    # position would isolate only one. Ignoring the mask costs a factor.
    units = [1 << j for j in range(16)]
    assert rare(units,16,1,2) == 16
    checks = 0
    for selector in range(256):
        menu = [i for i in range(8) if (selector >> i) & 1]
        for limit in range(2,6):
            for k in range(4):
                rare(menu,3,k,limit)
                checks += 1
    return checks


def protected():
    # The original alternating route has two tiles each storing six bits.
    # Every chosen local pattern must preserve its two motion totals.
    menu = defaultdict(list)
    for x in range(64):
        pair = divmod(x,8)
        menu[cost(visit_logs(pair))].append(x)
    attempts = matches = negative = 0
    for values in menu.values():
        for x in values:
            ref = divmod(x,8)
            _, budget, positive = run(ref,ref)
            assert positive
            for mask in masks(12,2):
                attempts += 1
                left = [u for u in values if not ((u ^ x) & mask)]
                right = [u for u in values if not (((u ^ x) << 6) & mask)]
                for a,b in product(left,right):
                    _, actual, answer = run(divmod(a,8),divmod(b,8))
                    assert actual == budget and answer == (a == b)
                    assert ((a | b << 6) & mask) == ((x | x << 6) & mask)
                    matches += 1
                    negative += int(not answer)
    assert 0 < negative < matches
    return attempts, matches, negative


def blocks():
    # Toy YES language: two identical four-bit halves in each block.
    # Distances to this language add on disjoint blocks.
    good = [17*i for i in range(16)]
    def local(x):
        return min((x ^ y).bit_count() for y in good)
    choices = [[p] + [u for u in range(256) if local(u) >= 3][:8]
               for p in (17,34,68)]
    cases = 0
    for row in product(*choices):
        changed = sum(x != c[0] for x,c in zip(row,choices))
        assert sum(map(local,row)) >= 3 * changed
        cases += 1
    # A near example separately close to two reference words cannot
    # replace distance from the whole projected YES catalogue.
    assert local(255) == 0 and (255 ^ 0).bit_count() == 8
    return cases


if __name__ == "__main__":
    print("Adaptive counts", hostile())
    print("Reference masks, replays, rejections", protected())
    print("Disjoint products", blocks())
