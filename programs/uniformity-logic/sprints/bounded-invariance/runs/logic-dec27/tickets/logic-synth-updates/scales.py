"""Controls for the padding and low/high subsequence tests."""
from pages import L, width, cap, words, expand, rows_stream, decode


def alignment(t, w, h, W):
    q = (h+w-1)//w
    for z in words(w+h):
        src = expand(t, w, h, z)
        # Each original sweep counts as W opportunities, allowing
        # only its active positions. Inactive blocks are skipped.
        log = z[:w].ljust(W, '0')
        for i in range(q):
            page = src[min((i+1)*w, h)]
            log += page.ljust(W, '0')
        T = q*W+t-h+1
        dst = expand(T, W, q*W, log)
        stream = rows_stream(dst)
        assert decode(T, W, q*W, stream) == log
        recovered = []
        for i in range(T):
            old, new = dst[i:i+2]
            assert set(old[w:]+new[w:]) <= {'0'}
            if i < q*W:
                r, j = divmod(i, W)
                live = j < w and r*w+j < h
            else:
                live = i-q*W < t-h
            if not live or i >= q*W:
                assert old == new
            if live:
                recovered.append(rows_stream([old[:w], new[:w]]))
        assert ''.join(recovered) == rows_stream(src)
    return 2**(w+h)


def high():
    n = sum(alignment(t, w, h, w+2) for t in range(1, 7)
            for w in range(1, 4) for h in range(t+1))
    checks = 0
    for a in range(16, 513):
        s, w = a*a//64, a**3//8
        assert (a+1)*(3*s) <= w
        # Check arbitrary large and moderate active prefixes.
        for H in (a**3, a**4, a**5, 2**a-2):
            H = min(H, 2**a-2)
            m = min(a*a, (H//w+1)//2)
            if m:
                assert (2*m-1)*w <= H
            if m < a*a:
                assert (2*m+1)*w > H
            checks += 1
    print(f"alignment cases {n}, high cap budgets {checks}")


def low():
    low_checks = 0
    for D in (1, 2, 3, 8, 31, 67):
        for A in range(2*D+3, 900):
            a = (A-1)//D
            r = D*a
            t = 2**(A-1)-1  # least t with L(t) = A
            assert L(t) == A and 2**r-2 < t and A-D <= r < A
            assert t < 2**(D*(a+1))
            # h(t) below t^(1/(2D)) gives an exponential margin here.
            assert t < 2**(2*D*(a//2+1))
            low_checks += 1
    # Replacing floor by ceiling can cross a monotone jump.
    A, D = 37, 10
    t = 2**(A-1)-1
    assert 2**(((A-1)//D)*D)-2 < t < 2**(((A-1+D-1)//D)*D)-2
    for a in (8, 16, 32, 64, 128, 512):
        m = 1 << (a-1)
        assert (2*m-1)*((64*a)**3//8) < 2**(64*a)-2 and m < 2**a
    print(f"rounded low caps {low_checks}, ceiling jump detected, 6 matching sizes")


def stretch():
    nchecks = 0
    for t in range(1, 10000):
        for C in (1, 3, 11):
            # Source cap at most C L^4, destination exactly min(T,L(T)^4).
            T = (t+2)**(64*C)
            b = min(t, C*L(t)**4)
            q = (b+width(t)-1)//width(t)
            assert q*width(T) <= cap(T) and q*width(T)+t <= T
            nchecks += 1
    print(f"stretch inequalities {nchecks}")


if __name__ == '__main__':
    high()
    low()
    stretch()
