"""Zero and one threshold decisions and dyadic code checks on finite lists."""
from itertools import product
from fractions import Fraction


def weight(d, h, z):
    # z = count / 32, including zero.
    return d + (h if z == 0 else min(h, (31 // z).bit_length()))


def charge():
    # Rows of the truth table are the observed bits S,U,V,X,Y.
    # The opposite comparison is made with the complementary score.
    valid = [col for col in product((0, 1), repeat=5)
             if col[0] <= col[1] and col[2] <= min(col[3:])]
    ws = [2, 5, 9]
    total = sum(ws)
    count = 0
    for table in product(valid, repeat=len(ws)):
        z = [sum(w*b for w, b in zip(ws, row)) for row in zip(*table)]
        joint = sum(w for w, col in zip(ws, table) if col[3] and col[4])
        for t in range(total+1):
            if z[0] > t and joint <= t:
                assert z[1] > t and z[2] <= t
                assert total-z[2] >= total-t and total-z[1] < total-t
            count += 1
    return count


def patterns():
    count = 0
    for freq in product([0, 1, 2, 3, 8, 16, 29, 32], repeat=3):
        for h in [2, 6]:
            d = 2
            weights = [weight(d, h, z) for z in freq]
            budget = Fraction(sum(freq), 32) + Fraction(3, 2**h)
            assert sum(Fraction(1, 2**j) for j in weights) <= budget / 2**d
            costs = [sum(w*b for w, b in zip(weights, mask))
                     for mask in product((0, 1), repeat=len(weights))]
            mass = sum(Fraction(1, 2**j) for j in costs)
            for cutoff in range(sum(weights)+1):
                assert sum(t <= cutoff for t in costs) <= 2**cutoff * mass
                count += 1
    return count


if __name__ == "__main__":
    print("threshold decisions and code bounds:", charge(), patterns())
