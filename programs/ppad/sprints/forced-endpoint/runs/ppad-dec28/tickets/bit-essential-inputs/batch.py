"""Replay the terminal-label test using template.py's fixed tables."""
from itertools import product
from template import (t, f, z, twin, high, ordinary, witness, relay, tree, width,
                      row, build, delta, graph, start, path, NOR, AND, OR)


def batch(d, col, cells, pairs, names):
    S, P = build()
    for a in range(width):
        h = witness+a
        S[h] = row(t, h, AND)
    for a, (i, value) in enumerate(zip(cells, names)):
        w = witness+value
        if d:
            h = relay+a
            P[i], S[i] = row(w, (twin, t)[col], AND), row(h, z, NOR)
            S[h], P[h] = row(i, z, NOR), row(t, h, AND)
        else:
            S[i], P[i] = row(w, (high, z)[col], NOR), row(t, i, AND)
    for j, (a, c) in enumerate(pairs):
        S[tree+j] = row(cells[a], cells[c])
    S[tree+2] = row(tree, tree+1, OR)
    S[f] = row(tree+2, z)
    return S, P


def model(d, cells, pairs, names):
    edges = start()
    for vals in product((0, 1), repeat=width):
        hits = [vals[names[a]] != vals[names[c]] for a, c in pairs]
        if not any(hits):
            continue
        label = sum(v << (witness+i) for i, v in enumerate(vals))
        for a, i in enumerate(cells):
            read = vals[names[a]]
            label |= (read if d else 1-read) << i
            if d:
                label |= (1-read) << (relay+a)
        label |= (hits[0] << tree) | (hits[1] << (tree+1)) | (1 << (tree+2))
        edges |= path(shared=label)
    assert (edges == start()) == all(names[a] == names[c] for a, c in pairs)
    return edges


def run():
    matchings = [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]
    cells = ordinary[:width]
    count = single = edges = 0
    for d, col, pairs in product((0, 1), (0, 1), matchings):
        base = batch(d, col, cells, pairs, [0]*width)
        for names in product(range(width), repeat=width):
            maps = batch(d, col, cells, pairs, names)
            assert delta(base, maps) == {(d, i, col, a)
                                         for i, v in zip(cells, names)
                                         for a in range(2) if v >> a & 1}
            found = graph(maps, range(witness, witness+width))
            assert found == model(d, cells, pairs, names)
            count += 1
            single += len(found) == 1
            edges += len(found)
    print("paired prints", count, "diagonal", single, "mutual edges", edges)


if __name__ == '__main__':
    run()
