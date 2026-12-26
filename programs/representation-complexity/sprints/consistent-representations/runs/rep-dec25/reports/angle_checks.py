"""Small numerical controls and exact margin checks for the second-hour note."""

from itertools import product
from mpmath import mp

mp.dps = 125
tol = mp.mpf("1e-88")


def signal(x, y, q):
    a = mp.pi / 2**q
    y0 = (x - y) * a
    slack = mp.cos(a) - mp.cos(y0)
    acc, coef = mp.mpf(0), mp.mpf(1)
    for j in range(q - 1):
        c = mp.cos(a * 2**j)
        acc += coef * (c - mp.cos(y0 * 2**j))**2 / (2*c)
        coef /= 4*c
    assert abs(slack - acc) < tol
    return (1-mp.cos(a))/2 + slack


def centered(z, b, q):
    high = 1 if b == q else (z >> b) & 1
    low = (z >> (b-1)) & 1
    tail = z % 2**(b-1)
    mag = tail if low else 2**(b-1) - tail
    return mag if high == low else -mag


def check_folds():
    count = 0
    for q in range(2, 7):
        a = mp.pi / 2**q
        for x, y in product(range(0, 2**q, 2), range(1, 2**q, 2)):
            u, v = x, y
            acc = (1-mp.cos(a))/2
            for b in range(q, 0, -1):
                u -= 2**(b-1)
                v -= 2**(b-1)
                assert u == centered(x, b, q) and v == centered(y, b, q)
                if u*v < 0:
                    acc += 2*mp.sin(a*abs(u))*mp.sin(a*abs(v))
                u, v = abs(u), abs(v)
            assert u+v == 1
            assert abs(acc - signal(x, y, q)) < tol
            count += 1
    return count


def check_join():
    count = 0
    for h, k in product(range(1, 8), repeat=2):
        a = mp.pi/32
        for u, v in product(range(h+1), range(k+1)):
            def weights(t, b):
                return [mp.sin(a*z)/mp.sin(a*b) for z in (b-t, t)]
            want = weights(u+v, h+k)
            got = [mp.mpf(0), mp.mpf(0)]
            for i, j in product((0, 1), repeat=2):
                w = weights(u, h)[i]*weights(v, k)[j]
                for d, z in enumerate(weights(i*h+j*k, h+k)):
                    assert z >= 0
                    got[d] += w*z
            assert max(abs(x-y) for x, y in zip(got, want)) < tol
            count += 1
    return count


def check_scales():
    count = 0
    for h in (6, 12, 24):
        length = 2**h
        q = h+12
        a = mp.pi/2**q
        for d in range(-16, 17):
            value = signal(2*length*max(0, d), 2*length*max(0, -d)+1, q)
            cheap = (1-mp.cos(a))/2 + 2*mp.cos(a)*mp.sin(length*d*a)**2
            assert value > 0 and abs(cheap-value) <= value*4/length
            count += 1
    # Margin at the proof's full values, using integers after clearing denominators.
    for h in range(6, 6001, 6):
        q = 193*h+5
        assert 2 + h//6 + 4*q < 800*h
        assert 2*2**h * 2*(8**(64*h)-1)//7+1 < 2**q
    return count


if __name__ == "__main__":
    print("opposite parities", check_folds())
    print("nonnegative joins", check_join())
    print("relative controls", check_scales(), "integer margins", 1000)
