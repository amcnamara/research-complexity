"""Finite controls for the replay interfaces and the counting inequalities."""

from collections import defaultdict
from itertools import product


def trace(word):
    """Two work sites. The cursor, visit phase and loop counter are finite here."""
    outside = inside = 0
    cursor = 0
    visits = []
    for lap in range(2):
        # Outside, consume one. Then inspect the next letter while crossing in.
        outside ^= word[cursor]
        cursor += 1
        outside ^= word[cursor]
        if not lap:
            # Pause-only inside visit, then cross straight back in.
            visits.append((cursor, cursor, word[cursor], word[cursor]))
            inside ^= word[cursor]
        entry = cursor
        # Hold at the end. Exit writes inside before landing outside.
        for _ in range(3):
            inside ^= word[cursor]
            cursor += 1
        inside ^= word[cursor]
        visits.append((entry, cursor, word[entry], word[cursor]))
        # Outside consumes the letter previously seen from inside.
        outside ^= word[cursor]
        cursor += 1
    assert cursor == len(word)
    # The visit order fixes states and head locations. Both start blank.
    return (0, inside, tuple(visits)), (outside, inside)


def substitution():
    words = list(product(range(2), repeat=10))
    runs = {w: trace(w) for w in words}
    pairs = differing = 0
    for mode in ("full", "omit_entry", "omit_exit", "omit_final"):
        groups = defaultdict(list)
        for w, ((start, end, visits), _) in runs.items():
            label = tuple((i, j, a if mode != "omit_entry" else None,
                           b if mode != "omit_exit" else None)
                          for i, j, a, b in visits)
            groups[start, end if mode != "omit_final" else None, label].append(w)
        failures = 0
        for group in groups.values():
            for ref, donor in product(group, repeat=2):
                (_, _, visits), arrival = runs[ref]
                hybrid = list(ref)
                for i, j, _, _ in visits:
                    hybrid[i:j] = donor[i:j]
                hybrid = tuple(hybrid)
                if mode == "full":
                    pairs += 1
                    differing += hybrid != ref and hybrid != donor
                failures += runs[hybrid][1] != arrival
        # Dropping the exit letter can change the donor's last inside write.
        # Dropping the entry letter can change an earlier exterior write.
        assert (failures == 0) == (mode == "full")
        print(mode, "failed splices", failures)
    assert differing > 0
    print("full pairs", pairs, "hybrids distinct from both words", differing)


def low_traffic():
    """All pairs of short walks and all destinations, chosen after the walks."""
    checked = 0
    s = 3
    for deltas in product((-1, 0, 1), repeat=9):
        for split in (0, 4, 9):
            phases = [defaultdict(int), defaultdict(int)]
            h = 0
            for i, delta in enumerate(deltas):
                if delta:
                    phases[int(i >= split)][max(h, h + delta)] += 1
                h += delta
            totals = [sum(x.values()) for x in phases]
            for side in (-1, 1):
                assert any(all(s * phase[h + side * j] <= 4 * count
                               for phase, count in zip(phases, totals))
                           for j in range(s, 2 * s))
            checked += 1
    print("walk and split cases", checked)


def windows():
    tested = 0
    for length in range(1, 16):
        for count in range(1, length + 1):
            labels = [j for j in range(count)
                      for _ in range(j * length // count, (j + 1) * length // count)]
            for mask in range(1 << length):
                used = {j for i, j in enumerate(labels) if (mask >> i) & 1}
                pieces = (mask & ~(mask << 1)).bit_count()
                assert len(used) <= mask.bit_count() // (length // count) + 2 * pieces
                tested += 1
    print("subsets of balanced windows", tested)


def sizes():
    """Exact integer sanity checks, not a test of the asymptotic quantifiers."""
    checked = 0
    for inv_mu in (9, 10, 16, 32):
        for factor in (256, 512):
            n = inv_mu * factor
            B = 1 << (n - 1)
            Z = factor << factor
            Q = 1 << ((Z.bit_length() - 1) // 2 - 8)
            d = 4 * inv_mu
            g, cap = 4, 3
            v = 2048 * g * (cap + 1)
            m = Q * Q // (64 * d)
            touched = (m + Q - 1) // Q + 2 * v
            assert 16 * d * touched * (touched - 1) <= m
            assert 8 * Z + m.bit_length() + m * n <= Z * n // 4
            for i in range(Q.bit_length()):
                b = 1 << i
                J = 24 * Z // b
                r = (33 * Z + b - 1) // b
                D = J * (n + b)
                W = Q * Q << ((n - 1) // b).bit_length()
                assert B % W == W % (Q * Q) == Q % b == 0
                assert W ** 7 < B
                assert J + n * n <= r and b * J + n * n <= 33 * Z
                assert 23 * Z * (n + b) <= b * D <= 24 * Z * (n + b)
                lb = (B // (b * J)).bit_length() - 1 + (b - 1)
                assert 4 * J * lb >= 3 * D
                assert 12 * (8 * Z + (n * n).bit_length() + n ** 3) <= 5 * D
                checked += 1
    print("parameter and block cases", checked)


if __name__ == "__main__":
    substitution()
    low_traffic()
    windows()
    sizes()
