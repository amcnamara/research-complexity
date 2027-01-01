"""Fixed mixture arithmetic. Check whole alternating order families at small sizes."""
from itertools import combinations, permutations, product
from math import factorial


def words(t, m):
    for i in range(t):
        for x in product((0, 1), repeat=2*m):
            # Right membership is the complement of the payload.
            yield (i, x), {i} | {t+j for j in range(m) if x[2*j]} | {
                t+m+j for j in range(m) if not x[2*j+1]}


def orders(m):
    for p, q in product(permutations(range(m)), repeat=2):
        yield tuple(a for j in range(m) for a in (2*p[j], 2*q[j]+1))


def masks(pi, r, m):
    t = len(pi)
    for j, l in product(range(m), repeat=2):
        chosen = {i for i, order in enumerate(pi)
                  if order.index(2*j) > order.index(2*l+1)}
        size = r-2-len(chosen)
        assert 0 <= size <= 3*r-t-2*m
        s = chosen | {t+j, t+m+l} | set(range(t+2*m, t+2*m+size))
        assert len(s) == r and max(s) < 3*r
        yield s


def check(r, t, m):
    assert t <= r-2 and 3*r-t-2*m >= r-2
    bank = list(words(t, m))
    allwins = []
    losses = []
    checked = 0
    for pi in product(orders(m), repeat=t):
        rows = list(masks(pi, r, m))
        wins = {h for h, ((i, x), _) in enumerate(bank)
                if all(x[j] >= x[k] for j, k in zip(pi[i], pi[i][1:]))}
        assert len(wins) == t*(2*m+1)
        loss = []
        for _, v in bank:
            total = 0
            for a in rows:
                h = len(a & v)
                total += (h-1)*(h-2)//2
                checked += 1
            loss.append(total)
        assert wins == {h for h in range(len(loss)) if loss[h] == 0}
        allwins.append(frozenset(wins))
        losses.append(loss)
    assert len(set(allwins)) == len(allwins) == factorial(m)**(2*t)
    comparisons = 0
    for i, row in enumerate(losses):
        for j, winners in enumerate(allwins):
            assert (sum(row[h] for h in winners) > 0) == (i != j)
            comparisons += 1
    return len(allwins), checked, comparisons


def compressed_supports(n):
    # An adverse factorization of a diagonal-zero matrix with many
    # overlapping supports. All ordered pairs see the same test indices.
    items = [frozenset(s) for s in combinations(range(n), n//2)]
    for complement in (False, True):
        s = [frozenset(range(n))-x if complement else x for x in items]
        for i, a in enumerate(s):
            assert [j for j, b in enumerate(s) if not (a-b)] == [i]
    return len(items)


if __name__ == "__main__":
    print("arrays, hits, prefix column averages (unscaled)")
    for sizes in [(4, 2, 2), (5, 3, 2), (5, 2, 3)]:
        print(sizes, check(*sizes))
    print("overlapping supports", compressed_supports(8))
