"""One-tape alternating-block controls. Run with python3 -B."""
from itertools import product


def strings(n):
    return map(''.join, product('01', repeat=n))


def word(x, k):
    return '1' * len(x) + '0' + ''.join(x if j % 2 == 0 else x[::-1] for j in range(k))


def reference(s):
    p = s.find('0')
    if p <= 0:
        return False
    k, extra = divmod(len(s)-p-1, p)
    return k >= 3 and extra == 0 and s == word(s[p+1:2*p+1], k)


def sweep(s):
    # Index variables and ticks instrument the heads. The control only sees
    # symbols, direction, a three-saturated block count and a boundary flag.
    tape = {0: '<'}
    p, h, steps = 0, 0, 1
    while p < len(s) and s[p] == '1':
        h += 1
        tape[h] = '_'
        p += 1
        steps += 2
    if p == len(s) or tape[h] == '<':
        return False, steps
    tape[h+1] = '>'
    p += 1
    steps += 4
    while tape[h] != '<':
        h -= 1
        steps += 1
    h += 1
    direction, blocks, fresh = 1, 0, True
    while p < len(s):
        if blocks == 0:
            tape[h] = s[p]
        elif tape[h] != s[p]:
            return False, steps + 1
        h += direction
        p += 1
        steps += 1
        fresh = tape[h] in '<>'
        if fresh:
            blocks = min(3, blocks + 1)
            direction *= -1
            h += direction
            steps += 1
    return fresh and blocks == 3, steps + 1


def check(s):
    answer, steps = sweep(s)
    assert answer == reference(s) and steps <= 8*(len(s)+1)
    return answer


def main():
    short, cuts, cells = 0, 0, 0
    for length in range(15):
        for s in strings(length):
            check(s)
            short += 1
    for m in range(1, 6):
        for k in range(3, 7):
            accepted = [word(x, k) for x in strings(m)]
            for j in range(m, (k-1)*m+1):
                i = m + 1 + j
                assert len({s[:i] for s in accepted}) == 2**m
                assert len({s[i:] for s in accepted}) == 2**m
                for a in accepted:
                    for b in accepted:
                        assert check(a[:i]+b[i:]) == (a == b)
                        cells += 1
                cuts += 1
    print(f"{short} short inputs, {cuts} input cuts, {cells} spliced words")


if __name__ == '__main__':
    main()
