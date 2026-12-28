"""Exercise local.md with actual interior enumeration on tiny signed instances.

The reader's work head moves forward at each fresh request and makes a
backward detour on a held symbol before advancing. Site tags stay local.
The parser can remember the two small signed names in finite control.
"""
from collections import defaultdict
from itertools import combinations, product
from random import Random


M, C = 2, 2
N = 5*M+4*C
MARK = 2
ROW, COL, PAY, END = range(4)
INIT = ((-1, 0), (-1, 0), 0)


def accept_bit(r, c):
    return ((r//2) if c//2 == 0 else 0) ^ (r % 2) ^ (c % 2)


def transition(state, tag, bit):
    """One fresh arrival. After both pairs close, retain only parity."""
    r, c, par = state
    kind, name = tag
    if kind == END:
        return "accept" if bit == MARK and r[1] == c[1] == 2 and par == 0 else None
    if bit == MARK:
        return None
    if bit == 0:
        return state
    if kind == PAY:
        return r, c, par ^ 1
    old, count = r if kind == ROW else c
    if count >= 2 or (count and name != old):
        return None
    if kind == ROW:
        r = (name, count + 1)
    else:
        c = (name, count + 1)
    if r[1] == c[1] == 2:
        par ^= accept_bit(r[0], c[0])
        r = c = (-1, 2)
    return r, c, par


def signed(tags, word):
    """Definition, independent of the parser. Short or long inputs reject."""
    if len(word) != N:
        return False
    hits = [[name for (kind, name), bit in zip(tags, word) if bit and kind == k]
            for k in (ROW, COL, PAY)]
    r, c, pay = hits
    return (len(r) == len(c) == 2 and r[0] == r[1] and c[0] == c[1]
            and len(pay) % 2 == accept_bit(r[0], c[0]))


def parse(tags, word):
    state = INIT
    for k, bit in enumerate((*word, MARK)):
        state = transition(state, tags[k], bit)
        if state is None:
            return False
        if state == "accept":
            return True
    return False


def increment(z, i):
    return z[:i] + (z[i]+1,) + z[i+1:]


def trace(tags, hit, lo, hi):
    """Trace an accepted tuple. Tags at sites are the only layout information."""
    inside = lambda k: lo <= k <= hi
    one = set(hit)
    idx = 0
    vector = (0,)*5
    state = INIT
    events = []
    scratch = {}
    row = min(k for k in hit if tags[k][0] == ROW)
    col = next(tags[k][1] for k in hit if tags[k][0] == COL)
    assert inside(row)
    designated = hit.index(row)
    # Record the input at the receiving side after each crossing. During
    # detours it is still held. A fresh arrival updates the count phase.
    for k in range(N+1):
        symbol = MARK if k == N else int(k in one)
        if k > 0 and inside(k-1) != inside(k):
            events.append((k-lo if inside(k) else k-1-lo, 0, state, symbol, idx))
        if symbol == 0 and not inside(k):
            vector = increment(vector, idx)
        idx += int(symbol == 1)
        state = transition(state, tags[k], symbol)
        if symbol == MARK:
            assert state == "accept"
            break
        scratch[k] = symbol
        if inside(k-1) != inside(k):
            edge = k-lo if inside(k) else k-1-lo
            events.append((edge, 1, state, symbol, idx))
            events.append((edge, 2, state, symbol, idx))
        assert scratch[k] == symbol
    return (col, designated, tuple(events)), vector


def interiors(segment, starting, key):
    """Realize the inside without seeing exterior tags, tapes or lengths.

    Relative coordinate 0 is the first inside site. Motion is monotone
    between detours, so the entry on the left and exit on the right are
    unique. An outside visit held just after exit can return briefly.
    """
    _, designated, events = key
    last = len(segment)-1
    if starting:
        init, required, phase = INIT, None, 0
    else:
        edge, stage, init, required, phase = events[0]
        assert edge == stage == 0
    for choice in product((0, 1), repeat=sum(tag[0] != END for tag in segment)):
        if required is not None and choice[0] != required:
            continue
        state, idx = init, phase
        counts = (0,)*5
        marked = False
        steps = 0 if starting else 1
        for k, tag in enumerate(segment):
            bit = MARK if tag[0] == END else choice[k]
            if bit == 0:
                counts = increment(counts, idx)
            if bit == 1:
                marked |= idx == designated
                idx += 1
                if idx > 4:
                    break
            state = transition(state, tag, bit)
            if state is None:
                break
            if bit == MARK:
                if state == "accept" and marked and idx == 4 and steps == len(events):
                    yield counts
                break
            # The departing held step and the return on the first site.
            written = bit
            if k == 0:
                detour = ((0, 1, state, bit, idx), (0, 2, state, bit, idx))
                if events[steps:steps+2] != detour:
                    break
                steps += 2
            assert written == bit
            if k == last:
                edge, stage, want, _, total = events[steps]
                if marked and (edge, stage, want, total) == (last, 0, state, idx):
                    # Further exterior detours enter this site in phase 2
                    # without reading a new bit or modifying its scratch.
                    tail = events[steps+1:]
                    assert not tail or (len(tail) == 2 and tail[0][:2] == (last, 1)
                                        and tail[1] == (last, 2, *tail[0][2:]))
                    yield counts


def recover(segment, starting, lists, columns):
    out = set()
    for key, vecs in lists.items():
        col, marked, _ = key
        assert len(vecs) <= 2*C
        for inside in interiors(segment, starting, key):
            for outside in vecs:
                counts = [a+b for a, b in zip(inside, outside)]
                if sum(counts) != N-4:
                    continue
                hits = tuple(sum(counts[:i+1])+i for i in range(4))
                if not set(columns[col]).issubset(hits):
                    continue
                if hits[marked] != min(set(hits)-set(columns[col])):
                    continue
                out.add(hits)
    return out


def main():
    data = [(k, i) for k in [COL, ROW] for i in range(4) for _ in range(2)] + [(PAY, 0)]*M
    rng = Random(713)
    total, queries, merged, outside, holds = 0, 0, 0, 0, 0
    for iteration in range(12):
        if iteration:
            rng.shuffle(data)
        tags = data + [(END, 0)]
        columns = {c: tuple(i for i, tag in enumerate(tags) if tag == (COL, c))
                   for c in range(2*C)}
        words = []
        for hit in combinations(range(N), 4):
            word = tuple(int(i in hit) for i in range(N))
            assert signed(tags, word) == parse(tags, word)
            if signed(tags, word):
                words.append(hit)
                assert not parse(tags, word[:-1]) and not parse(tags, (*word, 0))
        assert len(words) == 2*M*C
        for _ in range(200):
            test = tuple(rng.randrange(2) for _ in range(N))
            assert signed(tags, test) == parse(tags, test)
        for length in [1, 3, 6, 9]:
            for lo in range(N+2-length):
                hi = lo + length - 1
                for cap in [3, 6, 12]:
                    expected = set()
                    lists = defaultdict(set)
                    for hit in words:
                        first = min(i for i in hit if tags[i][0] == ROW)
                        if not lo <= first <= hi:
                            continue
                        key, vector = trace(tags, hit, lo, hi)
                        if len(key[2]) <= cap:
                            lists[key].add(vector)
                            expected.add(hit)
                            holds += int(any(ev[1] and ev[3] for ev in key[2]))
                    got = recover(tags[lo:hi+1], lo == 0, lists, columns)
                    assert got == expected, (got, expected, lo, hi)
                    total += len(got)
                    queries += 1
                    merged += len(got)-len(lists)
                    outside += int(lo != 0 and bool(got))
    assert merged and holds and outside
    print("window queries", queries, "reports", total, "shared keys beyond first", merged,
          "outside starts with reports", outside, "held-one crossings in runs", holds)


if __name__ == "__main__":
    main()
