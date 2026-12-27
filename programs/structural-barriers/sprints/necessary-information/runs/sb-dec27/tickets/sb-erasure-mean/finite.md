# All counts through twelve transmissions

**Computer-assisted candidate.** For $N\le12$ and all $K\le N$, the binary comparison $T\ge R$ holds conditional on every vector of counts for every number of receivers. Masks are independently uniform given those counts. This implies the [erasure comparison](fibers.md) for arbitrary reception probabilities in this range.

The hand proofs for [dimension at most three](promotion.md) and [at most three extra transmissions](responses.md) leave $4\le K\le N-4$. We verify the [sufficient coefficient order](responses.md#a-sufficient-condition-for-the-other-profiles) on this entire remaining domain. Its [known failure](obstruction.md) occurs outside the domain. The test applies for any number of receivers because the reciprocal bound uses one smallest factor to control the product of all the others.

## Finite reduction

At the current exposure let $X$ be the list of fixed rows. It spans because the center has succeeded. Its length lies between $K$ and $N-1$. There is a current uniform row and a uniform tail of length $t=N-1-\lvert X\rvert$. Reordering the fixed positions preserves the test and a change of basis only permutes the nonzero Fourier indices.

Choose a basis in the list and write its rows as the unit vectors. [finite.py](finite.py) enumerates the multiset of extra rows including repetitions and zeros. Two reductions limit repeated work.

1. Among all choices of basis, minimize the total number of ones in the extra rows. If an extra row $v$ contains bit $i$, it can replace basis row $e_i$. Another extra row $u$ containing that bit then has coordinates $u+v+e_i$. The removed basis row now has coordinates $v$, exactly replacing its old weight in the extra list. Reject a list only if some such change strictly lowers the total. In the code the adjustment for $v$ cancels its own term from the loop.
2. With this basis, permute coordinates to make the sorted extra list lexicographically least in integer encoding. Among coordinates having identical bits across the earlier extras, the next row must use the lowest available bits for its number of ones. Otherwise a permutation fixing all earlier rows reduces that entry, and re-sorting gives a smaller list. This proves the block generation rule by induction. A coordinate permutation preserves the total in step 1.

There is therefore at least one representative for every required case. There is no uniqueness assumption.

## Integral comparison

For each fixed subset, count its size and the bit mask of all forms vanishing on it. The mask is the intersection of the masks for its rows and has $2^d$ bits set for residual dimension $d$. For $r$ chosen tail positions put $c=\binom tr 2^{K(t+1)}$. Increment the two expected subset counts, scaled by the common power of two, by

```math
c\,s(r,d),\qquad c\,s(r+1,d)
```

at the sizes omitting and using the current row respectively. Here $s$ is the uniform span probability. For $d\gt0$ the magnitude at each nonzero vanishing form in the second count is increased by

```math
c\,\frac{s(r+1,d)-s(r,d)}{2^d-1}.
```

Indeed the extra rank when the row is outside the fixed span improves success by $s(r,d-1)-s(r,d)$. The outside probability is $1-2^{-d}$ and each nonzero annihilator contributes magnitude $2^{-d}$ times this improvement. All increments are integral, which the script also checks. The normalized magnitudes divide by the expected subset count including both contributions. We check strict positivity at zero and every adjacent comparison by integer cross multiplication. The script also compares to [response.py](response.py) on the first two prefixes in every tested dimension.

## Replay

Run `python3 -B finite.py` from this directory for the whole check. Use `python3 -B finite.py 9 --unpruned` for every multiset of extras through nine without either reduction. Both passed. Entries below count tested profiles after reductions, in increasing order of $K$ from four to $N-4$.

| $N$ | Counts by dimension |
|---|---|
| 8 | 96 |
| 9 | 373, 203 |
| 10 | 1419, 1249, 397 |
| 11 | 4932, 8086, 3910, 731 |
| 12 | 15315, 48542, 44366, 11114, 1282 |

The sum is 142015. The unpruned counts through nine are 969, 4845 and 6545. These computations are exhaustive subject to the stated reductions and the implementation. They have no formal verification. The stronger [direct mask calculation](fibers.md) conditions also on the common count on its smaller grid.
