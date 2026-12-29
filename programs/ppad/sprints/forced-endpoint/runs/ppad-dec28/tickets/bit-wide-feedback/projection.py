"""Exhaust prefix tests and arbitrary (even nonproduct) reply classes."""
from itertools import product, combinations


def answer(x,y):
    seen = False
    parity = 0
    for a,b in zip(x,y,strict=True):
        if a != b:
            seen = True
        elif seen:
            return None
        else:
            parity ^= 1
    return parity


def prune(words,h,q):
    chosen = set(words)
    for i in reversed(range(h)):
        live = {}
        for x in chosen:
            live.setdefault(x[:i],set()).add(x[i])
        new = {x for x in chosen if len(live[x[:i]]) >= 3}
        assert len(chosen)-len(new) <= 2*q**(h-1)
        chosen = new
    assert len(words) <= len(chosen)+2*h*q**(h-1)
    return chosen


def check(words,h,q):
    chosen = prune(words,h,q)
    count = 0
    for x,z in combinations(sorted(chosen),2):
        r = next(i for i in range(h) if x[i] != z[i])
        y = next(w for w in chosen if w[:r+1] == x[:r+1] and
                 all(w[j] not in (x[j],z[j]) for j in range(r+1,h)))
        assert answer(x,y) == (r+1)%2 and answer(z,y) == r%2
        count += 1
    return len(chosen),count


def classes(q,h):
    universe = list(product(range(q),repeat=h))
    for mask in range(1,1 << len(universe)):
        yield {x for i,x in enumerate(universe) if mask >> i & 1}


def leaves():
    pairs = live = sets = 0
    for words in classes(4,2):
        n,c = check(words,2,4)
        pairs += c
        live += n != 0
        sets += 1
    for h in range(1,6):
        words = set(product(range(12),repeat=h))
        if h < 3:
            check(words,h,12)
        assert prune(words,h,12) == words
    # Both words co-occur. They need not have distinct final messages.
    diagonal = {(0,0),(1,1)}
    assert {answer(x,z) for x,z in product(diagonal,repeat=2)} == {0}
    assert not prune(diagonal,2,2)
    return sets,live,pairs


def tuples():
    correlated = lifts = count = 0
    for B in classes(4,2):
        size = 1
        for i in (0,1):
            reps = {y[i]:y for y in B}
            size *= len(reps)
            Z = {(a,) for a in reps}
            _, c = check(Z,1,4)
            lifts += c
            for x,z in combinations(prune(Z,1,4),2):
                y = reps[x[0]]
                assert y in B and answer(x,(y[i],)) == 1 and answer(z,(y[i],)) == 0
        assert len(B) <= size
        correlated += len(B) < size
        count += 1
    return count,correlated,lifts


if __name__ == "__main__":
    print("projections, nonempty prunings, pairs", leaves())
    print("tuple classes, nonproducts, lifted pairs", tuples())
