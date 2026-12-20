"""Integer paired weights and without-replacement coverage."""
from itertools import combinations, product
from fractions import Fraction as F


def words(n, letters):
    return [sum(a << (3*i) for i, a in enumerate(w)) for w in product(letters, repeat=n)]


def test(n):
    legal = words(n, [0, 3, 5, 6])
    full = range(8**n)
    # Three laws with all cross edges present.  The last two nearly pin
    # a single legal or illegal assignment.  Work on raw integer weights.
    def dense(x):
        z = [1-2*((x >> i) & 1) for i in range(3*n)]
        return sum((1+(i+3*j) % 3)*(-1)**(i*j)*z[i]*z[j]
                   for i, j in combinations(range(len(z)), 2)) + sum(z)

    scores = [[dense(x)-k*(x ^ anchor).bit_count() for x in full]
              for k, anchor in [(0, 0), (140, 3), (140, 1)]]
    scores.append([-97*sum(((x >> (3*i) & 7).bit_count()-2)**2
                            for i in range(n)) for x in full])
    masks = 0
    for which, score in enumerate(scores):
        low = min(score)
        w = [1 << (v-low) for v in score]
        for _ in range(2):
            denom = sum(a*a for a in w)
            numerator = sum(w[x] for x in legal)**2
            if which == 2:
                assert sum(w[x]**2 for x in legal) * 2**150 < denom
            # Mask bounds never normalize by the legal part.
            for s in legal:
                changed = s.bit_count()//2
                a = sum(w[x]*w[x ^ s] for x in legal)
                b = sum((w[x]*w[x ^ s])**2 for x in full)
                if s:
                    assert a*a <= 2**changed * 3**(n-changed) * b
                else:
                    zero = F(a*a, b)
                masks += 1
            assert F(numerator, denom)**2 <= zero + 9**n - 3**n
            w = [a*a for a in w]
    return masks


def menus():
    legal = words(2, [0, 3, 5, 6])
    face = set(words(2, [3, 5, 6]))
    total = count = 0
    for menu in combinations(legal, 4):
        # Average squared likelihood error against uniform at one legal word
        hits = sum(t in face for t in menu)
        total += (F(16*hits, 4*9)-1)**2
        count += 1
    assert total/count == F(16-4, 16-1)*(F(16, 9)-1)/4
    return count


if __name__ == "__main__":
    print(test(2)+test(3), "weighted masks and", menus(), "distinct menus")
