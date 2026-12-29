"""Affine maps, transposed scores and exposing penalties for the ordered host.

A Face(n, I) keeps all pairs on the mixed face, including the two endpoints.
Face(n, I, D) keeps only D among bit-to-matching pairs and no bit-bit pairs.
Positions are one-based, D consists of (bit row, matching row) tuples.
No optimization routine is needed.
"""
from collections import Counter
from itertools import combinations
from host import edge, generate, labels, prefix, row


def a(i, j):
    return 'a', i, j


def z(u, v):
    return ('z', *edge(u, v))


def reciprocal(i, j):
    return z(a(i, j), a(j, i))


def binary_reading(h, singles):
    return {**singles, **{z(p[0], p[-1]): singles[p[0]] * singles[p[-1]]
                          for p in h['products']}}


def switch(values, *, to_xor):
    """Normalized product to XOR or back, on binary readings."""
    out = values.copy()
    for key, value in values.items():
        if key[0] == 'z':
            _, u, v = key
            s = values[u] + values[v]
            out[key] = s - 2*value if to_xor else (s - value)//2
    return out


def switch_score(weights, *, to_xor):
    """Return (multiplier, new weights). Multiply any old threshold as well."""
    factor = 2 if to_xor else 1
    out = Counter()
    for key, value in weights.items():
        if key[0] == 'z':
            _, u, v = key
            out[u] += value
            out[v] += value
            out[key] -= value if to_xor else 2*value
        else:
            out[key] += factor*value
    return factor, out


def penalty(n, I):
    """Return an affine constant and linear coefficients, to be minimized."""
    c = Counter()
    for i in labels(n):
        last = None
        if i not in I:
            c[prefix(i, 0)] += 1
            c[prefix(i, n-1)] -= 1
        for t, bit in enumerate(row(n, i), 1):
            before, after = prefix(i, t-1), prefix(i, t)
            if i in I:
                c[before] += 1
                if t == n-1:
                    c[after] += 1
                if last is not None:
                    c[last] += 1
                    c[bit] += 1
                    c[z(last, bit)] -= 2
            else:
                c[after] += 1
                c[before] += 1
                c[bit] += 1
                c[z(before, after)] -= 2
                c[z(before, bit)] += 2
                c[z(bit, after)] -= 2
                j = bit[2]
                if j > i and j not in I:
                    c[bit] += 1
                    c[a(j, i)] += 1
                    c[reciprocal(i, j)] -= 2
            last = bit
    return n - len(I), c


class Face:
    """Signed directions are allowed. The same straight-line map handles all."""

    def __init__(self, n, I, D=None):
        self.n = n
        self.h = generate(n)
        self.I = sorted(set(I))
        is_bit = set(self.I)
        if not is_bit <= set(labels(n)):
            raise ValueError("unknown row")
        self.J = [j for j in labels(n) if j not in is_bit]
        cross = {(i, j) for i in self.I for j in self.J}
        self.D = cross if D is None else set(D)
        if not self.D <= cross:
            raise ValueError("unknown port")
        self.C = list(combinations(self.I, 2)) if D is None else []
        # Selectors from the retained vector to a reduced description.
        take = {('x', i): row(n, i)[0] for i in self.I}
        take.update({('e', j, k): a(j, k) for j, k in combinations(self.J, 2)})
        take.update({('y', j, i): a(j, i) for j in self.J for i in self.I})
        take.update({('c', i, k): reciprocal(i, k) for i, k in self.C})
        take.update({('w', i, j): reciprocal(i, j) for i, j in sorted(self.D)})
        self.take = take
        # Linear inverse. The RHS is always zero, a copy or a binary sum.
        rules = {}
        for i in labels(n):
            rules[prefix(i, 0)] = ()
            prev = None
            for t, bit in enumerate(row(n, i), 1):
                j = bit[2]
                left, right = prefix(i, t-1), prefix(i, t)
                if i in is_bit:
                    rules[bit] = (('x', i),)
                    rules[right] = ()
                else:
                    name = ('y', i, j) if j in is_bit else ('e', *sorted((i, j)))
                    rules[bit] = (name,)
                    rules[right] = (left, bit)
                rules[z(left, bit)] = ()
                rules[z(left, right)] = () if i in is_bit else (left,)
                rules[z(bit, right)] = () if i in is_bit else (bit,)
                if prev is not None:
                    rules[z(prev, bit)] = (bit,) if i in is_bit else ()
                prev = bit
        for i, j in combinations(self.J, 2):
            rules[reciprocal(i, j)] = (('e', i, j),)
        for i, k in self.C:
            rules[reciprocal(i, k)] = (('c', i, k),)
        for i, j in sorted(self.D):
            rules[reciprocal(i, j)] = (('w', i, j),)
        self.rules = rules
        ordered = self.h['bits'] + [z(p[0], p[-1]) for p in self.h['products']]
        self.keep = [name for name in ordered if name in rules]
        assert len(self.keep) == len(rules) and set(take.values()) <= rules.keys()
        self.constant, self.energy = penalty(n, is_bit)
        assert self.energy.keys() <= rules.keys()

    def project(self, full):
        return {k: full[k] for k in self.keep}

    def reduce(self, displayed):
        return {k: displayed[v] for k, v in self.take.items()}

    def expand(self, reduced):
        values = reduced.copy()
        for name, rhs in self.rules.items():
            values[name] = sum(values[v] for v in rhs)
        return self.project(values)

    def reduce_score(self, displayed):
        # Reverse the same additions and copies. No dense prefix matrix.
        assert displayed.keys() <= self.rules.keys()
        coeff = Counter(displayed)
        for name, rhs in reversed(self.rules.items()):
            for v in rhs:
                coeff[v] += coeff[name]
        return {k: coeff[k] for k in self.take}

    def expand_score(self, reduced):
        return {self.take[k]: v for k, v in reduced.items()}

    def expose_then_score(self, displayed, threshold):
        """One integer direction and threshold on the whole product hull."""
        assert displayed.keys() <= self.rules.keys()
        scale = 1 + sum(map(abs, displayed.values()))
        score = Counter(displayed)
        for k, v in self.energy.items():
            score[k] -= scale*v
        return score, threshold + scale*self.constant
