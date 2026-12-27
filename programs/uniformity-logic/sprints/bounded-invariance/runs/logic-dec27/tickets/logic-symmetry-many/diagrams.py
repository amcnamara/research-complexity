"""Adverse finite diagrams for the many-successor proof. No model search."""

from collections import Counter
from itertools import product


def path(word):
    return set(zip(word, word[1:]))


def switch(edge):
    # B-side column permutation on the A by B rectangle, in either direction.
    x, y = edge
    mate = {"b": "e", "e": "b"}
    if x in "ad" and y in mate:
        return x, mate[y]
    if y in "ad" and x in mate:
        return mate[x], y
    return x, y


def cycles(domain, edges):
    src, dst = map(set, zip(*edges))
    assert len(edges) == len(src) == len(dst) == len(domain)-1
    assert all(x != y and (y, x) not in edges for x, y in edges)
    step = dict(edges)
    rest = set(domain)
    z, = rest - dst
    while z in step:
        rest.remove(z)
        z = step[z]
    rest.remove(z)
    out = []
    while rest:
        first = z = min(rest)
        seq = []
        while not seq or z != first:
            rest.remove(z)
            seq.append(z)
            z = step[z]
        out.append("".join(seq))
    return out


def colours(domain, symbol, messages):
    colour = {i: {"a": "A", "d": "A", "b": "B", "e": "B"}.get(i, i)
              for i in domain}
    adj = set.union(*symbol)
    adj |= {(y, x) for x, y in adj}
    for x, y in adj:
        assert colour[x] != colour[y]
        assert [z for u, z in adj | messages if x == u and colour[z] == colour[y]] == [y]


def test_pair(name, domain, symbol, expected):
    # Both designated pairs are identical in complete diagram. Set W(x,y)
    # on these two pairs and in both directions. P also holds at some
    # off-record pairs to test moving a varying, uncounted ordinary fact.
    w = {("a", "b"), ("d", "e"), ("b", "a"), ("e", "d")}
    p = w | {("a", "e"), ("b", "d")}
    # Both W and W^op can witness an exact-one request restricted to the
    # matched entries. The four W counts cannot be pooled at one endpoint.
    totals = []
    for change in (False, True):
        def move(relation):
            return {switch(e) for e in relation} if change else relation
        rel = [move(r) for r in symbol]
        witness, ordinary = move(w), move(p)
        assert witness <= ordinary
        assert Counter(x for x, _ in witness) == Counter("abde")
        assert Counter(y for _, y in witness) == Counter("abde")
        assert witness <= (rel[0] | {(v, u) for u, v in rel[0]})
        colours(domain, rel, witness)
        parts = [cycles(domain, h) for h in rel]
        all_parts = [(i, z) for i, pieces in enumerate(parts) for z in pieces]
        # Inclusion-exclusion on actual components. Markings grouped by the
        # set of marked vertices per successor must cancel in odd classes.
        groups = {}
        for flags in product((0, 1), repeat=len(all_parts)):
            chosen = [(i, z) for f, (i, z) in zip(flags, all_parts) if f]
            key = tuple("".join(sorted("".join(z for j, z in chosen if i == j)))
                        for i in range(len(rel)))
            groups[key] = (-1)**len(chosen)
        totals.append(groups)
        print(name, "switched" if change else "initial", parts, "signed", sum(groups.values()))
    assert sum(sum(x.values()) for x in totals) == expected
    return totals


def test():
    dom = "abcdefghijklm"
    s1 = path("abca") | path("defghijklm")
    s2 = path("abgidefhjcklm")
    s3 = path("bcahfdjekgilm")
    assert path("abca") <= s2 | s3
    assert not path("abca") <= s2 and not path("abca") <= s3
    # Weakening the reserved-colour test to consider only active neighbours
    # permits this additional witness predicate on two inactive pairs.
    loose = {("b", "d"), ("e", "c")}
    assert Counter(x for x, y in loose) == Counter("be")
    assert Counter(x for x, y in map(switch, loose)) == Counter("ee")
    colours(dom, [s1, s2, s3], set())
    try:
        colours(dom, [s1, s2, s3], loose)
    except AssertionError:
        pass
    else:
        raise AssertionError("a and d conflict at b")
    print("unprotected high counts (1,1) become (0,2)")
    test_pair("split", dom, [s1, s2, s3], 0)
    test_pair("reversed", dom, [s1, {(y, x) for x, y in s1}, s3], 1)
    # Two disjoint triangles and an isolated root. Swapping the shared
    # AB bundle turns them into a single 6-cycle in each direction.
    triangles = path("abca") | path("defd")
    back = {(y, x) for x, y in triangles}
    r = test_pair("parity", "abcdefz", [triangles, back, triangles], 0)
    for flags in product((0, 1), repeat=3):
        blocks = tuple("abcdef" if f else "" for f in flags)
        assert sum(g[blocks] for g in r) == (0 if sum(flags) % 2 else 2)

    # Four fixed vertices, one shared ordinary binary table. Replacing the
    # first traversal changes truth, pulling the others along would mask it.
    # Test two-name counts both ways on the shared exact-one relation.
    first = path("abcd")
    fixed = path("abcd"), path("dcba")
    witness = {("a", "c"), ("b", "d"), ("c", "a"), ("d", "b")}

    def probe(t, pair):
        a, b = pair
        return (t == a and all((v, u) in b for u, v in a)
                and Counter(x for x, y in witness) == Counter("abcd"))

    assert probe(first, fixed) and not probe(path("bacd"), fixed)
    assert probe(path("bacd"), (path("bacd"), path("dcab")))
    seen = 0
    for n in range(2, 10):
        line = list(range(n))
        t = path(line)
        for a in range(n-1):
            b = a+1
            cut = line[:a] + [b, a] + line[b+1:]
            u = {(x, y) for x, y in t if x not in (a, b) and y not in (a, b)}
            u.add((b, a))
            u.update((x, b) for x, y in t if y == a)
            u.update((a, y) for x, y in t if x == b)
            assert u == path(cut)
            seen += n*n
    print("same-carrier swap comparisons", seen)


if __name__ == "__main__":
    test()
