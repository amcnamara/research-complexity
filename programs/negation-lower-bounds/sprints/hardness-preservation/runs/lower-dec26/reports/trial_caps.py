"""Check unequal row capacities on the complete ordered score table."""
from itertools import combinations_with_replacement


def drops(row):
    return sum(x > y for x, y in zip(row, row[1:]))


def transfer(high, low):
    a = b = 0
    for index in range(1, len(high)):
        a += high[index - 1] > high[index]
        b += low[index - 1] > low[index]
        if a == b + 1 and high[index] == low[index]:
            return low[:index] + high[index:], high[:index] + low[index:]
    raise AssertionError("no meeting before second surplus drop")


def check(caps, e, width):
    h = len(caps)
    w = h - 2 * e
    if sum(min(b, width) for b in caps) < w * width:
        kept = [b for b in caps if b < width]
        assert len(kept) > 2 * e and sum(kept) // (len(kept) - 2 * e) < width
        return False, 0
    need = w * width
    target = []
    for b in caps:
        used = min(need, b, width)
        need -= used
        target.append(used)
    assert need == 0
    cols = 2 * width + 2
    rows = [[0, 1] * (width + 1) for _ in range(w)]
    rows += [[bit] * cols for bit in (0, 1) for _ in range(e)]
    current = [width] * w + [0] * (2 * e)
    count = 0
    while current != target:
        i = next(i for i in range(h) if current[i] > target[i])
        j = max(j for j in range(h) if current[j] < target[j])
        assert i < j and current[i] >= current[j] + 2
        rows[i], rows[j] = transfer(rows[i], rows[j])
        current[i] -= 1
        current[j] += 1
        count += 1
        assert (drops(rows[i]), drops(rows[j])) == (current[i], current[j])
    assert all(drops(r) <= b for r, b in zip(rows, caps))
    for c, col in enumerate(zip(*rows)):
        assert sum(x != c % 2 for x in col) == e
    return True, count


if __name__ == "__main__":
    cases = feasible = transfers = 0
    for h in range(1, 9):
        for e in range((h - 1) // 2 + 1):
            for caps in combinations_with_replacement(range(6), h):
                prev = True
                for width in range(7):
                    ok, changes = check(caps[::-1], e, width)
                    assert prev or not ok
                    prev = ok
                    cases += 1
                    feasible += ok
                    transfers += changes
    print(cases, "cases,", feasible, "feasible,", transfers, "transfers")
