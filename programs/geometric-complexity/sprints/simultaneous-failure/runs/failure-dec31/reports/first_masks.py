"""Check the scalar comparison and every switch witness on small mask families."""
from fractions import Fraction as F
from itertools import combinations

def mark_loss(mask, label):
    return int(label not in mask)

def compare(k):
    labels = range(k)
    masks = tuple(map(frozenset, combinations(labels, k//2)))
    center_loss = F(3, 4)
    moves = {s: tuple(mark_loss(s, j)-center_loss for j in labels) for s in masks}
    for s in masks:
        assert all((loss < 0) == (j in s) for j, loss in enumerate(moves[s]))
        for j in set(labels)-s:
            assert moves[s][j] == F(1, 4)
            assert center_loss + 4*moves[s][j] == F(7, 4)
            assert F(3, 4)*center_loss + F(1, 4)*(center_loss+4*moves[s][j]) == 1
    total = 0
    for s in masks:
        for t in masks:
            if s == t:
                continue
            loss = 8*sum(moves[s][j]*(int(j in t)-int(j in s)) for j in labels)
            assert loss >= 2
            j = next(iter(s-t))
            assert mark_loss(s,j) == 0 and mark_loss(t,j) == 1
            total += 1
    return total

if __name__ == "__main__":
    print("ordered comparisons",sum(compare(k) for k in range(2,11)))
