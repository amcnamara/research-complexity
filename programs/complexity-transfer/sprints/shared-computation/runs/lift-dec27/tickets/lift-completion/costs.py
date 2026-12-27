"""Exhaustive mask and proof checks on the three circuits in replay.py."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb
from replay import N, GATES, star, values, circuit, systems


def proofs(v, root, target):
    """Visit a shared gate once and retain the choices on the selected side."""
    def walk(reached, children, ambiguous):
        if not reached:
            yield children, ambiguous
            return
        g = max(reached)
        assert v[g] == target
        if g < 2 * N:
            choices = [()]
        else:
            op, a, b = GATES[g]
            if (op == "and") == target:
                choices = [(a, b)]
            else:
                choices = [(i,) for i in (a, b) if v[i] == target]
        for use in choices:
            yield from walk((reached - {g}) | set(use), {**children, g: use},
                            ambiguous + (len(choices) > 1))
    return tuple(walk({root}, {}, 0))


def reachable(proof, root, negative):
    """All opposite terminals reachable through one common path."""
    seen = {root}
    for g, children in proof.items():
        if g in seen:
            assert not negative[g]
            seen.update(i for i in children if not negative[i])
    return {g // 2 for g in seen if g < 2 * N}


def mask_tests(root, rows, cols, k):
    pp = [p for x in rows for p, _ in proofs(values(x), root, True)]
    tested = 0
    for y in cols:
        v = values(y)
        if v[root]:
            continue
        known = {i for i in range(N) if y[i] != 0}
        m = len(known)
        neg = proofs(v, root, False)
        cert = [(frozenset(g // 2 for g in p if g < 2*N), u) for p, u in neg]
        assert all(len(d) >= k + 1 for d, _ in cert)
        assert sum(Fraction(1, 2**u) for _, u in cert) == 1
        for p in pp:
            sites = reachable(p, root, v)
            assert all(sites & d for d, _ in cert)
            assert values(star(y, sites))[root]
        for b in range(m + 1):
            survive = Counter()
            for j in combinations(known, b):
                active = [u for d, u in cert if d.isdisjoint(j)]
                assert bool(active) != values(star(y, j))[root]
                if active:
                    survive[min(active)] += 1
                tested += 1
            bound = comb(m - k - 1, b)
            assert sum(survive.values()) <= len({d for d, _ in cert}) * bound
            for u in survive:
                assert sum(z for i, z in survive.items() if i <= u) <= 2**u * bound
    return tested


def compression(root):
    """Build the public graph with unary chains replaced by two source formulas."""
    used = {root}
    uses = Counter()
    for g in reversed(range(2*N, root + 1)):
        if g in used:
            for c in GATES[g][1:]:
                uses[c] += 1
                used.add(c)
    excess = sum(a - 1 for i, a in uses.items() if i >= 2*N)
    roots = {i for i, a in uses.items() if i >= 2*N and a >= 2} | {root}
    public = []
    refs = {}
    def make(*label):
        public.append(label)
        return len(public) - 1

    def has_reference(i, entry):
        if i in roots and i != entry:
            return True
        return i >= 2*N and any(has_reference(c, entry) for c in GATES[i][1:])

    def compress(i, entry):
        if not has_reference(i, entry):
            return make("local", i, None, None)
        start = i
        while i == entry or i not in roots:
            op, u, v = GATES[i]
            a, b = has_reference(u, entry), has_reference(v, entry)
            assert a or b
            if a and b:
                lower = make(op, compress(u, entry), compress(v, entry))
                break
            i = u if a else v
        else:
            lower = refs[i]
        if start == i:
            return lower
        low = make("local", start, i, False)
        high = make("local", start, i, True)
        return make("or", low, make("and", lower, high))

    for entry in sorted(roots):
        refs[entry] = compress(entry, entry)
    assert len(public) <= 20 * excess + 1

    def evaluate(y):
        def local(i, hole, bit):
            if i == hole:
                return bit
            if i < 2*N:
                sign, site = GATES[i]
                return y[site] in (sign, 0)
            op, u, v = GATES[i]
            a, b = local(u, hole, bit), local(v, hole, bit)
            return a and b if op == "and" else a or b
        bits = []
        for op, *args in public:
            if op == "local":
                val = local(*args)
            else:
                a, b = map(bits.__getitem__, args)
                val = a and b if op == "and" else a or b
            bits.append(val)
        return bits
    from itertools import product
    for y in product((-1, 0, 1), repeat=N):
        bits, val = evaluate(y), values(y)
        assert all(bits[refs[i]] == val[i] for i in roots)
    return excess, len(public)


if __name__ == "__main__":
    assert __debug__, "Run with assertions enabled"
    for kind, k in (("product", 2), ("union", 2), ("five", 4)):
        output = circuit(kind)
        checked = sum(mask_tests(output, *systems(kind, k, j), k) for j in (0, 1))
        print(kind, "additional masks", checked, "excess and public size", compression(output))
