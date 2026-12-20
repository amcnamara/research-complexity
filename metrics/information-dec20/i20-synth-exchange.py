"""Finite checks for the two symmetry arguments, standard library only."""
from collections import Counter, defaultdict
from itertools import product, permutations


def placements():
    # Sharp three-wise design on the projective line over F_5. Point 5 is infinity.
    p = 5
    maps = set()
    for a,b,c,d in product(range(p), repeat=4):
        if (a*d-b*c) % p == 0:
            continue
        pairs = [(a*i+b, c*i+d) for i in range(p)] + [(a,c)]
        maps.add(tuple(n * pow(m,-1,p) % p if m % p else p for n,m in pairs))
    assert len(maps) == 120
    for i,j,k in permutations(range(6),3):
        assert len({(v[i],v[j],v[k]) for v in maps}) == 120
    # Size-bias by x with arbitrary distinct weights, condition on its slot.
    tests = 0
    for x in range(6):
        for slot, weight in enumerate((19,15,9,5,3,1)):
            cond = [v for v in maps if v[slot] == x]
            for i,j in permutations([z for z in range(6) if z != slot],2):
                law = Counter()
                for v in cond:
                    law[v[i],v[j]] += weight
                assert len(law) == 20 and set(law.values()) == {weight}
                tests += 1
    return tests


def split(words):
    if not words:
        return {}
    if not words[0]:
        return {(): [()]}
    groups = defaultdict(list)
    for v in words:
        groups[v[0]].append(v[1:])
    candidates = defaultdict(list)
    for j, children in groups.items():
        for shape, part in split(children).items():
            candidates[shape].append([(j, *y) for y in part])
    result = {}
    for shape, parts in candidates.items():
        while parts:
            b = 1 << (len(parts).bit_length()-1)
            result[(b,*shape)] = sum(parts[:b], [])
            del parts[:b]
    return result


def prune(branches):
    leaves = list(product(*(range(r) for r in branches)))
    for mask in range(1 << len(leaves)):
        chosen = [leaf for i, leaf in enumerate(leaves) if mask >> i & 1]
        result = split(chosen)
        assert sorted(sum(result.values(), [])) == sorted(chosen)
        for shape, piece in result.items():
            for j, width in enumerate(shape):
                assert width & (width-1) == 0
                count = Counter(v[:j] for v in set(t[:j+1] for t in piece))
                assert set(count.values()) == {width}
    return 1 << len(leaves)


if __name__ == "__main__":
    print(placements(), "conditional two-position checks")
    print(sum(prune(x) for x in [(3,3),(2,2,3),(2,2,2,2)]), "subtree partitions")
