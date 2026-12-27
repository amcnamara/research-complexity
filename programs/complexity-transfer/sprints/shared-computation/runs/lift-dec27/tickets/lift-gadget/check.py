"""Local exhaustive checks for the cubic construction and the label cost."""
from itertools import product


def words(n):
    return product((0, 1), repeat=n)


def parity(bits):
    return sum(bits) % 2


def selectors(B):
    # Prefix bits, then indicators. A forbidden assignment encodes one clause.
    valid = {(0, 0, 0), (0, 1, 1), (1, 1, 0)}
    bad = set(words(3)) - valid
    choices = {}
    for p in words(B + 1):
        for s in words(B):
            if p[0] or not p[B]:
                continue
            if any((p[j], p[j+1], s[j]) in bad for j in range(B)):
                continue
            assert sum(s) == 1
            i = s.index(1)
            assert i not in choices
            choices[i] = (p, s)
    assert len(choices) == B
    for i, (p, s) in choices.items():
        assert p == tuple(int(j > i) for j in range(B + 1))
        assert s == tuple(int(j == i) for j in range(B))
    return choices


def vertex(B, charge):
    # A guard is three (edge, selector index, value) triples. A key holds
    # the guards, the three horizontal indices and a forbidden six-bit pattern.
    clauses = {}
    for j in range(B):
        local_charge = charge if j == 0 else 0
        cases = product(range(B), repeat=3) if j == 0 else words(3)
        for choice in cases:
            if j == 0:
                guard = tuple((e, choice[e], 1) for e in range(3))
                ins = choice
            else:
                guard = tuple((e, j, choice[e]) for e in range(3))
                ins = tuple(0 if active else j for active in choice)
            bad = {z for z in words(6) if parity(z) != local_charge}
            assert len(bad) == 32
            clauses[j, guard] = (ins, bad)
    assert len(clauses) == B**3 + 8*(B-1)
    return clauses


def check_map(B, m):
    choices = selectors(B)
    count = 0
    for c in (0, 1):
        clauses = vertex(B, c)
        for addr in product(range(B*(m-1)), repeat=3):
            slots = tuple(a // (m-1) for a in addr)
            s = [choices[j][1] for j in slots]
            enabled = [(j, ins, bad) for (j, guard), (ins, bad) in clauses.items()
                       if all(s[e][i] == bit for e, i, bit in guard)]
            assert sorted(j for j, _, _ in enabled) == list(range(B))
            # Each nonconstant table entry is its own symbol. This tests
            # dependence on all Bob entries before enumerating the selected bits.
            for j, ins, bad in enabled:
                cells = []
                for e, i in enumerate(ins):
                    table = [None] + [(e, (m-1)*i + t) for t in range(m-1)]
                    a = 1 + addr[e] % (m-1) if slots[e] == i else 0
                    cells.append(table[a])
                assert cells == (list(enumerate(addr)) if j == 0 else [None]*3)
                for bits in words(3):
                    values = tuple(0 if q is None else bits[q[0]] for q in cells)
                    pattern = values + (0, 0, 0)
                    assert (pattern in bad) == (j == 0 and parity(bits) != c)
                    if pattern in bad:
                        assert pattern[:3] == bits
                    count += 1
    return count


def projection_check():
    # For M=2 enumerate all families T, including correlated triples.
    triples = list(words(3))
    cases = 0
    for mask in words(len(triples)):
        T = [p for p, used in zip(triples, mask) if used]
        largest = max(len({p[i] for p in T}) for i in range(3))
        assert len(T) <= largest**3
        for c in (0, 1):
            valid = 0
            for table in words(6):
                if all(parity(table[2*i+p[i]] for i in range(3)) != c for p in T):
                    valid += 1
            assert valid <= 2**(6-largest)
            cases += 1
    return cases


if __name__ == "__main__":
    # G = H = K4. The local checks apply at both types of charge.
    n, B = 6, 4
    vertices = 2*n//3
    print("variables", n*(3*B+1) + vertices*6)
    print("clauses", n*(5*B+2) + vertices*32*(B**3 + 8*(B-1)))
    for m in (2, 3):
        print("addresses", m, "local slot and pattern tests", check_map(B, m))
    print("projection tests", projection_check())
