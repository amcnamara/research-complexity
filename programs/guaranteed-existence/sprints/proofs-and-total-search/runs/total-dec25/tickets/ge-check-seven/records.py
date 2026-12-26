"""Check the positive-query partition and all five-label marginal events.

Use the six-label row marginals proved by exact induced counts in verify.py
for m=64, k=2, R=2 and K=3. The other 58 labels have no specified edge.
The tests concern the block law before source deletion.
"""

from collections import Counter
from itertools import combinations, permutations
from math import factorial

V = range(6)
edges = list(combinations(V, 2))
M = len(edges)
FULL = 2**M-1
bits = {e: 1 << i for i, e in enumerate(edges)}


def mask(arrows):
    out = neg = 0
    for s, t in arrows:
        b = bits[min(s, t), max(s, t)]
        assert not out & b
        out |= b
        if s > t:
            neg |= b
    return out, neg


def covers(A, f):
    return all(u in A or v in A or not f & bits[u, v] for u, v in edges)


def choose(S, f):
    for k in range(3):
        for c in combinations(sorted(S), k):
            if covers(c, f):
                return c
    return None


def procedure(f):
    matched = set()
    asked = 0
    for i, j in edges:
        if i not in matched and j not in matched:
            b = bits[i, j]
            asked |= b
            if f & b:
                matched.update([i, j])
                if len(matched) > 4:
                    return None
    z = matched.copy()
    saturated = set()
    for v in sorted(matched):
        hits = 0
        for e in edges:
            if v not in e or asked & bits[e]:
                continue
            x = sum(e)-v
            if x in z:
                continue
            asked |= bits[e]
            if f & bits[e]:
                z.add(x)
                hits += 1
                if hits == 2:
                    saturated.add(v)
                    break
    for e in combinations(sorted(z), 2):
        asked |= bits[e]
    positive = f & asked
    chosen = choose(z, positive)
    if chosen is None:
        return None
    marked = set(chosen) | saturated
    assert len(marked) <= 3 and covers(marked, positive | (FULL ^ asked))
    assert z == {x for e in edges if bits[e] & positive for x in e}
    return positive, asked, tuple(sorted(marked))


def transform(values):
    out = list(values)
    for i in range(M):
        b = 1 << i
        for base in range(0, len(out), 2*b):
            for j in range(base, base+b):
                x, y = out[j], out[j+b]
                out[j], out[j+b] = x+y, x-y
    return out


def all_records():
    trans = [0]*(1 << M)
    orders = []
    for ranks in permutations(V):
        x = sum(bits[i, j] for i, j in edges if ranks[i] > ranks[j])
        assert trans[x] == 0
        trans[x] = 1
        orders.append(x)
    uniform = transform(trans)
    runs, seen, counts, moments = [], {}, Counter(), []
    for f in range(1 << M):
        record = procedure(f)
        if choose(V, f) is not None:
            assert record is not None
        runs.append(record)
        if record is None:
            moments.append(0)
        else:
            pos, asked, _ = record
            assert seen.setdefault(pos, record) == record
            counts[pos] += 1
            moments.append(uniform[f])
    for pos, count in counts.items():
        assert count == 1 << (M-seen[pos][1].bit_count())
    signed = transform(moments)
    assert sum(signed) == factorial(6) << M
    assert min(signed) < 0
    assert transform(signed) == [z << M for z in moments]
    print('characters', len(runs), 'accepted records', len(seen),
          'accepted characters', sum(counts.values()), 'negative atoms',
          sum(x < 0 for x in signed))
    return runs, orders, signed, trans


def events(runs, orders, signed):
    tri = [(0, 1), (1, 2), (2, 0)]
    other = [(3, 4), (4, 5), (5, 3)]
    two = [(i, j) for i in range(2) for j in range(3, 6)]
    three = two + [(2, j) for j in range(3, 6)]
    cases = {
        'two centers': tri+two,
        'three centers': tri+three,
        'reverse': tri+[(j, i) for i, j in three],
        'two cycles': tri+other,
        'disjoint': [(0, 4), (1, 5), (3, 2)],
        'mixed': tri+other+[(i, i+3) for i in range(3)],
        'order': edges,
    }
    for name, required in cases.items():
        specified, neg = mask(required)
        direct = sum(w for x, w in enumerate(signed) if x & specified == neg)
        grouped = Counter()
        f = specified
        while True:
            if runs[f] is not None:
                grouped[runs[f]] += 1
            if not f:
                break
            f = (f-1) & specified
        value = 0
        for (pos, asked, _), count in grouped.items():
            unread = specified & ~asked
            assert count == 1 << unread.bit_count()
            # Sum the remaining coins by testing unread orientations on orders.
            z = sum((-1)**((x ^ neg) & pos).bit_count()
                    for x in orders if not (x ^ neg) & unread)
            value += z << (M-(specified & asked).bit_count())
        assert direct == value
        print(name, 'records', len(grouped), 'numerator', value,
              'denominator', factorial(6) << M)


def restrictions(signed, trans):
    # Evaluate every orientation of every specified graph on five labels by
    # summing atoms directly, without a character formula.
    small = [bits[e] for e in edges if e[1] < 5]
    cycles = []
    for i, j, k in combinations(range(5), 3):
        c, sign = mask([(i, j), (j, k), (k, i)])
        cycles.extend([(c, sign), (c, c ^ sign)])
    seen = checked = triangles = 0
    def visit(i, spec, neg, atoms):
        nonlocal seen, checked, triangles
        if i < len(small):
            b = small[i]
            visit(i+1, spec, neg, atoms)
            visit(i+1, spec | b, neg, [x for x in atoms if not x & b])
            visit(i+1, spec | b, neg | b, [x for x in atoms if x & b])
            return
        seen += 1
        if choose(range(5), spec) is None:
            return
        checked += 1
        z = sum(signed[x] for x in atoms)
        assert z == sum(trans[x] for x in atoms) << M
        if any(spec & c == c and neg & c == sign for c, sign in cycles):
            triangles += 1
            assert z == 0
    visit(0, 0, 0, list(range(1 << M)))
    assert seen == 3**len(small)
    print('five labels', seen, 'covered', checked, 'covered triangle events', triangles)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    runs, orders, signed, trans = all_records()
    events(runs, orders, signed)
    restrictions(signed, trans)
