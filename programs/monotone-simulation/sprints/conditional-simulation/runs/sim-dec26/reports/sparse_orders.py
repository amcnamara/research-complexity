"""Finite checks of the sparse-order restriction and the dyadic selector cutoff."""
from math import comb

def ceil_log(x):
    return (x - 1).bit_length()

def check():
    intervals = caps = 0
    for v in range(3, 34):
        q = comb(v, 2)
        for s in range(v, 2*v+1):
            j = (s+1)//2 - (v+1)//2
            assert 0 <= j <= s-v
            assert all((w+j >= (s+1)//2) == (w >= (v+1)//2)
                       for w in range(1, v+1))
            shift = j*v + comb(j, 2)
            for width in (1, 2, max(1, q//4), q+1):
                for start in range(q+1):
                    end = min(start+width-1, q)
                    assert 0 <= shift+start <= shift+end <= comb(s, 2)
                    assert (shift+end)-(shift+start)+1 <= width
                    intervals += 1
    for n in range(2, 1025):
        for cap in range(ceil_log(n)+1):
            need = (n + (1 << cap) - 1) >> cap
            for width in {1, n, max(1, need-1), need}:
                cost = ceil_log((n+width-1)//width)
                assert (cost <= cap) == (width >= need)
                caps += 1
    print("shifted intervals", intervals, "cap tests", caps)

if __name__ == "__main__":
    check()
