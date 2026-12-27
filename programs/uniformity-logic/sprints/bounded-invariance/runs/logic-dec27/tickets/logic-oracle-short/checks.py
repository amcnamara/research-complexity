"""Finite checks of the signed splice, clocks and summary protocol.

Python 3.10+, no external packages. These are scaled traces and arithmetic,
not an implementation of the infinite oracle.
"""
from itertools import combinations, product
from math import isqrt


def L(t):
    return (t + 1).bit_length()


def trace(ops, cells, bits, membership):
    head = age = 0
    pending = ""
    for step in ops:
        age += 1
        if step in "01":
            pending += step
        elif step in "+-":
            if membership(pending) != (step == "+"):
                return False
            pending = ""
        elif step == ">":
            head += 1
        elif step == "<":
            head = max(0, head - 1)
        else:
            assert step == "."
        if head >= cells or len(pending) > bits:
            return False
    return age == len(ops) and cells >= 1


def stretches(ops, cells, bits, membership):
    # Each piece starts with an empty tape. Ordinary head and age survive.
    head = age = start = 0
    cuts = [j for j, step in enumerate(ops) if step in "+-"] + [len(ops)]
    for end in cuts:
        body = ops[start:end]
        word = "".join(step for step in body if step in "01")
        peak = head
        for step in body:
            head = max(0, head + int(step == ">") - int(step == "<"))
            peak = max(peak, head)
        if peak + 1 > cells or len(word) > bits:
            return False
        age += len(body)
        if end != len(ops):
            if membership(word) != (ops[end] == "+"):
                return False
            age += 1
        start = end + 1
    return age == len(ops)


def check_clock():
    traces = 0
    # Include small artificial ceilings to force both sorts of overflow.
    def oracle(word):
        return word.count("1") % 2 == 0

    for t in range(7):
        for row in product("01+-><", repeat=t):
            for cells, bits in ((1, 0), (3, 2), (L(t)**2, L(t)**2)):
                a = trace(row, cells, bits, oracle)
                b = stretches(row, cells, bits, oracle)
                assert a == b
                traces += 1

    def qualifies(row, n):
        cap = L(len(row))**2
        return len(row) <= n and stretches(row, cap, cap, oracle)

    assert qualifies("", 0) and qualifies("+", 1)
    for row in ("0"*26, "0"*26 + "+", ">"*26):
        assert not qualifies(row, 31)
        assert stretches(row, L(31)**2, L(31)**2, oracle)
        assert qualifies(row.ljust(31, "."), 31)
    assert not qualifies("0"*26 + "+....", 30)
    assert qualifies("0"*26 + "+....", 31)
    assert not stretches(">>+>", 3, 3, oracle)
    assert not stretches(">+00-", 3, 3, oracle)
    print("Step and grouped runs compared", traces)


def raw(i, h, a, b, x, y):
    assert 0 <= i <= h and 0 <= a < b < h*h
    fields = [format(z, f"0{bits}b") for z, bits in
              ((a, h), (b, h), (x, 16*h+1), (y, 16*h+1))]
    return "01" + "1"*i + "0" + "1"*h + "0" + "".join(fields)


def check_arithmetic():
    levels = 0
    for h in range(8, 201):
        T, B, D, k = 2**h, 2**(4*h), 2**(16*h), h*h
        assert 4*T**2 < D and T < B
        assert (4*h + h*(k+8*h)) // (12*h) + 2 <= k-1
        assert (4*h + h*(k+1)) // (12*h) + 2 <= k-1
        for i in (0, h//2, h):
            z = raw(i, h, k-2, k-1, 0, 2*D-1)
            assert h < len(z) == 35*h+i+6 <= 37*h
        for depth in range(1, h+1):
            m = 2**depth
            u = m//2
            assert 2*m*(m+1) <= B
            assert 2 + 8*u*u + 4*u*u <= 4*m*m
            levels += 1
    for n in range(128):
        for c in (1, 3, 40):
            table = max(min(t, c*L(t)) for t in range(n+1))
            assert table == min(n, c*L(n))
            for a in (1, 11, 45):
                e = (isqrt(a*c - 1) + 1)*L(n)
                assert a*c*L(n)**2 <= e*e
    # At these arithmetic test scales even a very loose polynomial fits.
    for r in (256, 1024, 4096):
        N = 1 << r
        h = L(N)**2
        assert h**12 < N and h > r*L(N)
        # A single allowed spike at N suffices for this block.
        assert L(N-1) < h and L(N+1) < h
    print("Bisection, coloring and budget cases", levels)


def ends(p, positive=False):
    return {v for sign, edge in p if sign or not positive for v in edge}


def compatible(a, b, bag):
    return (ends(a, True) & ends(b) <= bag and ends(b, True) & ends(a) <= bag)


def signed(p):
    yes = {e for sign, e in p if sign}
    no = {e for sign, e in p if not sign}
    return yes, no


def check_splice():
    # One fixed vertex. Each tuple's other vertices carry its index.
    # All six positive pairs are checked four times. A paired negative
    # deliberately conflicts with a different tuple's positive.
    count = 131
    bag = {(0, 0)}

    def vertex(i, part):
        return (part, 0 if part == 0 else i % count)

    def path(i):
        row = []
        for a, b in combinations(range(4), 2):
            row.append((True, (vertex(i, a), vertex(i, b))))
            row.append((False, (vertex(i+1, a), vertex(i+1, b))))
        return row*4 + [(True, ())]*16

    rows = [path(i) for i in range(count)]
    for row in rows:
        plus, minus = signed(row)
        assert not (plus & minus) and len(plus - {()}) == 6
    assert not compatible(rows[1][:32], rows[0][32:], bag)
    assert set.intersection(signed(rows[1][:32])[0], signed(rows[0][32:])[1])

    def merge(first, length):
        if length == 1:
            return [p[first:first+1] for p in rows]
        a = merge(first, length//2)
        b = merge(first + length//2, length//2)
        for shift in range(count):
            other = b[shift:] + b[:shift]
            if all(compatible(x, y, bag) for x, y in zip(a, other)):
                break
        else:
            raise AssertionError("no shift survived in scaled test")
        result = [x+y for x, y in zip(a, other)]
        for path0 in result:
            plus, minus = signed(path0)
            assert not plus & minus
            # Outside the bag, positive endpoints occur in distinct edges.
            full = [v for e in plus for v in e if v not in bag]
            assert len(full) == len(set(full))
        return result

    output = merge(0, len(rows[0]))
    # A permutation preserves exactly the transition multiset per position.
    for old, new in zip(zip(*rows), zip(*output)):
        assert sorted(old) == sorted(new)
    print("Spliced signed paths and transitions", count, sum(map(len, output)))


def check_avoidance():
    # Force the last possible left choice. Each right endpoint spoils
    # one distinct earlier choice, all by negative probes.
    tests = 0
    for u in range(1, 41):
        left = [[(True, (0, i))]*u for i in range(1, 2*u+2)]
        right = [(False, (2*i+1, 2*i+2)) for i in range(u)]
        assert [compatible(p, right, {0}) for p in left] == [False]*(2*u) + [True]
        assert len(ends(right)) == 2*u
        tests += 1
    print("Last-choice avoidance cases", tests)


def check_nested():
    # A small predetermined block, with two-colorable background and
    # a few literal paths depending on shorter answers. Variable a,b,c
    # is an edge of a possible triangle in the fresh pool.
    def triangle(x):
        return tuple(combinations(tuple(enumerate(x)), 2))

    def facts(raw_edges):
        # Address order, including two indirect probes and a reused no.
        a, b, c = triangle((0, 0, 0))
        s0 = a in raw_edges and c not in raw_edges
        s1 = s0 and b in raw_edges
        s2 = s1 and c in raw_edges
        s3 = s1 and not s2 and all(e in raw_edges for e in triangle((1, 1, 1)))
        s4 = not s3 and all(e in raw_edges for e in triangle((2, 2, 2)))
        return [s0, s1, s2, s3, s4, s1 and not s2 and not s3 and not s4]

    a, b, c = triangle((0, 0, 0))
    graph = {a, b}
    # Frozen yes paths query a and not c, then b. The other two
    # potential triangles are excluded by separate recorded no rows.
    assert facts(graph) == [True, True, False, False, False, True]
    assert c not in graph
    assert facts(graph | {c}) != facts(graph)
    direct = triangle((3, 3, 3))[1]

    def trace0(data):
        answers = facts(data)
        transcript = [answers[1]]
        if transcript[0]:
            transcript.append(direct in data)
        transcript.extend([answers[3 if transcript[-1] else 4], answers[5]])
        return transcript

    original = trace0(graph)
    unchanged = changed = 0
    for x in product((1, 2, 4, 5), repeat=3):
        new = graph.union(triangle(x))
        if facts(new) == facts(graph):
            assert trace0(new) == original
            unchanged += 1
        else:
            assert x in ((1, 1, 1), (2, 2, 2))
            assert trace0(new) != original
            changed += 1
    assert unchanged == 62 and changed == 2
    print("Stable and excluded tuples in nested example", unchanged, changed)


def check_binary_table():
    entries = 0
    for width in range(11):
        for bits in product("01", repeat=width):
            position = (1 << width) - 1 + int("0" + "".join(bits), 2)
            assert bin(position + 1)[3:] == "".join(bits)
            entries += 1
    gaps = 0
    for a in range(1, 6):
        d = a + 3
        for C in (1, 8, 40):
            for n in range(128):
                if (n+2)**2 <= 2*C*2**a + 2:
                    continue
                H, next_h = (n+2)**d, (n+3)**d
                Q = (H + next_h)//2
                assert H + C*(n+2)**a < Q < next_h - C*(n+3)**a
                gaps += 1
    print("Virtual table indices and charged gaps", entries, gaps)


if __name__ == "__main__":
    check_clock()
    check_arithmetic()
    check_splice()
    check_avoidance()
    check_nested()
    check_binary_table()
