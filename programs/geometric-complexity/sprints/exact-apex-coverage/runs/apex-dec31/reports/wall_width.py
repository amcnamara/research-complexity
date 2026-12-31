"""Exact fixtures for the one-bit restriction. No genericity assumption on the lift."""
from fractions import Fraction
from itertools import combinations, product


def display(bits):
    return bits + tuple(a * b for a, b in combinations(bits, 2))


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def check():
    cases = 0
    for k in range(2, 6):
        words = list(product((0, 1), repeat=k))
        for x in words:
            # Prescribed center with exact score losses equal to Hamming distances.
            y = tuple(2 * v - 1 for v in x) + (0,) * (k * (k - 1) // 2)
            apex = sum(x)
            for bits in (1, 8, 64, 256):
                gap = Fraction(1, 2**bits)
                for z in words:
                    loss = sum(a != b for a, b in zip(x, z, strict=True))
                    for dummy in (0, 1):
                        score = dot(display(z), y) - dummy * gap
                        assert apex - score == loss + dummy * gap
                        if z != x:
                            assert apex - score > gap
                        # At zero dummy prices both slopes project to the same base point.
                        slope = (0, *display(z), dummy, *(dummy * v for v in z))
                        assert slope[:1 + len(y)] == (0, *display(z))
                assert 0 < gap < 1
                cases += 1
    return cases


if __name__ == "__main__":
    print(check(), "prescribed centers and gaps checked")
