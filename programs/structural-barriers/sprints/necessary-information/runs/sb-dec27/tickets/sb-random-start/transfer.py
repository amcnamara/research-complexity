"""Logical oracle, arbitrary layouts, and the two scans with opposite defaults."""
from collections import Counter
from itertools import combinations
from random import Random


def bits(x, n):
    return tuple((x >> i) & 1 for i in range(n))


def named_example():
    # Four digits. Strength three is deliberately stronger than the toy cutoff.
    m, w = 16, 16
    full = (1 << m)-1
    a = [sum(((x >> j) & 1) << x for x in range(m)) for j in range(4)] + [0]
    b = a.copy()
    red = sum(1 << x for x in range(0, m, 2))
    for i in range(w):
        for key in range(256):
            v = sum(((key >> j) & 1) << (2*j+1) for j in range(8))
            if i < 3:
                v |= sum((j.bit_count() % 2) << (2*j) for j in range(8))
            u = v ^ (red if i < 3 else 0)
            if v not in a and full ^ v not in a and u not in b and full ^ u not in b:
                a.append(v)
                b.append(u)
                break
        else:
            raise AssertionError("missing legal column")
    checked = 0
    for k in range(4):
        for subset in combinations(range(len(a)), k):
            for pattern in range(1 << k):
                def count(table):
                    v = full
                    for i, z in enumerate(subset):
                        v &= table[z] if (pattern >> i) & 1 else full ^ table[z]
                    return v.bit_count()
                assert count(a) == count(b)
                checked += 1
    print("toy profile patterns", checked)
    return [list(zip(*(bits(col, m) for col in table))) for table in (a, b)]


def layouts(A, B, gen, kind):
    m, c = len(A), len(A[0])
    R = {x for x in range(m) if A[x] != B[x]}
    old = [(k, name, j) for k, size in [('row', m), ('col', c)]
           for name in range(2 * size) for j in range(2)]
    old += [('pay', x, 0) for x in range(m)]
    red = lambda tag: tag[0] == 'row' and tag[1]//2 in R
    if kind == 0:
        old.reverse()
    else:
        gen.shuffle(old)
    fresh = iter(sorted(tag for tag in old if red(tag)))
    new = [next(fresh) if red(tag) else tag for tag in old]
    assert sorted(new) == sorted(old)
    return old, new, R


def masks(layout, tag):
    return [sum(1 << i for i, (k, s, _) in enumerate(layout) if k == tag and s == j)
            for j in sorted({s for k, s, _ in layout if k == tag})]


def oracle(table, layout):
    rows, cols = masks(layout, "row"), masks(layout, "col")
    payload = sum(masks(layout, "pay"))
    expected = {r | c: table[x//2][z//2] ^ (x & 1) ^ (z & 1)
                for x, r in enumerate(rows) for z, c in enumerate(cols)}

    def run(word, length):
        return int(length == len(layout) and
                   expected.get(word & ~payload, -1) == (word & payload).bit_count() % 2)
    return run, rows, cols, payload


def prepare(B, layout, R, q):
    # No row names on the scan strip. Red data are in local block records.
    seen = Counter()
    pieces = []
    for place, (tag, name, cp) in enumerate(layout):
        if tag == 'row':
            tag = 'red' if name//2 in R else 'blue'
        block = name//2//q if tag == 'red' else None
        if place % q == 0 or (block is not None and seen[block] == 0):
            pieces.append([block, seen[block], [], []])
        if block is not None:
            # A cut at a multiple of q can split a red block. A piece
            # may have a nonred prefix before its first continuing red slot.
            if pieces[-1][0] is None:
                pieces[-1][0:2] = block, seen[block]
            assert pieces[-1][0] == block
            seen[block] += 1
        info = (name & 1) if tag == 'red' else name if tag == 'col' else 0
        pieces[-1][2].append((tag, info, cp if tag in ('col', 'red') else 0))
    for block, _, _, data in pieces:
        if block is not None:
            for x in range(q*block, q*block+q):
                data.append(B[x] if x in R else None)
    assert all(len(s) <= q for _, _, s, _ in pieces)
    assert len(pieces) <= (len(layout)+q-1)//q + len(B)//q
    return pieces


def scan(pieces, word, length):
    # Both deterministic completions see the same flags, even after an error.
    col = mark = None
    full = bad = blue = False
    state = par = sign = pos = 0
    for p, (_, _, strip, _) in enumerate(pieces):
        for offset, (kind, name, cp) in enumerate(strip):
            if pos >= length:
                return 0, 0
            bit = (word >> pos) & 1
            pos += 1
            if kind == "pay":
                par ^= bit
            elif kind == "blue":
                blue |= bool(bit)
            elif kind == "col" and bit:
                if col is None:
                    col = (name, cp)
                elif full or col != (name, 1-cp):
                    bad = True
                else:
                    full = True
            elif kind == "red":
                if state == 1:
                    bad |= not bit or cp != 1
                    state = 2
                elif bit and state == 0:
                    mark = (p, offset)
                    sign = name
                    bad |= cp != 0
                    state = 1
                elif bit:
                    bad = True
    if pos != length:
        return 0, 0
    if state == 0:
        return 0, 1
    if bad or blue or state != 2 or not full:
        return 0, 0
    p, offset = mark
    _, start, tags, data = pieces[p]
    r = (start + sum(k == "red" for k, _, _ in tags[:offset]))//4
    selected = [row for row in data if row is not None][r]
    value = int(par == selected[col[0]//2] ^ (col[0] & 1) ^ sign)
    return value, value


def experiment(A, B, q, runs, exhaustive=False):
    gen = Random(4109)
    stats = Counter()
    N = 5*len(A) + 4*len(A[0])
    for kind in range(runs):
        old, new, R = layouts(A, B, gen, kind)
        source, *_ = oracle(A, old)
        target, rows, cols, pay = oracle(B, new)
        pieces = prepare(B, new, R, q)
        stats["pieces"] += len(pieces)
        piece_id = [i for i, (_, _, strip, _) in enumerate(pieces) for _ in strip]
        stats["split"] += sum(len({piece_id[i] for i in range(N) if (mask >> i) & 1}) > 1
                              for j, mask in enumerate(rows) if j//2 in R)

        def check(x, length=N):
            answer = target(x, length)
            values = (source(x, length), *scan(pieces, x, length))
            assert sum(v != answer for v in values) <= 1
            if length != N or any(x & rows[2*j+s] for j in R for s in range(2)):
                assert values[1:] == (answer, answer)
            else:
                assert values == (answer, 0, 1)
            stats["words"] += 1
            stats["positive"] += answer
            for j, v in enumerate(values):
                stats["wrong"+str(j)] += int(v != answer)
            if length == N and x.bit_count() == 4 and not answer and values[2]:
                stats["false-four"] += 1
        if exhaustive:
            for x in range(1 << N):
                check(x)
        else:
            for r in rows:
                for c in cols:
                    check(r | c)
                    check(r | c | (gen.getrandbits(N) & pay))
                    check((r | c) ^ (1 << gen.randrange(N)))
        for pos in range(N):
            check(gen.getrandbits(pos), pos)
            check(gen.getrandbits(N+pos+1), N+pos+1)
    if R and len(R) < len(B):
        assert stats["split"] and stats["false-four"] and all(stats["wrong"+str(j)] for j in range(3))
    print("m", len(B), "red", len(R), "layouts", runs, dict(stats))


if __name__ == "__main__":
    # Reduced two-row selector model for exhaustive malformed words.
    for b in [[(1,), (1,)], [(1,), (0,)], [(0,), (0,)]]:
        experiment([(1,), (1,)], b, 1, 3, True)
    X, Y = named_example()
    experiment(X, Y, 4, 12)
