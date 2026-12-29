"""Line sampler with conflict deletion. Small exact checks, no random draws."""
from itertools import combinations


def multiply(a, b, modulus):
    n = modulus.bit_length()-1
    c = 0
    for _ in range(n):
        if b & 1:
            c ^= a
        b >>= 1
        a <<= 1
        if a >> n:
            a ^= modulus
    return c


def schedule(labels, q, modulus):
    # labels maps a point to its bin set. Two intersecting sets are incompatible.
    assert 1 << (modulus.bit_length()-1) == q
    for a in range(q):
        offsets = [multiply(a, x, modulus) for x in range(q)]
        if a:
            assert len(set(offsets)) == q
        for b in range(q):
            on = [(x, b ^ ax) for x, ax in enumerate(offsets) if (x, b ^ ax) in labels]
            conflicts = {p for p, s in combinations(on, 2) if labels[p] & labels[s]}
            conflicts.update(s for p, s in combinations(on, 2) if labels[p] & labels[s])
            keep = [p for p in on if p not in conflicts]
            assert all(not (labels[p] & labels[s]) for p, s in combinations(keep, 2))
            yield a, b, on, keep


def test(q, modulus):
    allpts = [(x, y) for x in range(q) for y in range(q)]
    # Pair consecutive points across x values and impose a second overlap
    # for some points in the larger plane.
    labels = {(x, y): {(0, x//2, y)} for x, y in allpts}
    if q >= 32:
        for x, y in allpts:
            labels[x, y].add((1, (x ^ 2)//4, x % 2, y ^ x))
    full = {p: set() for p in allpts}
    marked = {p: set() for p in allpts}
    for a, b, on, keep in schedule(labels, q, modulus):
        for p in on:
            full[p].add((a, b))
        for p in keep:
            # Allow a different adversarial set of failed local tests per point.
            if (a ^ p[0] ^ p[1]) >= q//16:
                marked[p].add((a, b))
    assert all(len(s) == q for s in full.values())
    assert all(len(full[p] & full[s]) == int(p[0] != s[0])
               for p, s in combinations(allpts, 2))
    if q == 4:
        # Check the sum of counts on every subset, omitting the conflict filter.
        masks = [sum(1 << (a*q+b) for a, b in full[p]) for p in allpts]
        union = [0]
        for bitset in masks:
            union += [u | bitset for u in union]
        for s, u in enumerate(union):
            t = s.bit_count()
            assert (t*q)**2 <= u.bit_count()*(t*q+t*t)
        print('order', q, 'subsets', len(union))
        return
    assert min(map(len, marked.values())) >= 7*q//8
    totals = []
    for order in (allpts, sorted(allpts, key=lambda p: p[::-1]),
                  sorted(allpts, key=lambda p: p[0] ^ p[1])):
        count = {(a, b): 0 for a in range(q) for b in range(q)}
        for t, p in enumerate(order, 1):
            for l in marked[p]:
                count[l] += 1
            if t < 16*q:
                continue
            assert 8*sum(count.values()) >= 7*t*q
            assert sum(h*h for h in count.values()) <= t*q+t*t
            hits = sum(h > 0 for h in count.values())
            assert 16*hits >= 11*q*q
            totals.append(hits)
    print('order', q, 'dense sets', len(totals), 'fewest hit lines', min(totals))


if __name__ == '__main__':
    test(4, 0b111)
    test(32, 0b100101)
