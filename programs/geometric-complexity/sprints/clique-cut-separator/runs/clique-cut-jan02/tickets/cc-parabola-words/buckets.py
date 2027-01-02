"""Integer check of every choice of representatives for three pairs of labels."""
from collections import Counter
from itertools import combinations, product

n = 6
blocks = [(0, 1), (2, 3), (4, 5)]
triples = list(combinations(range(n), 3))
box = list(product(*blocks))
words = [None, *product((0, 1), repeat=n)]


def pair_weights(law):
    w = Counter()
    for e, a in law.items():
        for ij in combinations(e, 2):
            w[ij] += a
    return w


def mass(law):
    return [sum(a for e, a in law.items() if j in e) for j in range(n)]


def check(law):
    p = mass(law)
    selected = Counter({e: a for e, a in law.items()
                        if all(p[j] > 0 and p[j] >= 2*p[j ^ 1] for j in e)})
    assert all(e in box for e in selected)
    w = pair_weights(selected)
    new = mass(selected)
    count = ties = 0
    for reps in box:
        r = [reps[j//2] for j in range(n)]
        D = 2*sum(max(p[j], p[j ^ 1])-p[j] for j in reps)
        ties += int(not D)
        reserve = [2*(max(p[j], p[j ^ 1])-p[j])-new[j ^ 1] for j in reps]
        assert min(reserve) >= 0
        for word in words:
            def cut(i, j):
                return int(word is not None and word[i] != word[j])

            def mono(e):
                return int(word is not None and len({word[i] for i in e}) == 1)

            actual = 2*(sum(reserve)+mono(reps)*sum(selected.values()))
            for (j, k), wt in w.items():
                a = cut(r[j], r[k])-cut(j, r[k])+int(r[j] != j)
                b = cut(j, r[k])-cut(j, k)+int(r[k] != k)
                assert a >= 0 and b >= 0
                actual += (a+b)*wt
            assert actual == 2*(D+sum(wt*mono(e) for e, wt in selected.items()))
            count += 1
    for e in selected:
        for j in e:
            assert p[j] > p[j ^ 1]
            for t in law:
                # Split off an arbitrary unit atom, leaving the rest together.
                first = mass({t: 1})
                assert (first[j] > first[j ^ 1] or
                        p[j]-first[j] > p[j ^ 1]-first[j ^ 1])
    return count, ties, bool(selected)


if __name__ == "__main__":
    even, odd = [Counter(box[i] for i in side) for side in ((0, 3, 5, 6), (1, 2, 4, 7))]
    assert pair_weights(even) == pair_weights(odd)
    laws = [Counter(), even, odd]
    for e in box:
        for f in triples:
            for t in (1, 2, 10**50):
                laws.append(Counter({e: t})+Counter([f]))
    print("laws, columns, winning choices, laws routed", len(laws),
          *(sum(field) for field in zip(*(check(law) for law in laws))))
