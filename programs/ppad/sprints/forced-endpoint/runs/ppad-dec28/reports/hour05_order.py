"""Finite checks for ordered messages on the matched-pin restriction."""
from itertools import product


def slots(word):
    word = word.rstrip("R")
    t = len(word) - len(word.rstrip("S"))
    return word[:-t] if t else "", t


def limit(word):
    pre, t = slots(word)
    return (1 << len(pre)) * ((1 << t) - 1)


def check_code(word):
    # Labels 1,...,n use every nonzero suffix in every prefix block.
    # The output party R gets y. Label zero means empty.
    pre, t = slots(word)
    n = limit(word)
    if not n:
        return 0
    width = (1 << t) - 1
    codes = [(0, 0)]
    for i in range(n):
        block, offset = divmod(i, width)
        codes.append((block, offset + 1))
    diagonals = set()
    for x, (left, a) in enumerate(codes):
        for y, (right, b) in enumerate(codes):
            sent = 0
            for j, role in enumerate(pre):
                sent |= (left if role == "S" else right) & (1 << j)
            suffix = a if sent == left else 0
            red = sent == right and suffix == b and b != 0
            assert red == (x == y != 0)
            if x == y:
                diagonals.add((sent, suffix))
    assert len(diagonals) == n + 1
    return len(codes)**2


def check_classes(q):
    # Images of the two diagonal groups in one prefix fibre. Each group
    # using a reply letter needs a spare code if the other group is live.
    top = pairs = 0
    for a, b in product(range(1 << q), repeat=2):
        if (b and a == (1 << q)-1) or (a and b == (1 << q)-1):
            continue
        top = max(top, a.bit_count() + b.bit_count())
        pairs += 1
    assert top == 2*(q-1)
    return pairs


def check_wires():
    count = 0
    for n, a, b, es, er in product(range(1, 25), range(1, 7), range(2),
                                   range(15), range(12)):
        for z in range(es+1):
            if n > 2*(a+es-z) or n > 2*a+3*b+2*z+4*er:
                continue
            gates = es+er+2*n-1
            assert 11*n <= 4*(gates+1)+6*a+3*b
            count += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions")
    assert limit("RSS") == 6 and limit("SRS") == 4
    assert limit("SSR") == 3 and limit("SSS") == 7
    patterns = checked = 0
    for k in range(1, 8):
        for letters in product("SR", repeat=k):
            word = "".join(letters)
            checked += check_code(word)
            patterns += 1
            if k >= 3 and limit(word) >= (1 << k)-3:
                assert word in ("S"*k, "R"+"S"*(k-1))
    for j in range(2, 15):
        r = 2**j-1
        k = 1 + j*((3*r+j-1)//j)
        assert ((1 << k)-2) % r == 0
    print("orders", patterns, "input pairs", checked, "lengths", 13)
    print("feasible image pairs", sum(check_classes(q) for q in range(2, 9)))
    print("accounting tests", check_wires())
