"""Echo strings on all small matching streams, including truth-padding cost."""
from itertools import product
from route import L, w, interleave, words


def echo(t, stream):
    # Signed unit (index, truth sign), with one common initial contradiction.
    clauses = [(0, True), (0, False)]
    width = w(t)
    for pos, value in enumerate(stream):
        if pos < 2*width or pos % 2:
            clauses.append((0, value == '1'))
    clauses.extend((j, True) for j in range(1, t+1))
    return tuple(clauses)


def controls():
    all_outputs = set()
    many = 0
    for t in range(1, 5):
        width = w(t)
        outputs = set()
        for rows in product(tuple(words(width)), repeat=t+1):
            stream = ''.join(interleave(x, y) for x, y in zip(rows, rows[1:]))
            out = echo(t, stream)
            assert out[:2] == ((0, True), (0, False)) and out not in all_outputs
            indices = [i for i, sign in out]
            assert indices == sorted(indices)
            assert 2**len(set(indices)) == 2**(t+1)
            outputs.add(out)
            many += 1
        assert len(outputs) == 2**((t+1)*width)
        all_outputs.update(outputs)
    print("distinct signed outputs", len(all_outputs), "histories", many)


def pressure():
    # Use dyadic t and bit lengths only. Give every possible T the same
    # oversized envelope on w(T), and allow t^d different producers as well.
    budget = 0
    for d in range(1, 17):
        for a in range(32, 129):
            t = 1 << a
            bound = t**d
            bits = (t+1)*w(t)
            assert t+1 > d*a  # truth table branch never fits
            assert 2*d*a + w(bound) + bits//2 < bits
            assert bits//2 >= t
            budget += 1
    print("counting margins", budget)


if __name__ == "__main__":
    controls()
    pressure()
