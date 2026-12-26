"""Checks on K_{3,3}. Every edge is a separate input bit. No solver."""
from collections import Counter
from itertools import combinations, product


def signs(xs):
    return product((0, 1), repeat=len(xs))


def character_test(edges, stars):
    # On K_{3,3} every shore of size 3 has at least 5 crossing edges.
    # Charge vertex zero. Work at degree 4.
    moments = {}
    for n in range(4):
        for shore in combinations(range(6), n):
            cut = frozenset(i for i, (u, v) in enumerate(edges, 1)
                            if (u in shore) != (v in shore))
            if len(cut) <= 4:
                assert n < 3 and cut not in moments
                moments[cut] = -1 if 0 in shore else 1
    assert moments[frozenset()] == 1

    def price(cube):
        # Multiply by 2**len(cube) so the calculation is integral.
        total = 0
        for take in signs(cube):
            key = frozenset(abs(lit) for lit, yes in zip(cube, take) if yes)
            sign = (-1)**sum(lit < 0 for lit, yes in zip(cube, take) if yes)
            total += sign*moments.get(key, 0)
        return total

    clauses = []
    checked = 0
    for v, star in enumerate(stars):
        # Signed literals form a clause. Its violation sets negative literals to one.
        for bits in signs(star):
            if sum(bits) % 2 != (v == 0):
                c = tuple(-e if b else e for e, b in zip(star, bits))
                clauses.append(c)
                extras = [()] + [(s*i,) for i in range(1, 10) if i not in star
                                 for s in (-1, 1)]
                for extra in extras:
                    assert price(c+extra) == 0
                    checked += 1
    assert checked == 312 and len(clauses) == 24
    print("character checks", checked)
    return clauses


def copy_control(clauses):
    # r stores current relay. Substituting the old variable for a copy
    # and constant one for each private bit must give exactly the input.
    mapping = [None]

    def fresh(old=0):
        mapping.append(old)
        return len(mapping)-1

    def implication(u, v):
        t, a, b, c, z = [fresh() for _ in range(5)]
        return [(-u, v, -t), (t, a, -b), (a, b, -c), (b, c, -z),
                (b, c, z), (t, -a, -z), (t, -a, z)]

    r = {e: fresh(e) for e in range(1, 10)}
    aux, copied = [], []
    for clause in clauses:
        row = []
        for lit in clause:
            e = abs(lit)
            u, p, v = r[e], fresh(e), fresh(e)
            r[e] = v
            row.append(p if lit > 0 else -p)
            aux.extend(implication(u, p)+implication(p, v)+implication(v, u))
        copied.append(tuple(row))
    uses = Counter(abs(i) for c in copied+aux for i in c)
    for x, n in uses.items():
        for _ in range(4-n):
            a, b, c, d, e = [fresh() for _ in range(5)]
            aux.append((x, a, b))
            aux.extend((u, v, w) for u in (a, b) for v, w in combinations((c, d, e), 2))

    all_rows = copied+aux
    assert all(len(set(map(abs, c))) == len(c) == 3 for c in all_rows)
    assert len({frozenset(c) for c in all_rows}) == len(all_rows)
    assert Counter(abs(i) for c in all_rows for i in c) == {e: 4 for e in range(1, len(mapping))}
    assert len(mapping)-1 == 9*317 and 3*len(all_rows) == 4*(len(mapping)-1)

    def project(clause):
        out = []
        for lit in clause:
            e = mapping[abs(lit)]
            if e == 0 and lit > 0:
                return None
            if e:
                val = e if lit > 0 else -e
                if -val in out:
                    return None
                out.append(val)
        return tuple(out)

    assert [project(c) for c in copied] == clauses
    assert all(project(c) is None for c in aux)
    print("copied variables", len(mapping)-1, "clauses", len(all_rows))


def scan(clauses, x, d, g):
    w = 3
    a = min(len(clauses), d//w)
    b = min(a, max(1, g//w))
    assert d >= w and g <= d

    def first(left, right, budget):
        reads = 0
        for j in range(left, right):
            reads += w
            assert reads <= budget
            if all(x[abs(l)-1] == (l < 0) for l in clauses[j]):
                return j
        return None

    def flag(left, right):
        return first(left, right, d) is not None

    for i in range(0, len(clauses), a):
        j = min(len(clauses), i+a)
        if flag(i, j):
            break
    else:
        raise AssertionError("no failed batch")
    while j-i > b:
        k = (i+j)//2
        if flag(i, k):
            j = k
        else:
            i = k
    return i if g < w else first(i, j, g)


if __name__ == "__main__":
    edges = list(product(range(3), range(3, 6)))
    stars = [[i for i, e in enumerate(edges, 1) if v in e] for v in range(6)]
    cnf = character_test(edges, stars)
    copy_control(cnf)
    count = 0
    for x in signs(edges):
        bad = [i for i, c in enumerate(cnf) if all(x[abs(l)-1] == (l < 0) for l in c)]
        for d in (3, 4, 6, 13, 18, 21, 35, 72, 80):
            for g in (0, 2, d//2, d):
                assert scan(cnf, x, d, g) == min(bad)
                count += 1
    print("exact batch tests", count)
