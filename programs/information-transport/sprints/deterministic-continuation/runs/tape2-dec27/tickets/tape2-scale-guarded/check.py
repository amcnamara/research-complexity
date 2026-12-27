"""Small Boolean checks of the structural reductions, with no minimization search."""
from collections import Counter
from itertools import product
from fractions import Fraction


def cube(n):
    return tuple(product((0, 1), repeat=n))


def eval_gate(op, *args):
    if op == '&':
        return int(all(args))
    if op == '|':
        return int(any(args))
    assert op == '~' and len(args) == 1
    return 1 - args[0]


def local():
    # Two points on the free slice, one critical address.
    count = 0
    for op in '&|~':
        arity = 1 if op == '~' else 2
        for args in product(cube(3), repeat=arity):
            def marked(v):
                return int(v[0] == v[1] and v[2] == 1)
            result = tuple(eval_gate(op, *point) for point in zip(*args))
            pins = sum(map(marked, args))
            bonus = int(pins == 1 and marked(result))
            saved = int(any(a == b for a, b, _ in args))
            assert pins + bonus <= saved + marked(result)
            if op == '|' and args[0] == (1, 1, 1) and not args[1][-1]:
                assert bonus == 1
            count += 1
    print('local marked inequalities', count)


def reader():
    # The second pin may itself have different values on the two sides.
    cases = 0
    for i, op, u, v in product(range(2), '&|~', range(2), range(2)):
        def direct(x, other):
            return 1-x if op == '~' else eval_gate(op, x, other)
        ordinary, changed = direct(i, u), direct(1-i, v)
        pair = (ordinary, changed)
        if op == '~':
            assert pair == (1-i, i)
        elif op == '&':
            assert pair == ((u, 0) if i else (0, v))
        else:
            assert pair == ((1, v) if i else (u, 1))
        cases += 1
    print('oriented pin pairs', cases)


def trace(values, gates):
    wires = list(values)
    for op, *pins in gates:
        wires.append(eval_gate(op, *(wires[p] for p in pins)))
    return tuple(wires)


def gate_count(sigma, tau, gates):
    """Physical pin counts for one trace restricted at several core addresses."""
    offset = len(tau)-len(gates)
    marked = {i for i, high in enumerate(tau)
              if high and len({v[i] for v in sigma}) == 1}
    assert len(tau)-1 not in marked
    uses = Counter(p for _, *pins in gates for p in pins if p in marked)
    assert uses.keys() == marked
    extra = sum(uses.values())-len(marked)
    hit = two = other = 0
    for j, (_, *pins) in enumerate(gates, offset):
        m = sum(p in marked for p in pins)
        hit += (m > 0)
        two += (m == 2)
        other += (j in marked and m < 2)
        assert m != 2 or j in marked
    raw = len([i for i in marked if i < offset])
    assert hit + two == sum(uses.values()) == raw + two + other + extra
    return raw, hit, other, extra


def sections(gates, core, t, marker, terminal):
    tables = {}
    for x in cube(t):
        for z in range(2):
            out = {w: trace((*w, z, *x), gates)[-1] for w in cube(4)}
            for w, value in out.items():
                if not z or w not in terminal:
                    assert value == (core(*w) and (not z or all(x)))
            if z:
                tables[x] = tuple(out[w] for w in terminal)
    tau = trace((*marker, 1, *((1,)*t)), gates)
    sigma = [trace((*w, 0, *((1,)*t)), gates) for w in cube(4)]
    return tables, gate_count(sigma, tau, gates)


def abstract_examples():
    # These slices test the hypotheses of the pin proofs only. They are
    # not the terminal subcube T of the prescribed random source.
    # a,d,b,e,z,x1,x2. G=(a&d)|~(b&e). The two OR sources differ.
    five = [('&', 2, 3), ('|', 4, 7), ('~', 8),
            ('|', 5, 2), ('&', 10, 0), ('|', 6, 3), ('&', 12, 1),
            ('&', 11, 13), ('|', 9, 14)]
    def g(a, d, b, e):
        return (a & d) | (1 - (b & e))
    marker = (1, 1, 0, 0)
    terminal = [w for w in cube(4) if g(*w) and w != marker]
    tabs, counts = sections(five, g, 2, marker, terminal)
    assert len(set(tabs.values())) == 4 and counts == (3, 5, 2, 0)
    for x, v in tabs.items():
        expected = tuple(a & d & (b | x[0]) & (e | x[1])
                         for a, d, b, e in terminal)
        assert v == expected
    print('five insertions, sections, (raw, hit, other, extra)', len(set(tabs.values())), counts)

    # a,b,e,f,z,s,u,v. G=a&((b&e)|~f). Observe a=0 and the marker.
    three = [('&', 4, 5), ('&', 8, 6), ('&', 8, 7),
             ('|', 2, 10), ('|', 1, 9), ('|', 3, 4),
             ('~', 13), ('&', 11, 12), ('|', 14, 15), ('&', 0, 16)]
    def h(a, b, e, f):
        return a & ((b & e) | (1-f))
    marker = (1, 0, 0, 0)
    terminal = [w for w in cube(4) if w[0] and w != marker]
    tabs, counts = sections(three, h, 3, marker, terminal)
    assert counts == (4, 6, 0, 2)
    assert len({tabs[tuple(j != i for j in range(3))] for i in range(3)}) == 3
    print('three distinct single omissions, counts', counts)
    lifts = 0
    for labels in product(range(3), repeat=6):
        if len(set(labels)) != 3:
            continue
        high = set()
        low = set()
        for x in cube(6):
            reduced = tuple(all(x[j] for j, g in enumerate(labels) if g == i)
                            for i in range(3))
            (high if all(x) else low).add(tabs[reduced])
        assert high == {tabs[1, 1, 1]} and low == {v for k, v in tabs.items() if not all(k)}
        lifts += 1
    assert lifts == 540
    print('labelled lifts to six bits', lifts)


def masks():
    t = 6
    bits = cube(t)
    # All individual subsets, including those splitting the pairs.
    for beta in range(2):
        answers = set()
        for keep in bits:
            section = []
            for x in bits:
                u = all(v for v, use in zip(x, keep) if use)
                v = all(v for v, use in zip(x, keep) if not use)
                for z, y, g in cube(3):
                    value = g and (not z or (u and (y or v)))
                    assert value == (g and (not z or (u if y else all(x))))
                section.extend(int(u and b) for b in (1, 1, 1, beta))
            answers.add(tuple(section))
        assert len(answers) == 2**t
        print('subset tables, beta', beta, len(answers))
    # A discrepancy can only be inserted when ALL spares are high.
    checks = 0
    for original in cube(3):
        for replacement in cube(3):
            if original == replacement:
                continue
            diff = next(i for i in range(3) if original[i] != replacement[i])
            for i in range(t+2):
                spares = tuple(j != i for j in range(t+2))
                seen = replacement if all(spares) else original
                assert seen[diff] != replacement[diff]
                checks += 1
    print('payload discrepancy witnesses', checks)


def scales():
    checks = 0
    for L in range(48, 161):
        k = L//16
        t = 2*k
        S = 2**L
        R = 2**(4*k+5)
        assert 3**(8*t) <= 3**L and 3**t <= S
        assert (R//32)**4 <= S < 2**16*(R//32)**4
        checks += 1
    for degree in (1, 2, 8, 40):
        boundary = Fraction(2, 2*degree+1)
        assert boundary*(degree + Fraction(1, 2)) == 1
        assert Fraction(1, 8)*(2 + Fraction(1, 2)) < 1
    print('integer rounding cases', checks, 'and strict exponent boundaries')


if __name__ == '__main__':
    local()
    reader()
    abstract_examples()
    masks()
    scales()
