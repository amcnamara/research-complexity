"""Control: delete just the predecessor lookup sign in a one-path count."""

from collections import Counter
from math import factorial, prod

from histogram_test import one, predecessors
from tokens_test import tokens, insertion


def comparison(n):
    assert n in range(1, 7)
    # Partial vertex record = ((out, in),). Side by side, two sums.
    table = {(): (1, 1)}
    for m in range(n):
        table = {w + (((0, 0),),): entry for w, entry in table.items()}
        for j in range(m):
            fresh = {}
            left = n*(n-1)//2 - (m*(m-1)//2 + j + 1)
            for w, (correct, wrong) in table.items():
                need = n-1-sum(bool(x[0][0]) for x in w)
                for y, reorder in predecessors(w, j, m):
                    old = [(i, 0, h) for i, record in enumerate(y)
                           for h, z in enumerate(record[0]) if z == 2]
                    for x, z, f, r in one(y[j][0], y[m][0], need, left,
                                         m+1 == n, left == 0):
                        if j and x < y[j-1][0]:
                            continue
                        if j+1 == m and x > z:
                            continue
                        key = y[:j] + ((x,),) + y[j+1:m] + ((z,),)
                        added = [(0, a, b) for a, b, h in ((j, m, f), (m, j, r)) if h == 2]
                        delta = insertion(old, tokens(added))
                        a, b = fresh.get(key, (0, 0))
                        fresh[key] = a+correct*delta*reorder, b+wrong*delta
            table = fresh
    result = [0, 0]
    for word, values in table.items():
        copies = factorial(n)//prod(factorial(t) for t in Counter(word).values())
        for i, x in enumerate(values):
            result[i] += x*copies
    assert result[0] == factorial(n)
    print("size, signed, missing lookup sign", n, *result)
    return result


if __name__ == "__main__":
    totals = [comparison(n) for n in range(1, 7)]
    assert any(a != b for a, b in totals)
