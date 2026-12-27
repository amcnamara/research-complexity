"""Finite controls for grouped path queries. Run python3 -B groups.py."""
from collections import defaultdict
from itertools import combinations, permutations
from math import comb, factorial

from encoding import control, read_word, relabel, suffix_size, write_word


def div_up(t, d):
    return (t + d - 1) // d


def local_count(t, q, adaptive):
    if t == 1:
        return 0
    return div_up(t, q) if adaptive else div_up(t-1, q-1)


def local_slot(t, q, adaptive, b):
    """Head, list on a zero answer, list on a one answer."""
    m = local_count(t, q, adaptive)
    assert 0 <= b < m
    if not adaptive:
        i = 1 + (q-1)*b
        tail = tuple(range(i, min(i+q-1, t)))
        return 0, tail, tail

    def tail(row):
        return tuple(min(row*q+j, t-1) for j in range(1, q))

    return b*q, tail(b), tail((b-1) % m)


def different(slot, bit):
    head, no, yes = slot
    value = bit(head)
    return any(bit(x) != value for x in (yes if value else no))


def subset(u, j, rank):
    """Unrank a j-subset without enumerating subsets."""
    assert 0 <= rank < comb(u, j)
    ans = []
    for i in range(u):
        if not j:
            break
        first = comb(u-i-1, j-1)
        if rank < first:
            ans.append(i)
            j -= 1
        else:
            rank -= first
    return tuple(ans)


def sorted_root(u, j, z):
    bits = iter(f"{z:0{u*(u-1)}b}")
    return int("".join(str(int(a < j)) if a == b else next(bits)
                       for a in range(u) for b in range(u)), 2)


def spread(u, j, g, rank):
    looped = set(subset(u, j, rank))
    lo, hi = iter(range(j)), iter(range(j, u))
    p = tuple(next(lo if i in looped else hi) for i in range(u))
    return relabel(u, g, p)


def slots(u, q, adaptive):
    h = 1 << (u*(u-1))
    return h * sum(u-1 + local_count(comb(u, j), q, adaptive) for j in range(u+1))


def graph_slot(u, q, adaptive, rank):
    """Decode one path suffix rank. None is an always-zero test."""
    h = 1 << (u*(u-1))
    for j in range(u+1):
        t = comb(u, j)
        width = u-1 + local_count(t, q, adaptive)
        if rank >= width*h:
            rank -= width*h
            continue
        z, index = divmod(rank, width)
        g = sorted_root(u, j, z)
        if index < u-1:
            if index + 1 == j:
                return None  # would cross the diagonal boundary
            p = list(range(u))
            p[index], p[index+1] = p[index+1], p[index]
            other = (relabel(u, g, p),)
            return g, other, other
        a, no, yes = local_slot(t, q, adaptive, index-u+1)
        return (spread(u, j, g, a),
                tuple(spread(u, j, g, i) for i in no),
                tuple(spread(u, j, g, i) for i in yes))
    return None


def size(u, q, adaptive):
    return 2 + suffix_size(slots(u, q, adaptive))


def compiled_slot(v, arcs, q, adaptive):
    i = read_word(v, arcs)
    if i is None:
        return None
    for u in range(2, v):
        w = size(u, q, adaptive)
        if w == v:
            test = graph_slot(u, q, adaptive, i)
            return (u, test) if test is not None else None
        if w > v:
            break
    return None


def check_table(xs, tests, q, adaptive):
    positions = {x: i for i, x in enumerate(xs)}
    for a, no, yes in tests:
        assert a in positions and all(y in positions for y in no+yes)
        assert max(len(no), len(yes)) < q
        assert adaptive or no == yes
    for table in range(1 << len(xs)):
        def bit(x):
            return (table >> positions[x]) & 1
        assert any(different(test, bit) for test in tests) == (0 < table < (1 << len(xs))-1)
    return 1 << len(xs)


def small_checks():
    local_tables = orbit_tables = 0
    for q in range(2, 7):
        for adaptive in (False, True):
            for t in range(1, 13):
                tests = [local_slot(t, q, adaptive, b)
                         for b in range(local_count(t, q, adaptive))]
                local_tables += check_table(range(t), tests, q, adaptive)
    for u in range(1, 11):
        for j in range(u+1):
            assert [subset(u, j, i) for i in range(comb(u, j))] == list(combinations(range(u), j))
    for u in (1, 2, 3):
        n = 1 << (u*u)
        perms = list(permutations(range(u)))
        orbit = {g: min(relabel(u, g, p) for p in perms) for g in range(n)}
        members = defaultdict(list)
        for g, key in orbit.items():
            members[key].append(g)
        # Require a genuine partition, even on highly symmetric digraphs.
        assert sorted(spread(u, j, sorted_root(u, j, z), i)
                      for j in range(u+1) for z in range(1 << (u*(u-1)))
                      for i in range(comb(u, j))) == list(range(n))
        for q in (2, 3, 4):
            for adaptive in (False, True):
                tests = defaultdict(list)
                v = size(u, q, adaptive)
                for rank in range(slots(u, q, adaptive)):
                    test = graph_slot(u, q, adaptive, rank)
                    w = write_word(v, rank)
                    a = compiled_slot(v, control["path"](w), q, adaptive)
                    assert a == ((u, test) if test is not None else None)
                    b = compiled_slot(v, control["path"]((2, 1)+w[2:]), q, adaptive)
                    assert b is None
                    if test is not None:
                        tests[orbit[test[0]]].append(test)
                assert graph_slot(u, q, adaptive, slots(u, q, adaptive)) is None
                for key, xs in members.items():
                    orbit_tables += check_table(xs, tests[key], q, adaptive)
    print(f"{local_tables} local tables, {orbit_tables} orbit tables, including repetitions across caps")


def bounds():
    for adaptive in (False, True):
        prev = 0
        for u in range(1, 41):
            q = 2 if u % 2 else u**4
            s = slots(u, q, adaptive)
            assert u == 1 or (u < suffix_size(s) <= u*u+u)
            assert size(u, q, adaptive) > prev
            prev = size(u, q, adaptive)
    for u in (12, 31, 37, 45):
        n = 1 << (u*u)
        r = (u+1) << (u*(u-1))
        a, f = slots(u, 2, True), slots(u, 2, False)
        k = suffix_size(a)
        below = sum(factorial(i) for i in range(k))
        assert 2*below < n-4 <= 2*a
        assert a <= factorial(k) and below + factorial(k) < n-r <= f <= factorial(k+1)
        print(f"u={u}, adaptive optimum {2+k}, fixed optimum {3+k}, anchored q=2")
        if u == 12:
            print(f"slots {a} and {f}, k={k}, through k: {below + factorial(k)}")


if __name__ == "__main__":
    small_checks()
    bounds()
