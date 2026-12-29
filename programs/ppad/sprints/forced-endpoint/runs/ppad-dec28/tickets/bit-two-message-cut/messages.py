"""Finite checks of the two game arguments and adaptive upper bounds."""
from itertools import combinations, product


def projection(C, mask):
    if not mask:
        return list(C)[:1]
    groups = {}
    for w in C:
        groups.setdefault(w[0], []).append(w[1:])
    trees = [projection(t, mask[1:]) for t in groups.values()]
    if mask[0]:
        if sum(bool(t) for t in trees) < 3:
            return []
        return [(letter,)+suffix
                for letter, t in zip(groups,trees) for suffix in t]
    return max(trees, key=len, default=[])


def compare(u, v):
    return tuple(a == b for a, b in zip(u,v,strict=True))


def ternary():
    domain = list(product(range(4), repeat=2))
    cases = witnesses = 0
    for length in range(1, len(domain)+1):
        for C in combinations(domain,length):
            charge = 0
            for mask in product((False,True),repeat=2):
                tree = projection(C,mask)
                d = sum(mask)
                charge += (2**(2-d))*len(tree)
                for y,z in combinations(tree,2):
                    k = next(i for i in range(d) if y[i] != z[i])
                    left = (True,)*(k+1)+(False,)*(d-k-1)
                    right = (True,)*k+(False,)*(d-k)
                    assert any(compare(w,y) == left and compare(w,z) == right
                               for w in tree)
                    witnesses += 1
            assert charge >= length
            cases += 1
    return cases,witnesses


def order_reply():
    # Sentinel 3 is excluded only on the first side. Repeated orders are
    # allowed. All equality patterns, including unpromised ones, are checked.
    cases = 0
    for labels in product(range(2),repeat=3):
        order = sorted(range(3),key=labels.__getitem__)
        back = [order.index(i) for i in range(3)]
        for X,Y in product(product(range(3),repeat=3),product(range(4),repeat=3)):
            for a in range(7):
                sender = sum(x << (2*i) for i,x in enumerate(X))
                summary = sender % (1 << a)
                other = sum(Y[j] << (2*i) for i,j in enumerate(back))
                supplied = (summary ^ other) % (1 << a)
                flags = [(supplied >> (2*i)) % 4 == 0 for i in range(3)]
                remaining = other >> a
                diff = ((sender >> a) ^ remaining) << a
                answers = tuple(flags[i] and (diff >> (2*i)) % 4 == 0 for i in order)
                assert answers == compare([X[i] for i in order],Y)
                cases += 1
    return cases


def linear(bits):
    """Nested 32-fold code at dimensions 1,2,4 only."""
    if len(bits) == 1:
        return bits*32
    h = len(bits)//2
    sub = linear(bits[h:])*2
    return tuple(r ^ (bits[0] & (i//(32*h))) ^ (sum(
                     x*((i >> (h-1+j)) & 1) for j,x in enumerate(bits[:h])) % 2)
                 for i,r in enumerate(sub))


def forest(n, equations):
    root = list(range(n))
    label = [0]*n
    edges = []
    for u,v,b in equations:
        adjust = label[u]^label[v]^b
        r, s = root[u], root[v]
        if r == s:
            if adjust:
                return None
        else:
            edges.append((u,v,b))
            for i in range(n):
                if root[i] == s:
                    root[i] = r
                    label[i] ^= adjust
    assert len(edges) < n
    return edges


def coded():
    for k in (1,2,4):
        for w in product(range(2),repeat=k):
            if any(w):
                assert sum(linear(w)) >= 8*k
    count = bad = 0
    for e in range(1,5):
        h = 1 << (e-1).bit_length()
        for prefix in product(range(2), repeat=4-h):
            known = linear(prefix+(0,)*h)
            # Forest, cycle, and a collapse to a self-pair.
            choices = list(combinations((0,1,2,32,33,66),2))
            for queries in combinations(choices,3):
                eqs = [(i%(32*h), j%(32*h), known[i]^known[j])
                       for i,j in queries]
                reply = forest(32*h,eqs)
                bad += reply is None
                for suffix in product(range(2),repeat=h):
                    original = linear(prefix+suffix)
                    residual = linear(suffix)
                    assert tuple(a ^ b for a,b in zip(known,residual*(4//h))) == original
                    want = all(original[i] == original[j] for i,j in queries)
                    got = reply is not None and all(
                        residual[i]^residual[j] == b for i,j,b in reply)
                    assert want == got
                    count += 1
    return count,bad


if __name__ == "__main__":
    print("classes, separated leaf pairs", ternary())
    print("order reply all budgets", order_reply())
    print("coded replies, infeasible forests", coded())
