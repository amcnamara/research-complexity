"""Exact sparse-XOR layout, transfer of every answer, and the two-copy local rules."""
from itertools import product


def sites(n):
    return [(t, i) for t in range(n) for i in range(t+1)]


def layout(s, d, r):
    n = 1 + d*(s-1) + r
    wires = {}
    centers = {}
    shares = 0
    for u in range(r):
        wires[u, 0] = ("one", None)

    def put(t, p, kind, v):
        nonlocal shares
        assert 0 <= p <= t < n
        if (t, p) in wires:
            assert kind == "left" and wires[t, p] == (kind, v)
            shares += 1
        wires[t, p] = kind, v

    for t, i in sites(s):
        u, p = r+d*t, t+(d-2)*i
        centers[u, p] = (t, i)
        put(u, p, "xor", (t, i))
        if t == s-1:
            continue
        a, b = (t+1, i), (t+1, i+1)
        for j in (1, 2):
            put(u+j, p, "xor", a)
            put(u+j, p+j, "xor", b)
        for j in range(3, d-1):
            put(u+j, p, "left", a)
            put(u+j, p+1, "right", a)
            put(u+j, p+j-1, "right", b)
            put(u+j, p+j, "left", b)
        put(u+d-1, p+1, "xor", a)
        put(u+d-1, p+d-2, "xor", b)

    assert shares == (s-1)*(s-2)//2
    remaining = {v for v, (kind, _) in wires.items() if kind == "xor"}
    assert len(remaining) == len(centers)+3*s*(s-1)
    parts = 0
    while remaining:
        part = set()
        todo = [next(iter(remaining))]
        while todo:
            site = todo.pop()
            if site not in remaining:
                continue
            part.add(site)
            remaining.remove(site)
            t, i = site
            todo.extend([(t+1, i), (t+1, i+1), (t-1, i), (t-1, i-1)])
        assert len(part) <= 7 and len(part.intersection(centers)) == 1
        parts += 1
    assert parts == len(centers)
    return n, wires, centers


def transfer(s, d, r):
    # One bit of these integers for every pair of source words.
    n, wires, centers = layout(s, d, r)
    total = 1 << (s*(s+1))
    full = (1 << total)-1

    def column(j):
        b = 1 << (1 << j)
        return full // (b+1)*b

    values = {"one": {None: full}, "xor": {}, "left": {}, "right": {}}
    for k, v in enumerate(sites(s)):
        x, y = column(2*k), column(2*k+1)
        values["xor"][v] = x ^ y
        values["left"][v] = x & ~y
        values["right"][v] = ~x & y

    def answer(word, v):
        t, i = v
        return word[v] & ~(word.get((t+1, i), 0) | word.get((t+1, i+1), 0))

    word = {u: values[kind][v] for u, (kind, v) in wires.items()}
    logical = values["xor"]
    assert full ^ word[0, 0] == (0 if r else full ^ logical[0, 0])
    for u in word:
        if u in centers:
            want = answer(logical, centers[u])
        elif u == (r-1, 0):
            want = full ^ logical[0, 0]
        else:
            want = 0
        assert answer(word, u) == want
    return total


def choices(switch, a, b, letter):
    if switch:
        return a == letter, b == letter, a != b
    return a <= letter, letter <= 1-b, a*b


def coordinates():
    count = 0
    for delta in range(3):
        for labels in product((0, 1), repeat=delta+1):
            for aa, bb in product(product((0, 1), repeat=delta+1), repeat=2):
                for letters in product((0, 1), repeat=delta+1):
                    triples = [choices(*z) for z in zip(labels, aa, bb, letters)]
                    alice = aa[0] == letters[0] and (labels[0] or letters[0])
                    alice = alice and all(q[0] for q in triples[1:])
                    denied = not triples[0][1] and all(q[1] for q in triples[1:])
                    if alice and denied:
                        assert triples[0][2] and not any(q[2] for q in triples[1:])
                    if triples[0][0] and triples[0][1]:
                        assert not triples[0][2]
                    count += 1
    return count


if __name__ == "__main__":
    print("local rule tuples", coordinates())
    print("all-pair transfers", sum(transfer(s, d, r)
          for s in range(1, 4) for d in range(5, 14) for r in range(d)))
    for gap in (5, 6, 9, 17, 33):
        layout(24, gap, gap-1)
    print("large geometric checks", 5)
