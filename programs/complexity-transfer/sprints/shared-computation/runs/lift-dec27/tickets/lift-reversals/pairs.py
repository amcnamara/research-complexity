"""Local finite checks of the R(N) reversal classification.
All input alphabets here are the private bit pairs on fixed small scopes.
"""
from collections import Counter
from itertools import combinations, product

C = {
    "P": ("tab", "001"),
    "Q": ("abc", "001"),
    "R": ("bcd", "001"),
    "S": ("bcd", "000"),
    "T": ("tad", "011"),
    "U": ("tad", "010"),
}


def values(scope):
    return [frozenset(i for i, e in zip(scope, v) if e)
            for v in product((0, 1), repeat=len(scope))]


def ports(scope, word):
    ones = frozenset(x for x, s in zip(scope, word) if s == "1")
    zeros = [x for x in scope if x not in ones]
    for w in product("AB", repeat=len(zeros)):
        aa = frozenset(x for x, side in zip(zeros, w) if side == "A")
        bb = frozenset(zeros) - aa
        if (ones or aa) and (ones or bb):
            yield "".join(w), (ones, aa, bb)


def miss(x, p, i):
    return not p[0] <= x or bool(p[i] & x)


def rev(x, y, p):
    return miss(x, p, 1) and miss(y, p, 2)


def failed(xy):
    return {k for k, (u, s) in C.items()
            if "".join(str(int(i in xy)) for i in u) == s}


def private():
    names = {k+s: p for k, (u, w) in C.items() for s, p in ports(u, w)}
    assert len(names) == 24
    pairs = list(product(values("tabcd"), repeat=2))
    legal = {(x, y) for x, y in pairs if not failed(x & y)}
    assert all("t" in x & y for x, y in legal)
    order = ["P", "Q", "R", "S", "T", "U"]
    outcomes = Counter()
    for (i, p), (j, q) in combinations(names.items(), 2):
        assert order.index(i[0]) <= order.index(j[0])
        A = [(x, y) for x, y in pairs if rev(x, y, p) and rev(x, y, q)]
        if not A:
            key = "empty"
        elif any(xy in legal for xy in A):
            key = "compatible"
        elif all(not ({"b", "c"} & x & y) for x, y in A):
            key = "PQ"
        elif all(not ({"a", "b"} & x & y) for x, y in A):
            key = "PU"
        else:
            raise AssertionError((i, j))
        opposite = str.maketrans("AB", "BA")
        if i[1] == "B":
            i = i.translate(opposite)
            j = j.translate(opposite)
        template = i + " " + j
        pred = "compatible"
        if template in {"PAA SBAA", "QAA SABA", "RAA SAAB"}:
            pred = "empty"
        if template in {"PAA QAA", "PAA QAB", "PAA QBB"}:
            pred = "PQ"
        if template in {"PAA UAA", "PAA UBB", "PAB UAA"}:
            pred = "PU"
        assert pred == key, (template, key)
        outcomes[key] += 1
    print("one enforcer", dict(outcomes))
    # A grouped clause includes c and two independent c variables.
    # Setting the latter both to one on both sides maximizes reversal.
    cross = Counter()
    for i, p in names.items():
        assert any(rev(x, y, p) for x, y in legal)
        for j, q in ports("cfg", "000"):
            A = [(x, y) for x, y in pairs if rev(x, y, p)
                 and rev(x | {"f", "g"}, y | {"f", "g"}, q)]
            assert not A or any(xy in legal for xy in A)
            assert bool(A) == ((i, j) not in {("QAA", "BAA"), ("QBB", "ABB")})
            cross["compatible" if A else "empty"] += 1
    print("enforcer and its group", dict(cross))


def originals():
    X = values("xyz")
    masks = {k: {} for k in (0, 1)}
    for charge, items in masks.items():
        for bits in product("01", repeat=3):
            if bits.count("1") % 2 == charge:
                continue
            for s, p in ports("xyz", bits):
                items["".join(bits) + s] = p
        assert len(items) == 13 - charge
        for p, q in combinations(items.values(), 2):
            assert any(rev(x, y, p) and rev(x, y, q)
                       and len(x & y) % 2 == charge for x, y in product(X, repeat=2))
        for i in "xyz":
            for p in items.values():
                all_proj, passing = set(), set()
                for x, y in product(X, repeat=2):
                    if not rev(x, y, p):
                        continue
                    v = (i in x, i in y)
                    all_proj.add(v)
                    if len(x & y) % 2 == charge:
                        passing.add(v)
                assert all_proj == passing
                assert any(not (a and b) for a, b in passing)
    count = Counter()
    # Glue a charged and an uncharged star along position x.
    # Permutations of slots preserve the collection of labelled ports.
    def projection(p):
        return {("x" in x, "x" in y) for x, y in product(X, repeat=2) if rev(x, y, p)}
    for i, p in masks[1].items():
        for j, q in masks[0].items():
            possible = bool(projection(p) & projection(q))
            assert possible == ((i, j) not in
                                {("000ABB", "100BB"), ("000BAA", "100AA")})
            count["compatible" if possible else "empty"] += 1
    print("same-star pairs", sum(len(x)*(len(x)-1)//2 for x in masks.values()))
    print("adjacent stars sharing x", dict(count))
    mixed = Counter()
    # x is the copy shared with the link (source u or successor v).
    # If it is a different copy only its product is identified.
    for mode in ("u", "v", "different"):
        for w, q in ports("uvt", "101"):
            all_links = [(a, b) for a, b in product(values("uvt"), repeat=2)
                         if rev(a, b, q)]
            good = [(a, b) for a, b in all_links if "t" in a & b
                    and ("u" in a & b) == ("v" in a & b)]
            for charge, items in masks.items():
                for i, p in items.items():
                    star = [(x, y) for x, y in product(X, repeat=2) if rev(x, y, p)]

                    def same(x, y, a, b):
                        return mode == "different" or (
                            ("x" in x) == (mode in a) and ("x" in y) == (mode in b))

                    assert any(same(x, y, a, b) for x, y in star for a, b in all_links)
                    ok = any(same(x, y, a, b) and len(x & y) % 2 == charge
                             and ("x" in x & y) == ("u" in a & b)
                             for x, y in star for a, b in good)
                    blocked = mode == "u" and (i, w) in {("000ABB", "B"), ("000BAA", "A")}
                    assert ok != blocked
                    if blocked:
                        assert all("t" not in a & b for x, y in star for a, b in all_links
                                   if same(x, y, a, b))
                    mixed["compatible" if ok else "forced t=0"] += 1
    print("original and link at x", dict(mixed))


if __name__ == "__main__":
    private()
    originals()
