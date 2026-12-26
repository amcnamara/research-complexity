"""Finite tests of (19)–(22). Edges are (row, column) pairs of labels."""
from itertools import combinations, permutations, product
from math import factorial

from graphs import bits, tiny_tables


def switches(p):
    assert p in (2, 4, 8, 16)
    up = [1 << i for i in range(p.bit_length()-1)]
    return up + up[-2::-1]


def traces(p):
    # Keep one certificate for each permutation attainable at each level.
    # Only needed up to p = 8. Wire w in a stage of stride s has outputs
    # w and w xor s, with disjoint two-wire switches.
    states = {tuple(range(p)): []}
    for s in switches(p):
        pairs = [(w, w ^ s) for w in range(p) if w < (w ^ s)]
        nxt = {}
        for mask in range(1 << len(pairs)):
            swap = list(range(p))
            for i in bits(mask):
                a, b = pairs[i]
                swap[a], swap[b] = b, a
            for perm, path in states.items():
                out = tuple(swap[w] for w in perm)
                if out not in nxt:
                    nxt[out] = path + [out]
        states = nxt
    assert len(states) == factorial(p)
    return states


def extend(p, part):
    perm = dict(part)
    assert len(perm) == len(set(perm.values())) == len(part)
    left = sorted(set(range(p))-set(perm))
    right = sorted(set(range(p))-set(perm.values()))
    perm.update(zip(left, right, strict=True))
    return tuple(perm[i] for i in range(p))


def board_tests(routes):
    n, p = 2, 8
    levels = switches(p)
    length = len(levels)
    u = p*(length+1)
    h, m = n+3*u, 3*u+6*p*length+9*n
    label = lambda net, level, wire: n+net*u+p*level+wire
    ins = lambda net, i: label(net, 0, i)
    outs = lambda net, i: label(net, length, i)
    arcs = [{(label(net, lev, w), label(net, lev+1, v))
             for lev, s in enumerate(levels) for w in range(p) for v in (w, w ^ s)}
            for net in range(3)]
    fixed = {(u, u) for u in range(n, h)} | arcs[1] | arcs[2]
    fixed.update((outs(0, i), i//3) for i in range(3*n))
    fixed.update((i, ins(1, i)) for i in range(n))
    fixed.update((outs(2, i), i) for i in range(n))
    slots = {(i//3, ins(0, i)) for i in range(3*n)}
    bridges = [(outs(1, i), ins(2, i)) for i in range(n)]
    host = fixed | arcs[0] | slots | set(bridges)
    assert len(host) == m and all(0 <= v < h for edge in host for v in edge)

    def paths(net, part):
        perm = extend(p, part)
        lists = [tuple(range(p))] + routes[perm]
        return [[label(net, j, seq[i]) for j, seq in enumerate(lists)] for i in range(p)]

    def edges(path):
        return set(zip(path, path[1:]))

    all_edges = list(product(range(n), repeat=2))
    cases = 0
    for mask in range(1 << len(all_edges)):
        board = [all_edges[i] for i in bits(mask)]
        table = tiny_tables(n, board)
        # Local address of a contact uses the opposite endpoint.
        src = [3*i+j for i, j in board]
        dst = [3*j+i for i, j in board]
        first = paths(0, list(zip(src, dst, strict=True)))
        pins = fixed.union(*(edges(q) for q in first))
        for word in range(1 << len(board)):
            match, cover = table(word)
            active = {(board[i][0], first[src[i]][0]) for i in bits(word)}
            unmatched_l = sorted(set(range(n))-{board[i][0] for i in match})
            unmatched_r = sorted(set(range(n))-{board[i][1] for i in match}, reverse=True)
            delta = n-len(match)
            for j in range(n+1):
                x = pins | active | set(bridges[:j])
                assert x <= host and len(x) == word.bit_count()+3*u+5*p*length+5*n+j
                k = min(delta, j)
                second = paths(1, list(zip(unmatched_l[:k], range(k), strict=True)))
                third = paths(2, list(enumerate(unmatched_r[:k])))
                witness = set()
                for i in match:
                    a, b = board[i]
                    witness |= edges([a]+first[src[i]]+[b])
                for t in range(k):
                    a, b = unmatched_l[t], unmatched_r[t]
                    witness |= edges([a]+second[a]+third[t]+[b])
                used = {a for a, _ in witness}
                witness.update((i, i) for i in range(n, h) if i not in used)
                assert witness <= x
                assert len({a for a, _ in witness}) == len({b for _, b in witness}) == len(witness)
                assert len(witness) == h-max(0, delta-j)
                if j >= delta:
                    left, right = set(range(h)), set()
                else:
                    left = {a//2 for a in cover if not a % 2}
                    right = {b//2 for b in cover if b % 2}
                    # On each path take all rows if the initial contact
                    # is already covered, otherwise take all columns.
                    for q in first:
                        a = (q[0]-n)//3
                        if (a, q[0]) not in x or a in left:
                            left.update(q)
                        else:
                            right.update(q)
                    right.update(range(n+u, n+2*u))
                    left.update(range(n+2*u, h))
                    left.update(a for a, _ in bridges[:j])
                assert len(left)+len(right) == len(witness)
                assert all(a in left or b in right for a, b in x)
                cases += 1
    print("universal board certificates", cases)


def interval_tests(n):
    simple = good = checks = 0
    indices = range(n)
    intervals = [[(a+j) % n for j in range(length)]
                 for length in range(2, n-2) for a in indices]
    for perm in permutations(indices):
        if any(perm[i] in (i, (i+1) % n) for i in indices):
            continue
        simple += 1
        neigh = [{i, (i+1) % n, perm[i]} for i in indices]

        def enough(rows):
            return len(set().union(*(neigh[i] for i in rows))) >= len(rows)+2

        if not all(enough(rows) for rows in intervals):
            if n <= 7:
                assert not all(enough(bits(mask)) for mask in range(1, 1 << n)
                               if mask.bit_count() <= n-2)
            continue
        good += 1
        if n <= 7:
            assert all(enough(bits(mask)) for mask in range(1, 1 << n)
                       if mask.bit_count() <= n-2)
            possible = set()
            for diag in product(*neigh):
                if len(set(diag)) == n:
                    possible.update(combinations(enumerate(diag), 2))
            board = [(i, j) for i in indices for j in neigh[i]]
            for e, f in combinations(board, 2):
                assert ((e, f) in possible) == (e[0] != f[0] and e[1] != f[1])
                checks += 1
    print("side, simple, condition (22), co-occurrences tested", n, simple, good, checks)


if __name__ == "__main__":
    assert __debug__
    for width in (2, 4, 8):
        settings = traces(width)
        print("width and permutations", width, len(settings))
    board_tests(settings)
    for n in range(3, 10):
        interval_tests(n)
