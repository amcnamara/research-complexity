"""Verify the protected data in the single-point saturation order."""
from itertools import product


def build():
    # Coordinates (a,b,c,r1,r2) in the region 10.  Store an arbitrary
    # four-bit table at a=0.  Add any subset of a=1 points individually.
    addresses = list(product((0, 1), repeat=5))
    stable = stages = 0
    for tag, tail in product(range(16), repeat=2):
        current = {x: x[3] for x in addresses}

        def replace(index, bit):
            nonlocal current, stages
            current = {x: current[x[:index]+(bit(x),)+x[index+1:]] for x in addresses}
            stages += 1

        def inspect():
            nonlocal stable
            found = sum(current[0, b, c, 0, 0] << (2*b+c)
                        for b, c in product((0, 1), repeat=2))
            assert found == tag
            stable += 1

        for a, word in enumerate((tag, tail)):
            for j in range(4):
                if not word >> j & 1:
                    continue
                replace(3, lambda x: x[3] | x[4])
                if a:
                    inspect()
                for i, value in enumerate((a, j//2, j % 2)):
                    if value:
                        replace(4, lambda x: x[4] & x[i])
                    else:
                        replace(4, lambda x: 1-x[4])
                        if a:
                            inspect()
                        replace(4, lambda x: x[4] | x[i])
                        if a:
                            inspect()
                        replace(4, lambda x: 1-x[4])
                    if a:
                        inspect()
                replace(4, lambda x: 1)
                if a:
                    inspect()
            inspect()
        for x, value in current.items():
            a, b, c, r1, r2 = x
            assert value == r1 | ((tag, tail)[a] >> (2*b+c) & 1)
    return stages, stable


def lookup(bits, L):
    cols = 1 << (L*L-1).bit_length()
    width = L-4*(L-1).bit_length()
    groups = (cols+width-1)//width
    active = (bits+cols-1)//cols
    fields = (bits-1).bit_length()
    rows = (1 << fields)//cols
    assert 1 <= active <= rows
    # Decode all row and column minterms, including one shared zero.
    return (2*(rows+cols)+fields+1+groups*(1 << width)
            + active*(groups+1))


def margins():
    trials = 0
    for L, den, eps in product((8192, 16384, 32768), (9, 16), (3, 4, 6)):
        # N=2^(den L), epsilon=1/eps.
        n, S = den*L, 1 << L
        m = (eps-1)*S*L//eps
        h = ((S*L//(8*eps)).bit_length()-1)//2
        q2 = 1 << (2*h)
        z = (L-1).bit_length()
        tag = S*L-m-q2-64*S*z
        assert tag > S*L//(4*eps)
        base = sum(lookup(x, L) for x in (m, q2, tag))
        extra = 20*(4*den)*h*h + 128*n
        assert base+extra < S-2*(L//16)-1
        assert n-4*(L//16)-8 > (4*S*L).bit_length()
        # Check the clipped-crossing scale for a fixed degree at
        # both k endpoints when the exponent margin is positive.
        for k in (1, L//16):
            R = 1 << (4*k+5)
            D = den-1
            assert R*R*S**D < 1 << (n-L//4)
            assert (S*L) > R*R
            trials += 1
    return trials


if __name__ == "__main__":
    print("substitution stages, protected reads", build())
    print("lookup and time margins", margins())
