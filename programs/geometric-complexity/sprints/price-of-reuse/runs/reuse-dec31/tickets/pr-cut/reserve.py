"""Replay the correction factors of the branching strict-witness lemma."""
from itertools import combinations, product


def coefficients(mask, stage, chosen):
    """Column-independent, in units where one debit is twice one half."""
    gates = {}
    for j in range(stage+1):
        for i in range(2):
            e = (mask[j] >> i) & 1
            weight = 4 + 2*(stage-j+i)
            for case in ("ordinary", "exception", "end", "suffix"):
                debit = 0
                if j in chosen and i == 0 and case == "ordinary":
                    debit = 2
                if ((j in chosen and i == 0) or (j == stage and i == 1)) and case == "suffix":
                    debit = 4
                gates[j, i, e, case] = weight - debit
                assert gates[j, i, e, case] >= 0
    gates["unspent"] = 2
    for j in range(len(mask)):
        gates["omitted", j] = 2 * (j not in chosen)
        gates["end", j] = 2 * (j < stage and j not in chosen)
    return gates


def column(v, h, k, t):
    """Row-independent. The first bit is fixed zero in the subcube."""
    gates = {}
    for j in range(t):
        case = ("exception" if v[j] & 1 else "ordinary") if j < h else (
            "end" if j == h else "suffix")
        for i in range(2):
            for e in (0, 1):
                gates[j, i, e, case] = 1 if j > h else 2*abs(((v[j] >> i) & 1)-e)
        gates["omitted", j] = 2 * (j < h and v[j] & 1)
        gates["end", j] = 2 * (j == h)
    gates["unspent"] = 2 * (k-1-sum(x & 1 for x in v[:h]))
    assert min(gates.values()) >= 0
    return gates


def checks():
    totals = 0
    t = 3
    for k in range(1, t):
        columns = [(h, v, column(v, h, k, t)) for h in range(t)
                   for v in product(range(4), repeat=h+1)
                   if sum(x & 1 for x in v[:h]) < k]
        for g in range(t):
            for a in product(range(4), repeat=g+1):
                for chosen in combinations([j for j in range(g) if a[j] & 1], k):
                    row = coefficients(a, g, chosen)
                    for h, v, col in columns:
                        raw = sum((4+2*(g-j+i)) *
                                  (1 if j > h else 2*(((a[j]^v[j]) >> i) & 1))
                                  for j in range(g+1) for i in range(2))
                        # The column functions are doubled and the debit is two.
                        assert sum(x*col.get(idx, 0) for idx, x in row.items()) + 4 == raw
                        totals += 1
    return totals


def flags():
    checked = 0
    for n in range(2, 8):
        for g in range(n):
            for h in range(n):
                for k in range(1, g+1):
                    for chosen in combinations(range(g), k):
                        for count in range(min(k, h+1)):
                            for bad in combinations(range(h), count):
                                before = sum(j < h and j not in bad for j in chosen)
                                after = sum(j > h for j in chosen)
                                paid = before+after+(h < g)
                                refund = k-1-count+len(set(bad)-set(chosen)) + (
                                    h < g and h not in chosen)
                                assert paid == refund+1 and refund >= 0
                                checked += 1
    return checked


if __name__ == "__main__":
    print("actual bit columns", checks(), "flag choices", flags())
