"""Exhaust the two-mask compilation on small monotone examples."""

from itertools import combinations


def words(full, size):
    positions = [i for i in range(full.bit_length()) if full >> i & 1]
    for chosen in combinations(positions, size):
        yield sum(1 << i for i in chosen)


def submasks(full):
    x = full
    while True:
        yield x
        if not x:
            break
        x = (x - 1) & full


def monotone_functions(m):
    for table in range(1 << (1 << m)):
        f = tuple(bool(table >> x & 1) for x in range(1 << m))
        if all(not f[x] or f[x | (1 << j)]
               for x in range(1 << m) for j in range(m)):
            yield f


def check(m, f, p, k, t):
    full = (1 << m) - 1
    # One term for every true word w asks for its positive bits and
    # its first t absent bits (or all absences if fewer). On disjoint
    # signs (z,neg), if a term w <= z fires, its requested absences
    # still come first for z, so the term for z also fires.
    def accepts(z, neg):
        assert not z & neg
        live = full ^ z
        demand = next(words(live, min(t, live.bit_count())))
        return f[z] and (neg & demand) == demand

    rows = triples = 0
    for fixed in words(full, p):
        free = full ^ fixed
        for x in submasks(free):
            out = False
            for j in range(k + 1):
                for removed in words(fixed, j):
                    for size in range(t + 1):
                        for zero in words(free, size):
                            out |= accepts((fixed & ~removed) | (x & ~zero),
                                           removed | zero)
                            triples += 1
            assert out == f[x | fixed]
            rows += 1
    return rows, triples


def main():
    cases = rows = triples = 0
    for m in range(1, 5):
        for f in monotone_functions(m):
            k = max([0] + [
                x.bit_count() for x in range(1 << m)
                if f[x] and all(not f[x ^ (1 << i)]
                                for i in range(m) if x >> i & 1)
            ])
            for p in range(k, m + 1):
                for t in range(min(k, m - p) + 1):
                    a, b = check(m, f, p, k, t)
                    cases += 1
                    rows += a
                    triples += b
    print(f"{cases} cases, {rows} restricted words, {triples} copy evaluations")


if __name__ == "__main__":
    main()
