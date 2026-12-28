"""Integer tests for a supplied leading-bit normalization. No bit oracle."""
from schedules import evaluate


def leading(a, s):
    assert a > 0 and s >= 1
    b = a.bit_length()
    dropped = max(0, b-s)
    return b, a >> dropped


def extract(product, s, report):
    b, digits = report
    assert digits.bit_length() == min(s, b)
    return product // (digits << max(0, b-s))


def check():
    tests = 0
    for j in range(9):
        s = j+1
        for a in range(1, 257):
            report = leading(a, s)
            for h in range(2**j+1):
                assert extract(a*h, s, report) == h
                tests += 1
    print("integer recovery checks", tests)
    for w in range(1, 6):
        a = evaluate(w)
        for j in (0, 1, 3, 11, 29, 51, 67):
            for h in (0, 1, 2**j-1, 2**j):
                assert extract(a*h, j+1, leading(a, j+1)) == h
    print("checked the computed A values through side five")
    for j in range(2, 101):
        t = 2**j
        a, b = (t-1)*(2*t+3), t*(2*t+3)
        assert a*t == b*(t-1) and leading(a, j) == leading(b, j)
        assert leading(a, j+1) != leading(b, j+1)
    print("one bit less can fail on the scalar promise for j=2..100")


if __name__ == "__main__":
    check()
