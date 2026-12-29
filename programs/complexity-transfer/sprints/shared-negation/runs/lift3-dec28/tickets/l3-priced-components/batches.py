"""Exhaust two adaptive batches, integer phases, both clipping choices."""

from itertools import product


def step(values, lengths, left, right):
    k = sum(values)
    width, rem = divmod(right-left, sum(lengths))
    assert not rem
    edges = [left]
    for n in lengths:
        edges.append(edges[-1]+n*width)
    return k, edges


def plan(x, mode):
    # The identities, not just the first count, choose the next data.
    a, b, c, d = x
    first = (a, b or (c and d))
    second = (c, d) if first[0] else (b, c or d)
    if first[0] != first[1]:
        second = second[::-1]
    choices = [(1, 1, 2), (1, 3, 0), (2, 0, 2), (0, 4, 0)]
    batches = [(first, choices[mode]),
               (second, choices[(mode+first[0]+2*first[1]) % 4])]
    return batches, (first[0] ^ second[0]) or ((1-first[1]) and second[1])


def check_one(x, mode, h, m, theta, reverse):
    den = 32
    raw = sum(x)
    batches, predicate = plan(x, mode)

    def rnd(a):
        return (a*m+theta)//den

    left, right = 0, den
    rules = []
    for values, lengths in batches:
        k, edges = step(values, lengths, left, right)
        left, right = edges[k:k+2]
        rules.append((values, k, list(map(rnd, edges))))
    mid = rnd((left+right)//2)
    ans = 0
    for cut in range(1, len(x)+m+1):
        passed = True
        for values, count, edges in rules:
            n = len(values)
            high = any(count >= k and raw >= cut-edges[k] for k in range(n+1))
            flags = [count >= k and raw >= cut-edges[k+1] for k in range(n+1)]
            if high or not any(flags):
                passed = False
                bit = high
                break
            assert [k for k in range(n+1) if flags[k]] == [count]
            slack = sum(any(flags[k] for k in range(n+1-i)) for i in range(1, n+1))
            for value in values:
                assert (sum(values)-value+slack >= n) == (not value)
        if passed:
            b = cut-mid+(h if reverse else 0)
            bit = raw >= b or (raw >= b-h and predicate)
        ans += int(bit) << (cut-1)
    if reverse:
        expected = raw+mid-min(h, mid-rnd(left))*(1-predicate)
    else:
        expected = raw+mid+min(h, rnd(right)-mid)*predicate
    assert ans == (1 << expected)-1
    return ans, right-left


def audit():
    words = list(product(range(2), repeat=4))
    cuts = comparisons = phases = 0
    for mode, h, m in product(range(4), range(1, 4), range(1, 5)):
        totals = dict.fromkeys(words, 0)
        widths = {}
        for theta in range(32):
            tables = []
            for sign in range(2):
                answers = {}
                for x in words:
                    answers[x], widths[x] = check_one(x, mode, h, m, theta, sign)
                    cuts += m+4
                tables.append(answers)
                for x in words:
                    for i, b in enumerate(x):
                        if not b:
                            y = x[:i]+(1,)+x[i+1:]
                            assert not (answers[x] & ~answers[y])
                            comparisons += m+4
            for x in words:
                totals[x] += tables[0][x].bit_count()-tables[1][x].bit_count()
        for x in words:
            assert totals[x] == min(32*h, m*widths[x]//2)
            phases += 1
    assert (1+4)/8 == 5/8 < 3/4  # midpoint bias of the two-bit example
    print(cuts, "cuts,", comparisons, "order edges,", phases, "phase averages")


if __name__ == "__main__":
    audit()
