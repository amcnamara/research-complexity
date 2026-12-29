"""Four-bit boundary conditions and the shared-bit test."""
from itertools import product
from collections import Counter
from paired import flats, image

stats = Counter()


def heavy(X):
    return any(len({(x & m).bit_count() % 2 for x in X}) < 2
               for m in range(16) if m.bit_count() > 2)


def binary(X):
    return all(x in X or any(x & m not in image(X, m)
               for m in range(16) if m.bit_count() <= 2) for x in range(16))


def core():
    F = flats(4)
    ok = {X: binary(X) for X in F}
    for X in F:
        assert (not heavy(X)) == all(ok[Y] for Y in F if X <= Y)
        if not heavy(X):
            stats['largest class'] += 1
    for m in range(1,15):
        for offset in range(16):
            X = {x for x in range(16) if (x^offset)&m in [0,m]}
            assert X in F and not heavy(X)
            for i in range(4):
                if not m & (1<<i) and m.bit_count() <= 2:
                    sub = m | (1<<i)
                    Y = {x for x in range(16) if (x^offset)&sub in [0,sub]}
                    assert Y < X and len(Y)*2 == len(X) and not heavy(Y)
                    stats['changes'] += 1


def joint():
    # Tree of common orientations. All passive terminals permit
    # either, irrespective of restrictions on unrelated bits.
    for n in range(2,9):
        for signs in product([0,1],repeat=n):
            if min(signs) == max(signs):
                continue
            for i in range(n):
                for j in range(n):
                    if signs[i] or not signs[j]:
                        continue
                    req = [[{0,1} for _ in signs] for _ in range(4)]
                    for r in range(4):
                        if r & 1:
                            req[r][i] = {0}
                        if r & 2:
                            req[r][j] = {0}
                        hits = {g for g in [0,1] if all(g^s in X
                                for s,X in zip(signs,req[r]))}
                        assert len(hits) == 2-r.bit_count()
                        stats['orientations'] += 1
    # For the different branch with one joint parity, all odd
    # vectors are covered simultaneously on the positive inputs.
    for n in range(2,12):
        vectors = [p for p in product([0,1],repeat=n) if sum(p)%2]
        assert len(vectors) == 2**(n-1)
        assert all(set(X) == {0,1} for X in zip(*vectors))
        for p in vectors:
            assert not all(bit == 0 for bit in p)
            stats['odd vectors'] += 1


if __name__ == '__main__':
    core()
    joint()
    print(dict(stats))
