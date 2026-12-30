"""Check the single-hit bound and conditional product on all small projections."""
from itertools import product

from corner import support_laws


def check(m):
    laws = list(support_laws(m))
    count = 0
    tight = 0
    for x, y in product(laws, repeat=2):
        for a in range(m-1):
            single = 0
            first = 0
            moment = 0
            base = 5
            for (p, s), freq in x.items():
                for (q, t), mult in y.items():
                    if p+q == 1:
                        single += freq*mult
                    if p+q == 0:
                        first += freq*mult*(s[a]+t[a])
                        moment += freq*mult*base**(s[a]+t[a])
            assert first <= single
            # Conditional product after clearing the probability of no hits.
            def factor(law):
                return sum(n*base**z[a] for (hit, z), n in law.items() if not hit)

            assert moment == factor(x)*factor(y)
            count += 1
            tight += first == single > 0
    return count, tight


if __name__ == "__main__":
    print("positions and positive tight cases:", check(2), check(3))
