"""Boolean controls for the comparisons in scope.md. Standard library only."""

from itertools import product
from math import prod


def tree_test():
    # Scalar DAGs written as nested tuples: variable, ("sum", ...), ("mul", l, r).
    # Deliberately model only the predicates discussed, not any library's API.
    def inspect(g):
        if isinstance(g, str):
            return frozenset([g]), {}
        kids = [inspect(k) for k in g[1:]]
        scopes = [x[0] for x in kids]
        record = {}
        for _, splits in kids:
            assert all(record[k] == splits[k] for k in record.keys() & splits.keys())
            record.update(splits)
        scope = frozenset.union(*scopes)
        if g[0] == "sum":
            assert all(s == scope for s in scopes)
        else:
            assert g[0] == "mul" and len(scopes) == 2 and scopes[0].isdisjoint(scopes[1])
            record[scope] = frozenset(scopes)
        return scope, record

    first = ("mul", ("mul", "a", "b"), ("mul", "c", "d"))
    crossed = ("mul", ("mul", "a", "c"), ("mul", "b", "d"))
    extra = ("mul", ("mul", ("sum", "a", "a"), "b"), ("mul", "c", "d"))
    assert inspect(first)[0] == inspect(crossed)[0]
    assert inspect(first)[1] != inspect(crossed)[1]
    assert first != extra and inspect(first) == inspect(extra)
    print("Same scalar scope can hide a split mismatch. A different sum can preserve every split.")


def power_test():
    for x in (0, 1):
        assert (1-x+x)**2 == (1-x)**2 + x**2 == 1
        assert ((1+x)**2 == 1 + x) == (x == 0)
        assert 1 + x**2 == 1 + x
    print("Overlapping branches at one give 4 instead of 2 under termwise rooting.")


def mixed_test():
    # p=(1+x)y, q=x(1+y), r=p-q, f=2p-r. The p gate is shared.
    tables = {"1+x": (1, 2), "y": (0, 1), "x": (0, 1), "1+y": (1, 2)}
    products = {"p": ("1+x", "y"), "q": ("x", "1+y")}
    sums = {"r": [(1, "p"), (-1, "q")], "f": [(2, "p"), (-1, "r")]}
    cache = {}

    def compile_pair(a, b):
        if (a, b) in cache:
            return
        if a in sums or b in sums:
            # A lone product here acts as a unit-weight one-term sum.
            kids = [(s*t, (i, j)) for s, i in sums.get(a, [(1, a)])
                    for t, j in sums.get(b, [(1, b)])]
        elif a in products:
            kids = [(1, pair) for pair in zip(products[a], products[b])]
        else:
            assert a in tables and b in tables and a[-1] == b[-1]
            kids = []
        for _, (i, j) in kids:
            compile_pair(i, j)
        cache[a, b] = kids

    compile_pair("f", "f")
    assert ("r", "p") in cache and ("p", "r") in cache
    assert all((g, g) in cache for g in tables.keys() | products.keys() | sums.keys())
    for x, y in product((0, 1), repeat=2):
        vals = {a: table[x if a[-1] == "x" else y] for a, table in tables.items()}
        vals.update({g: vals[i]*vals[j] for g, (i, j) in products.items()})
        for g, terms in sums.items():
            vals[g] = sum(w*vals[h] for w, h in terms)
        compiled = {}
        for (a, b), kids in cache.items():
            terms = [w*compiled[pair] for w, pair in kids]
            out = (sum(terms) if a in sums or b in sums else
                   prod(terms) if terms else vals[a]*vals[b])
            assert out == vals[a]*vals[b]
            compiled[a, b] = out
        assert compiled["f", "f"] == (x + y + 2*x*y)**2
    print("Ordered gate pairs and compiled edges:", len(cache), sum(map(len, cache.values())))


def latent_test(d):
    words = list(product((0, 1), repeat=d))
    for x in words:
        # In each block the two products select the 00 and 11 cells.
        terms = [prod((1-a)*(1-b) + 2*a*b for a, b in zip(x, u)) for u in words]
        assert sum(v != 0 for v in terms) == 1
        assert sum(v*v for v in terms) == 4**sum(x) == prod(1+a for a in x)**2
    assert sum(4**sum(x) for x in words) == 5**d
    # Each latent block has two binary products plus a binary sum. For
    # visible-only products all scalar factors are folded into input tables.
    compact = 6*d + 2*(d-1)
    expanded = len(words)*(2*(d-1) + 1)
    redesigned = 2*(d-1)
    print(f"{d} bits: latent {compact}, separate compiled squares plus sum {expanded}, "
          f"one redesigned compiled square {redesigned} edges")


if __name__ == "__main__":
    tree_test()
    power_test()
    mixed_test()
    for bits in (2, 5, 8):
        latent_test(bits)
