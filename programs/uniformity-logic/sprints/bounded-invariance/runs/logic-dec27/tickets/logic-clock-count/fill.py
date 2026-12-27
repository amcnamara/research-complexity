"""Size and local readout tests. Does not construct the large arithmetic tableau."""


def sizes(p, t):
    b, D, j = p*p, 1 << p, (t+1).bit_length()
    W = b*j*j
    paid = D + sum(b*k*k * D**(k+1) for k in range(1, j+1))
    B = paid + W*(t+1) + W*D**(j+1)
    G = D**4*(t+1)**(p+2)
    assert G.bit_length() <= 7*p*j
    assert B+W <= G
    q, r = divmod(G-B, W)
    u, z = divmod(r, b)
    assert q >= 1 and 0 <= u < j*j and 0 <= z < b
    assert z.bit_length() <= p
    assert B+q*W+b*u+z == G
    return G, B, W, q, u, z


def readout(b, markers, bits):
    # Trailer is on the validated zero-count row. Leader sees only the tail.
    W = b*len(markers)
    x = y = 0
    found = False
    for mark in markers:
        x += b
        assert x <= W+y and W+y-x <= W
        amount = 0 if found else b
        if mark is not None:
            assert not found and 0 <= mark < b
            found, amount = True, mark
        for _ in range(amount):
            if y == len(bits) or bits[y] != "0":
                return False
            y += 1
            assert x <= W+y and W+y-x <= W
    return found and y == len(bits)


def tails():
    total = 0
    for p in (4, 5, 8):
        b = p*p
        for j in range(1, 5):
            for r in range(b*j*j):
                u, z = divmod(r, b)
                marks = [None]*(j*j)
                marks[u] = z
                assert readout(b, marks, "0"*r)
                assert not readout(b, marks, "0"*(r+1))
                if r:
                    assert not readout(b, marks, "0"*(r-1))
                    assert not readout(b, marks, "0"*(r-1)+"1")
                total += 1
    print("tail sizes", total)


def reserve():
    total = 0
    for p in (4, 5, 7, 9, 16, 31, 64, 128):
        for j in (1, 2, 3, 4, 7, 8, 15, 16, 31, 32, 63, 64, 127, 128):
            for t in ((1 << (j-1))-1, (1 << j)-2):
                G, B, W, q, u, z = sizes(p, t)
                assert G < sizes(p, t+1)[0]
                assert q.bit_length() <= 7*p*j*j
                if j == 1 and p <= 5:
                    # Count the actual zero-reaching subtraction rows at time zero.
                    x = q
                    used = B
                    while x:
                        borrow, new = 1, 0
                        for i in range(7*p):
                            bit = ((x >> i) & 1)-borrow
                            borrow = int(bit < 0)
                            new += (bit & 1) << i
                        assert borrow == 0 and new == x-1
                        x = new
                        used += W
                    assert used+p*p*u+z == G
                total += 1
    print("length endpoints", total)


if __name__ == "__main__":
    assert __debug__
    reserve()
    tails()
