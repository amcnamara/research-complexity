"""Check the projection on a ternary cycle and count two shared selectors separately.
All assignments in these small controls are enumerated directly.
"""
from functools import cache
from itertools import product


@cache
def pairs(mask):
    """Two adjacent edge marginals from each odd set of local tuples."""
    out = set()
    s = mask
    while s:
        if s.bit_count() % 2:
            left, right = 0, 0
            for i, j in product(range(3), repeat=2):
                if s >> (3*i+j) & 1:
                    left ^= 1 << i
                    right ^= 1 << j
            out.add((left, right))
        s = (s-1) & mask
    return out


def cycle(a, b, c, d):
    # A --- B --- C --- D --- A. Odd mass at any one vertex
    # propagates, including when the designated socket is D.
    return any(v == vv and w == ww and (z, u) in pairs(d)
               for u, v in pairs(a) for vv, w in pairs(b) for ww, z in pairs(c))


def unused():
    # A and C enable one coefficient each. B checks their sum.
    # At D permit 00 and any subset of the eight other tuples.
    checked = 0
    for rhs in range(2):
        b = sum(1 << (3*i+j) for i, j in product(range(2), repeat=2) if i ^ j == rhs)
        for x, y in product(range(2), repeat=2):
            a, c = 1 | (x << 1), 1 | (y << 3)
            for extra in range(256):
                d = 1 | (extra << 1)
                assert sum(m.bit_count() for m in (a, b, c, d)) == 5+x+y+extra.bit_count()
                assert cycle(a, b, c, d) == (not rhs or x or y)
                checked += 1
    # Equal weights but opposite decisions if a filler can touch the active code.
    # B enforces inequality. One extra tuple at A makes A's second bit one.
    b = (1 << 1) | (1 << 3)
    assert not cycle(1, b, 1, 3)
    assert cycle(3, b, 1, 1)
    assert not cycle(1, b, 1, 0)
    print('ternary padding trials', checked)


def route(p, v, w, digits):
    """Truth tables are parallel simulations. Only the named gate operations
    emit gates. The supplied decision is replaced by a marked external wire.
    """
    all_words = (1 << (1 << p))-1
    raw = [all_words // ((1 << (1 << i))+1) << (1 << i) for i in range(p)]
    binary = neg = 0

    def either(x, y):
        nonlocal binary
        binary += 1
        return x | y

    def both(x, y):
        nonlocal binary
        binary += 1
        return x & y

    def invert(x):
        nonlocal neg
        neg += 1
        return all_words ^ x

    cuts = [all_words]
    for x in raw:
        cuts = [all_words] + [either(b, both(a, x)) for a, b in zip(cuts, cuts[1:]+[0])]
    assert binary == p*(p+1)
    r = (p-v+w)//w
    k = (r-1).bit_length()
    live = [all_words]
    blocks = []
    for shift in reversed(range(k)):
        upper = []
        for j, on in enumerate(live):
            index = v + (((2*j+1) << shift)*w)
            upper.append(both(on, cuts[index] if index <= p else 0))
        joint = upper[0]
        for bit in upper[1:]:
            joint = either(joint, bit)
        left = invert(joint)
        if digits:
            blocks += [left] * (w << shift)
            live = [both(on, bit) for on in live for bit in (left, joint)]
        else:
            live = [f for on, hi in zip(live, upper) for f in (both(on, left), hi)]
    assert not any(live[r:])
    if digits:
        # Expose every complemented digit, including in a padded tree.
        # One additional position is permanently on.
        offset = 1 + v + w*((1 << k)-1)
        pad = [all_words] + blocks
    else:
        offset = p+1
        prefix = [live[0]]
        for on in live[1:r]:
            prefix.append(either(prefix[-1], on))
        pad = []
        for t in range(1, offset+1):
            last = min(r-1, (offset-v-t)//w)
            pad.append(prefix[last] if last >= 0 else 0)
    # Even a supplier that outputs one everywhere below the lowest legal
    # weight is safely masked. This checker counts only the surrounding gates.
    assert both(cuts[v], all_words) == cuts[v]
    assert neg == k
    tree = 4*((1 << k)-1) if digits else 3*((1 << k)-1) + (r-1)
    assert binary+neg == p*(p+1) + tree + 1
    assert binary+neg <= p*(p+1) + 4*((1 << k)-1)+k+1
    for x in range(1 << p):
        s = x.bit_count()
        idx = max(0, s-v)//w
        assert [i for i, flag in enumerate(live) if flag >> x & 1] == [idx]
        assert ((cuts[v] >> x) & 1) == (s >= v)
        if s >= v:
            wt = s + sum((f >> x) & 1 for f in pad)
            assert wt == offset+(s-v) % w
    return 1 << p


if __name__ == '__main__':
    unused()
    for digits in [False, True]:
        cases = [route(p, v, w, digits) for p in range(1, 13)
                 for v in range(1, p+1) for w in range(1, p+1)]
        print('digits' if digits else 'prefix', 'layouts', len(cases), 'word checks', sum(cases))
