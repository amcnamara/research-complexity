"""Independent counts for the hour-three grouped rank bound. No circuit search."""
from fractions import Fraction as Q
from itertools import product


def ceil_div(a, b):
    return (a + b - 1) // b


def check_orders():
    # A sufficient rational inequality for all d >= 3, B >= d, q >= 1024,
    # n >= B and v*d >= 10^7*B. Normalize by (d/B)*v.
    total = (Q(1, 40 * 1024**2) + Q(4 * 64 * 1001, 120 * 1024**3)
             + Q(4, 5 * 1000) * (1 + Q(6, 64 * 3)) + Q(47, 10**7))
    assert total < Q(1, 1200)
    count = 0
    for d in (3, 10, 2**40):
        for B in (d, d+1, 5*d):
            for q in (1024, 1 << 32784):
                scale = 10 * (4*B + 6) * q**3
                first = (scale * B).bit_length()
                for j, delta in product((first, first+5, first+41), range(-2, 3)):
                    v = (1 << j) + delta
                    n = v // scale
                    assert n >= B and v*d >= 10**7 * B
                    # Use the maximal possible core order. All summands increase.
                    cycles = (4*v // 5) // (1000*B+1)
                    upper = (d*n*q + 2*64*(1000*B+3)*ceil_div(n, B)
                             + 41 + d*cycles + 6*ceil_div(cycles, 64))
                    assert 1200*B*upper <= d*v
                    for width in (1, 2, 3, 4, 5):
                        saving = (19200 * width * B // d).bit_length() - 1
                        cuts = ceil_div(upper, width)
                        used = (cuts - 1).bit_length()
                        assert used <= (16*v-1).bit_length() - saving
                        if B == d and width == 4:
                            assert saving == 16
                        count += 1
    return total, count


def fixtures():
    # Abstract request lists. Each entry of a guest interval is one request.
    # The number of requests per owner and the end residues can vary.
    cases = 0
    crossed_ends = set()
    for counts in product(range(1, 8), repeat=3):
        guest = [i for i, length in enumerate(counts) for _ in range(length)]
        for isolated, edges, block in product((0, 1, 4, 11), (0, 1, 4), (1, 2, 4)):
            words = guest + [3+i for i in range(isolated) for _ in range(4)]
            words += [3+isolated+i for i in range(2*edges) for _ in range(3)]
            # Cut this tape into cycles, then into blocks of cycles.
            for sizes in ((4,), (5, 6, 7), (7, 4, 5, 6)):
                cycles = []
                p = 0
                while p < len(words):
                    length = sizes[len(cycles) % len(sizes)]
                    cycles.append(words[p:p+length])
                    p += length
                positions = {}
                loss = 0
                for start in range(0, len(cycles), block):
                    chunk = sum(cycles[start:start+block], [])
                    if len(set(chunk)) == 1 and chunk[0] < 3:
                        continue  # absorbed, no requests cross
                    loss += sum(i < 3 for i in chunk)
                    for i in chunk:
                        if i >= 3:
                            positions.setdefault(i, []).append(start)
                assert loss <= 3 * block * max(sizes)
                residual = [sum(pos != row[0] for pos in row)
                            for i, row in positions.items() if i < 3+isolated]
                crossed_ends.update(residual)
                assert sum(residual) <= 3 * ceil_div(len(cycles), block)
                edge_loss = 0
                for i in range(3 + isolated, 3 + isolated + 2*edges, 2):
                    a, b = positions[i], positions[i+1]
                    edge_loss += sum(pos != a[0] for pos in a)
                    edge_loss += sum(pos != b[0] for pos in b)
                    edge_loss += a[0] != b[0]
                assert edge_loss <= 5 * edges
                cases += 1
    assert crossed_ends == {0, 1, 2, 3}
    # Without consecutive ownership, every block can be mixed with just two owners.
    tape = [0, 1] * 64
    chunks = [tape[i:i+8] for i in range(0, len(tape), 8)]
    assert sum(len(set(z)) > 1 for z in chunks) == 16 > len(set(tape))
    return cases


if __name__ == "__main__":
    print("Normalized bound and selector checks", check_orders())
    print("Request fixtures", fixtures())
