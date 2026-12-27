"""Check the previous path matrix restricted to complementary binary tables."""


def reached(n, w):
    active = 1 & w
    for t in range(1, n):
        w >>= t
        active = (active | active << 1) & w
    return active


def increments(data, fourier=False):
    stride = 1
    size = len(data)
    while stride < size:
        for base in range(0, size, 2*stride):
            for j in range(base, base+stride):
                a, b = data[j], data[j+stride]
                data[j+stride] = a-b if fourier else a+b
                if fourier:
                    data[j] = a+b
        stride *= 2


def rank_two(data):
    # Span of all translates. Use bit vectors and adjacent half-block swaps.
    size = len(data)
    data = sum((v % 2) << i for i, v in enumerate(data))
    masks = []
    step = 1
    while step < size:
        masks.append((((1 << size)-1)//((1 << step)+1), step))
        step *= 2
    basis = {}
    for i in range(size):
        if i:
            mask, jump = masks[(i & -i).bit_length()-1]
            data = (data & mask) << jump | (data >> jump) & mask
        v = data
        while v:
            k = v.bit_length()
            if k not in basis:
                basis[k] = v
                break
            v ^= basis[k]
    return len(basis)


def check(n):
    b = n*(n+1)//2
    size = 1 << b
    data = [(-1)**(b-s.bit_count()) if reached(n, s) else 0 for s in range(size)]
    increments(data)
    ranks = {}
    for j in [-1, *range((n+1)//2)]:
        fixed = 0 if j < 0 else 1 << (b-n+j)
        # For a leaf, discard the duplicate inputs in the fixed position.
        row = [data[z | fixed] for z in range(size) if not z & fixed]
        r = len(row) if j < 0 else rank_two(row)
        if j < 0 and n <= 4:
            assert rank_two(row) == r
        increments(row, True)
        ranks[j] = (r, sum(bool(a % 3) for a in row), sum(bool(a) for a in row))
    print("side", n, "global then leaves, characteristics 2,3,0", ranks)


if __name__ == "__main__":
    for n in range(2, 6):
        check(n)
