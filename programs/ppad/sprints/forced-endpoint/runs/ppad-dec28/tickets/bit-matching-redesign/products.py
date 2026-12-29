"""Synthetic finite checks of the signed graph and both matching rules."""
from itertools import product, combinations_with_replacement

POS = (0, 1, 2)
NEG = (3, 4)
DIGITS = POS + NEG
STAR = 3


def positive(word):
    return sum(a in NEG for a in word) % 2 == 0


def step(word, pairs):
    for j, (d, local) in enumerate(zip(word, pairs)):
        for a, b in local:
            if d in (a, b):
                return word[:j] + (b if d == a else a,) + word[j+1:]
    return None


def rules(state):
    variable, redesign = [], []
    for e in state:
        edges = [(e, 3 + e % 2)] if e != STAR else []
        variable.append(edges)
        used = set(x for pair in edges for x in pair)
        plus = [x for x in POS if x not in used]
        minus = [x for x in NEG if x not in used]
        redesign.append(list(zip(plus[1:], minus, strict=True)))
    return variable, redesign


def check_graph(state, colour):
    r = len(state)
    words = list(product(DIGITS, repeat=r))
    base = [[(1, 3), (2, 4)]] * r
    variable, redesigned = rules(state)
    source = (0, 0, ())
    vertices = {source}
    nxt, prv = {}, {}

    def vertex(w):
        return colour, 1, w

    def join(u, v):
        assert u not in nxt and v not in prv and u != v
        nxt[u], prv[v] = v, u
        vertices.update((u, v))

    free = set()
    for w in words:
        if positive(w):
            other = step(w, base)
            if other is None:
                assert not any(w)
            mid = (0, 2, w)
            join(source if other is None else vertex(other), mid)
            join(mid, vertex(w))
        mate = step(w, variable)
        if mate is None:
            free.add(vertex(w))
        elif positive(w):
            assert not positive(mate) and step(mate, variable) == w
            join(vertex(w), vertex(mate))

    assert source not in prv and nxt[source] in nxt and prv[nxt[source]] == source
    assert (set(nxt) ^ set(prv)) == free | {source}
    assert len(free) == 3 ** (r - state.count(STAR)) * 5 ** state.count(STAR)
    # Check both compositions on the canonical words, using self at missing ports.
    for v in vertices:
        f = nxt.get(v, v)
        g = prv.get(v, v)
        assert ((prv.get(f, f) == v) != (nxt.get(g, g) == v)) == (v in free or v == source)
    pairs = {}
    holes = []
    for v in free:
        w = v[2]
        assert (v in prv) == positive(w)
        mate = step(w, redesigned)
        if mate is None:
            holes.append(w)
        else:
            assert positive(w) != positive(mate)
            assert vertex(mate) in free
            pairs[v] = vertex(mate)
    assert all(pairs[y] == x for x, y in pairs.items())
    assert len(holes) == 1 and positive(holes[0])
    return {v[2] for v in free}, len(pairs) // 2


def check():
    num = shared = shifted = moves = 0
    for r in range(1, 5):
        family = {}
        for z in product(range(4), repeat=r):
            for b in range(2):
                family[z], used = check_graph(z, b)
                shifted += used
                num += 1
        for a, b in combinations_with_replacement(family.values(), 2):
            assert a & b
            shared += 1
        for z, free in family.items():
            for i, state in enumerate(z):
                if state != STAR:
                    upper = z[:i] + (STAR,) + z[i+1:]
                    assert free < family[upper]
                    moves += 1
    print("graphs, common-answer pairs, redesigned pairs, one-slot erasures",
          num, shared, shifted, moves)


if __name__ == "__main__":
    check()
