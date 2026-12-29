"""Integer checks of the supplied-address convention. No grid-sized integers."""
from itertools import product


def logceil(x):
    return (x - 1).bit_length()


def stripe(k, L, gates):
    c = (2*k+1).bit_length()
    r = k*L + 2 + c
    i = (7+r)+(8+r)
    w = logceil(i+gates+2)
    header = 2*((6+r)+2+1)+3
    bare = header + i+gates+2 + gates*(4+2*w)+2*w
    N = bare + (i+1)
    assert N == 6*k*L + 66 + 6*c + gates*(5+2*w) + 2*w
    assert i+1 == 2*k*L+20+2*c
    return N


def small_mode(by_bits=False):
    # Use only numerical size allowances for F and the auxiliary gates.
    # The exponents are chosen once per (j,b,constant), across all samples.
    count = peak = 0
    sizes = [2,3,4,7,15,16,17,31,32,64,128,257]
    for j,b,C in product(range(1,6),range(3,7),(1,4,17)):
        for A in (1 << t for t in range(13)):
            for p in sizes:
                s = C*p**(b-1) // (logceil(p+1) if by_bits else 1)
                witness = j*(s+1)
                gates = j*(j*s+j*2**j) + 100*(j+2)**2
                L = 1 << (A*p)
                N = stripe(j,L,gates)
                q = logceil(N+2)
                D = q**b // (logceil(q+1) if by_bits else 1)
                if L < witness+3 or N-D > 6*j*(L-witness-2):
                    break
            else:
                count += len(sizes)
                peak = max(peak,A)
                break
        else:
            raise AssertionError((j,b,C))
    return count,peak


def modes():
    # Compare test failures using exact W and floor rounding for sample prints.
    n_long = n_short = 0
    for j,b,power,g in product(range(1,6),range(3,6),
                                (0,5,100,1024,8192,65536),(0,1,10,100,1000,10000)):
        W = 72 << power
        i = (2*W).bit_length() + W.bit_length()
        w = logceil(i+g+2)
        N = 2*((W//2).bit_length()+2+1)+3+2*i+3+g*(5+2*w)+2*w
        p = logceil(N+2)
        D = p**b
        u = min(i,2*g+2)+10+2*p
        B = (N-D)//(6*j)-u
        cap = (6*W).bit_length()-1
        if j*B > cap:
            n_long += 1
            continue
        # Round the additive constant upwards, as in the proof.
        assert g*(5+2*w) <= D + 6*j*(u+1) + 16
        if (j+1)*B > cap:
            n_short += 1
    return n_long,n_short


if __name__ == '__main__':
    assert __debug__
    print('uniform power samples and largest A',small_mode())
    print('by printed bits, samples and largest A',small_mode(True))
    print('long and short branch threshold successes',modes())
