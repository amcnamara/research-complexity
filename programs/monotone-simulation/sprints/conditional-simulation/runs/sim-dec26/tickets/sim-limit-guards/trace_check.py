"""Finite controls for the vertex-erasure proof in restriction.md."""
from itertools import combinations
from math import comb
from random import Random


def union(masks):
    result = 0
    for mask in masks:
        result |= mask
    return result


def bits(mask):
    while mask:
        b = mask & -mask
        yield b
        mask -= b


def subsets(mask):
    s = mask
    while True:
        yield s
        if not s:
            return
        s = (s-1) & mask


def minimal(terms):
    return {t for t in terms if not any(u != t and u & t == u for u in terms)}


def antichains(choices):
    if not choices:
        yield ()
        return
    t, *tail = choices
    yield from antichains(tail)
    # Choices are in increasing numeric order. Only supersets can conflict.
    for others in antichains([u for u in tail if u & t != t]):
        yield (t,) + others


class Universe:
    def __init__(self, v, m=None):
        self.vertices = (1 << v)-1
        self.ends = [i | j for i, j in combinations(bits(self.vertices), 2)][:m]
        self.edges = (1 << len(self.ends))-1
        self.internal = {s: sum(1 << i for i, pair in enumerate(self.ends)
                                if pair & s == pair) for s in subsets(self.vertices)}

    def vertices_of(self, term):
        return union(self.ends[b.bit_length()-1] for b in bits(term))

    def tree(self, terms, core=0):
        # This tree is fixed before the restriction.
        if not terms or any(self.vertices_of(t) == core for t in terms):
            return core, (), ()
        used, petals = 0, []
        for t in terms:
            p = self.vertices_of(t) & ~core
            if not used & p:
                petals.append(p)
                used |= p
        assert all(self.vertices_of(t) & used for t in terms)
        children = []
        for a in bits(used):
            bigger = core | a
            groups = {}
            for t in terms:
                if self.vertices_of(t) & a:
                    groups.setdefault(t & self.internal[bigger], []).append(t)
            assert len(groups) <= 2**core.bit_count()
            children.extend(self.tree(group, bigger) for group in groups.values())
        return core, petals, children

    def reached(self, tree, live):
        core, petals, children = tree
        yield core
        if all(p & live for p in petals):
            for child in children:
                yield from self.reached(child, live)

    def check(self, terms, tree, live):
        reached = list(self.reached(tree, live))
        width = max((self.vertices_of(t).bit_count() for t in terms), default=0)
        images = minimal({t & self.internal[live] for t in terms})
        assert all(any(t & self.internal[s] == t for s in reached) for t in images)
        support = union(images)
        assert support.bit_count() <= len(reached)*comb(width, 2)
        return support


def exhaustive():
    # K4 minus one edge gives all 7,581 monotone functions of five inputs.
    u = Universe(4, 5)
    tests = 0
    for terms in antichains(list(range(1 << 5))):
        tree = u.tree(terms)
        for live in subsets(u.vertices):
            support = u.check(terms, tree, live)
            free = u.internal[live]
            def answer(x):
                return any(t & (free ^ x) == 0 for t in terms)
            # Semantic relevance by direct comparison on the entire free cube.
            actual = sum(b for b in bits(free) if any(
                answer(x) != answer(x | b) for x in subsets(free ^ b)))
            assert actual == support
            tests += 1
    assert tests == 7581*16
    return tests


def larger():
    # Overlapping terms on nine vertices. Test both stages of the embedding.
    u = Universe(9)
    rng = Random(179)
    families = [tuple(bits(u.edges)),
                tuple(u.internal[sum(triple)]
                      for triple in combinations(bits(u.vertices), 3)),
                tuple(u.internal[x | 1] for x in bits(u.vertices ^ 1))]
    for _ in range(5):
        terms = set()
        for _ in range(20):
            core = sum(rng.sample(list(bits(u.vertices)), 5))
            terms.add(sum(rng.sample(list(bits(u.internal[core])), 4)))
        families.append(tuple(sorted(terms)))
    tests = 0
    for terms in families:
        zero_tree = u.tree(terms)
        for z in combinations(bits(u.vertices), 3):
            rest = u.vertices ^ sum(z)
            # CNF: incident zeros project each clause to the vertices left.
            cnf = u.check(terms, zero_tree, rest)
            # DNF: incident zeros discard any term that touches them.
            survivors = [t for t in terms if not t & ~u.internal[rest]]
            one_tree = u.tree(survivors)
            for d in combinations(bits(rest), 3):
                data = sum(d)
                high = u.internal[rest] ^ u.internal[data]
                assert high.bit_count() == comb(3, 2) + 9
                dnf = u.check(survivors, one_tree, data)
                final = minimal({t & u.internal[data] for t in terms if not t & high})
                assert not union(final) & ~cnf
                assert not dnf & ~u.internal[data]
                tests += 1
    assert tests == len(families)*comb(9, 3)*comb(6, 3)
    return tests


def offsets():
    tests = 0
    for v in range(4, 10004):
        n, N = comb(v, 2), comb(3*v, 2)
        k, K = (v+1)//2, (3*v+1)//2
        z, w = v//2, (v+1)//2
        B = comb(v, 2)+v*v
        extra = N//2-n//2-B
        assert 3*B == N and B+n <= 2*B
        assert 9*z >= 3*v and z+w == v
        assert 0 <= extra <= w*v
        assert K == v+k and v+1 < K
        assert B+extra+n//2 == N//2
        tests += 1
    return tests


if __name__ == "__main__":
    print("five-edge functions and restrictions", exhaustive())
    print("nine-vertex family and partition tests", larger())
    print("native offsets and capacities", offsets())
