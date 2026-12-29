"""Exact checks of two patch restrictions and demand patterns. Python 3."""
from itertools import product
from pathlib import Path
import sys

siblings = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(siblings / d) for d in ("bit-shallow-labels", "bit-layout-size")]
from controls import const, word, edge_census, patch
from layout import bits, description
from check_layout import row
from checks import Probe
from routers import packed, sorted_reads, Tiny


def number(w):
    return word(len(w), [j for j, b in enumerate(w) if b])


def fixed(r, pi, x, y):
    n = len(pi)
    s = [row((1,), lambda u: u & r), row((1,), lambda u: 1-u), row((1,), int)]
    p = [const(0), row((2,), int), const(0)]
    for i in range(n):
        s.append(row((1,), lambda u: u & x[i]))
        p.append(row((3+n+i, 3+pi[i]), lambda c, z: c & (z ^ y[i])))
    for i in range(n):
        s.append(row((1, 3+i), lambda u, z: u & (1-z)))
        p.append(const(0))
    return s+p


def coords(pi, locality):
    n = len(pi)
    keep = lambda j: row((j,), int, locality)
    z = const(0, locality)
    data = [keep(3+i) for i in range(n)]
    t = keep(2)
    s = [z, const(1, locality), t] + data + [keep(3+n+i) for i in range(n)] + [z]
    p = [z, z, t] + data + [keep(3+i) for i in pi] + [z]
    return s+p


def test_projections(n):
    words = list(product((0, 1), repeat=n))
    pairs = list(product(words, repeat=2))
    legal = {tuple([b]*len(pairs)) for b in (0, 1)}
    for col in zip(*(x+y for x, y in pairs)):
        legal.update([col, tuple(1-a for a in col)])
    total = patches = sites = 0
    for shift in range(n):
        pi = [(i+shift) % n for i in range(n)]
        m = 2*n+3
        middle = word(m, [1])
        for r in (0, 1):
            prints = []
            for x, y in pairs:
                rows = fixed(r, pi, x, y)
                prints.append(description(m, 2, rows))
                equal = y == tuple(x[j] for j in pi)
                last = number((r, 0, 1)+x+(1,)*n)
                edges = [(0, middle)] + ([(middle, last)] if equal else [])
                edge_census(rows, edges, set(range(m)))
                assert edges[-1][1] >> (m-1) == r*equal
                total += 1
                if n <= 3:
                    patch(rows, middle, [] if equal else [1])
                    patches += 1
                    if equal:
                        patch(rows, last, [1])
                        patches += 1
            assert set(zip(*prints)) <= legal

        m += 1
        for k in (1, 2):
            rows = coords(pi, k)
            edges = []
            for t, x in product((0, 1), words):
                y = tuple(x[j] for j in pi)
                edges.append(tuple(number((0, h, t)+x+y+(0,)) for h in (0, 1)))
            edge_census(rows, edges, set(range(m)))
            assert all(max(edge) < 1 << (m-1) for edge in edges)
            sites += 1
            addresses = []
            for x, y in pairs:
                v = number((0, 0, 1)+x+y+(0,))
                equal = y == tuple(x[j] for j in pi)
                if n <= 3:
                    patch(rows, v, [-1] if equal else [])
                    patches += 1
                addresses.append([b for c in (24 << m, 1) for off in range(17)
                                  for b in bits(c+16*v+off, m+7)])
            assert set(zip(*addresses)) <= legal
    return total, sites, patches


def demands():
    count = 0
    for size in (4, 8):
        half, width = size//2, (size-1).bit_length()
        cases = [[j]*size for j in range(size)]
        cases += [[(i+j) % size for i in range(size)] for j in range(size)]
        cases += [[(i+j) % half for i in range(half)] + [a]*half
                  for j in range(half) for a in range(size)]
        batch = [bits(x, size)+[b for j in perm for b in bits(j, width)]
                 for perm in cases for x in range(1 << size)]
        for sort in (True, False):
            table = list(range(2, 2+size))
            queries = [[1]+list(range(i, i+width))
                       for i in range(2+size, 2+size+width*size, width)]
            g = Probe(size+width*size)
            out = (sorted_reads(g, table, queries) if sort else
                   packed(g, table, queries, 1, Tiny))
            words = g.eval(batch)
            for port, gate in enumerate(out):
                plane = ''.join(str((x >> perm[port]) & 1) for perm in cases
                                for x in range(1 << size))
                assert int(plane[::-1], 2) == words[gate]
        count += len(batch)
    return count


if __name__ == "__main__":
    print("per router", demands(), "batches")
    tests = list(zip(*(test_projections(n) for n in range(1, 5))))
    print("fixed graphs, site graphs, signed patches", *map(sum, tests))
