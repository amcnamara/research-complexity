"""Check the optional fully occupied variant in result.md."""
from itertools import product


def check():
    count = 0
    for k in range(2, 17):
        for h, f, r, w in product(range(2), range(2), range(k), range(k)):
            if f and not h:
                continue
            t = max(h*r, w)
            d = lambda i: 1 <= i <= w
            for i in range(k):
                old = 2*r+f
                if i:
                    assert (d(i) or (h and old >= 2*i)) == (t >= i)
                    count += 1
                odd = d(i+1) or (d(i) and f) or (h and old >= 2*i+1)
                assert odd == (2*t+f >= 2*i+1)
                count += 1
    print("Occupied guard comparisons", count)


if __name__ == "__main__":
    check()
