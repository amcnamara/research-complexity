"""Integer tests of two recursive edge partitions. A vertex names its parent edge."""
from collections import Counter
from functools import cache
from math import isqrt

stats = Counter()


def phi_mul(factor, k, upper):
    """Floor or ceiling of factor * phi**k by integer arithmetic."""
    u, v = factor, 0
    for _ in range(k):
        u, v = v, u+v
    return u+(v+isqrt(5*v*v))//2 + int(upper and v > 0)


def scaled(factor, k, path, upper=True):
    return factor*2**k if path else phi_mul(factor, k, upper)


def parameters(d, r, path):
    k = 0
    while scaled(r**(2*k), k, path, False) < d:
        k += 1
    L = r**k
    T = scaled(L, k, path)
    b = 2+3*L
    assert T*L >= d and 2*T-1 <= scaled(3*L, k, path, False)
    assert k == 0 or scaled(r**(2*k-2), k-1, path, False) < d
    return k, T, b


@cache
def cap(b, h, path):
    if path:
        return 2+(b-2)*(1 << h)
    if h < 2:
        return b
    return cap(b, h-1, False)+cap(b, h-2, False)


@cache
def shapes(n):
    if n == 1:
        return ((),)
    return tuple((x, y) for i in range(1, n) for x in shapes(i) for y in shapes(n-i))


def tree(shape):
    ch = {}
    def add(t):
        kids = tuple(map(add, t))
        i = len(ch)
        ch[i] = kids
        return i
    add(shape)
    return ch


def comb_tree(n, mid=False):
    ch = {}
    def add(*kids):
        i = len(ch)
        ch[i] = kids
        return i
    def run(k):
        v = add()
        for _ in range(1, k):
            v = add(v, add())
        return v
    if mid:
        add(run(n//2), run(n-n//2))
    else:
        run(n)
    return ch


def coarse(ch, T):
    hold, cuts, parts = {}, set(), []
    root = max(ch)
    for v in sorted(ch):
        a = {v}
        for child in ch[v]:
            a.update(hold.pop(child, ()))
        if v != root and len(a) >= T:
            cuts.add(v)
            parts.append(a)
        else:
            hold[v] = a
    parts.append(hold.pop(root))
    assert not hold and len(cuts)*T <= len(ch)
    assert sum(map(len, parts)) == len(ch) and set.union(*parts) == set(ch)
    owner = {v: i for i, p in enumerate(parts) for v in p}
    assert {x for v in ch for x in ch[v] if owner[x] != owner[v]} == cuts
    assert max(map(len, parts)) <= 2*T-1
    return parts, cuts


def local(ch, p):
    sizes, parent = {}, {}
    for v in sorted(p):
        sizes[v] = 1
        for x in ch[v]:
            if x in p:
                parent[x] = v
                sizes[v] += sizes[x]
    assert sizes[max(p)] == len(p)
    return sizes, parent


def spine(ch, p):
    """Return the original internal vertices in path order, with both end groups."""
    sites = {v for v in p if ch[v]}
    adj = {v: set() for v in sites}
    for v in sites:
        for x in ch[v]:
            if x in sites:
                adj[v].add(x)
                adj[x].add(v)
    if not adj or any(len(ns) > 2 for ns in adj.values()):
        return []
    x = min(v for v, ns in adj.items() if len(ns) <= 1)
    groups = []
    while True:
        groups.append((x, 1+sum(c in p and not ch[c] for c in ch[x])))
        if not adj[x]:
            break
        y, = adj[x]
        adj[y].remove(x)
        x = y
    assert sum(m for _, m in groups) == len(p)
    return groups


def detach(ch, p, edge):
    todo, part = [edge], set()
    while todo:
        v = todo.pop()
        part.add(v)
        todo.extend(x for x in ch[v] if x in p)
    assert part < p
    return part, p-part


def cut_plan(ch, p, b, path, original=False):
    """Terminal = a vertex set. Otherwise use (edge, detached plan, other plan)."""
    a = len(p)
    if a <= b:
        return p
    sizes, parent = local(ch, p)
    def go(q):
        return cut_plan(ch, q, b, path, original)
    def one(edge):
        x, y = detach(ch, p, edge)
        return edge, go(x), go(y)
    def two(first, second):
        x, y = detach(ch, p, first)
        u, v = detach(ch, y, second)
        stats["two capacity"] += 1
        return first, go(x), (second, go(u), go(v))

    h = 0
    while cap(b, h, path) < a:
        h += 1
    A = cap(b, h-1, path)
    if path:
        groups = spine(ch, p)
        prefix, options = 0, []
        for (u, m), (v, _) in zip(groups, groups[1:]):
            prefix += m
            if original or prefix >= a-A:
                edge = v if parent.get(v) == u else u
                options.append((abs(2*prefix-a), edge))
        err, edge = min(options) if original else options[0]
        assert err <= (3 if original else 2*A-a)
        stats["spine"] += 1
        return one(edge)

    if original:
        # Find a centroid directly by testing all component sizes.
        v = next(v for v in sorted(p) if 2*max([a-sizes[v]]+
                 [sizes[x] for x in ch[v] if x in p]) <= a)
        branches = [(sizes[x], x) for x in ch[v] if x in p]
        if v in parent:
            branches.append((a-sizes[v], v))
        branches.sort(reverse=True)
        (x, e), (y, f) = branches[:2]
        if phi_mul(x, 2, False) >= a or a-x <= b:
            return one(e)
        # The detached side may be the parent side of the centroid.
        low, high = detach(ch, p, e)
        if e == v:
            low, high = high, low
        u, w = detach(ch, high, f)
        assert sorted((len(u), len(w))) == sorted((y, a-x-y))
        stats["two parent"] += 1
        return e, go(low), (f, go(u), go(w))

    # The first overfull vertex in postorder has no overfull child.
    v = min(x for x in p if sizes[x] > A)
    kids = [x for x in ch[v] if x in p]
    for x in kids:
        if a-sizes[x] <= A:
            return one(x)
    x, y = kids
    assert max(sizes[x], sizes[y], a-sizes[v]+1) <= cap(b, h-2, False)
    return two(x, y)


def audit(ch, p, plan, b, path, original, r):
    """Check actual components, all incident fine edges and the log-order cost."""
    fine = set()
    def visit(q, node, ancestors):
        if isinstance(node, set):
            assert q == node and len(q) <= b
            stats["terminal"] += 1
            stats["silent"] += all(ch[v] for v in q)
            boundary = {c for v in p for c in ch[v] if c in p and ((v in q) != (c in q))}
            assert boundary <= ancestors
            stats["multiple boundary"] += len(boundary) >= 2
            return 0, 1
        edge, left, right = node
        assert edge not in fine
        fine.add(edge)
        l, u = detach(ch, q, edge)
        def member(t):
            while not isinstance(t, set):
                t = t[1]
            return min(t)
        if member(left) not in l:
            l, u = u, l
        dl, ml = visit(l, left, ancestors | {edge})
        dr, mr = visit(u, right, ancestors | {edge})
        return 1+max(dl, dr), r*max(ml, mr)
    D, m = visit(p, plan, set())
    assert m == r**D
    if original and D:
        extra, slack = (1, 3) if path else (2, 2)
        assert scaled(b-slack, max(0, D-extra), path) <= len(p)-slack
    if not original:
        budget = 0
        while cap(b, budget, path) < len(p):
            budget += 1
        assert D <= budget
    return D


def trial(ch, r, path, force=False):
    k, T, b = parameters(len(ch), r, path)
    if force:
        T, b = len(ch)+1, 6
    parts, outer = coarse(ch, T)
    assert len(outer) <= r**k
    for p in parts:
        for old in (False, True):
            plan = cut_plan(ch, p, b, path, old)
            D = audit(ch, p, plan, b, path, old, r)
            if not force:
                assert D <= k+int(not path)+(1 if old else 0)
    stats["instances"] += 1


def run():
    for n in range(2, 11):
        for shape in shapes(n):
            ch = tree(shape)
            stats["ordered shapes"] += 1
            trial(ch, 2, False, True)
            if spine(ch, set(ch)):
                stats["path shapes"] += 1
                trial(ch, 2, True, True)
    fib = [(), ((), ())]
    for _ in range(15):
        fib.append((fib[-1], fib[-2]))
    perfect = ()
    for _ in range(11):
        perfect = perfect, perfect
    for r in (2, 3, 5, 17):
        for ch in (tree(fib[-1]), tree(perfect), comb_tree(2017), comb_tree(2027, True)):
            for path in range(1+bool(spine(ch, set(ch)))):
                trial(ch, r, bool(path))
        for h in range(1, 9):
            for path in (False, True):
                d = scaled(r**(2*h), h, path, False)
                for delta in (-1, 0, 1):
                    k, T, b = parameters(d+delta, r, path)
                    assert k == h+(delta > 0)
                    assert cap(b, k+int(not path), path) >= 2*T-1
                    stats["thresholds"] += 1
    print(dict(sorted(stats.items())))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    run()
