"""Exhaustive mutual-edge checks of the locality-two lists in slice.md."""
from functools import lru_cache
from itertools import product


def schedule(outputs):
    times, t = [], 0
    for b in outputs:
        t += 1
        t += (t % 2 != b)
        times.append(t)
    return times


def instance(triggers, outputs, x):
    times = schedule(outputs)
    length = times[-1]
    m = 3*length + sum(triggers)
    u = {j: j for j in range(1, length+1)}
    z = {j: length+j for j in range(1, length)}
    z[length] = 0
    w = {j: 2*length+j-1 for j in range(1, length+1)}
    s, p = {}, {}
    changed = []
    for j in u:
        s[u[j]] = ([u[j-1]], "01") if j > 1 else ([], "1")
        s[z[j]] = ([z[j-1]], "10") if j > 1 else ([], "1")
        s[w[j]] = ([u[j]], "10")
        p[u[j]] = ([u[j], u[j+1]], "0001") if j < length else ([], "0")
        p[z[j]] = ([z[j], w[j]], "0110")
        if length == 1:
            p[w[j]] = [], "0"
        elif j+2 <= length:
            p[w[j]] = [u[2], u[j+2]], "0010"
        else:
            p[w[j]] = [u[2]], "01"

    aux = 3*length
    for j, a, bit in zip(times, triggers, x):
        if a == 0:
            p[u[j]] = [u[j], u[j+1]], "000" + str(bit)
            changed.append((u[j], 3))
        else:
            s[aux] = [aux], "01"
            p[aux] = [u[j+1], aux], "00" + str(bit) + "0"
            changed.append((aux, 2))
            aux += 1
    assert set(s) == set(p) == set(range(m)) and aux == m

    width = (m-1).bit_length()

    def record(args, table):
        assert len(args) <= 2 and len(table) == 1 << len(args)
        return (format(len(args), "02b") +
                "".join(format(i, f"0{width}b") for i in args).ljust(2*width, "0") +
                table.ljust(4, "0"))

    head = "1"*width + "0" + format(m-1, f"0{width}b")
    word = head + "".join(record(*side[i]) for side in (s, p) for i in range(m))
    positions = [len(head) + (m+row+1)*(2*width+6)-4+j for row, j in changed]

    # Bit zero of a packed vertex is its colour.
    def vertex(t):
        return (sum((j <= t) << u[j] for j in u) +
                sum((min(t, j) % 2) << z[j] for j in z) +
                sum((0 < t <= j) << w[j] for j in w))

    stop = next((i for i, (a, b) in enumerate(zip(triggers, x)) if a == b), len(x))
    path = [vertex(t) for t in range(times[stop]+1)]
    assert path[-1] & 1 == outputs[stop]
    return word, positions, path


@lru_cache(maxsize=4)
def packed(m):
    # One bit per vertex. Every column represents a raw vertex coordinate.
    columns = []
    for j in range(m):
        block = 1 << j
        col = ((1 << block) - 1) << block
        while 2*block < 1 << m:
            block *= 2
            col |= col << block
        columns.append(col)
    return columns, (1 << (1 << m))-1


def check(word, path):
    width = word.index("0")
    m = 1 + int(word[width+1:2*width+1], 2)
    size = 2*width+6
    records = [word[j:j+size] for j in range(2*width+1, len(word), size)]
    assert len(records) == 2*m
    raw, full = packed(m)

    def evaluate(record, values):
        arity = int(record[:2], 2)
        assert arity <= 2
        args = [values[int(record[j:j+width], 2)] for j in range(2, 2+arity*width, width)]
        result = 0
        for i, bit in enumerate(record[-4:][:1 << arity]):
            if bit == "1":
                term = full
                for k, col in enumerate(args):
                    term &= col if i & (1 << (arity-1-k)) else full ^ col
                result |= term
        return result

    successor = [evaluate(rec, raw) for rec in records[:m]]
    tails = full
    for j, rec in enumerate(records[m:]):
        assert rec[-4] == "0"  # P(0) = 0
        tails &= full ^ (evaluate(rec, successor) ^ raw[j])
    assert path[0] == 0 and len(set(path)) == len(path)
    assert tails == sum(1 << v for v in path[:-1])
    for v, target in zip(path, path[1:]):
        assert sum(((col >> v) & 1) << j for j, col in enumerate(successor)) == target
    return 1 << m


def run(n):
    graphs, vertices = 0, 0
    for outputs in product((0, 1), repeat=n+1):
        for triggers in product((0, 1), repeat=n):
            if n == 3 and schedule(outputs)[-1] > 5:
                continue
            base, positions, _ = instance(triggers, outputs, [0]*n)
            for x in product((0, 1), repeat=n):
                word, varying, path = instance(triggers, outputs, x)
                assert varying == positions and len(set(positions)) == n
                diff = {j for j, (a, b) in enumerate(zip(base, word)) if a != b}
                assert diff == {j for j, bit in zip(positions, x) if bit}
                vertices += check(word, path)
                graphs += 1
    print(f"n={n} graphs={graphs} vertices={vertices}")


if __name__ == "__main__":
    for n in range(4):
        run(n)
