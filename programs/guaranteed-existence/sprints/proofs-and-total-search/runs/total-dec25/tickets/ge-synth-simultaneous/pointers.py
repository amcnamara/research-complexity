"""Check every allowed output of the two bit-coordinate controls."""
from collections import Counter
from itertools import product


def decode(bits, k, answer):
    # Zero is the answer label for the long clause, i+1 names the negative unit.
    mask = answer - 2**k
    if answer == 1:
        return 0
    assert 0 < mask < 2**k
    first = (mask & -mask).bit_length()-1
    start = first*k
    return 1+next(i for i in range(start, start+k) if bits[i])


def end_of_line(m, sentinel, pointer):
    succ = {v: pointer if v == 1 else 2 for v in range(1, m+1)}
    pred = {v: v if v == sentinel else 1 for v in range(2, m+1)}
    edge = {v: u for v, u in succ.items() if pred.get(u) == v}
    incoming = set(edge.values())
    for v in succ:
        if v == 1:
            if v not in edge or v in incoming:
                yield v
        elif (v in edge) != (v in incoming):
            yield v


def end_of_potential_line(m, sentinel, pointer):
    # Labels returned here are the columns. The decoder also knows the row.
    root = (1, 1)
    succ = {root: pointer}  # missing entries are null
    pred = {(2, j): 1 for j in range(1, m+1) if j != sentinel}
    active = {v for v, u in succ.items()
              if v[0] == m or pred.get((v[0]+1, u)) == v[1]}
    reached = {(i+1, succ[i, j]) for i, j in active if i < m}
    if root not in active:
        yield 1
    for v in product(range(1, m+1), repeat=2):
        if v[0] == m and v in active:
            yield v[1]
        elif v not in active and v in reached:
            yield v[1]
        elif v in active and v not in reached and v != root:
            yield v[1]


def check(k):
    sent = 2**k
    m = 2*sent-1
    counts = Counter()
    for bits in product(range(2), repeat=k*k):
        pointer = sent + sum(int(any(bits[j*k:j*k+k])) << j for j in range(k))
        for graph in (end_of_line, end_of_potential_line):
            outputs = list(graph(m, sent, pointer))
            assert outputs == ([pointer] if any(bits) else [1])
            for output in outputs:
                clause = decode(bits, k, output)
                assert (bits[clause-1] if clause else not any(bits))
                counts[graph.__name__] += 1
    print(k, dict(counts))


if __name__ == '__main__':
    for size in (2, 3):
        check(size)
