"""Finite truth tables for per-map loss and simultaneous input lists."""
from itertools import product, combinations


def boxed(words, widths):
    opts = [list(combinations(range(3), b)) for b in widths]
    return max(sum(all(x in a for x, a in zip(w, box)) for w in words)
               for box in product(*opts))


def exhaustive():
    # Sort vectors only to quotient out label permutations. Keep multiplicity.
    from itertools import combinations_with_replacement
    checks = 0
    for words in combinations_with_replacement(product(range(3), repeat=2), 5):
        for widths in product(range(1, 4), repeat=2):
            most = max(len(sub) for d in range(6) for sub in combinations(words, d)
                       if all(len(set(col)) <= b for col, b in zip(zip(*sub), widths)))
            assert most == boxed(words, widths)
            checks += 1
    return checks


def field_example():
    def word(x, y):
        return x, y, (x+y) % 5

    all_words = {word(x, y) for x, y in product(range(5), repeat=2)}
    assert len(all_words) == 25
    # A line spanned by a nonzero vector is in at most one kernel.
    assert max(w.count(0) for w in all_words if any(w)) == 1
    inside = {w for w in all_words if all(v in (0, 1, 2) for v in w)}
    assert all(word(x, y) in inside for x, y in product(range(2), repeat=2))
    assert len(inside) == 6
    return len(inside)


if __name__ == "__main__":
    print("multiset and list-width comparisons", exhaustive())
    print("words in the three lists over F5", field_example())
