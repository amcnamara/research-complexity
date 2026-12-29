"""The eight locality-two controls in price.md. Every input record names 0 and 1."""
from itertools import product


def fixture(s0, s4, loop):
    # Records have four rows. All names are fixed throughout the eight cases.
    tables = []
    for values in ((s0, 0, s4, 0), ((0, 0, 4, 0) if loop else (0, 4, 0, 4))):
        tables += [tuple((v >> b) & 1 for v in values) for b in (2,1,0)]

    def at(offset, x):
        return sum(tables[offset+i][x >> 1] << (2-i) for i in range(3))

    s, p = [tuple(at(k,x) for x in range(8)) for k in (0,3)]
    assert p[0] == p[s[0]] == 0 and s[0] != 0
    edges = [(x,s[x]) for x in range(8) if p[s[x]] == x]
    assert edges == [(0,s0), (4,s4)]
    tails = {x for x,y in edges}
    heads = {y for x,y in edges}
    answers = (tails ^ heads) - {0}
    colours = {v >> 2 for v in answers}
    print(edges, "answers", sorted(answers), "colours", sorted(colours))
    return tuple(b for t in tables for b in t), colours


def neighbour(a, b, slot):
    assert [i for i, (x,y) in enumerate(zip(a[0], b[0])) if x != y] == [slot]


def checks():
    blue = {e: fixture(2+4*e, 4, True) for e in (0,1)}
    red = {(v,e): fixture(v, 2+4*e, False) for v,e in product((4,5,1), (0,1))}
    for e in (0,1):
        assert blue[e][1] == red[4,e][1] == {e}
        neighbour(red[4,e], red[5,e], 8)
        neighbour(red[5,e], red[1,e], 0)
        assert red[1,e][1] == {0,1}
    neighbour(blue[0], blue[1], 0)
    neighbour(red[4,0], red[4,1], 2)
    print("eight valid sources, six one-entry comparisons OK")


if __name__ == "__main__":
    checks()
