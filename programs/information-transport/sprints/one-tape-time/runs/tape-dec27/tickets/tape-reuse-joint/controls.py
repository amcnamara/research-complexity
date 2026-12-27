"""Finite logic tests for the two linear layouts and the stricter syntax."""
from itertools import product


def pi(i, m):
    return 2 * (i % (m // 2)) + i // (m // 2)


def data(seed):
    m = len(seed)
    return tuple(v for i in range(m) for v in (seed[i], seed[pi(i, m)])) + seed


def formula(word, early, strict):
    m = word.find("0")
    if m < 2 or m % 2 or (strict and m & (m - 1)) or len(word) != 4*m+2:
        return False
    b, s = (word[m+1], word[m+2:]) if early else (word[-1], word[m+1:-1])
    x, z, y = s[:2*m:2], s[1:2*m:2], s[2*m:]
    if b == "0":
        return x == y
    return all(z[i] == y[pi(i, m)] for i in range(m))


def traversal(word, guess, strict):
    """None means early. Each guess otherwise runs on the delayed format."""
    stream = iter(word)
    cells = []
    while True:
        bit = next(stream, None)
        if bit == "0":
            break
        if bit != "1" or next(stream, None) != "1":
            return False
        cells.append([None, None])
    h = len(cells)
    if not h or (strict and h & (h - 1)):
        return False
    b = next(stream, None) if guess is None else guess
    try:
        if b == "0":
            for cell in cells:
                for field in range(2):
                    cell[field] = next(stream)
                    next(stream)
        elif b == "1":
            for field in range(2):
                for cell in cells:
                    next(stream)
                    cell[field] = next(stream)
        else:
            return False
        same = True
        for cell in cells:
            for field in range(2):
                same &= (next(stream) == cell[field])
        if guess is not None and next(stream) != guess:
            return False
    except StopIteration:
        return False
    return next(stream, None) is None and same


def check(word, strict):
    assert traversal(word, None, strict) == formula(word, True, strict)
    accepts = sum(traversal(word, b, strict) for b in "01")
    assert accepts == int(formula(word, False, strict))


if __name__ == "__main__":
    for strict in (True, False):
        short = formatted = shared = 0
        for n in range(15):
            for bits in product("01", repeat=n):
                check("".join(bits), strict)
                short += 1
        for m in (2, 4):
            for tail in product("01", repeat=3*m+1):
                check("1"*m + "0" + "".join(tail), strict)
                formatted += 1
        for m in (2, 4, 6, 8, 10, 12):
            for u in product("01", repeat=m):
                for b in "01":
                    mid = "".join(data(u))
                    head = "1"*m + "0"
                    allowed = not strict or (m & (m - 1)) == 0
                    assert traversal(head+b+mid, None, strict) == allowed
                    assert traversal(head+mid+b, b, strict) == allowed
                    assert not traversal(head+mid+b, str(1-int(b)), strict)
                    # Break only the unselected test, then the selected test.
                    for k in (0, 1):
                        damaged = mid[:k] + str(1-int(mid[k])) + mid[k+1:]
                        expected = allowed and k != int(b)
                        assert traversal(head+damaged+b, b, strict) == expected
                        assert traversal(head+b+damaged, None, strict) == expected
                    assert not traversal(head+mid, b, strict)
                    assert not traversal(head+mid+b+b, b, strict)
                    shared += 1
        print("power only" if strict else "even", short, formatted, shared)
