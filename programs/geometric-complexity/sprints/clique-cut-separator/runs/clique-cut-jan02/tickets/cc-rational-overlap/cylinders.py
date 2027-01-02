"""Mask-identity, proper-pattern and size checks on the layout with R markers."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb


def add(target, source, amount=1):
    for key, value in source.items():
        target[key] += amount*value


def readings(law):
    pairs = defaultdict(int)
    for A, w in law.items():
        for e in combinations(sorted(A), 2):
            pairs[e] += w
    return {e: v for e, v in pairs.items() if v}


def cube(D, before, after):
    """Positive on empty and double swaps. Pair and total readings vanish."""
    assert len(set(before+after)) == 6 and D.issuperset(before) and D.isdisjoint(after)
    atoms = {}
    for bits in product((0, 1), repeat=3):
        T = D
        for i, bit in enumerate(bits):
            if bit:
                T = (T-{before[i]}) | {after[i]}
        atoms[T] = (-1)**sum(bits)
    assert not readings(atoms) and not sum(atoms.values())
    return atoms


class Layout:
    def __init__(self, r):
        self.r = r
        self.all = frozenset(range(3*r))
        self.D = frozenset(range(r))
        self.fill = frozenset(range(2*r-2*((r-2)//2)))
        self.mark = frozenset(range(2*r, 3*r))
        self.lit = self.all-self.fill-self.mark
        self.opp = dict(zip(sorted(self.lit), [x for a in range(min(self.lit), 2*r, 2)
                                               for x in (a+1, a)]))
        self.cuts = [self.mark | frozenset(a+b for a, b in zip(sorted(self.lit)[::2], bits))
                     for bits in product((0, 1), repeat=len(self.lit)//2)]
        self.tight = {frozenset(A) for A in combinations(sorted(self.all), r)
                      if all(1 <= len(set(A) & S) <= 2 for S in self.cuts)}

    def negative(self, A):
        """Replace minus a nearby atom. Negative charges are tight or at D."""
        a, b = sorted(self.mark)[:2]
        out = defaultdict(int)
        literals = sorted(A & self.lit)
        if A == self.D or A in self.tight:
            out[A] = -1
        elif not literals:
            # A -> B moves one of its outside fillers home.
            f = min(A-self.D)
            g = min(self.D-A)
            h, j = sorted(A-{f})[:2]
            B = (A-{f}) | {g}
            # -A ≡ -B plus the other six entries of this cube.
            out[A] = -1
            add(out, cube(A, [f, h, j], [g, a, b]))
            assert out.pop(B) == -1
            add(out, self.negative(B))
        elif len(literals) == 1:
            x = literals[0]
            f = min(self.D-A)
            B = (A-{x}) | {f}
            h, j = sorted(B-{f})[:2]
            out[A] = -1
            add(out, cube(B, [f, h, j], [x, a, b]), -1)
            assert out.pop(B) == -1
            add(out, self.negative(B))
        else:
            x, y = literals
            z = self.opp[x]
            assert z != y
            f, g = sorted(self.D-A)
            h = min(self.D-{f, g})
            out[A] = -1
            add(out, cube(self.D, [f, g, h], [x, y, z]))
            for u, l in zip((f, g, h), (x, y, z)):
                B = self.D-{u} | {l}
                assert out.pop(B) == -1
                add(out, self.negative(B))
        assert all(w >= 0 or T in self.tight or T == self.D for T, w in out.items())
        assert sum(map(abs, out.values())) <= 70
        return out

    def shell(self, j):
        return [self.D-set(f) | set(t) for f in combinations(sorted(self.D), j)
                for t in combinations(sorted(self.all-self.D), j)]

    def check(self):
        r = self.r
        N = comb(3*r, r)
        H = r**10
        pad = 10*r*r
        law = defaultdict(Q)
        for A in self.tight:
            law[A] = H
        base = readings(law)
        total = H*len(self.tight)
        # A nontrivial row-zero trade within two swaps. The designated reading
        # is -1 or 0 according to the literal value.
        f, g = sorted(self.D)[:2]
        x, a = min(self.lit), min(self.mark)
        change = {self.D: -1, self.D-{f} | {x}: 1, self.D-{g} | {a}: 1,
                  self.D-{f, g} | {x, a}: -1}
        delta = readings(change)
        assert len(delta) == 4 and all(sum(w for e, w in delta.items() if i in e) == 0
                                       for i in self.all)
        m = Q(2*r, 3)
        c = Q(comb(2*r, 2)*comb(r, 2), comb(3*r, 2))
        counter = 0
        for j, u in enumerate((1-m+c, m-2*c, c)):
            shell = self.shell(j)
            for A in shell:
                value = change.get(A, 0)-u/len(shell)
                assert pad+value >= 0
                law[A] += pad+value
                repl = self.negative(A)
                assert readings(repl) == readings({A: -1}) and sum(repl.values()) == -1
                add(law, repl, pad)
                counter += 1
        assert sum(law.values())+1 == total
        assert law[self.D] < 0 and min(w for T, w in law.items() if T != self.D) >= 0
        assert min(law[T] for T in self.tight) > -law[self.D]
        pairs = readings(law)
        for e in combinations(range(3*r), 2):
            assert pairs.get(e, 0)+Q(comb(r, 2), comb(3*r, 2)) == base[e]+delta.get(e, 0)
        for S in self.cuts:
            # The reserve of mass one is uniform on all masks.
            loss = sum(Q(w)*(len(A & S)-1)*(len(A & S)-2)/2 for A, w in law.items())
            loss += 1-Q(len(S), 3)+Q(comb(len(S), 2)*comb(r, 2), comb(3*r, 2))
            assert loss == -int(x in S)
        tests = 0
        for j in range(r):
            for U in combinations(range(3*r), j):
                # Only the pattern matching D can have a negative summand.
                A = (self.D-{min(self.D-set(U))}) | {min(self.mark-set(U))}
                assert (set(U) & A) == (set(U) & self.D)
                assert law[A]+law[self.D] > 0
                tests += 2**j
        print("R, tight, negative templates, proper patterns", r, len(self.tight),
              counter, tests)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    for r in (4, 5, 6):
        Layout(r).check()
