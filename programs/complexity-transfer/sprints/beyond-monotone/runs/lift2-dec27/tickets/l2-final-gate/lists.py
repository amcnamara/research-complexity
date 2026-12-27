"""Exact arithmetic for the shifted-quantile implication of lists.md.

These are constructed arrays of distributions satisfying the two growth
properties. There is no assumption of a hard instance in the experiment.
"""
from collections import Counter
from fractions import Fraction
from itertools import product


def example(M, R, d, Q):
    J = range(4*M*d+(R-1)*d)
    I = range(4*M*d)
    offset = 2*R
    body = offset*(Q-1)

    def row(i, w):
        # Upper-tail quantiles in descending order. Body ranks can collide
        # at a fixed score when an increase moves across the stages.
        def core(z):
            shift = max(0, w-i*d + (body-1-z)*d)
            return i+1+min(M-R-2, shift//(3*d))

        return ([M-1]*(offset-2*i) +
                [core(z) for z in range(body)] + [0]*(2*i))

    data = {(w, i): row(i, w) for w in J for i in range(R)}
    for (w, i), law in data.items():
        assert len(law) == offset*Q and law == sorted(law, reverse=True)
        assert min(law) >= 0 and max(law) < M
        if w:
            assert all(a <= b for a, b in zip(data[w-1, i], law))

    def b(z, w, i):
        return data[w, i][z + offset-2*i]

    repeated = 0
    for z in range(body):
        assert all(b(z, w+d, i+1) > b(z, w, i)
                   for w in J if w+d in J for i in range(R-1))
        marks = [0]*R
        for w in I:
            seen = set()
            for i in range(R):
                value = b(z, w, i)
                if value in seen:
                    marks[i] += 1
                seen.add(value)
        assert marks[0] == 0 and max(marks) <= d*(M-1)
        repeated += sum(marks)

    # Optimal list at each w: take the most frequent labels, ties arbitrary.
    frequencies = [Counter(x for i in range(R) for x in data[w, i]) for w in I]
    nontrivial = 0
    for l in range(1, R):
        hits = sum(sum(c for _, c in h.most_common(l)) for h in frequencies)
        actual = Fraction(hits, len(I)*R*offset*Q)
        bound = Fraction(1, Q) + Fraction(Q-1, Q)*(
            Fraction(l, R)+Fraction((R-1)*d*(M-1), R*len(I)))
        assert actual <= bound
        nontrivial += int(bound < 1)
    return repeated, nontrivial


if __name__ == "__main__":
    counts = [example(*params) for params in
              product((8, 16), (2, 3, 4, 5), (1, 2, 3), (2, 3, 4))]
    print("examples", len(counts), "repeated quantiles", sum(r for r, _ in counts),
          "bounds below one", sum(n for _, n in counts))
