"""Check the two tagged-prefix layouts on small fields and raw-copy edge schedules.

The tests use tiny bands, not asymptotic MCSP thresholds. No lookup from the
actual input is used to choose a distinguishing probe between two models.
"""

from random import Random

from batch import apply, schedule
from predict import count, dyadic, model


def multiply(x, y, modulus):
    top = 1 << (modulus.bit_length() - 1)
    acc = 0
    while y:
        if y & 1:
            acc ^= x
        x <<= 1
        if x & top:
            x ^= modulus
        y >>= 1
    return acc


def projection(u, x, modulus, widths, reverse):
    coeff = []
    for width in widths:
        coeff.append(u & ((1 << width) - 1))
        u >>= width
    acc = 0
    for c in coeff if reverse else reversed(coeff):
        acc = multiply(acc, x, modulus) ^ c
    return acc


def masks(modulus, widths, reverse):
    j = modulus.bit_length() - 1
    q = 1 << j
    rows = []
    for x in range(q):
        columns = [projection(1 << v, x, modulus, widths, reverse)
                   for v in range(sum(widths))]
        rows.append([sum(((a >> h) & 1) << v for v, a in enumerate(columns))
                     for h in range(j)])
    return rows


def calibrate(bits, modulus, widths, reverse):
    j = modulus.bit_length() - 1
    q = 1 << j
    c = len(widths) - 1 if reverse else 0
    full = widths.index(j)
    base = [None] * (q * q)
    for x in range(q):
        test = full if x else c
        for a in range(1 << widths[test]):
            u = a << sum(widths[:test])
            assert (u + 1) * q <= len(bits)
            z = projection(u, x, modulus, widths, reverse)
            assert base[x * q + z] is None
            base[x * q + z] = bits[u * q + x]
    return [int(b or 0) for b in base]


def unequal(dim, stop, model_a, model_b):
    """Find an address where the proposed predictions disagree, by dyadic counts."""
    for prefix in dyadic(dim, 0, stop):
        for i, eq_a in enumerate(model_a[0].cells):
            for k, eq_b in enumerate(model_b[0].cells):
                if model_a[1][i] == model_b[1][k]:
                    continue
                rows = prefix + eq_a + eq_b
                if count(dim, rows):
                    w = 0
                    for v in reversed(range(dim)):
                        b = int(not count(dim, rows + ((1 << v, 0),)))
                        rows += ((1 << v, b),)
                        w |= b << v
                    assert w < stop
                    return w
    return None


def test_fields():
    rng = Random(1957)
    trials = probes = equivalent = batches = 0
    for j, fields in ((3, (11, 13)), (4, (19, 25, 31))):
        q = 1 << j
        widths = [j, j, 1]
        dim = sum(widths) + j
        stop = (1 << dim) - 2*q - 6
        for reverse in (False, True):
            systems = {m: masks(m, widths, reverse) for m in fields}
            models = {m: model(j, systems[m], [0] * q) for m in fields}
            for actual in fields:
                for constant in (False, True):
                    seed = [rng.randrange(2) if not constant else 1 for _ in range(q*q)]
                    data = [seed[(i % q)*q + projection(i//q, i%q, actual, widths, reverse)]
                            for i in range(stop)]
                    opts = [(models[m], calibrate(data, m, widths, reverse), m) for m in fields]
                    while len(opts) > 1:
                        a, b = opts[-2:]
                        i = unequal(dim, stop, a, b)
                        if i is None:
                            equivalent += 1
                            opts.pop()
                        else:
                            probes += 1
                            pred = a[1][a[0].lookup(i)]
                            assert pred != b[1][b[0].lookup(i)]
                            opts.pop(-1 if pred == data[i] else -2)
                    _, recovered, chosen = opts[0]
                    # One moving slot per raw address, coordinates updated in order.
                    clocks = [0] * q
                    slots = []
                    for i in range(stop):
                        x = i % q
                        z = projection(clocks[x], x, chosen, widths, reverse)
                        clocks[x] += 1
                        slots.append(recovered[x*q+z])
                    assert slots == data
                    # Cross-check the early schedule, including partial final batches.
                    built = []
                    for start in range(0, stop, q*q):
                        batch = []
                        for x in range(q):
                            matrix = [v & (q-1) for v in reversed(systems[chosen][x])]
                            shift = projection(start//q, x, chosen, widths, reverse)
                            values = [recovered[x*q+(w ^ shift)] for w in range(q)]
                            batch.append(apply(values, schedule(matrix)))
                        built.extend(batch[x][w] for w in range(q) for x in range(q))
                        batches += 1
                    assert built[:stop] == data
                    trials += 1
    assert probes and equivalent
    print('source trials, distinguishing probes, ties, batches', trials, probes, equivalent, batches)


def edges():
    windows = active = 0
    for j in range(1, 7):
        q = 1 << j
        for width in (q, 3*q):
            length = width * q
            starts = 3 * length + 1
            # Count all coverages by interval differences. The ordinary sweep
            # includes the edge on which the window slides to its next origin.
            motion = [0] * (starts + length + 2)
            local = motion.copy()
            for i in range(starts):
                motion[i] += 1
                motion[i + length] -= 1
                left = i + (i % q) * width
                local[left] += 1
                local[left + width] -= 1
            m = a = 0
            for x, y in zip(motion, local):
                m, a = m + x, a + y
                assert 0 <= m <= length and 0 <= a <= width + 2
                active += int(a > 0)
            windows += starts
    print('sliding window positions, edge cases with active computation', windows, active)


if __name__ == '__main__':
    test_fields()
    edges()
