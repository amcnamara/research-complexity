"""Finite adverse tests for density.md at e9efbae3f. Run with Python 3."""
from collections import Counter, defaultdict
from itertools import groupby, product
from math import isqrt
from typing import NamedTuple


W = 4
# A nonblank prepared tape. The test input is the part following the cut.
initial = tuple(int(x % W == 3) for x in range(13))


class Step(NamedTuple):
    start: tuple  # head, state, cursor, exposed letter
    old: int
    new: int
    end: tuple


def trace(word, heavy):
    """One tiny deterministic transducer per fixed heavy value, no observer."""
    tape = list(initial)
    steps = []
    cursor = x = 0
    state = (0, 0)

    def port():
        return x, state, cursor, word[cursor] if cursor < 12 else -1

    def act(y, dest, advance=False, write=None):
        nonlocal x, state, cursor
        src = port()
        old = tape[x]
        new = old if write is None else write
        tape[x] = new
        assert abs(x - y) <= 1
        x, state, cursor = y, dest, cursor + int(advance)
        steps.append(Step(src, old, new, port()))

    # The finite control makes a round trip carrying the next letter past
    # the two joins. The departure that consumes it can be delayed.
    for p in range(12):
        if p in (4, 8):
            act(p - 1, (p, 1))
            act(p, (p, 2))
        if word[p]:
            act(p, (p, 3))
        act(p + 1, (p + 1, 0), True, word[p])
    read = tuple(steps)
    steps.clear()
    # Extra trips straddle both ends of some tiles. Internal trips depend
    # on the marker image. Local waits also change and restore a symbol.
    for p in range(12, 0, -1):
        pc = 24 - p
        if tape[p]:
            act(p, (pc, 1), write=0)
            act(p, (pc, 2), write=1)
            if p % W == 1:
                act(p + 1, (pc, 3))
                act(p, (pc, 4))
        if p % W in (0, 3):
            for z in range(heavy):
                act(p - 1, (pc, 5 + 2*z))
                act(p, (pc, 6 + 2*z))
        act(p - 1, (pc + 1, 0))
    return read, tuple(steps)


def edge(s):
    x, y = s.start[0], s.end[0]
    return max(x, y) if x != y else None


def observe(word, run, R, D):
    read, post = run
    p = 0
    for z, s in enumerate(read):
        p += edge(s) is not None
        if p == R:  # wins a tie on arrival
            return 'read', read[:z+1], (), Counter()
    count = Counter()
    for z, s in enumerate(post):
        e = edge(s)
        if e is None:
            continue
        count[e] += 1
        paid = sum(word[x] != initial[x] and min(count[x], count[x+1]) >= 3
                   for x in range(12))
        bill = sum(min(v, W) for v in count.values())
        if paid >= 2 and bill >= 2*D:
            if bill == 2*D and count[e] <= W:
                return 'span', read, post[:z+1], count
            assert paid <= 3
            return 'site', read, post[:z+1], count
    assert paid < 2 or bill < 2*D
    return ('site' if paid < 2 else 'span'), read, post, count


def visits(seq, region):
    return tuple((inside, tuple(group)) for inside, group in
                 groupby(seq, key=lambda s: s.start[0] in region))


def record(word, obs, k, omit=''):
    tag, read, post, count = obs
    a, b = k*W, (k+1)*W
    tile = range(a, b)
    before = tuple(seg for inside, seg in visits(read, tile) if inside)
    # Only consider suppliers with a consumed character.
    if not any(v[0].start[2] < v[-1].end[2] for v in before):
        return None
    def port(q):
        return q[:3] if omit == 'held' else q

    def header(v):
        pos = [s.start[0] for s in v] + [v[-1].end[0]]
        return (port(v[0].start), port(v[-1].end),
                sum(edge(s) is not None for s in v), min(pos), max(pos))

    part = range(a, a)
    if tag == 'site':
        low = [e for e in range(a, b+1) if count[e] < 3]
        if len(low) >= 2:
            part = range(low[0], low[-1])
    if tag == 'span' and k == 1 and max(count[a], count[b]) < W:
        part = tile
    snapshot = ()
    if tag != 'read' and omit != 'image':
        snapshot = tuple(x for x in tile if x not in part and word[x] != initial[x])
    after = tuple(v for inside, v in visits(post, part) if inside)
    key = (tag, k, part, tuple(map(header, before)), port(read[-1].end),
           snapshot, tuple((v[0].start, v[-1].end) for v in after),
           bool(post and post[-1].end[1] == (24, 0)))
    return key, before, after


def splice(seq, part, fragments):
    it = iter(fragments)
    out = []
    for inside, v in visits(seq, part):
        out.extend(next(it) if inside else v)
    assert next(it, None) is None
    return tuple(out)


def matches(mix, heavy, read, post, tag):
    # Do not compare the newly exposed letter until actually inspected.
    # Compare the timing only against the recomputed run on the mixture.
    actual_read, actual_post = trace(mix, heavy)
    if tag != 'read' and len(actual_read) != len(read):
        return False
    for predicted, actual in ((read, actual_read), (post, actual_post)):
        if len(actual) < len(predicted):
            return False
        for s, t in zip(predicted, actual):
            if s[:3] != t[:3] or s.end[:3] != t.end[:3]:
                return False
    return True


def exchanges():
    stats = Counter()
    words = [tuple(0 if x % W == 2 else bits[x - (x+1)//4] for x in range(12))
             for bits in product((0, 1), repeat=9)]
    assert len(set(words)) == 512
    for heavy, R, D in [(1, 5, 3), (1, 16, 3), (1, 30, 4), (1, 30, 11),
                        (1, 30, 30), (2, 30, 12), (2, 30, 30)]:
        index = defaultdict(list)
        obs = {w: observe(w, trace(w, heavy), R, D) for w in words}
        for w, o in obs.items():
            for k, omit in product(range(3), ('', 'held', 'image')):
                rec = record(w, o, k, omit)
                if rec:
                    index[omit, rec[0]].append((w, rec[1], rec[2]))
        for w, o in obs.items():
            tag, read, post, count = o
            for omit in ('', 'held', 'image'):
                mix, pre, later = list(w), read, post
                removed = set()
                changes = 0
                for k in (0, 1, 2):
                    rec = record(w, o, k, omit)
                    if not rec:
                        continue
                    key = rec[0]
                    opts = index[omit, key]
                    a, b = k*W, (k+1)*W
                    donor, before, after = opts[0]
                    if donor[a:b] == w[a:b]:
                        donor, before, after = opts[-1]
                    if donor[a:b] == w[a:b]:
                        continue
                    changes += 1
                    for v in before:
                        i, j = v[0].start[2], v[-1].end[2]
                        mix[i:j] = donor[i:j]
                    pre = splice(pre, range(a, b), before)
                    later = splice(later, key[2], after)
                    removed.update(range(a, b))
                valid = matches(tuple(mix), heavy, pre, later, tag)
                if omit:
                    stats['bad_without_'+omit] += not valid
                    continue
                assert valid
                stats['tested'] += 1
                if post and post[-1].end[1] == (24, 0):
                    assert trace(tuple(mix), heavy)[1] == later
                    stats['terminal'] += 1
                if tuple(mix) == w:
                    continue
                stats[tag] += 1
                stats['multiple'] += changes > 1
                stats['different_duration'] += len(pre)+len(later) != len(read)+len(post)
                stats['different_return_moves'] += sum(edge(s) is not None for s in later) != sum(count.values())
                stats['hold_stop'] += tag == 'read' and read[-1].end[2] < 12
                stats['tie'] += tag == 'read' and read[-1].end[2] == 12
                assert [edge(s) for s in read if edge(s) is not None] == [
                    edge(s) for s in pre if edge(s) is not None]
                assert mix[read[-1].end[2]:] == list(w[read[-1].end[2]:])
                # Test the original histories on every unmodified departure site.
                assert [s for s in later if s.start[0] not in removed] == [
                    s for s in post if s.start[0] not in removed]
                for x in range(12):
                    if min(count[x], count[x+1]) < 3 or w[x] == initial[x]:
                        continue
                    if {x-1, x, x+1}.isdisjoint(removed):
                        assert mix[x] == w[x]
                        assert sum(s.start[0] == x and edge(s) is not None for s in later) >= 3
                        stats['protected'] += 1
    for k in ('read', 'span', 'site', 'multiple', 'different_duration',
              'different_return_moves', 'hold_stop', 'tie', 'terminal', 'protected',
              'bad_without_held', 'bad_without_image'):
        assert stats[k], (k, stats)
    print('Replay', dict(sorted(stats.items())))


def ceildiv(x, y):
    return (x+y-1)//y


def budgets():
    # Exact S, since n = degree * exponent and mu = 1/degree.
    cases = indices = 0
    C = 64
    for degree, exponent in product((9, 16, 23), (216, 315, 460)):
        n = degree*exponent
        B = 1 << (n-1)
        Z = (1 << exponent)*exponent
        Q = 1 << ((Z.bit_length()-1)//2-8)
        t = isqrt(Q*Q//n)
        H = Q*(Q//t)
        m = ceildiv(32*Z, H)
        assert H % Q == 0 and 32*Z <= m*H <= 33*Z
        assert n*t <= 2*H and t*H <= Q**2 <= 2*t*H
        d = 4*degree
        lost = d*(H//Q)**2
        excluded = 1
        price = n*n*ceildiv(B, H)
        split = (n+1)*H
        for i in range(1, n+1):
            j = i*C
            if j**13 > t:
                break
            indices += 1
            R = B*t//j**12
            D = B*H//j**10
            u = ceildiv(H, j**4)
            assert D >= R >= B
            worst = 0
            for p in sorted({0, B-1, B, 2*B-1, 2*B, 3*B, 4*B, 8*B-1, R//2, R-1, R}):
                assert p <= R
                cases += 1
                a = 1 + p//B
                ell = (2*a-1).bit_length()
                W = j**4*a*H
                V = j**3*W
                h = V//H
                r = ceildiv(B, j**14*a*ell)
                assert h*j**5 <= 2*t and V*j**5 <= 2*Q**2
                assert m*(W+2) < r and m*(W+1)*W < D
                assert p*j**4*H <= B*W
                assert h*n*p*j**9 <= 2*B*W
                assert h*D*j**7 <= B*W
                assert h*r*ell*j**7 <= 2*B
                assert u*j**4 <= 2*H
                # Test the displayed terms of (5), not an unspecified
                # constant in the asymptotic bound. Maximize each index
                # separately so the measured loads need not agree.
                copied = h*(n*(1+ceildiv(p, W)) + i*W + i*ceildiv(D, W)
                            + r*(i + (2*j-1).bit_length() + ell))
                local = ceildiv(B, H)*i*(1+u)
                worst = max(worst, copied+local)
            price += worst
            # The last p is R and maximizes V.
            excluded += h
            lost += 3*d*(H//Q)*(V//Q)
            split += 2*B//j**4
        assert lost*4 < H and excluded*m*2*H < B
        assert price*128 < B and split*4 < B
    print('Exact budgets', indices, 'included indices,', cases, 'loads')


if __name__ == '__main__':
    exchanges()
    budgets()
