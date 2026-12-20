"""Integer likelihood tests after choosing predictions from a posterior."""
from itertools import product
from fractions import Fraction as F
from math import prod

# Fixed table on eight hidden inputs. Entries need not be independent here.
tables = [0b00110110, 0b11100001, 0b00001111, 0b10100001, 0b10010110]
bits = [[(t >> i) & 1 for i in range(8)] for t in tables]
seen = singular = ties = 0
for counts in product(range(3), repeat=8):
    size = sum(counts)
    if not size:
        continue
    scores = []
    for j, row in enumerate(bits):
        plus = sum(c*v for c, v in zip(counts, row))
        scores.append((max(plus, size-plus), j, 2*plus >= size))
    scores.sort(reverse=True)
    top = scores[:3]
    correct = [sum(bits[j][i] == y for _, j, y in top) for i in range(8)]
    total = sum(c*v for c, v in zip(counts, correct))
    assert total == sum(a for a, _, _ in top)
    assert all(3*a <= total for a, _, _ in scores[3:])
    # Exponential weights at t = log(6/5), scaled by 30^3.
    weights = [36**v * 25**(3-v) for v in correct]
    # Clear the posterior normalizer and exponentiate the log inequality.
    assert prod((size*w)**c for c, w in zip(counts, weights)) <= (
        prod((sum(weights)*c)**c for c in counts))
    seen += 1
    singular += 0 in counts
    ties += scores[2][0] == scores[3][0]
print(seen, "selected lists including", singular, "null fibers and", ties, "boundary ties")

q = F(1, 2**2048)
h = 1024/q
tau = q/512
assert h.denominator == 1
assert h*(q/32-tau) == 30 and h*(F(1, 4)-2*tau) > 30
assert h*(F(31, 8)-tau) > 30
print("All three block exponents at least 30")
