"""Checks for the three unary-length fields in the independently reviewed coding."""

from bisect import bisect_right
from itertools import product

from controls import size
from panels import field, read


def words(n):
    for bits in product("01", repeat=n):
        yield "".join(bits)


def reassemble(x):
    """Model the chunk pointers and suffix states, without any interpreter."""
    b = max(1, ((len(x) + 2).bit_length() - 1) // 2)
    bits = field(x)
    bits += "0" * (-len(bits) % b)
    states = {"": None}
    for length in range(1, b + 1):
        for w in words(length):
            states[w] = (w[0], w[1:])
    targets = [bits[i:i + b] for i in range(0, len(bits), b)]
    out = []
    for target in targets:
        while target:
            bit, target = states[target]
            out.append(bit)
    seed, rest = read("".join(out))
    assert seed == x and "1" not in rest
    return len(targets), len(states)


def unpack(y):
    try:
        e, tail = read(y)
        w, tail = read(tail)
        deadline, rest = read(tail)
    except (ValueError, AssertionError):
        return None
    if rest or "0" in deadline:
        return None
    return e, w, len(deadline)


def check_layout():
    parsed = cases = endpoints = 0
    for t in range(3, 9):
        ell = 2 * t + 3
        j0 = 1 << ell
        bins = {}
        for j in range(j0, 2 * j0):
            parsed += 1
            triple = unpack(bin(j)[3:])
            if triple is not None:
                e, w, a = triple
                assert len(e) + len(w) + a == t
                bins.setdefault(e, []).append((j, a))
        for k in range(1, t - 1):
            for tail in words(k - 1):
                e = "0" + tail
                start = int("1" + field(e), 2) << (ell - len(field(e)))
                width = 1 << (ell - len(field(e)))
                nxt = format(int(e, 2) + 1, f"0{k}b")
                assert (start + width) == int("1" + field(nxt), 2) * width
                assert start + 2 * width <= 2 * j0
                assert all(start + width // 4 <= j < start + width for j, _ in bins[e])
                assert all(j >= start + 5 * width // 4 for j, _ in bins[nxt])
                for budget in range(t - k - 1):
                    r = t - k - budget
                    candidates = [j for j, a in bins[e] if a == budget]
                    assert len(candidates) == 1 << r
                    assert all(y - x == 1 << (2 * budget + 1)
                               for x, y in zip(candidates, candidates[1:]))
                    # A yes may also accept at other budgets. A no contributes
                    # nothing. Give the next description every syntactic hit.
                    for c, d in ((1, 1), (99, 3)):
                        hits = [size(j, c, d) for j, a in bins[e] if a >= budget]
                        extra = [size(j, c, d) for j, _ in bins[nxt]]
                        total = hits + extra
                        length = (width // 4) * j0 ** (2 * d - 1)
                        left = size(start, c, d)
                        right = size(start + width, c, d)
                        assert left + length <= right
                        assert right + length <= size(2 * j0, c, d)
                        for off in (0, length // 2, length - 1):
                            u, v = left + off, right + off
                            assert bisect_right(total, v) - bisect_right(total, u) >= 1 << r
                            assert bisect_right(extra, v) == bisect_right(extra, u)
                            endpoints += 1
                    cases += 1
    return parsed, cases, endpoints


if __name__ == "__main__":
    checked = 0
    for m in range(10):
        for seed in words(m):
            reassemble(seed)
            checked += 1
    for length in (127, 256, 1023, 4096, 16384):
        chain, suffix = reassemble(("01101" * length)[:length])
        assert chain + suffix <= 10 * length
        checked += 1
    print("Chunk reconstructions", checked)
    print("Numerals, layouts, offset pairs", check_layout())
