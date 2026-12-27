"""Integer checks for the cost of saving vertices. Run python3 -B rounding.py."""
from math import factorial

from groups import slots, suffix_size


def main():
    examples = {}
    last = {s: 0 for s in range(1, 5)}
    for u in range(2, 101):
        n = 1 << (u*u)
        r = (u+1) << (u*(u-1))
        k = suffix_size(n)
        fact = factorial(k)
        assert fact//k < n <= fact
        # If a two-orientation program uses at most k+2-s vertices,
        # q >= (n-r) / P[k-s], where P[l] is the sum through l!.
        prefix = sum(factorial(i) for i in range(k+1))
        total = prefix
        for s in last:
            if k <= s:
                continue
            total -= factorial(k+1-s)
            cap = factorial(k-s)
            assert cap <= total <= 2*cap
            q = k**s + k**(s-1)
            a = slots(u, q, True)
            f = slots(u, q+1, False)
            assert a*q >= n-4 and f*q >= n-r
            assert (a-u*r)*q <= n and (f-u*r)*q <= n
            if max(a, f) > cap:
                last[s] = u
            if u == 66:
                # Exact witness that fewer than 90% of k^s calls fail here.
                assert 10*(n-r) > 9*k**s*total
        for q in (2, 3, 4, 5):
            a, f = slots(u, q, True), slots(u, q, False)
            ka, kf = suffix_size(a), suffix_size(f)
            if kf != ka + 1 or q in examples:
                continue
            shorter = sum(factorial(i) for i in range(ka))
            if q*shorter < n-r and (q-1)*(shorter + factorial(ka)) < n-r:
                examples[q] = (u, ka+2, kf+2)
    assert last == {1: 8, 2: 20, 3: 30, 4: 42}
    print("Last exceptions in 2..100 with k>s, by requested saving:", last)
    print("Example (u, two-orientation optimum, anchored fixed optimum), by q:", examples)
    print("u=66 lower bound exceeds 0.9 k^s for s=1..4")


if __name__ == "__main__":
    main()
