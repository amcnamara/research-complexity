"""Price the two comparison encodings and test a mixed-coefficient obstruction."""
from itertools import permutations, product


def promised(n):
    # Every triangle maps to ONE legal rectangle plus any remaining literals.
    count = 0
    for i, j, k in permutations(range(n), 3):
        ones = {(i,j), (j,k), (k,i)}
        def bit(a,b):
            if a == b or (a,b) in ones:
                return 1
            assert (b,a) in ones
            return 0
        assert (bit(i,i),bit(i,k),bit(j,i),bit(j,k)) == (1,0,0,1)
        assert len({(i,i), (i,k), (j,i), (j,k)}) == 4
        count += 1
    return count


def comparisons(n):
    rows = range(1 << n)
    def first_zero(row):
        return next((t for t in range(n) if not row >> t & 1), n)

    def at_least(row, j):
        return (row+1) % (1 << j) == 0

    def exact(row, j):
        return at_least(row,j) and not row >> j & 1

    for a, b in product(rows, repeat=2):
        strict = sum(at_least(a,t+1) and exact(b,t) for t in range(n))
        tie = sum(exact(a,t) and exact(b,t) for t in range(n+1))
        assert strict == (first_zero(a) > first_zero(b))
        assert strict+tie == (first_zero(a) >= first_zero(b))
    return len(rows)**2


def pair_test():
    weights = {(0,0):0,(0,1):1,(1,0):1,(1,1):-1}
    for p in product((-1,0,1),repeat=2):
        total = sum(v for w,v in weights.items()
                    if all(x == -1 or x == y for x,y in zip(p,w)))
        assert abs(total) <= 1
    assert sum(v*(1-a*b) for (a,b),v in weights.items()) == 2
    # Tensor inverse of [[1,1],[1,0]] with integer entries.
    mat = ((1,1),(1,0))
    inv = ((0,1),(1,-1))
    for a,b in product(range(2),repeat=2):
        assert sum(mat[a][i]*inv[i][b] for i in range(2)) == int(a == b)


def block():
    # Row zero has positives in columns 1,2,3; column zero has
    # positives in rows 1,2,3. Nine negatives are independently toggled.
    matches = [sum(1 << (4*i+j) for i,j in enumerate(p))
               for p in permutations(range(4))]
    pos = 4382
    neg = 61152
    for corner in (0, 1):
        total = 0
        for n in range(1 << 9):
            edges = pos | corner
            for i in range(9):
                if n >> i & 1:
                    edges |= 1 << (4*(i//3+1) + i%3+1)
            assert edges & ~neg == pos | corner
            works = any(edges & m == m for m in matches)
            total += (-1)**n.bit_count()*works
        assert total == -4


if __name__ == "__main__":
    pair_test()
    block()
    print("triangle labelings", promised(20))
    print("pairs of rows", sum(comparisons(n) for n in range(1,9)))
