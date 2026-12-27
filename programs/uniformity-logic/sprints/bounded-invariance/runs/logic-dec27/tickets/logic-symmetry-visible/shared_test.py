"""Direct tests with several foreign symbols and a single fixed comparison."""
from itertools import permutations, product
from math import factorial


def check(n, k):
    orders = list(permutations(range(n)))
    N, q, h = factorial(n), factorial(n-2), k-1
    adjacent = set(zip(range(n-1), range(1, n)))
    # First vertex is the visible minimum, followed by its visible successor.
    head = {t for t in orders if t[0] == 0 and (t[0], t[1]) in adjacent}
    assert len(head) == q
    pairs = 0
    for shared in product(orders, repeat=h):
        bits = [t in head and t in shared for t in orders]
        pairs += sum(x != y for x, y in product(bits, repeat=2))
    one = N**h-(N-1)**h
    both = N**h-2*(N-1)**h+(N-2)**h
    assert pairs == 2*q*((N-1)*one-(q-1)*both)
    print("size, foreign symbols per evaluation, pairs", n, k, pairs)


if __name__ == "__main__":
    for size, symbols in ((2, 6), (3, 5), (4, 2), (4, 3), (4, 4)):
        check(size, symbols)
