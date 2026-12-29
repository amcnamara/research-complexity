"""Integer moment checks on arbitrary pairs of Hamming tails."""
from math import comb
from itertools import product


def C(z, j):
    return comb(z, j) if z >= 0 else (-1)**j*comb(j-z-1, j)


def threshold(m, r, s):
    # Check the dual for *each* eligible order, including zero pairings
    # modulo some primes. Each vector is constant within weight levels.
    n = r+s+1
    for d in range(r+1, n+1):
        weight = [(-1)**w*C(w-r-1, m-d) for w in range(m+1)]
        assert not any(weight[r+1:m-s])
        for j in range(d):
            assert sum(comb(m-j, w-j)*weight[w] for w in range(j, m+1)) == 0
        high = sum(comb(m, w)*weight[w] for w in range(m-s, m+1))
        assert high == (-1)**(m+d-1-r)*comb(d-1, r)
    # Upper polynomial restricted to the first n coordinates.
    selected = [sum((-1)**(j-1-r)*comb(j-1, r)*comb(x, j)
                    for j in range(r+1, n+1)) for x in range(n+1)]
    for x, y in product(range(n+1), range(m-n+1)):
        w = x+y
        if w <= r or w >= m-s:
            assert selected[x] == int(w > r)
    return n-r


def cube(k):
    r = (2*k-1)//3
    return max(i for i in range(r+1, 2*r+1) if comb(i-1, r) % 2)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    pairs = [threshold(m, r, s) for m in range(1, 25)
             for r in range(m) for s in range(m-r)]
    print(len(pairs), 'tail choices,', sum(pairs), 'integer tests')
    for k in range(2, 513):
        assert cube(k) == 1 << ((2*k-1)//3).bit_length()
    print('511 one-supply sizes')
    for q in (2, 4, 8, 16, 32, 64, 128):
        # k=2q+1. A fully symmetric completion has degree 4q,
        # whereas assigning one free vote to each labelled position costs 2q.
        assert cube(2*q+1) == 2*q
        assert all(comb(4*q, i) % 2 == 0 for i in range(1, 4*q))
