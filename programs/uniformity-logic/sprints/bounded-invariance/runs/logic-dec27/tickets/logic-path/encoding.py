"""Exact path codes for unrestricted binary relations. Use python3 -B encoding.py."""
from itertools import permutations
from math import factorial
from pathlib import Path
import runpy

control = runpy.run_path(str(Path(__file__).resolve().parents[6] / "control.py"))


def rank(p):
    """Lexicographic, on a permutation of range(len(p))."""
    remaining = list(range(len(p)))
    r = 0
    for x in p:
        i = remaining.index(x)
        r = r * len(remaining) + i
        remaining.pop(i)
    return r


def unrank(k, r):
    assert 0 <= r < factorial(k)
    remaining = list(range(k))
    word = []
    while remaining:
        i, r = divmod(r, factorial(len(remaining) - 1))
        word.append(remaining.pop(i))
    return tuple(word)


def suffix_size(count):
    k, cap = 0, 1
    while cap < count:
        k += 1
        cap *= k
    return k


def count(u, pair):
    return (1 << (u * u)) * (factorial(u) if pair else 1)


def path_size(u, pair):
    return 2 + suffix_size(count(u, pair))


def write_word(v, r):
    return (1, 2) + tuple(3 + i for i in unrank(v - 2, r))


def read_word(v, arcs):
    """Accept precisely a spanning directed path beginning with 1,2."""
    if v < 2 or len(arcs) != v - 1:
        return None
    succ = dict(arcs)
    if len(succ) != v - 1 or succ.get(1) != 2:
        return None
    word = [1, 2]
    seen = {1, 2}
    while word[-1] in succ:
        y = succ[word[-1]]
        if not 3 <= y <= v or y in seen:
            return None
        seen.add(y)
        word.append(y)
    if len(word) != v:
        return None
    return rank([i - 3 for i in word[2:]])


def decode(v, arcs, pair):
    r = read_word(v, arcs)
    if r is None:
        return None
    for u in range(1, v):
        size = path_size(u, pair)
        if size > v:
            break
        if size == v and r < count(u, pair):
            if pair:
                g, i = divmod(r, factorial(u))
                return u, g, unrank(u, i)
            return u, r, None
    return None


def relabel(u, g, p):
    """Row-major binary integer. Vertex i of the new graph denotes old p[i]."""
    y = 0
    for i in p:
        for j in p:
            y = 2 * y + ((g >> (u*u - 1 - i*u - j)) & 1)
    return y


def matrix_code(u, g, matrix, pad="0"):
    return "1" + pad * (2*u) + f"{g:0{u*u}b}" + matrix + pad * (2*u*u)


def parse_matrix(m, y):
    if not m or m % 2 or len(y) != m*m:
        return None
    u = m // 2
    a = y[u*u:2*u*u]
    rows = [a[i*u:(i+1)*u] for i in range(u)]
    if any(row.count("1") != 1 for row in rows):
        return None
    if any(a[i::u].count("1") != 1 for i in range(u)):
        return None
    return u, int(y[:u*u], 2), tuple(row.index("1") for row in rows)


def matrix(p):
    return "".join(str(int(j == i)) for i in p for j in range(len(p)))


def adjacent(u):
    p = tuple(range(u))
    return [p[:i] + (i+1, i) + p[i+2:] for i in range(u-1)]


def closure(u, g, moves):
    reached, todo = {g}, [g]
    while todo:
        current = todo.pop()
        for p in moves:
            h = relabel(u, current, p)
            if h not in reached:
                reached.add(h)
                todo.append(h)
    return reached


def main():
    path = control["path"]
    assert parse_matrix(3, "0"*9) is None
    assert parse_matrix(0, "") is None
    assert parse_matrix(4, "0"*4 + "1010" + "0"*8) is None
    assert parse_matrix(4, "0"*4 + "1100" + "0"*8) is None
    valid, invalid, graph_count, pair_count = 0, 0, 0, 0
    for u in (1, 2, 3):
        m = 2*u
        perms = list(permutations(range(u)))
        good = {matrix(p): p for p in perms}
        for i in range(1 << (u*u)):
            a = f"{i:0{u*u}b}"
            parsed = parse_matrix(m, matrix_code(u, 0, a)[1+m:])
            if a in good:
                assert parsed == (u, 0, good[a])
                valid += 1
            else:
                assert parsed is None
                invalid += 1
        for g in range(1 << (u*u)):
            graph_count += 1
            assert closure(u, g, adjacent(u)) == {relabel(u, g, p) for p in perms}
            for p in perms:
                pair_count += 1
                for pad in "01":
                    bits = matrix_code(u, g, matrix(p), pad)
                    word = control["encode"](tuple(map(int, bits)))
                    assert len(word) == 2*(1 + 2*u + 4*u*u)
                    for flag, w in [(1, word), (0, (2, 1)+word[2:])]:
                        a, x, y = control["decode"](len(w), path(w), 2)
                        assert a == flag and x == pad*m
                        assert parse_matrix(len(x), y) == (u, g, p)
        for pair in (False, True):
            v = path_size(u, pair)
            for i, suffix in enumerate(permutations(range(3, v+1))):
                w = (1, 2) + suffix
                assert w == write_word(v, i)
                assert decode(v, path((2, 1)+suffix), pair) is None
                got = decode(v, path(w), pair)
                if i >= count(u, pair):
                    assert got is None
                elif pair:
                    assert got == (u, i//len(perms), perms[i % len(perms)])
                    assert rank(got[2]) == i % len(perms)
                else:
                    assert got == (u, i, None)
    for pair in (False, True):
        sizes = [path_size(u, pair) for u in range(1, 33)]
        assert all(a < b for a, b in zip(sizes, sizes[1:]))
        for v in range(14):
            assert (decode(v, path(range(1, v+1)), pair) is not None) == (v in sizes)
        for arcs in ([(1, 2), (3, 4), (4, 3)], [(1, 2), (2, 3), (2, 4)],
                     [(1, 2), (2, 4), (4, 5)], [(1, 2), (2, 3), (3, 2)]):
            assert decode(4, arcs, pair) is None
    print(f"{valid} permutation matrices, {invalid} rejected, {graph_count} graphs,"
          f" {pair_count} pairs, both paddings, suffix ranks and size gaps OK")


if __name__ == "__main__":
    main()
