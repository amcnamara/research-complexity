"""Check exact lengths, mode inequalities and uniform padding numerically."""
from itertools import product


def p(n):
    return (n+1).bit_length()


def grid_length(rho, g):
    # W = 72 * 2^rho, side 36 * 2^rho, t = 2, R = 0.
    header = 2*((6+rho) + 2 + 1)+3
    raw = 8+rho + 7+rho
    w = (raw+g+1).bit_length()
    charge = raw+1 + g+1 + g*(4+2*w)+2*w
    bare = header+charge
    old = header+2*raw+3+g*(5+2*w)+2*w
    assert old-bare == raw+1
    if rho < 3000:
        W = 72 << rho
        assert raw == (2*W).bit_length()+W.bit_length()
        assert header == 2*((W//2).bit_length()+2+1)+3
    return bare, w


def budget(j, k, b, nu, g, length):
    c = (4*k+1).bit_length()
    rho = k*length+2+c
    n, w = grid_length(rho, g)
    assert n == 4*k*length+46+4*c + g*(5+2*w)+2*w
    return (nu+1 <= k*length+2 and length >= 2*nu+1
            and n-p(n)**b <= 6*j*(length-2*nu))


def guards():
    regular = small = finite = 0
    for j, b, z, g in product(range(1, 9), (3, 4, 5), range(6, 61, 3),
                              (0, 1, 32, 450, 32000, 2**26)):
        rho = 1 << z
        n, w = grid_length(rho, g)
        s = (n-p(n)**b)//(6*j)
        pins = min(2*g+2, 2*rho+15)
        u = pins+10+2*p(n)
        B = s-u
        k = 3*j//2
        # floor(log(6W)) = rho+8.
        if B <= 0 or (k+1)*B <= rho+8:
            finite += 1
        elif j % 2 == 0 and k*B <= rho+8:
            assert g*(5+2*w) <= p(n)**b + 6*j*(u+1)+12
            small += 1
        else:
            regular += 1
    print("ordinary, small, below guard", regular, small, finite)


def padding():
    ordinary = small = largest = 0
    for j, b, coeff in product(range(1, 9), (3, 4, 5), (1, 8, 64, 512)):
        k = (3*j-1)//2
        rows = []
        for z in (2, 3, 5, 8, 12, 19, 31, 48):
            n = (1 << z)-2
            assert p(n) == z
            nu = 12+coeff*(n+2)**2
            g = 41*nu+117
            length = 64*j*(g+nu+2)**2
            assert budget(j, k, b, nu, g, length)
            ordinary += 1
            if j % 2 == 0:
                nu = 12+coeff*z**(b-1)
                g = 41*nu+117
                rows.append((z, nu, g))
        if rows:
            A = 1
            while not all(budget(j, k+1, b, nu, g, 1 << (A*z))
                          for z, nu, g in rows):
                A *= 2
                assert A <= 8192
            largest = max(largest, A)
            small += len(rows)
    print("ordinary and short padding samples, largest uniform A",
          ordinary, small, largest)


if __name__ == "__main__":
    guards()
    padding()
