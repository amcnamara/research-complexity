"""Finite structural tests for the two cut certificates and the physical trace.
No truth-table membership search. Run with ordinary (assert-enabled) Python.
"""
from collections import defaultdict
from itertools import product


def words(n):
    return map("".join, product("01", repeat=n))


def blocks(seed_size, projection, limit, group, header="", pad=0):
    """Physical indices of each (first copy, input, reversed copy) group."""
    start = len(header)
    triples = []
    for i in range(0, len(projection), limit):
        coords = projection[i:i+limit]
        end = start + 2*seed_size + len(coords)
        indices = [(start+v, start+seed_size+j, end-1-v) for j, v in enumerate(coords)]
        groups = [indices[j:j+group] for j in range(0, len(indices), group)]
        triples.append((start, end, groups))
        start = end
    return header, start + pad, triples


def first(exterior, middle):
    return next((i for i, (a, b) in enumerate(zip(exterior, middle)) if a != b), None)


def passes(x, y, z):
    j = first(x, y)
    return j is None or j != first(z, y)


def reply(w, layouts):
    for h, m, triples in layouts:
        if len(w) == m and w.startswith(h):
            for start, end, groups in triples:
                for group in groups:
                    if not passes(*zip(*[(w[a], w[b], w[c]) for a, b, c in group])):
                        return 0
            return 1
    return 0


def unsplit(e, y, f, short):
    """All admissible labels, including overlaps."""
    j = first(e, y)
    if j is None:
        yield ("clean",)
    if short:
        for i in range(len(y)):
            if e[:i] == y[:i] and e[i] != f[i]:
                yield (i, e[i])
    elif j is not None:
        if f[j] == y[j]:
            yield (j, y[j])
        for i in range(j):
            if f[i] != y[i]:
                yield (j, i, y[i])


def certificates(w, cut, layouts, short):
    active = [(h, triples) for h, m, triples in layouts if m == len(w)]
    match = [(h, ts) for h, ts in active if w.startswith(h)]
    if not match:
        yield 0, "bad", w[:max((len(h) for h, _ in active), default=0)]
        return
    (h, triples), = match
    intact_bad, factors = set(), []
    for start, end, groups in triples:
        for number, group in enumerate(groups):
            x, y, z = zip(*[(w[a], w[b], w[c]) for a, b, c in group])
            # First position where the three bits are not identical.
            t = next((i for i in range(len(y)) if x[i] != y[i] or z[i] != y[i]), None)
            failed = t is not None and x[t] == z[t]
            if end <= cut or start >= cut:
                if failed:
                    intact_bad.add(end <= cut)
                continue
            if failed:
                yield 0, h, number, (x, y, z)
            if group[-1][1] < cut:
                factors.append(list(unsplit(x, y, z, short)))
            elif group[0][1] >= cut:
                factors.append(list(unsplit(z, y, x, short)))
            else:
                factors.append([] if failed else [(x, y, z)])
    for side in intact_bad:
        yield 0, h, "intact", side
    if not intact_bad:
        for witness in product(*factors):
            yield 1, h, witness


def products():
    # Three eligible layouts at length 11, one at 10. Every other length
    # tested here has a constant reply. These headers are toy prefix codes.
    mixed = [blocks(3, [0, 1, 0, 2], 4, 2, "0"),
             blocks(1, [0]*5, 4, 2, "10"),
             blocks(2, [1, 1, 0, 1], 4, 3, "110"),
             blocks(2, [1, 0, 0], 3, 2, "111")]
    padded = [blocks(2, [1, 0, 1, 1], 4, 2, pad=2)]
    for short in (False, True):
        checked = rectangles = 0
        for layouts, lengths in [(mixed, (0, 1, 2, 9, 10, 11)), (padded, (10,))]:
            for m in lengths:
                for cut in range(m+1):
                    incidence = defaultdict(set)
                    for w in words(m):
                        labels = set(certificates(w, cut, layouts, short))
                        assert {l[0] for l in labels} == {reply(w, layouts)}
                        for label in labels:
                            incidence[label].add((w[:cut], w[cut:]))
                        checked += 1
                    for pairs in incidence.values():
                        # Exact equality with the full product of both projections.
                        assert len(pairs) == len({a for a, _ in pairs}) * len({b for _, b in pairs})
                        rectangles += 1
        print("short" if short else "source", checked, "words with cuts,", rectangles, "products")
    # Removing earlier disagreements loses this passing word.
    assert list(unsplit("01", "00", "11", False)) == [(1, 0, "0")]
    # Tying the exteriors gives equality, even though they are separated by the cut middle.
    for x, y in product(words(5), repeat=2):
        assert passes(x, y, x) == (x == y)
    assert passes("0", "1", "1") and not passes("0", "1", "0")


def walk(seed, data, ruler, header, pad):
    """Use flags on the scanned cell and a forward stream with an end marker."""
    # H for the literal header, D for ignored trailing bits to the left.
    assert not (header and pad)
    tape = [["H", None, None, bit] for bit in header]
    tape += [["D", i == 0, None, "0"] for i in range(pad)]
    tape += [["S", i == 0, i == len(seed)-1, None] for i in range(len(seed))]
    tape += [["R", i == 0, i == ruler-1, None] for i in range(ruler)]
    tape[len(header)+pad].append(bool(pad))
    head, moves = pad, 0
    incoming, choices, out = iter(data + "#"), iter(seed), []

    def move(step):
        nonlocal head, moves
        head += step
        moves += 1
        assert 0 <= head < len(tape)

    while tape[head][0] == "H":
        out.append(tape[head][3])
        move(1)
    held = next(incoming)
    while True:
        while tape[head][0] == "S":
            cell = tape[head]
            if cell[3] is None:
                cell[3] = next(choices)
            out.append(cell[3])
            move(1)
        while True:
            assert tape[head][0] == "R" and held != "#"
            out.append(held)
            held = next(incoming)
            if held == "#" or tape[head][2]:
                break
            move(1)
        while tape[head][0] == "R":
            move(-1)
        while True:
            assert tape[head][0] == "S"
            out.append(tape[head][3])
            if tape[head][1]:
                break
            move(-1)
        if held == "#":
            break
    # The initial seed flag encodes whether any padding is present.
    if tape[head][4]:
        while True:
            move(-1)
            assert tape[head][0] == "D"
            out.append(tape[head][3])
            if tape[head][1]:
                break
    assert next(choices, None) is None
    return "".join(out), moves


def traces():
    checked = 0
    for P, ndata, limit in product((1, 2, 3), range(1, 8), (1, 2, 4)):
        pi = [(i*i+1) % P for i in range(ndata)]
        B = (ndata + limit - 1)//limit
        for h, pad in [("11010", 0), ("", 0), ("", 3)]:
            layout = blocks(P, pi, limit, 2, h, pad)
            for s, data in product(words(P), words(ndata)):
                w, moves = walk(s, data, limit, h, pad)
                expected = "".join(s + data[i:i+limit] + s[::-1]
                                   for i in range(0, ndata, limit))
                assert w == h + expected + "0"*pad
                assert moves == len(h) + pad + 2*(ndata+(P-1)*B)
                assert reply(w, [layout]) == (data == "".join(s[i] for i in pi))
                checked += 1
    print(checked, "local traces")


def ceildiv(n, d):
    return (n+d-1)//d


def accounting():
    """Both ends of each plateau of k at sampled n, without constructing tables."""
    lengths = set()
    checked = 0
    for n in [3072, 3073, 3328, 4095, 4096, 4097, 6911, 6912, 8191, 8192,
              8193, 16383, 16384, 16385, 31999, 32000, 32768, 65535, 65536, 65537]:
        ell, N = (n-1).bit_length(), 1 << n
        lam = n.bit_length()
        p, g = n//32, n//(32*ell)
        B = ceildiv(N, p*g)
        per_header = 3 + (1 << (3*p))*(g + (1+2*p+2*p*p)**g)
        assert per_header**2 <= N
        k = 1
        while 256*n*k**3 <= n*n:
            lo = max(256*n*ell, 256*n*k**3)
            hi = min(n*n, 256*n*(k+1)**3 - 1)
            for S in sorted({lo, hi}) if lo <= hi else []:
                f = (ceildiv(n*k, ell)-1).bit_length()
                j = (k*ell-1).bit_length()
                P = 1 << (f+2*j)
                assert f+j < n and P*32 < S*ell
                horner = 13*(ceildiv(n-f-j, f)*f*f + ceildiv(f, j)*j*j)
                h = 1 << (ell.bit_length()-2)
                library = 3*h*(1 << h)+f+2*j
                assert P % h == 0
                tree = 3*(P//h - 1)
                assert 8*horner <= S and 8*library <= S and 8*tree <= 3*S
                code = "1"*lam + "0" + format(n, f"0{lam}b") + format(S, f"0{2*lam}b")
                assert len(code) == 4*lam+1
                size = N + 2*P*B
                m = len(code) + size
                padded = size + (int(code[::-1], 2)-size) % (1 << len(code))
                assert max(m, padded) <= N*N and padded not in lengths
                assert bin(padded)[2:][::-1].startswith(code)
                lengths.add(padded)
                u = m.bit_length()-1
                # Uniform upper bound using all potential headers and a rounded sqrt.
                cost = (1+u)**3 * (1 << ceildiv(u+1, 2)) + (1 << (4*u.bit_length()+1))
                assert cost <= m
                checked += 1
            k += 1
    print(checked, "parameter pairs")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    products()
    traces()
    accounting()
