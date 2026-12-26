"""Check the four-occurrence transformation on local and assembled formulas."""

from collections import Counter
from itertools import combinations, product
from random import Random

from split import Pool, bits, check_one, cut_chain, evaluate, expand, lift, needs, occurrence, split


def implication(u, v, pool):
    # Berman, Karpinski and Scott §2.1 in violation polarity.
    t, a, b, c, d = pool.fresh(5)
    return ((u, -v, t),
            (-t, -a, b), (-a, -b, c), (-b, -c, d), (-b, -c, -d),
            (-t, a, d), (-t, a, -d))


def realize_edge(group):
    """Represent u(1-v) with a source index and any necessary extra literals."""
    u, nv, t = group[0]
    _, na, b = group[1]
    _, _, c = group[2]
    _, _, d = group[3]
    yield 0, (u, nv, t)
    for word in bits(4):
        tests = (u, nv, -t) + tuple(needs(i, z) for i, z in zip((-na, b, c, d), word))
        j = next(j for j in range(1, 7) if set(group[j]) <= set(tests))
        yield j, tests


def patch(x, pool):
    a, b, c, d, e = pool.fresh(5)
    yield -x, -a, -b
    for omitted in product((a, b), (c, d, e)):
        yield tuple(-v for v in (a, b, c, d, e) if v not in omitted)


def discrepancy(triangle, first):
    """One ray of the triangle minus its cyclic successor."""
    u, v = triangle[first][0][0], triangle[(first+1) % 3][0][0]
    for i, extra, sign in ((first, (), 1), ((first+1) % 3, (-u,), -1),
                           ((first+2) % 3, (v,), -1)):
        for j, test in realize_edge(triangle[i]):
            yield triangle[i][j], test+extra, sign


def gadgets():
    pool = Pool(3)
    tri = tuple(implication(i, j, pool) for i, j in ((1, 2), (2, 3), (3, 1)))
    for group in tri:
        edge = list(realize_edge(group))
        assert all(set(group[j]) <= set(test) for j, test in edge)
        u, nv, t = group[0]
        assert t > 0
        for a in bits(7):
            x = dict(zip((u, -nv, *range(t, t+5)), a))
            assert sum(evaluate(v, x) for _, v in edge) == (x[u] and not x[-nv])
    for k in range(3):
        corr = list(discrepancy(tri, k))
        assert all(set(c) <= set(v) and len(v) <= 8 for c, v, _ in corr)
        assert expand([(v, w) for _, v, w in corr]) == {
            frozenset({1+k}): 1, frozenset({1+(k+1) % 3}): -1}
    assert pool.last == 18
    # Check every assignment of the entire triangle, including all enforcers.
    allowed = set()
    for x in bits(18):
        if not any(evaluate(c, (0,)+x) for group in tri for c in group):
            allowed.add(x[:3])
    assert allowed == {(0, 0, 0), (1, 1, 1)}
    p = list(patch(1, Pool(1)))
    assert occurrence(p) == Counter({1: 1, 2: 4, 3: 4, 4: 4, 5: 4, 6: 4})
    assert all(not evaluate(c, (0, value, 1, 1, 1, 1, 1)) for c in p for value in (0, 1))
    print("edge assignments, triangle assignments, allowed triples", 3*128, 2**18, len(allowed))


class Regular:
    def __init__(self, raw, raw_variables):
        self.pool = Pool(2*raw_variables)
        self.inputs = 2*raw_variables
        self.triangles = {i: [] for i in range(1, self.inputs+1)}
        self.origin = {i: i for i in self.triangles}
        self.incidence = {}
        self.clauses = []
        self.base = []
        self.blocks = []
        for u, w in raw:
            for word in lift(u):
                block = split(word, self.pool)
                for z in block.aux:
                    self.origin[z] = z
                self.base.extend(block.sources)
                if len(word) == 2:
                    for v in block.sources:
                        new = self.place(v)
                        self.blocks.append((v, new, (new,), w))
                else:
                    copies = self.place(word)
                    mapping = dict(zip(word, copies))
                    def translated(v):
                        return tuple(mapping.get(j, j) for j in v)
                    self.clauses.extend(translated(v) for v in block.sources)
                    self.blocks.append((word, copies, tuple(map(translated, block.proof)), w))
        # Keep a representative as the first relay. Only parity coordinates
        # are copied. All other names left out of origin are fixed to true.
        for seq in self.triangles.values():
            for tri in seq:
                for group in tri:
                    self.clauses.extend(group)
        used = occurrence(self.clauses)
        assert max(used.values()) == 4
        for i, freq in used.items():
            for _ in range(4-freq):
                self.clauses.extend(patch(i, self.pool))
        assert set(occurrence(self.clauses).values()) == {4}
        assert len(self.clauses)*3 == self.pool.last*4
        assert all(len(c) == 3 and len(set(map(abs, c))) == 3 for c in self.clauses)
        assert len(set(map(frozenset, self.clauses))) == len(self.clauses)

    def place(self, word):
        inside = []
        for lit in word:
            i = abs(lit)
            if i > self.inputs:
                inside.append(lit)
                continue
            path = self.triangles[i]
            root = path[-1][-1][0][0] if path else i
            leaf, nxt = self.pool.fresh(2)
            self.origin[leaf] = self.origin[nxt] = i
            self.incidence[leaf] = len(path)
            path.append(tuple(implication(a, b, self.pool)
                              for a, b in ((root, leaf), (leaf, nxt), (nxt, root))))
            inside.append(needs(leaf, lit > 0))
        result = tuple(inside)
        if len(word) == 3:
            self.clauses.append(result)
        return result

    def pushed(self):
        # Restriction, keeping all copies equal and every fresh filler true.
        for c in self.clauses:
            u = set()
            for lit in c:
                if abs(lit) not in self.origin:
                    if lit < 0:
                        break
                    continue
                x = needs(self.origin[abs(lit)], lit > 0)
                if -x in u:
                    break
                u.add(x)
            else:
                yield frozenset(u)

    def proof(self):
        for old, new, splits, weight in self.blocks:
            for test in splits:
                yield test, weight
            terms = list(old)
            for j, bit in enumerate(new):
                original = abs(old[j])
                if original > self.inputs:
                    continue
                sign = weight if bit > 0 else -weight
                rest = tuple(terms[:j]+terms[j+1:])
                path = self.triangles[original]
                idx = self.incidence[abs(bit)]
                for pos in range(idx+1):
                    last = pos == idx
                    for _, test, c in discrepancy(path[pos], 0 if last else 2):
                        yield test+rest, c*sign*(1 if last else -1)
                terms[j] = bit
            assert tuple(terms) == new


def verify_assembly(raw, nv, full):
    reg = Regular(raw, nv)
    assert Counter(reg.pushed()) == Counter(map(frozenset, reg.base))
    # The multiplier identities telescope on actual copies at each source.
    rng = Random(929)
    for _ in range(4):
        values = [rng.getrandbits(1) for _ in range(reg.pool.last+1)]
        total = 0
        for old, new, parts, c in reg.blocks:
            total += c*sum(evaluate(test, values) for test in parts)
            terms = list(old)
            for j, bit in enumerate(new):
                if bit == old[j]:
                    continue
                rest = terms[:j]+terms[j+1:]
                sign = 1 if bit > 0 else -1
                idx = reg.incidence[abs(bit)]
                path = reg.triangles[abs(old[j])]
                price = 0
                for pos in range(idx+1):
                    root = path[pos][0][0][0]
                    dest = path[pos][1 if pos == idx else 2][0][0]
                    price += values[root]-values[dest]
                total += c*sign*price*evaluate(rest, values)
                terms[j] = bit
        assert total == 1
    print("regular variables, clauses, maximum original occurrence",
          reg.pool.last, len(reg.clauses), max(map(len, reg.triangles.values())))
    if full:
        sources = set(map(frozenset, reg.clauses))
        terms = list(reg.proof())
        assert all(3 <= len(u) <= 15 and len(set(map(abs, u))) == len(u) for u, c in terms)
        # A first-zero term can have its source anywhere in the term.
        for u, _ in terms:
            assert any(frozenset(c) in sources for c in combinations(u, 3))
        check_one(terms)
        print("full regular expansion terms", len(terms))


if __name__ == "__main__":
    gadgets()
    small = [((needs(1, a), needs(2, b)), 2) for a, b in bits(2)] + [((1,), -1), ((-1,), -1)]
    verify_assembly(small, 2, True)
    verify_assembly(*cut_chain(1), False)
