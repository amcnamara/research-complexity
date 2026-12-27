"""Finite checks for the counts in groups.md and the signals of returns.md."""

from itertools import combinations, product
from math import comb


def prices():
    checked = 0
    for n, q, degree, pairs in product(range(1, 18), (2, 3, 4, 64), (3, 4, 9, 18), range(5)):
        length = degree + 1
        slots = length * n
        for links in range(degree * n // 2 + 1):
            count = 2 * links * q**3 + (slots - 2 * links) * q**2
            trees = q * (slots + links) + n
            leaves = 6 * links * q**3 + 2 * (slots - 2 * links) * q**2 + n * (q**2 + 1)
            vertices = count + n + leaves - 2 * trees
            edges = 2 * leaves - 3 * trees
            requests = 4 * vertices - 2 * edges
            slack = 3 * vertices - 2 * requests - 5 * links * q**3
            assert slack == (links * (3 * q**3 - 6 * q)
                             + (slots - 2 * links) * (q**2 - 2 * q) + n * (3 * q**2 - 4))
            assert slack >= pairs
            A = (4 * length + 2) * q**3
            order = 10 * A * n
            isolated, adjustment = divmod(order - vertices - requests - 8 * pairs, 5)
            if adjustment:
                order += 5 - adjustment
                isolated += 1
            assert order // (10 * A) == n and isolated >= 0
            core = requests + 6 * pairs + 4 * isolated
            cycles = core // (1000 * degree + 1)
            arbitrary = 2 * (links * q**3 + requests + 3 * isolated + 5 * pairs) + degree * cycles
            assert 1000 * arbitrary <= 1201 * order
            if q >= 64:
                ordered = 2 * links * q**3 + 2 * (1000 * degree + 3) * n + (6 + degree) * cycles + 40
                assert 1000 * ordered <= 30 * order
            checked += 1
    print("count identities and costs", checked)


def ordered_boundaries():
    tests = 0
    for requests in product(range(1, 7), repeat=3):
        for isolated, size in product(range(1, 9), range(4, 12)):
            labels = [i for i, r in enumerate(requests) for _ in range(r)]
            labels.extend(3 + j for j in range(isolated) for _ in range(4))
            groups = [labels[j:j+size] for j in range(0, len(labels), size)]
            unpaid = sum(sum(i < 3 for i in g) for g in groups if len(set(g)) > 1)
            assert unpaid <= len(requests) * size
            lost = sum(4 - max(g.count(3 + j) for g in groups) for j in range(isolated))
            assert lost <= 3 * (len(groups) - 1)
            tests += 1
    print("consecutive groupings", tests)


def legal():
    # K5, partition 01 | 234. Make a single Bob table with opposite
    # demands on crossing edge 02 and one public charge at vertex 4.
    edges = list(combinations(range(5), 2))
    cross = [e for e in edges if e[0] < 2 <= e[1]]
    ports = {w: [e for e in edges if w in e] for w in range(5)}
    D = 2 * len(cross)
    charge = 4
    f = cross[0]
    table = {e: (int(e == (2, 4)), int(e == (2, 4)) ^ int(e == f)) for e in edges}
    rows = {}
    for w in range(5):
        rows[w] = {x for x in product((0, 1), repeat=4)
                   if sum(table[e][a] for e, a in zip(ports[w], x)) % 2 == int(w == charge)}
        assert len(rows[w]) == (8 if w in f else 16)
    spare = [(w, e) for e in cross if e != f for w in e]
    for rank in range(D - 1):
        for sign in (0, 1):
            checked = 0
            for w in range(5):
                block = {x for x in product((0, 1), repeat=4)
                         if all((w, e) in spare[:rank] or a == int(not sign and w == 2 and e == f)
                                for e, a in zip(ports[w], x))}
                if sign:
                    assert (0, 0, 0, 0) in block
                else:
                    assert block <= rows[w]
                checked += len(block).bit_length()-1
            assert checked == rank
    print("matched ranks on one table", D - 1)


def distinguishing():
    # bit masks of allowed values at each end, 1={0}, 2={1}, 3={0,1}
    cases = 0
    for m in range(2, 10):
        for h in range(1, min(m, 4)+1):
            sets = list(combinations(range(m), h))
            assert len(sets) == comb(m, h)
            for S in sets:
                for T in sets:
                    if S == T:
                        continue
                    f = next(iter(set(T) - set(S)))
                    for nonempty in (0, 1):
                        for u in range(2*m - h - nonempty):
                            masks = [1] * (2*m)
                            masks[f] = 3 if nonempty else 2
                            masks[f+m] = 2
                            extra = [j for j in range(2*m) if j not in S and j != f
                                     and (not nonempty or j != f+m)]
                            for j in extra[:u]:
                                masks[j] = 3
                            assert masks.count(3) == u + nonempty
                            assert all(masks[j] & masks[j+m] for j in range(m))
                            assert all(masks[j] == 1 for j in S)
                            for j in T:
                                masks[j] &= 1
                            if nonempty:
                                assert min(masks) and masks.count(3) <= u
                                assert masks[f] & masks[f+m] == 0
                            else:
                                assert masks[f] == 0
                            cases += 1
    print("return distinctions", cases)


if __name__ == "__main__":
    prices()
    ordered_boundaries()
    legal()
    distinguishing()
