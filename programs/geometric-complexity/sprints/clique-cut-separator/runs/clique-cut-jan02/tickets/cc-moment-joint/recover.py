"""Exact relabeling checks. Only a decoded matrix reaches the proposal rule."""
from collections import Counter
from itertools import combinations, product
from random import Random


def parts(vertices, adjacent):
    todo = set(vertices)
    while todo:
        queue = [todo.pop()]
        for v in queue:
            add = {x for x in todo if adjacent(v, x)}
            queue.extend(sorted(add))
            todo -= add
        yield frozenset(queue)


def proposals(y, scales):
    k = len(y)
    r = k // 3
    # Try every scale in the indicated field, without a supplied group layout.
    for scale in scales:
        for v in parts(range(k), lambda i, j: y[i][j] <= 8*scale):
            if len(v) != r:
                continue
            high = lambda i, j: y[i][j] >= 32*scale
            blocks = list(parts(v, high))
            signs, minus, center, links, private = {}, {}, {}, {}, {}
            out = set(range(k)) - v
            for a in blocks:
                t = min(a)
                l = frozenset(i for i in a if high(i, t))
                if not l or 2*len(l) != len(a):
                    break
                load = lambda side: sum(y[i][j] for i in side for j in v-a)
                signs[a], minus[a] = sorted([l, a-l], key=load, reverse=True)
            if len(signs) != len(blocks):
                continue
            q, m = len(blocks), len(signs[blocks[0]])
            if m < 3 or q % m or q*m*2 != r:
                continue
            groups = q // m
            for a in blocks:
                def diff(i, b):
                    return sum(y[i][j] for j in signs[b])-sum(y[i][j] for j in minus[b])
                hits = {i: {b for b in blocks if b != a and diff(i, b)}
                        for i in signs[a]}
                zero = [i for i in hits if not hits[i]]
                if len(zero) != 1:
                    break
                center[a] = zero[0]
                links[a] = set.union(*hits.values())
                private[a] = {i for i in out if diff(i, a) < 0}
            if len(center) != q:
                continue
            whole = {frozenset(center[b] for b in group)
                     for group in parts(blocks, lambda a, b: b in links[a])}
            # Additional templates for the prefix version.
            leaf = min(vv for a in blocks for vv in signs[a] if vv != center[a])
            mass = sum(y[leaf])//(r-1)
            d = {z for z in out if mass-y[leaf][z] <= (m*groups*(q+1)+24)*scale}
            common = {z for z in d if mass == y[leaf][z]}
            anchors = set.union(*private.values()) - d
            c = min(center.values())
            order = sorted(out-d-anchors, key=lambda j: (-y[c][j], j))
            extend = lambda t: common | set(order[:t-len(common)])
            p, e = extend(r-m), extend(r-3)
            extra = {frozenset(p | private[a] | {h}) for a in blocks for h in minus[a]}
            extra.update(frozenset(p | word) for word in whole)
            yield scale, whole, extra, d, e, anchors


def fixture(m, groups, arbitrary):
    q = groups*m
    r, k = 2*q*m, 6*q*m
    rng = Random(73+m)
    plus = [[2*(i*m+j) for j in range(m)] for i in range(q)]
    centers = [row[i % m] for i, row in enumerate(plus)]
    anchor = list(range(r, r+q))
    left = r+q
    small = [set(range(left+i*(m-2), left+(i+1)*(m-2))) for i in range(q)]
    spare = list(range(left+q*(m-2), left+q*(m-1)))
    pad = list(range(spare[-1]+1, spare[-1]+1+r))
    zeros = list(range(left, k))
    common = set(pad[:r-m])
    law = Counter()

    def add(a, weight=1):
        assert len(a) == r
        law[frozenset(a)] += weight

    def orbit(a, weight):
        blocks = sorted({v//(2*m) for v in a if v < r})
        for flip in product(range(2), repeat=len(blocks)):
            choices = dict(zip(blocks, flip))
            add({v ^ choices.get(v//(2*m), 0) for v in a}, weight)

    def fill(a, pool):
        if arbitrary:
            return a | set(rng.sample(sorted(set(pool)-a), r-len(a)))
        return a | set([v for v in pool if v not in a][:r-len(a)])

    def move(i, j, s):
        core = {centers[i]+1} | set(rng.sample(pad, r-3) if arbitrary else pad[:r-3])
        x, z, t = centers[i], spare[i], plus[i][j % m]
        for a, b in [(x, s), (t, z)]:
            orbit(core | {a, b}, 2)
            add(core | {a, b}, -2)
        for a, b in [(t, s), (x, z)]:
            add(core | {a, b}, 2)

    expected = []
    for start in range(0, q, m):
        expected.append(set(centers[start:start+m]))
        add(common | expected[-1], 2)
        for i, j in combinations(range(start, start+m), 2):
            move(i, j, centers[j])
            move(j, i, plus[i][j % m])
    for i in range(q):
        add(common | small[i] | {centers[i]+1, anchor[i]}, 2)

    for u, v in combinations(range(k), 2):
        a = {u, v}
        if v < r and (u ^ 1) != v:
            first = rng.choice([u, v]) if arbitrary else u
            a.add(first ^ 1)
        elif v >= r and not a.intersection(anchor):
            a.add(rng.choice(anchor) if arbitrary else anchor[0])
        orbit(fill(a, zeros), 1)

    # Choose the same padding for all copy pairs.
    base = set(rng.sample(pad, r-2) if arbitrary else pad[:r-2])
    tails = [base]
    for a in anchor:
        tails.append({a} | set(rng.sample(pad, r-3) if arbitrary else pad[:r-3]))
        for z in zeros:
            rest = [t for t in zeros if t != z]
            tails.append({a, z} | set(rng.sample(rest, r-4) if arbitrary else rest[:r-4]))
    for row in plus:
        for x, y in product(row, repeat=2):
            for tail in tails:
                add({x, y+1} | tail, groups)
    ref = rng.sample(zeros, r+1) if arbitrary else zeros[:r+1]
    for a in anchor:
        for i, j in combinations(ref, 2):
            add({a} | (set(ref)-{i, j}), groups)
    for z in zeros:
        add(fill({anchor[0], anchor[1], z}, zeros), groups)
    a, b, f, h = anchor[:2] + ref[:2]
    unit = Counter()
    for u, v, sign in [(a, b, 1), (f, h, 1), (a, h, -1), (f, b, -1)]:
        unit[frozenset({u, v} | set(ref[2:r]))] += sign

    assert min(law.values()) >= 0
    return k, r, law, unit, expected, set(anchor)


def check(m, groups, arbitrary=False):
    k, r, law, unit, expected, anchor = fixture(m, groups, arbitrary)
    n = 0
    rng = Random(17)
    for s in (-1, 0, 1):
        scale = 2**(5+s)
        weights = {a: scale*law[a]+s*unit[a] for a in law.keys() | unit.keys()}
        if s >= 0:
            assert min(weights.values()) >= 0
        perm = rng.sample(range(k), k)
        rename = lambda a: frozenset(perm[i] for i in a)
        y = [[0]*k for _ in range(k)]
        for mask, w in weights.items():
            for i, j in combinations(rename(mask), 2):
                y[i][j] += w
                y[j][i] += w
        assert min(y[i][j] for i, j in combinations(range(k), 2)) > 0
        for selected, whole, extra, d, e, anchors in proposals(y, [1 << i for i in range(1, 9)]):
            if selected != scale:
                continue
            if whole != {rename(a) for a in expected}:
                continue
            # Only verify the theorem at the actual scale here. Other proposals
            # can stay in the cone, where each column is a true mask.
            if not arbitrary:
                assert len(d) == r-4 and len(e) == r-3
            if not arbitrary:
                assert anchors == rename(anchor)
                for mask, w in weights.items():
                    u = rename(mask)
                    assert not w or u in extra or len(u-d) <= 6 or e <= u
                    n += int(w > 0)
            break
        else:
            raise AssertionError("no recovered proposal")
        # Evaluate every substituted word from the observed matrix.
        a0 = sum(map(sum, y))//(r*(r-1))
        for assignment in product(range(2), repeat=m*groups):
            u = rename(anchor | {v for v in range(r) if assignment[v//(2*m)] != v % 2})
            loss = a0 - sum(sum(y[j]) for j in u)//(r-1)
            loss += sum(y[i][j] for i, j in combinations(u, 2))
            total = sum((len(u & a)-1)*(len(u & a)-2) for a in whole)
            assert loss == scale*total+s
            assert (loss < 0) == (s < 0 and total == 0)
    return k, n, 3*2**(m*groups)


if __name__ == "__main__":
    for params in [(3, 1), (4, 1), (3, 2), (3, 1, True), (3, 2, True)]:
        print("m, groups, arbitrary / rows, covered positive masks, words", params, check(*params))
