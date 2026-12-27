"""Step-level controls for the coordinate-dependent selector in carry.md."""
from itertools import product
from random import Random
from paths import Port, Step


def chunks(x, w):
    c = w.bit_length()-1
    return tuple(x[i:i+c] for i in range(0, len(x), c))


def protect(y, w):
    """Pick a finite example and check every ordered pair at each layer."""
    rng = Random(731)
    state = dict.fromkeys(y, 0)
    live = {}
    masks = []
    for row in zip(*(chunks(x, w) for x in y), strict=True):
        values = dict(zip(y, row))
        for _ in range(1000):
            inc = {a: rng.getrandbits(w) for a in sorted(set(row))}
            if any(bits & ~inc[values[r]] == 0 for (_, r), bits in live.items()):
                continue
            nxt = {x: state[x] ^ inc[values[x]] for x in y}
            new = {(x, r): (nxt[x] ^ nxt[r]) & ~inc[values[r]]
                   for x, r in product(y, repeat=2) if values[x] != values[r]}
            if any(8*bits.bit_count() < w for bits in new.values()):
                continue
            live.update(new)
            for (x, r), bits in live.items():
                assert bits and (nxt[x] ^ nxt[r]) & bits == bits
            state = nxt
            masks.append(inc)
            break
        else:
            raise AssertionError('finite sample failed to find masks')
    assert len(set(state.values())) == len(y)
    return masks


def run(x, w, masks):
    c = w.bit_length()-1
    m = w+c+1
    phase, head, cursor, tape = 'start', 0, 0, 0
    trace = []

    def port():
        return Port(phase, head, cursor, (x+'#')[cursor])

    def step(move, new=None, write=None, advance=0):
        nonlocal phase, head, cursor, tape
        before, read = port(), (tape >> head) & 1
        val = read if write is None else write
        tape ^= (read ^ val) << head
        head += move
        assert head >= 0
        phase, cursor = new or phase, cursor+advance
        trace.append(Step(before, port(), read, val))

    def walk(target, new):
        assert target != head
        direction = (1 if target > head else -1)
        while head != target:
            step(direction, new if head+direction == target else None)

    walk(m, 'begin')
    spans = []
    for i, packet in enumerate(chunks(x, w)):
        direction = 1 if i % 2 == 0 else -1
        start, source = len(trace), head
        dest = source+(w+1)*direction
        step(-direction, 'save')
        for j in range(len(packet)):
            bit = int(port().symbol)
            step(0, 'delay' if bit else 'resume', bit)
            if bit:
                at = head
                walk(head-direction*(1 << (len(packet)-1-j)), 'delay-back')
                walk(at, 'resume')
            if j+1 < len(packet):
                step(-direction, 'save', advance=1)
            else:
                walk(source, 'cross')
        s = int(packet, 2)
        assert len(trace)-start == 3*len(packet)+2*s
        step(direction)
        while head != dest:
            col = head-m-1
            update = (masks[i][packet] >> col) & 1
            step(direction, 'pad' if head+direction == dest else None,
                 ((tape >> head) & 1) ^ update)
        walk(dest+direction*((1 << c)-s), 'pad-back')
        walk(dest, 'finish')
        step(0, 'begin', advance=1)
        assert len(trace)-start == 3*len(packet)+w+2+(2 << c)
        spans.append((start, len(trace)))
    step(0, 'yes')
    return tuple(trace), spans


def audit(y, w, masks):
    timed, configs = {}, {}
    paths = {}
    for x in y:
        p, spans = run(x, w, masks)
        tape, port = 0, p[0].before
        for t, s in enumerate(p):
            assert port == s.before
            assert ((tape >> port.head) & 1) == s.read
            key = (t, port, s.read)
            assert timed.setdefault(key, s.action()) == s.action()
            assert configs.setdefault((port, tape), s.action()) == s.action()
            tape ^= (s.read ^ s.write) << port.head
            port = s.after
        paths[x] = p
    return paths, spans


def core_test(y, w, masks):
    """Necessary conditions, keeping every reference value possible in the
    time gap. Drop all constraints on the margins in this test.
    """
    m = w + (w.bit_length()-1) + 1
    packets = [sorted(set(row)) for row in zip(*(chunks(x, w) for x in y), strict=True)]
    paths, spans = audit(y, w, masks)

    def table(trace):
        return [[(t, trace[t]) for t in range(a, b)
                 if trace[t].before.head == m+1+j][0] for a, b in spans for j in range(w)]

    images = {x: table(p) for x, p in paths.items()}
    trials = 0
    for parts in product(*packets):
        z = ''.join(parts)
        desired = table(run(z, w, masks)[0])
        for r in y:
            ref = images[r]
            trials += 1
            # A shifted row must have a single owner for all its visits.
            eligible = []
            for i in range(len(parts)):
                sl = slice(i*w, (i+1)*w)
                if desired[sl.start][0] == ref[sl.start][0]:
                    eligible.append(y)
                else:
                    eligible.append([x for x in y if images[x][sl] == desired[sl]])
            # For each column separately propagate possible last owners.
            # Allow different choices among eligible actors per column,
            # even on a shifted row if they supply the same whole row.
            for j in range(w):
                last = None
                for i, candidates in enumerate(eligible):
                    k = i*w+j
                    t, s = desired[k]
                    actors = {x for x in candidates if images[x][k] == desired[k]}
                    if last is not None:
                        values = {ref[k][1].read}
                        if desired[k-w][0] < ref[k-w][0]:
                            values.add(ref[k-w][1].read)
                        if ref[k][0] < t:
                            values.add(ref[k][1].write)
                        if s.read not in values:
                            actors &= last
                    last = actors
                    if not actors:
                        break
                if not last:
                    break
            else:
                assert z in y, (r, z)
                continue
            assert z not in y
    print('protected core, words / width / pairs', len(y), w, trials)


def unprotected():
    # Column one has weight 1. The reference flips it after the early visit.
    y = ('00001', '01000', '10000')
    d, r, e = y
    masks = [{'0': 0, '1': b} for b in (2, 1, 0, 0, 3)]
    paths, spans = audit(y, 2, masks)
    z = '00000'
    hybrid, _ = run(z, 2, masks)
    labels = [d]*spans[0][0]
    left = 4
    for i, (a, b) in enumerate(spans):
        for t in range(a, b):
            h = hybrid[t].before.head
            if i < 2:
                donor = d
            elif h == left+1:
                donor = e
            elif h == left+2:
                donor = r
            elif i == 2 or (i == 3 and h >= left+3):
                donor = d
            else:
                donor = r
            labels.append(donor)
    labels.append(r)
    assert z not in paths and len(labels) == len(hybrid)
    ref = paths[r]
    tape, rtape, seen, cuts = 0, 0, {}, [0]
    skew = 0
    for t, (s, owner) in enumerate(zip(hybrid, labels)):
        assert s == paths[owner][t]
        if t and labels[t-1] != owner:
            assert hybrid[t-1].after == s.before == ref[t].before
        j = s.before.head
        assert (tape >> j) & 1 == s.read
        if j in seen and labels[seen[j]] != owner:
            assert any((v >> j) & 1 == s.read for v in cuts[seen[j]+1:t+1])
            if (rtape >> j) & 1 != s.read:
                skew += 1
        tape ^= (s.read ^ s.write) << j
        rtape ^= (ref[t].read ^ ref[t].write) << ref[t].before.head
        seen[j] = t
        cuts.append(rtape)
    assert skew
    print('unprotected splice', z, 'steps / early handoffs', len(labels), skew)


if __name__ == '__main__':
    for w in (16, 32):
        a = w.bit_length()-1
        # A pair of changes can be separated by multiple equal rows.
        data = ('00000', '01001', '11000', '00010', '10111', '10011')
        y = tuple(''.join(b*a for b in x) for x in data)
        core_test(y, w, protect(y, w))
    unprotected()
