"""Local generators on the fixed pyramid and both monotone game maps."""
from itertools import product
from scan import bad, children


def layout(n):
    sites = n*(n+1)//2
    arcs = children(n)
    labels = []
    for v in range(sites):
        options = arcs.get(v, ())
        for mask in range(1 << len(options)):
            group = sum(1 << u for j, u in enumerate(options) if mask >> j & 1)
            other = sum(1 << u for u in options) ^ group
            labels.append((v, group, other))
    return sites, labels


def evaluate(n, labels, x):
    result = 0
    witnesses = {}
    for j in reversed(range(len(labels))):
        v, group, _ = labels[j]
        if x >> j & 1 and result & group == group:
            result |= 1 << v
            witnesses[v] = j
    assert result < 1 << (n*(n+1)//2)
    return result, witnesses


def maps(n):
    sites, labels = layout(n)
    all_sites = (1 << sites)-1
    inputs = range(1, 1 << sites, 2)
    encoded = {}
    for a in inputs:
        x = sum(int(a >> v & 1 and not (a & other)) << j
                for j, (v, group, other) in enumerate(labels))
        y = sum(int(not (a >> v & 1) or bool(a & group)) << j
                for j, (v, group, other) in enumerate(labels))
        assert evaluate(n, labels, x)[0] == a
        assert evaluate(n, labels, y)[0] == a ^ all_sites
        encoded[a] = (x, y)
    for a, b in product(inputs, repeat=2):
        x, y = encoded[a][0], encoded[b][1]
        assert {v for j, (v, _, _) in enumerate(labels) if (x & ~y) >> j & 1} == set(
            bad(n, a & b, False))
    print("side", n, "active root pairs", len(inputs)**2, "coordinates", len(labels))


def reverse(n):
    _, labels = layout(n)
    yes, no = {}, {}
    for x in range(1 << len(labels)):
        gen, witness = evaluate(n, labels, x)
        if gen & 1:
            yes[x] = (gen, witness)
        else:
            no[x] = gen
    for x, (a, choices) in yes.items():
        for y, gen in no.items():
            for v in bad(n, a & ~gen, False):
                j = choices[v]
                assert x >> j & 1 and not (y >> j & 1)
    print("side", n, "arbitrary monotone input pairs", len(yes)*len(no))


def local():
    # For any legal sink, the closure value and one chosen local rule on
    # Alice's side suffice. Check even arbitrary bit settings on unused rules.
    count = 0
    for a, c in product(range(4), repeat=2):
        if a & c != a:
            continue
        for x, y in product(range(16), repeat=2):
            left = [s for s in range(4) if x >> s & 1 and a & s == s]
            right = [s for s in range(4) if y >> s & 1 and c & s == s]
            if left and not right:
                assert all(not y >> s & 1 for s in left)
                count += len(left)
    print("local positive rule choices", count)


if __name__ == "__main__":
    local()
    for n in range(1, 5):
        maps(n)
    reverse(1)
    reverse(2)
