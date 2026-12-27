"""Check positions, schedule and uniqueness of equality transcripts.
No input decision procedure is used. A lane (j,t) has source t and
destination t+2**j. In padded layouts positions retain a zero flag.
"""
from collections import Counter
from itertools import product


def edges(n):
    return {(j, t) for j in range(max(n-1, 0).bit_length()) for t in range(n-(1 << j))}


def recover(size):
    # 2*E(n) strictly increases from n=1 on.
    n = 1
    while 2*len(edges(n)) < size:
        n += 1
    return n if 2*len(edges(n)) == size else None


def direct(n, stats):
    p = (n-1).bit_length()
    pairs = edges(n)
    sources = [(j, t) for t in range(n) for j in range(p) if t+(1 << j) < n]
    targets = [(j, i-(1 << j)) for i in range(n) for j in range(p) if (1 << j) <= i]
    size = len(sources)
    assert size == n*p - (1 << p) + 1 and recover(2*size) == n
    assert sorted(sources) == sorted(targets) == sorted(pairs)
    dest = {item: i for i, item in enumerate(targets)}
    pi = [dest[item] for item in sources]
    assert sorted(pi) == list(range(size))
    straightforward = [(j, t) for j in range(p) for t in range(n-(1 << j))]
    repeated = [(j, i-(1 << j)) for j in range(p) for i in range(1 << j, n)]
    assert straightforward == repeated == sorted(pairs)
    stats["nonidentity matchings"] += pi != list(range(size))
    if n <= 6:
        for x in product(range(2), repeat=n):
            correct = tuple(x[t] for j, t in targets)
            hits = 0
            for guesses in product(range(2), repeat=size):
                ok = all(x[t] == guesses[pi[i]] for i, (j, t) in enumerate(sources))
                assert ok == (guesses == correct)
                hits += ok
                stats["word pairs"] += 1
            assert hits == 1
            # A private choice supplies a bit at a scheduled position only.
            # A record with any other length is outside the grammar.
            assert all(len(other) != size for other in (correct[:-1], correct + (0,)))
            stats["unique strings"] += 1


def grouped(n, d, stats):
    p = (n-1).bit_length()
    span = 1 << p
    seen = Counter()
    for a in range(0, p, d):
        size = min(p-a, d)
        q, b = 1 << a, 1 << size
        block = q*b
        assert span % block == 0
        for base in range(0, span, block):
            # First half: one pair per original position, including padding.
            sent = [(i, i >= n) for i in range(base, base+2*block)]
            assert sent[-1][0] < 2*span
            # Second half: one forward pass per row, returning physically.
            cells = [None]*(2*block)
            cursor = 0
            for row in range(2*b):
                for addr in range(2*block):
                    if addr % (2*b) == row:
                        assert cells[addr] is None
                        cells[addr] = sent[cursor]
                        cursor += 1
                stats["scratch pass moves"] += 4*block
            assert cursor == len(sent) and None not in cells
            stats["windows"] += 1
            stats["guessed bits"] += 2*cursor
            for col, row, e in product(range(q), range(b), range(size)):
                i = col*2*b + row
                k = i + (1 << e)
                assert k // (2*b) == col
                (t, zero1), (u, zero2) = cells[i], cells[k]
                assert u == t + (1 << (a+e))
                if not zero1 and not zero2:
                    seen[a+e, t] += 1
                else:
                    stats["padding lanes"] += 1
    assert set(seen) == edges(n) and set(seen.values()) == {1}
    stats["covered edges"] += sum(seen.values())
    stats["grouped layouts"] += 1


if __name__ == "__main__":
    totals = Counter()
    for n in range(2, 66):
        direct(n, totals)
        p = (n-1).bit_length()
        for d in range(1, p+1):
            old = totals["guessed bits"]
            grouped(n, d, totals)
            assert totals["guessed bits"]-old == 4*(1 << p)*((p+d-1)//d)
    for k, v in sorted(totals.items()):
        print(k, v)
