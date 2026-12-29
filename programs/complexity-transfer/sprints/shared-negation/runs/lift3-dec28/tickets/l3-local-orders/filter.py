"""Audit a selector between binary levels with a numerical matrix filter.

Run with NumPy. The polynomial identities, unlike this numerical control,
are checked separately in Order.lean.
"""

from itertools import product
from math import ceil, sqrt

import numpy as np


def matrix_game(bits, labels, pick):
    # The active subtree changes with the selector. Positions 0,1,2 share
    # a fixed root, a public test and a private gate. The two possible
    # children of the public test can have different gate types.
    # Labels specify the private gates in order 0, 2, 3, 4.
    size = 11
    eye = np.eye(size)
    cols = []
    u = 4 * 2  # r = 1, k = 2
    cols.append(eye[0] / (4 * sqrt(u)))

    def private(i, a, b, conj, x, y):
        if conj:
            cols.append(eye[i] - (eye[a] + eye[b]) * 2**(-0.25))
            return x and y
        cols.extend((eye[i] - 2**0.25 * eye[j] for j in (a, b)))
        return x or y

    for j, z in enumerate(bits):
        cols.append(eye[5+j] * z)
    for j in range(2):
        cols.append((eye[1] - eye[3+j]) * (j == pick))
    branches = (private(3, 5, 6, labels[2], bits[0], bits[1]),
                private(4, 7, 8, labels[3], bits[2], bits[3]))
    right = private(2, 9, 10, labels[1], bits[4], bits[5])
    answer = private(0, 1, 2, labels[0], branches[pick], right)
    matrix = np.stack(cols, axis=1)
    vals, vectors = np.linalg.eigh(np.einsum('ri,rj->ij', matrix, matrix) / 128)
    assert min(vals) > -1e-10 and max(vals) < 1
    m = ceil(256*u)
    zero = abs(vals) < 1e-11
    theta = np.arccos(1 - vals[~zero])
    filt = np.ones(len(vals))
    filt[~zero] = (np.sin(m*theta)/(m*np.sin(theta)))**2
    p = np.sum(vectors[0, :]**2 * filt)
    assert (p >= 16/17 - 1e-8 if answer else p <= 1/16 + 1e-8), p
    return abs(p - answer)


def positive_node():
    # Consider each possible row and column separately in the glue rule.
    good = 0
    for a, b, p, q, r, s, t, u in product((0, 1), repeat=8):
        if not ((r if a else p and q) and (not t and not u if b else not s)):
            continue
        assert (p and q) or (a and r)
        assert not ((s and t) or (b and u))
        good += 1
    return good


if __name__ == "__main__":
    errors = [matrix_game(inp, lab, pick)
              for inp in product((0, 1), repeat=6)
              for lab in product((0, 1), repeat=4)
              for pick in range(2)]
    print(len(errors), "filter values, largest numerical error", max(errors))
    print(positive_node(), "admissible glue cases")
