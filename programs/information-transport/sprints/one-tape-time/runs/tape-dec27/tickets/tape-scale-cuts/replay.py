"""Finite structural tests for cuts.md. Run with Python 3 and assertions."""
from collections import defaultdict
from itertools import product


# Two short test headers, both with two seed cells, five positions,
# a block of four and a final singleton. Two other headers are malformed.
MAPS = {"00": (0, 1, 1, 0, 0), "01": (1, 1, 0, 1, 0)}
# Each tuple gives the index of the first X bit, first Y bit, end of Y,
# and the first global position. The Z field is in reverse order.
LAYOUT = ((2, 4, 8, 0), (10, 12, 13, 4))
M = 15


def binary(i, size):
    return format(i, f"0{size}b")


def decode(word):
    """Compute group contents and their two actual first differences."""
    header = word[:2]
    if header not in MAPS:
        return header, ()
    triples = []
    for start, data, end, base in LAYOUT:
        groups = []
        for a in range(data, end, 2):
            b = min(a + 2, end)
            coords = MAPS[header][base + a - data:base + b - data]
            x = "".join(word[start + i] for i in coords)
            y = word[a:b]
            z = "".join(word[end + 1 - i] for i in coords)
            j = next((i for i in range(len(y)) if x[i] != y[i]), None)
            k = next((i for i in range(len(y)) if z[i] != y[i]), None)
            groups.append((a, b, x, y, z, j, k))
        triples.append((start, end + 2, groups))
    return header, triples


def verdict(parsed):
    header, triples = parsed
    if header not in MAPS:
        return False
    return not any(j is not None and j == k for _, _, groups in triples
                   for *_, j, k in groups)


def label(parsed, cut):
    header, triples = parsed
    if header not in MAPS:
        return header, "malformed"
    active = ()
    for start, end, groups in triples:
        if start < cut < end:
            active = groups
        elif any(j is not None and j == k for *_, j, k in groups):
            return header, "local failure", end <= cut
    tags = []
    for a, b, x, y, z, j, k in active:
        if j is not None and j == k:
            return header, "failure", a, x, y, z
        if a < cut < b:
            tags.append(("straddling group", x, y, z))
            continue
        if a >= cut:  # suffix owns y and the reversed exterior
            x, z, j, k = z, x, k, j
        if j is None:
            tags.append(("clean",))
        elif z[j] == y[j]:
            tags.append(("match", j, y[j]))
        else:
            assert k is not None and k < j
            tags.append(("earlier", k, j, y[k]))
    return header, "pass", tuple(tags)


def rectangles():
    """Close each observed label under arbitrary prefix/suffix products.
    The product can be larger than the set canonically assigned that label.
    """
    words = [decode(binary(i, M)) for i in range(1 << M)]
    decisions = list(map(verdict, words))
    products, pairs = 0, 0
    for cut in range(M + 1):
        families = defaultdict(lambda: (set(), set()))
        low = (1 << (M - cut)) - 1
        for i, w in enumerate(words):
            key = label(w, cut)
            left, right = families[key]
            left.add(i & ~low)
            right.add(i & low)
        for key, (left, right) in families.items():
            wanted = key[1] == "pass"
            products += 1
            pairs += len(left) * len(right)
            assert all(decisions[x | y] == wanted for x in left for y in right)
    # On the two physical fields equal, any mismatch fails. Outside,
    # both copies may miss the middle, at two different first positions.
    assert verdict(decode("00" + "10" + "0000" + "10" + "00" + "0" + "00"))
    return (M + 1) * len(words), products, pairs


def walks():
    """Track unit moves and readbacks on the toy projection layouts."""
    trials, passed = 0, 0
    for header, coords in MAPS.items():
        for data, value in product(range(32), range(4)):
            table, seed = binary(data, 5), binary(value, 2)
            tape = list(header + seed + "....")
            head = cursor = moves = 0
            emitted = []
            while head < 2:
                emitted.append(tape[head])
                head += 1
                moves += 1
            while cursor < len(table):
                while head < 4:
                    emitted.append(tape[head])
                    head += 1
                    moves += 1
                while head < len(tape) and cursor < len(table):
                    emitted.append(table[cursor])
                    cursor += 1
                    head += 1
                    moves += 1
                while head > 4:
                    head -= 1
                    moves += 1
                while head > 2:
                    head -= 1
                    emitted.append(tape[head])
                    moves += 1
            assert moves == 2 + 2 * len(table) + 2 * len(seed) * 2
            assert len(emitted) == M
            accepted = verdict(decode("".join(emitted)))
            assert accepted == (table == "".join(seed[i] for i in coords))
            trials += 1
            passed += int(accepted)
    return trials, passed


def ceil_log(x):
    return (x - 1).bit_length()


def arithmetic():
    """Finite floor/ceiling checks. Only numbers of bits, no huge tables."""
    count = 0
    for ell in (17**3, 20**3, 23**3):
        n = 1 << ell
        top = 1 << ((ell - 8) // 3)
        k0 = {17**3: 17, 20**3: 20, 23**3: 23}[ell]
        for k, S in ((k0, 256 * n * ell), (k0, 256 * n * (k0 + 1)**3 - 1),
                     (k0 + 1, 256 * n * (k0 + 1)**3), (top - 1, n*n - 1),
                     (top, n*n)):
            assert 256 * n * k**3 <= S < 256 * n * (k + 1)**3
            a = 1 << ceil_log((n * k + ell - 1) // ell)
            q = 1 << ceil_log(k * ell)
            P = a * q * q
            assert P < 8 * n * k**3 * ell and 32 * P <= S * ell
            p, g = n // 32, n // (32 * ell)
            L = p * g
            assert 4096 * L * ell >= n*n
            # Sum of the three terms of (3), each bounded by 2**(n/2-2).
            assert 2 * (3 * p + ceil_log(g) + 2) <= n
            assert 2 * (3 * p + g * ceil_log(1 + 2*p + 2*p*p) + 2) <= n
            assert min(a * q, L) >= n * k * k
            count += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    print("Words with cut, rectangle hulls, pairs tested", rectangles())
    print("Physical traces and accepting traces", walks())
    print("Arithmetic rows", arithmetic())
