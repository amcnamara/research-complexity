"""Fixed demands, simultaneous reindexing, and an actual carry under every input."""
from itertools import combinations, permutations, product
from random import Random
from math import comb


def letters(slot):
    return (slot // B, slot % B)


def demands(slot, code):
    return tuple(row[letters(slot)[r]] for r, row in code)


def assign(p, demand):
    a, b = (demand[u] for u in p)
    if a is not None and b is not None and a != b:
        return None
    return a if a is not None else (b or 0)


def matching(choices):
    # Deterministic augmentations. The first free neighbor may have to move.
    owner = {}
    moves = 0
    for t in range(len(choices)):
        front = [t]
        parent = {}
        seen = {t}
        end = None
        for i in front:
            for s in choices[i]:
                if s in parent:
                    continue
                parent[s] = i
                if s not in owner:
                    end = s
                    break
                j = owner[s]
                if j not in seen:
                    seen.add(j)
                    front.append(j)
            if end is not None:
                break
        if end is None:
            return None, moves
        old = {i: s for s, i in owner.items()}
        while True:
            i = parent[end]
            owner[end] = i
            if i == t:
                break
            end = old[i]
            moves += 1
    return {i: s for s, i in owner.items()}, moves


def trial(code, terms, check=True):
    ds = [demands(s, code) for s in range(B*B)]
    choices = [[s for s, d in enumerate(ds) if all(assign(p, d) is not None for p in term)]
               for term in terms]
    f, moves = matching(choices)
    if f is None:
        return None
    split = [None] * (2*B*B)
    for i, s in f.items():
        split[2*s:2*s+2] = [[], []]
        for p in terms[i]:
            alpha = assign(p, ds[s])
            assert all(ds[s][z] in (alpha, None) for z in p)
            split[2*s+alpha].append(p)
    groups = {}
    for s, t in combinations(range(B*B), 2):
        r = int(letters(s)[0] == letters(t)[0])
        a, b = letters(s)[r], letters(t)[r]
        for u, v in product(range(2), repeat=2):
            groups.setdefault((r, a, b, u, v), []).append((2*s+u, 2*t+v))
    assert len(groups) == 4*B*(B-1)
    assert sum(map(len, groups.values())) == 4*comb(B*B, 2)
    for (r, a, b, u, v), pairs in groups.items():
        remote = {z for z, (q, row) in enumerate(code)
                  if q == r and row[a] == 1-u and row[b] == 1-v}
        assert remote and len(remote) <= len(code)//2
        for pair in pairs:
            for idx in pair:
                assert all(z not in remote for p in (split[idx] or []) for z in p)
    if not check:
        return moves
    nbits = sum(map(len, terms))
    tested = 0
    for labels in product((0, 1), repeat=nbits):
        rails = {p[v] for p, v in zip((p for t in terms for p in t), labels)}
        expected = sum(all(p[1] in rails for p in term) for term in terms)
        x = [int(t is not None and all(p[1] in rails for p in t)) for t in split]
        nx = [int(t is None or any(p[0] in rails for p in (t or []))) for t in split]
        assert all(v + w == 1 for v, w in zip(x, nx))
        count = sum(x) + 2*sum(sum(x[i]*x[j] for i, j in g) % 2 for g in groups.values())
        assert count // 2 % 2 == expected % 2
        tested += 1
    return moves, tested


def small():
    global B
    B = 2
    code = [(r, w) for r in range(2) for w in product(range(B), repeat=B)]
    # Demands with no holes left unconstrained can already strand a single pair.
    assert trial(code, [[(0, 3)]]) is None
    # Two dense rows supplemented by stars. Test all orientations and both lengths
    # on a movable subset. All omitted sites still belong to the actual cuts.
    code = [(r, w) for r in range(2) for w in product((0, 1, None), repeat=B)]
    movable = [1, 2, 3, 5, 6, 7, 10, 11]
    layouts = cases = rematched = 0
    for a, b, c, d, e, f in permutations(movable, 6):
        for terms in ([[(a,b)], [(c,d)], [(e,f)]], [[(a,b),(c,d)], [(e,f)]]):
            ans = trial(code, terms)
            if ans is None:
                continue
            k, n = ans
            rematched += k > 0
            cases += n
            layouts += 1
    assert rematched > 0
    print("small feasible layouts, label vectors, requiring moves", layouts, cases, rematched)


def universal():
    global B
    B = 6
    # Assign a separate hole site per direction. Each of the few possible
    # endpoint conflicts spoils only a subset of the slots.
    code = []
    for r in range(2):
        for a, b in combinations(range(B), 2):
            for x, y in product(range(2), repeat=2):
                w = [None]*B
                w[a], w[b] = x, y
                code.append((r, tuple(w)))
    ds = [demands(s, code) for s in range(B*B)]
    # All one- and two-pair terms, including the worst possible pairing.
    n = len(code)
    count = 0
    low = B*B
    allowed = {(a,b):sum(1 << i for i,d in enumerate(ds) if assign((a,b), d) is not None)
               for a,b in combinations(range(n),2)}
    for a, b, c, d in combinations(range(n), 4):
        low = min(low, (allowed[a,b] & allowed[c,d]).bit_count(),
                  (allowed[a,c] & allowed[b,d]).bit_count(),
                  (allowed[a,d] & allowed[b,c]).bit_count())
        count += 3
    assert low == 12
    print("all two-pair terms in the uniform test, minimum choices", count, low)
    rng = Random(190)
    good = moved = 0
    for _ in range(400):
        order = rng.sample(range(n), n)
        terms = [[(order[k],order[k+1]),(order[k+2],order[k+3])] for k in range(0,48,4)]
        ans = trial(code, terms, False)
        if ans is not None:
            good += 1
            moved += ans > 0
    assert good == 400
    print("sampled twelve-term matchings, requiring moves", good, moved)


def hall():
    checks = 0
    sets = [list(i for i in range(4) if s >> i & 1) for s in range(16)]
    for v in product(sets, repeat=4):
        ans, _ = matching(v)
        test = all(len(set().union(*w)) >= r
                   for r in range(1,5) for w in combinations(v,r))
        assert test == (ans is not None)
        if ans is not None:
            assert len(set(ans.values())) == 4 and all(s in v[j] for j, s in ans.items())
        checks += 1
    print("Hall tables", checks)


if __name__ == "__main__":
    hall()
    small()
    universal()
