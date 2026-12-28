"""One complete finite instance of tight.md, including its optimal cover."""
from collections import defaultdict
from itertools import combinations, product
from math import log

G, L = 3, 16
codes = [tuple((j >> i) & 1 for j in range(L)) for i in range(4)]
M = len(codes)
assert all(sum(a == b == 1 for a, b in zip(s, t)) == 4 for s, t in combinations(codes, 2))
groups, strings = range(G), range(M)
vectors = list(product(strings, repeat=G))
private = {("x", sigma, i, b) for sigma in vectors for i in groups for b in range(2)}
vset = {("v", i, j) for i in groups for j in range(L)}
# Enough slots at this finite size for the required rectangles and derivative.
slots = {v: [("e", v, u) for u in range(32)] for v in sorted(vset)}
slotset = set().union(*slots.values())
guard = {v: ("R", v) for v in vset}
left, extra = ("L",), ("C",)
others = vset | slotset | set(guard.values()) | {left, extra}
suppliers = private | others
anchors = slotset | set(guard.values()) | {left, extra}
tests = {("q", i, s) for i in groups for s in strings}
main = {("p", i, s, t, b) for i in groups for s, t in product(strings, repeat=2)
        for b in range(2) if s != t}


def witnesses(z):
    _, i, s, t, b = z
    return {("v", i, j) for j in range(L) if codes[s][j] == b != codes[t][j]}


def meets(x, z):
    _, sig, i, b = x
    _, row, s, t, val = z
    return row == i and ((sig[i], b) == (s, val) or (sig[i], b) == (t, 1-val))


# Integer units here are half-weights.
rects = []
for v, names in sorted(slots.items()):
    _, i, j = v
    for s in strings:
        b = codes[s][j]
        endpoint = {x for x in private if x[2:] == (i, b) and x[1][i] == s}
        zset = {z for z in main if v in witnesses(z) and meets(next(iter(endpoint)), z)}
        e = names.pop()
        rects += [(endpoint | {e, v}, zset | {e}, 1), ({e, v}, {e}, 1)]
vacant = [(e, v) for v, names in slots.items() for e in names]
for test in sorted(tests):
    _, i, s = test
    e, v = vacant.pop()
    rects.append(({e, v} | {x for x in private if x[1][i] != s}, {e, test}, 2))
for e, v in vacant:
    rects.append(({e, v}, {e}, 2))
rects.append((private | vset | {left}, slotset | {left}, 2))
rects.append((others, tests | {extra}, 2))
for v, a in guard.items():
    rects.append(({v, a} | {e for e in slotset if e[1] == v},
                  {a} | {z for z in main if v in witnesses(z)}, 2))

lookup = defaultdict(dict)
account = defaultdict(int)
for U, V, weight in rects:
    assert U and V and len(vset & U) in (1, G*L)
    for x in U:
        account[x] += weight*len(vset)//len(vset & U)
        for z in V:
            lookup[x][z] = lookup[x].get(z, 0) + weight
assert min(min(c.values()) for c in lookup.values()) >= 2
assert sum(w for _, _, w in rects) == 2*len(anchors)
assert all(x in lookup[x] for x in anchors)
assert all(x not in lookup[y] or y not in lookup[x] for x, y in combinations(anchors, 2))
assert max(account.values()) == 2*len(anchors)
assert all(account[v] == 2*len(anchors) for v in vset)
for x in private:
    assert {z for z in main if z in lookup[x]} == {z for z in main if meets(x, z)}
for sig in vectors:
    assert {x for x in suppliers if all(("q", i, sig[i]) not in lookup[x] for i in groups)} == {
        x for x in private if x[1] == sig}


def beta(x, rho):
    if x[0] == "x":
        _, sig, i, b = x
        return b if sig[i] == rho[i] else 1-b
    if x[0] in ("R", "e"):
        x = x[1]
    if x[0] == "v":
        return codes[rho[x[1]]][x[2]]
    return 0


checks = 0
for z in main:
    _, i, s, t, b = z
    for rho in vectors:
        if rho[i] not in (s, t):
            continue
        for x in suppliers:
            if z in lookup[x]:
                assert beta(x, rho) == (b if rho[i] == s else 1-b)
                checks += 1
for sig, tau in combinations(vectors, 2):
    i = next(i for i in groups if sig[i] != tau[i])
    z = ("p", i, sig[i], tau[i], 0)
    for label, word in enumerate((sig, tau)):
        x = ("x", word, i, label)
        assert z in lookup[x] and beta(x, word) == label

# Check (8) numerically for every possible positive incident count.
# The maximum charge uses all endpoint terms of those suppliers.
w = len(anchors)
p = int(w**0.75)
assert p**4 <= w**3 < (p+1)**4
k, D = 32*w/p, log(w)
scales = [1/(64*(1+log(D)))]
while scales[-1] < D**4:
    scales.append(2*scales[-1])
r = k/(2*G)
for count in range(1, G+1):
    a = count/(2*G)
    gain = sum(l*r/(l+r)-a*l*r/(a*l+r) for l in scales)/len(scales)
    charge = count*4*(1-a+gain*G*L/k)
    assert charge <= k*(-a*log(a)-(1-a)*log(1-a))
print("weight, first budget, incidences, checks, conflicts", w, p,
      sum(map(len, lookup.values())), checks, len(vectors)*(len(vectors)-1)//2)
