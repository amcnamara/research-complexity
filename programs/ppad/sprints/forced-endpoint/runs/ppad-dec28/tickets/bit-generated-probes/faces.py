"""Finite checks of cube.md, separately testing the added invariants."""
from itertools import combinations, product
from math import comb
from random import Random
from prints import V, I, Z, O, NEG, T, W, TOK, RAW, p, common, m, n


def subsets(items):
    for k in range(len(items)+1):
        yield from (frozenset(q) for q in combinations(items, k))


def layout():
    extra = [common(((i,), "10"), 25) for i in I]
    extra += [common(((i, j), "1101"), 4) for i in I for j in I if i != j]
    validation = [p.pack([O]+[((i,), "01") if i in U else Z for i in I])
                  for U in subsets(I) if U]
    q = [common(((i,), "10"), 0) for i in V]
    assert q[0] == p.pack([NEG]+[Z]*n)
    assert set(q[1:]) <= set(T.values())
    bank = set(T.values()) | set(W.values())
    fresh = extra+validation
    assert len(fresh) == len(set(fresh)-bank) == n*n+2**n-1
    assert q[0] not in (bank | set(fresh))
    for x in fresh+q:
        assert len(p.graph(x)[0]) == 1
    for g in p.GROUP:
        assert [p.renamed(x, g) for x in q] == [q[g[i]] for i in V]
        assert {p.renamed(x, g) for x in fresh} == set(fresh)
    selected = []
    for j, raw in enumerate(RAW):
        for neg in (0, 1):
            if any(raw["test", k] ^ neg for k in range(4)):
                continue
            mask = frozenset(i for i in V if int(q[i][j]) ^ neg)
            assert (0 not in mask and bool(mask)) == (0 not in mask and m-1 in mask)
            if 0 not in mask and mask:
                selected.append((j, neg))
                assert mask == frozenset(i for i in V if i & (1 << (len(p.HEADER)+p.W+1-j)))
    assert selected == [(len(p.HEADER)+2+j, 0) for j in range(p.W)]
    for u in TOK:
        assert all(u[key] == 0 for key in W)
    print(f"{len(extra)} loss cells, {len(validation)} validation rows, "
          f"{len(selected)} eligible masks")


def loss(V, seq):
    return frozenset((i, j) for H in seq for i in H for j in V if j not in H)


def extract(V, L):
    # Proper lower profiles of a nonzero minimal class are all zero.
    atoms = [i for i in V if (i, 0) in L and all(
        (j, 0) not in L or (j, i) in L or (i, j) not in L for j in V)]
    masks = frozenset(frozenset(j for j in V if (i, j) not in L) for i in atoms)
    labels = {i: frozenset(H for H in masks if i in H) for i in V}
    assert len(set(labels.values())) == 2**len(masks)
    assert all(((i, j) in L) == bool(labels[i]-labels[j]) for i in V for j in V)
    return masks


def bank(masks):
    unions = {frozenset().union(*A): A for A in subsets(masks) if A}
    assert len(unions) == 2**len(masks)-1
    return unions


def validate(V, all_axes, w):
    all_unions = bank(all_axes)
    I = frozenset(V[1:])
    count = 0
    for seen in subsets(all_axes):
        # Repeat every incoming digit, reverse order and test all omissions.
        L = loss(V, tuple(seen)+tuple(reversed(tuple(seen))))
        actual = extract(V, L)
        assert actual == seen
        valid = bank(actual)
        prev = set()
        for t in range(1, w+2):
            now = set()
            for U, K in all_unions.items():
                if len(K) == 1:
                    (H,) = K
                    j = next(b for b in range(w) if 1 << b in H)
                    got = (1 << j, 0) in L
                else:
                    tests = {H in prev and frozenset().union(*(K-{H})) in prev for H in K}
                    assert len(tests) == 1
                    got = tests.pop()
                if got:
                    now.add(U)
            assert now == {U for U, K in valid.items() if len(K) <= t}
            assert (I in now) == (len(seen) == w and t >= w)
            prev = now
            count += 1
    return count


def faces(V, axes):
    axes = list(axes)
    out = {}
    for directions in product((0, 1, 2), repeat=len(axes)):
        C = set(V)
        free = []
        for H, b in zip(axes, directions):
            if b == 2:
                free.append(H)
            elif b:
                C.intersection_update(H)
            else:
                C.difference_update(H)
        U = frozenset(C-{0})
        if not U or (len(U) == 1 and free):
            continue
        assert U not in out
        out[U] = (len(free), frozenset((U-H, U & H) for H in free))
    return out

def check_frames(w, rand):
    V = range(2**w)
    axes = [frozenset(i for i in V if i & (1 << j)) for j in range(w)]
    histories = validate(V, axes, w)
    cube = faces(V, axes)
    full = frozenset(V[1:])
    assert cube[full][0] == w
    assert len(cube) == 3**w-1-w
    for U, (d, splits) in cube.items():
        assert 2*len(U) >= 2**d and len(splits) == d
        for a, b in splits:
            assert a and b and not a & b and a | b == U
            assert max(cube[a][0], cube[b][0]) == d-1
    for i in full:
        for d in range(w+1):
            assert sum(k == d and i in U for U, (k, _) in cube.items()) <= comb(w, d)
    # Verify transport without assuming the public digit names commute.
    perms = p.GROUP if w == 2 else [(0, *rand.sample(list(full), len(full))) for _ in range(4)]
    for g in perms:
        def act(U):
            return frozenset(g[i] for i in U)
        supplied = [act(H) for H in axes]
        got = faces(V, extract(V, loss(V, supplied)))
        expected = {act(U): (d, frozenset((act(a), act(b)) for a, b in splits))
                    for U, (d, splits) in cube.items()}
        assert got == expected

    # Good coordinates are marked and agree with one requested pattern.
    tests = (list(subsets(full)) if w <= 3 else
             [full]+[frozenset(rand.sample(list(full), rand.randrange(len(full)))) for _ in range(24)])
    for good in tests:
        prev = set()
        for t in range(1, w+3):
            live = set()
            for U, (d, splits) in cube.items():
                if d == 0:
                    passed = U <= good
                else:
                    results = {a in prev and b in prev for a, b in splits}
                    assert len(results) == 1
                    passed = results.pop()
                if passed:
                    live.add(U)
            assert live == {U for U, (d, _) in cube.items() if U <= good and d+1 <= t}
            prev = live
    return histories, len(cube), len(tests)


def check():
    layout()
    rand = Random(20261229)
    for w in range(2, 7):
        histories, count, tests = check_frames(w, rand)
        print(f"w={w}, validation rounds={histories}, "
              f"punctured supports={count}, match profiles={tests}")
    axes = [frozenset(i for i in V if i & (1 << j)) for j in range(p.W)]
    seen, fallback = 0, 0
    supports = faces(V, axes)
    for _, _, f in W:
        if frozenset(i for i, _ in f) in supports:
            seen += 1
        else:
            fallback += 1
    assert seen and fallback and seen+fallback == len(W)
    print(f"m={m}, eligible match rows={seen}, ordinary targets among W={fallback}")


if __name__ == "__main__":
    check()
