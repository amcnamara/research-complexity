"""Exact controls for the cut chain, input copying and randomized clause splits.

A signed integer in a cube is the required true (positive) or false (negative)
bit. These are violation patterns, so the corresponding clauses are negated.
"""
from collections import Counter
from dataclasses import dataclass
from itertools import product
from random import Random


def bits(k):
    return product(range(2), repeat=k)


def needs(i, b):
    return i if b else -i


def evaluate(cube, x):
    return all(x[abs(i)] == (i > 0) for i in cube)


def consistent(cube):
    return not any(-i in cube for i in cube)


def expand(terms):
    """Collect ordinary multilinear coefficients by literal expansion."""
    out = Counter()
    for cube, w in terms:
        assert len({abs(i) for i in cube}) == len(cube)
        positives = frozenset(i for i in cube if i > 0)
        row = {positives: w}
        for i in cube:
            if i < 0:
                row.update({u | {-i}: -a for u, a in row.items()})
        out.update(row)
    return {u: w for u, w in out.items() if w}


def check_one(terms):
    assert expand(terms) == {frozenset(): 1}


def occurrence(cubes):
    return Counter(abs(i) for c in cubes for i in c)


class Pool:
    def __init__(self, start=0):
        self.last = start

    def fresh(self, k=1):
        self.last += k
        return tuple(range(self.last-k+1, self.last+1))


def cut_chain(n):
    """Generate every local pattern of the shorter chain, including the ends."""
    pool = Pool()
    terms = []

    def add(vals, word, weight):
        u = []
        for i, b in zip(vals, word, strict=True):
            if type(i) is bool:
                if i != bool(b):
                    return
            else:
                u.append(needs(i, b))
        if consistent(u):
            terms.append((tuple(dict.fromkeys(u)), weight))

    def link(left, right, coeff):
        def cuts(side, count, sign):
            out = []
            for entry in side:
                row = (entry,) + pool.fresh(count-1) + (False,)
                for i in range(count):
                    add(row[i:i+2], (0, 1), sign*coeff)
                out.append(row)
            return out
        L = cuts(left, len(right), -1)
        R = cuts(right, len(left), 1)
        for i, p in enumerate(L):
            for j, v in enumerate(R):
                for a, b, c, d in bits(4):
                    diff = (a > b) - (c > d)
                    if diff:
                        add(p[j:j+2]+v[i:i+2], (a, b, c, d), coeff*diff)

    previous = (True,)*(n+1)
    for t in range(n):
        layer = pool.fresh(2*n)
        link(previous+(True,)*n, layer+layer, 2**t)
        previous = layer
    link(previous, (True,)*n, 2**n)
    assert all(1 <= len(u) <= 4 for u, _ in terms)
    assert max(occurrence(u for u, _ in terms).values()) <= 21
    check_one(terms)
    return terms, pool.last


def copy_before(terms):
    """Raw copies with path equalities. Check the telescoped identity."""
    pool = Pool()
    copies = {}
    bare = []
    proof = []
    correction = []
    for u, w in terms:
        new = []
        for i in u:
            j, = pool.fresh()
            copies.setdefault(abs(i), []).append(j)
            new.append(needs(j, i > 0))
        new = tuple(new)
        bare.append(new)
        proof.append((new, w))
        correction.append((u, new, w))
    for row in copies.values():
        for a, b in zip(row, row[1:]):
            bare.extend(((a, -b), (-a, b)))
    assert max(occurrence(bare).values()) <= 5
    for u, new, w in correction:
        test = [needs(copies[abs(i)][0], i > 0) for i in u]
        for k, i in enumerate(u):
            row = copies[abs(i)]
            if row[0] == abs(new[k]):
                continue
            rest = tuple(test[:k]+test[k+1:])
            for a, b in zip(row, row[1:]):
                sign = w if i > 0 else -w
                proof.append(((a, -b)+rest, sign))
                proof.append(((-a, b)+rest, -sign))
                if b == abs(new[k]):
                    break
            test[k] = new[k]
    check_one(proof)
    return bare, proof


def lift(u):
    for word in bits(len(u)):
        out = []
        for i, b in zip(u, word):
            j = 2*abs(i)
            out.extend((needs(j-1, b), needs(j, b ^ (i > 0))))
        yield tuple(out)


def groups(word):
    return [word[:2]] + [(i,) for i in word[2:-2]] + [word[-2:]]


@dataclass(frozen=True)
class Split:
    word: tuple
    aux: tuple
    sources: tuple
    proof: tuple


def split(word, pool):
    if len(word) == 2:
        z, = pool.fresh()
        clauses = (word+(z,), word+(-z,))
        return Split(word, (z,), clauses, clauses)
    blocks = groups(word)
    z = pool.fresh(len(blocks)-1)
    sources, proof = [], []
    for i, group in enumerate(blocks):
        arrive = (z[i-1],) if i else ()
        leave = (-z[i],) if i < len(z) else ()
        sources.append(arrive+group+leave)
        # First fall. It is unique even on nonmonotone auxiliaries.
        proof.append(word+z[:i]+leave)
    return Split(word, z, tuple(sources), tuple(proof))


def complete(block, x, backwards):
    if len(block.word) == 2:
        return (int(backwards),)
    choices = [i for i, group in enumerate(groups(block.word))
               if not evaluate(group, x)]
    step = choices[-1 if backwards else 0] if choices else 0
    return tuple(int(i < step) for i in range(len(block.aux)))


def local_checks(r):
    """The all-zero word represents all polarities by coordinate flips."""
    width = 2*r
    block = split(tuple(-i for i in range(1, width+1)), Pool(width))
    assert all(len(set(map(abs, c))) == 3 for c in block.sources)
    assert all(set(c) <= set(u) for c, u in zip(block.sources, block.proof))
    assert expand([(u, 1) for u in block.proof]+[(block.word, -1)]) == {}
    inputs = 0
    for a in bits(width+len(block.aux)):
        x = (0,)+a
        assert sum(evaluate(u, x) for u in block.proof) == evaluate(block.word, x)
        inputs += 1

    hits = Counter()
    draws = 0
    for masks in product(range(4), repeat=r):
        for backwards in (False, True):
            draws += 1
            assignments = []
            for raw in bits(r):
                x = [0]
                for i, mask in enumerate(masks):
                    pin = mask//2
                    pair = [pin, raw[i] ^ pin]
                    x.extend(pair[::(-1 if mask % 2 else 1)])
                x.extend(complete(block, x, backwards))
                assert sum(evaluate(c, x) for c in block.sources) == evaluate(block.word, x)
                assert not evaluate(block.word, x) or not any(raw)
                assignments.append(x)
            for j in range(1, len(assignments[0])):
                values = {x[j] for x in assignments}
                if len(values) == 1:
                    hits[j, values.pop()] += 1
    for j in range(1, width+len(block.aux)+1):
        for b in range(2):
            assert 4*hits[j, b] >= draws
    print("width, assignments, restrictions, minimum constant count",
          width, inputs, draws, min(hits.values()))


def build(n):
    raw, count = cut_chain(n)
    pool = Pool(2*count)
    sources, proof = [], []
    for u, w in raw:
        for word in lift(u):
            block = split(word, pool)
            start = len(sources)
            sources.extend(block.sources)
            for j, v in enumerate(block.proof):
                assert set(sources[start+j]) <= set(v)
                proof.append((start+j, v, w))
    assert all(len(set(map(abs, c))) == 3 for c in sources)
    assert max(occurrence(sources).values()) <= 336
    assert max(len(v) for _, v, _ in proof) <= 13
    return sources, proof, pool.last


def whole():
    for n in (1, 2, 3):
        raw, _ = cut_chain(n)
        bare, copied = copy_before(raw)
        assert all(len(c) <= 5 for c, _ in copied)
        print("raw n, clauses, copied clauses, copied terms",
              n, len(raw), len(bare), len(copied))
        c, proof, size = build(n)
        if n == 1:
            check_one((u, w) for _, u, w in proof)
        rng = Random(100+n)
        for _ in range(12):
            x = [rng.getrandbits(1) for _ in range(size+1)]
            assert sum(w for _, u, w in proof if evaluate(u, x)) == 1
        print("split n, variables, clauses, occurrence, terms",
              n, size, len(c), max(occurrence(c).values()), len(proof))


if __name__ == "__main__":
    for r in range(1, 5):
        local_checks(r)
    whole()
