"""Visit every labelled edge, then replay only its leader bits and the physical moves."""

from itertools import product


def edge(vertex, bit):
    window, phase, h = vertex
    i = h if h % 2 == phase else h - 1
    extended = window + bit
    if extended[i+1] not in (window[0], bit):
        h = 2*i+1-h
    assert 0 <= h < len(window)
    return (extended[1:], 1-phase, h)


def labels(d):
    root = ("1"*(d+1), 0, 0)
    pending = [root]
    used = {}
    circuit = []
    while pending:
        v = pending[-1]
        which = used.get(v, 0)
        if which < 2:
            used[v] = which+1
            pending.append(edge(v, str(which)))
        else:
            circuit.append(pending.pop())
    assert len(used) == 4*(d+1)*2**d and min(used.values()) == 2
    circuit.reverse()
    assert circuit[0] == circuit[-1] == root
    return "".join(vertex[0][-1] for vertex in circuit[1:])


def replay(d, bits):
    assert bits[0] == "0" and len(bits) == 8*(d+1)*2**d
    word = "1"*(d+1) + bits + bits[0]
    t, p, l = 1, 1, 1+d
    par = phase = 0
    rear = middle = "1"
    records = set()
    solo = left = both = 0
    factors = {"".join(z) for z in product("01", repeat=2)}

    def record(half):
        assert t <= p <= l and l-t == d
        return (half, rear, middle, phase, par, p-t, word[t:l+1])

    first = record(False)
    for _ in bits:
        assert par == (p-t) % 2 and rear == word[t-1] and middle == word[p-1]
        current = record(False)
        assert current not in records
        records.add(current)
        both += all(w in word[t:p] and w in word[p:l] for w in factors)
        lower = phase == par
        observed = word[p] if lower else middle
        switch = observed != rear and observed != word[l]
        if switch and lower:
            p += 1
            half = record(True)
            assert half not in records
            records.add(half)
            solo += 1
        hold = switch and not lower
        if hold:
            left += 1
        else:
            middle = word[p]
            p += 1
        rear = word[t]
        t += 1
        l += 1
        phase ^= 1
        par ^= switch

    assert record(False) == first
    assert solo == left == d*2**d
    assert len(records) == len(bits)+solo
    return len(bits), len(records), both


if __name__ == "__main__":
    assert __debug__
    print("d edges records both_gaps_all_pairs")
    for d in range(1, 13):
        print(d, *replay(d, labels(d)))
