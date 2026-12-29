"""Exact integer checks using lengths. No large board or factorial is built."""

def budgets(s):
    j = 1 << s
    n = 1 << j
    m = n//(j*j)
    a, e, k = (1 << 32)*j, j-2*s, j+2*s-1
    L = a*m
    logP = e*k
    logL = j-s+32
    logJ = n-j*j-1
    assert m == 1 << e and L == 1 << logL and logJ >= logL
    assert logP == j*j-j-4*s*s+2*s and j*j-logP <= 2*j
    assert logP+logL <= j*j-6 and logP > 4
    header = 2*(6+n+1+j*j+1)+3
    i = 2*n+13

    def size(g):
        w = (i+g+1).bit_length()
        return header+i+g+2+g*(4+2*w)+2*w+i+1

    low = size(k*L)
    high = size(k*L+(1 << 22)*n)
    assert 6*(1 << 30)*n*(j+31) <= low <= high <= (1 << 52)*n*j
    q = high//2
    assert q < 2*k*L*e
    # Worst case for a common path with any side information from a supply.
    loss = 1+L*q.bit_length()+(i+1)+(q.bit_length()+1)
    before = k*L*(e-2)-loss
    assert before*100 >= 49*high
    assert before-q//2 > 2*j*j
    assert q//2-2-2*36+2*j*j < before
    assert header+i+1+2*logP+4*36 <= low//2
    assert (2*logP+1).bit_length() <= j
    return before*10000//high


if __name__ == "__main__":
    print("lower fractions in ten-thousandths", [(s, budgets(s)) for s in range(13, 20)])
