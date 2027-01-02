"""Small exact arrays for overlap, relabeling and the two common backgrounds."""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
from random import Random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "cc-reflect"))
from cycles import PIN, bundle, edges, key, network  # noqa: E402


def pool(r):
    # Replace 2r-1 by PIN to match the numbering of cycles.py.
    return [PIN, *range(2*r-1), *range(2*r, 3*r)]


def loss(y, r, s):
    """r(r-1) times the homogeneous loss."""
    return sum((2-r*((a in s)+(b in s))+r*(r-1)*((a in s) and (b in s)))*v
               for (a, b), v in y.items())


def colors(v, pairs):
    """First vertex in each component receives +1."""
    adj = {i: [] for i in v}
    for a, b in pairs:
        adj[a].append(b)
        adj[b].append(a)
    signs = {}
    for i in v:
        if i not in signs:
            stack = [i]
            signs[i] = 1
            while stack:
                j = stack.pop()
                for k in adj[j]:
                    if k not in signs:
                        signs[k] = -signs[j]
                        stack.append(k)
                    if signs[k] == signs[j]:
                        return None
    return {i for i in signs if signs[i] == 1}


def readings(y, r, labels, pin, all_levels):
    rest = [i for i in labels if i != pin]
    index = {i: y[key(i, pin)] for i in rest}
    top = set(sorted(rest, key=lambda i: -index[i])[:r])
    v = [i for i in rest if i not in top]
    q = len(v)
    z = {key(i, j): y[key(i, j)] for i, j in combinations(v, 2)}
    tests = [{e: w-index[e[0]]-index[e[1]] for e, w in z.items()}]
    if all_levels:
        total = sum(z.values())
        t = {i: (3*q-5)*sum(w for e, w in z.items() if i in e)-2*total
             for i in v}
        tests += [z, {e: (2*q-5)*(3*q-5)*w-t[e[0]]-t[e[1]]
                      for e, w in z.items()}]
    for table in tests:
        levels = sorted(set(table.values()), reverse=True)
        yield top, set(), set(v) | {pin}
        for level in levels:
            if not all_levels and level <= 0:
                break
            pairs = {e for e, w in table.items() if w >= level}
            chosen = colors(v, pairs)
            if chosen is None:
                break  # all further levels contain the same odd cycle
            yield top, pairs, chosen | {pin}


def stress():
    rng = Random(1902)
    r = 4
    q = 5
    labels = pool(r)
    v = list(range(q))
    graph = list(combinations(v, 2))
    n_pass = n_reject = n_tie = n_cross = 0
    b = 19
    for raw in product(range(2), repeat=len(graph)):
        present = {e for e, flag in zip(graph, raw) if flag}
        base = Counter({(PIN,): 3*b, (): -b})
        for e in present:
            scale = b + rng.randrange(300)
            base.update({k: c*scale for k, c in bundle(e, v).items()})
        y = Counter(edges(base, r))
        # A genuine perturbation using almost the entire stated budget.
        for e in combinations(rng.sample(labels, r), 2):
            y[key(*e)] += 2*b-1
        assert min(y.values()) >= 0
        # Random cancellation in both fields and permutation of all labels.
        perm = dict(zip(labels, rng.sample(labels, 3*r)))
        z = Counter()
        for e in combinations(labels, 2):
            c = rng.getrandbits(90)
            z[key(*(perm[i] for i in e))] = (y[key(*e)] + c)-c
        expected = {key(perm[i], perm[j]) for i, j in present}
        bip = colors(v, present) is not None
        hit = False
        for p in labels:
            for top, pairs, s in readings(z, r, labels, p, False):
                n_cross += 1
                if p == perm[PIN]:
                    assert top == set(map(perm.get, range(2*r, 3*r)))
                    if pairs == expected:
                        assert bip and loss(z, r, s) < 0
                        hit = True
                if not bip:
                    assert loss(z, r, s) >= 0
        assert hit == bip
        if bip:
            n_reject += 1
            base[()] = 0
            color = colors(v, present)
            assert loss(edges(base, r), r, color | {PIN}) == 0
            n_tie += 1
        else:
            n_pass += 1
    print("Genuine, forbidden, restored ties, cuts", n_pass, n_reject, n_tie, n_cross)


def hidden(bits, h):
    m = len(bits)//h
    used = m*(2*h+int(h % 2 == 0))
    r = (used+5)//2
    q = 2*r-1
    assert q >= used+3
    v = list(range(q))
    flag, live, _, shade = network(m, h, bits)
    possible = m*(3*h+int(h % 2 == 0))
    width = (8*r**3).bit_length()
    dummies = set(range(used, used+3))
    tri = 1 << ((2*possible+1)*width)
    huge = tri << width
    weights = Counter({(PIN,): 3+huge, (): -1})
    for i in v:
        weights[(PIN, i)] = huge
    for i, j in combinations(sorted(dummies), 2):
        weights[i, j] = tri
    # One fixed slot per possible edge, in lexicographic order.
    graphs = [network(m, h, [a]*len(bits))[1] for a in (0, 1)]
    slots = sorted(set.union(*graphs))
    assert len(slots) == possible
    for j, e in enumerate(slots):
        if e in live:
            scale = (1 << ((2*j+1)*width))*(1+(1 << width))
            weights.update({k: c*scale for k, c in bundle(e, v).items()})
    y = Counter(edges(weights, r))
    assert min(y.values()) > 0
    if not flag:
        cut = {PIN} | dummies | {i for i in shade if shade[i] == 1}
        assert loss(y, r, cut) == -(r*(r-1))**2
    return r, y, flag


def shield():
    count = hits = crossings = 0
    for h in (2, 3):
        for bits in product(range(2), repeat=3*h):
            r, y, flag = hidden(bits, h)
            count += 1
            hits += int(not flag)
            for p in pool(r):
                tested = set()
                for top, graph, s in readings(y, r, pool(r), p, True):
                    if p == PIN:
                        assert not graph
                    else:
                        assert PIN in top and PIN not in s
                    tested.add(frozenset(s))
                for s in tested:
                    assert loss(y, r, s) > 0
                    crossings += 1
    print("Covered names, hidden strict violations, distinct cuts by pin",
          count, hits, crossings)


if __name__ == "__main__":
    stress()
    shield()
