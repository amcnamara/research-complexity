"""Finite checks for the unary indexed table and CLOCK framing.

No interpreter or graph compiler. The head test models literal simultaneous
moves. Layout checks ignore table validity to give the next bin every chance.
"""

from bisect import bisect_right

from controls import size
from fields import words
from panels import read


def move(heads, mask, step):
    positions = [z + step * flag for z, flag in zip(heads, mask)]
    return positions if min(positions) >= 0 else None


def check_heads(b, payload):
    k = 1 << b
    assert len(payload) == b * k
    # Two rows per bit position once ordinary work symbols are fixed.
    forward = {(j, bit): [((i >> j) & 1) != bit for i in range(k)]
               for j in range(b) for bit in (0, 1)}
    probe = {(j, g): [payload[i*b+j] != g for i in range(k)]
             for j in range(b) for g in "01"}
    out = []
    heads = [0] * k
    for z in range(k):
        moves = [forward[j, (z >> j) & 1] for j in range(b)]
        for mask in moves:
            heads = move(heads, mask, 1)
        assert heads == [bin(i ^ z).count("1") for i in range(k)]
        for j in range(b):
            legal = []
            for g in "01":
                mask = probe[j, g]
                held = move(heads, mask, -1)
                if held is not None:
                    assert move(held, mask, 1) == heads
                    legal.append(g)
            assert legal == [payload[z*b+j]]
            out.extend(legal)
        for mask in reversed(moves):
            heads = move(heads, mask, -1)
        assert heads == [0] * k
    assert "".join(out) == payload
    return len(out)


def check_layout():
    parsed = cases = endpoints = 0
    slack = set()
    for ell in range(8, 18):
        j0 = 1 << ell
        bins = {}
        for j in range(j0, 2*j0):
            parsed += 1
            try:
                e, tail = read(bin(j)[3:])
                w, a = read(tail)
            except (ValueError, AssertionError):
                continue
            if "0" not in a:
                assert 2 * (len(e) + len(w) + 1) + len(a) == ell
                bins.setdefault(e, []).append((j, len(a)))
        for e in bins:
            k = len(e)
            if "0" not in e or ell < 2*k + 6:
                continue
            nxt = format(int(e, 2) + 1, f"0{k}b")
            width = 1 << (ell - 2*k - 1)
            start = int("1" + "1"*k + "0" + e, 2) * width
            assert start + 2*width <= 2*j0
            for off, key in ((0, e), (width, nxt)):
                assert all(start + off + width // 4 <= j < start + off + width
                           for j, _ in bins[key])
            for floor in range(ell - 2*k - 5):
                a = floor + (ell - floor) % 2
                slack.add(a - floor)
                r = (ell - 2 - a) // 2 - k
                assert r >= 2
                js = [j for j, budget in bins[e] if budget == a]
                assert len(js) == 1 << r and js[0] >= start + width // 2
                assert all(y - x == 1 << a for x, y in zip(js, js[1:]))
                # The designated progression alone suffices on yes.
                for c, d in ((1, 1), (19, 3)):
                    extra = [size(j, c, d) for j, _ in bins[nxt]]
                    hits = [size(j, c, d) for j in js] + extra
                    length = width * j0 ** (2*d - 1) // 4
                    left = size(start, c, d)
                    right = size(start + width, c, d)
                    assert left + length <= right
                    assert right + length <= size(2*j0, c, d)
                    for off in (0, length // 2, length - 1):
                        u, v = left + off, right + off
                        assert bisect_right(hits, v) - bisect_right(hits, u) == 1 << r
                        assert bisect_right(extra, v) == bisect_right(extra, u)
                        endpoints += 1
                cases += 1
    assert slack == {0, 1}
    return parsed, cases, endpoints


if __name__ == "__main__":
    bits = 0
    for b in range(1, 8):
        n = b * (1 << b)
        if b <= 2:
            payloads = words(n)
        else:
            table = "".join(words(b))
            payloads = ["0"*n, "1"*n, table, table[::-1], ("01101"*n)[:n]]
        for data in payloads:
            bits += check_heads(b, data)
    print("Joint head probes with both choices", bits)
    print("Numerals, layouts, offset pairs", check_layout())
