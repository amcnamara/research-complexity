"""Check unique rank keys and relabel both indices at prescribed prices."""
from itertools import permutations, product
from math import factorial

from prices import table, flags, pullback


T, P, Q = 2, 2, 3
N = T+P+Q
TAGS = ['S']*T + ['L']*P + ['R']*Q
RECT = [[256]*Q for _ in range(P)]


def code(digits):
    return sum(x*(N+1)**r for r,x in enumerate(digits))


def arrange(w):
    _, tags = flags(w, T, P, Q, False)
    sel, left, right = ([i for i,x in enumerate(tags) if x == c] for c in 'SLR')
    words = []

    def order(ids, key):
        # Small adjacent comparator fixture in place of the asymptotic network.
        word = []
        for lim in range(len(ids)-1,0,-1):
            for j in range(lim):
                diff = key(ids[j+1])-key(ids[j])
                if abs(diff) <= 192:
                    return False
                word.append(diff < 0)
                if diff < 0:
                    ids[j],ids[j+1] = ids[j+1],ids[j]
        words.append(tuple(word))
        return True

    if not order(right, lambda j: -sum(w[i][j] for i in sel)):
        return None
    if not order(sel, lambda i: code(-w[i][j] for j in right)):
        return None
    if not order(left, lambda l: code(-w[i][l] for i in sel)):
        return None
    return tuple(sel+left+right), tuple(words)


def main():
    accepted = canonical = 0
    examples = []
    for u in product(range(Q+1), repeat=T*P):
        rows = [u[i*P:(i+1)*P] for i in range(T)]
        w = table(TAGS,rows,RECT)
        found = arrange(w)
        profiles = [tuple(sum(v<j for v in row) for j in range(1,Q+1))
                    for row in rows]
        good = (all(j in u for j in range(1,Q)) and
                len(set(profiles)) == T and len(set(zip(*rows))) == P)
        assert (found is not None) == good
        if good:
            accepted += 1
            if found[0] == tuple(range(N)):
                canonical += 1
                examples.append(rows)
    assert accepted == canonical*factorial(T)*factorial(P)
    # Every labelled split and a perturbation of one mixed price.
    # Scaling makes the integer digit keys stay separated on the perturbation.
    checked = 0
    for labels in permutations(range(N)):
        record = None
        for rows in [examples[0],examples[-1]]:
            for dx in (0,1):
                x = [r.copy() for r in RECT]
                x[1][1] += dx
                base = table(TAGS,rows,x)
                w = pullback(base,labels)
                recovered, word = arrange(w)
                assert recovered == labels
                assert [[w[i][j] for j in recovered] for i in recovered] == base
                if record is None:
                    record = word
                assert record == word
                checked += 1
    print("grid, accepted, canonical, orderings, tables:",
          (Q+1)**(T*P), accepted, canonical, factorial(N), checked)


if __name__ == "__main__":
    main()
