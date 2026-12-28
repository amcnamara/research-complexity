# An absolute transmission threshold with arbitrarily many receivers

**MINIMALITY · decoder · candidate hand proof.** Yes. There is an absolute $N_0$ such that for every $N\ge N_0$, $1\le K\le N$, every finite $L\ge1$ and every choice of reception probabilities $p_1,\ldots,p_L\in(0,1)$,

```math
T\ge R .
```

The comparison even holds conditional on **every vector of reception counts**, with independent uniform subsets of the prescribed sizes. It allows all probabilities distinct and arbitrarily close to zero or one. The proof gives existence of $N_0$ without an explicit value. It awaits independent review.

## What is compared

The common list consists of $N$ independent uniform rows in $\mathbb F_2^K$. Receiver $i$ hears each position with probability $p_i$ independently across positions and receivers and independently of the rows. $T$ is the probability that every receiver's rows span. To compute $R$, use the same masks and keep the rows heard by everybody shared. Replace every other received occurrence by its own independent uniform row. In particular, hearing a row at all but one receiver does not preserve that sharing. Average both over masks and values.

The shared list uses $NK$ independent fair bits. Given counts $m_i$ and common count $J$, the redraw uses $K(J+\sum_i(m_i-J))$ such bits for the values. Both experiments have the same positions, mask randomness, timing, no feedback and the exact simultaneous spanning test. Conditioning on the counts leaves independent uniform subsets, so the [fixed-count theorem](comparison.md) gives the asserted comparison by averaging.

For the [deterministic decoder obligation](../../../../../../OBLIGATIONS.md), this prices randomness and compares reliability in a specified random linear representation. It does not lower-bound the bit cost of one deterministic decoder across arbitrary first-message partitions. The first missing step for that obligation is an argument covering **every** permitted partition at a common first budget. No complexity class conclusion follows.

## Why the argument changes

The [three-law proof](../sb-three-probabilities/result.md) at `052e76a6d0af8a702ec54d21c55cdd025f0824eb` uses four representatives to control the lower bound when all three groups have sufficient multiplicity. With singleton groups, even a constant fraction of the largest same-law pair covariance may be far too much to charge. At $K=4,L=N$ take one channel with probability $1/N$ and the others with distinct probabilities $1-1/(jN)$ for $2\le j\le N$. The [adverse calculation](controls.md) gives a repeated weak-channel covariance at least of order $1/N$, yet the excess of actual joint success over the product of the marginals, divided by that product, is at most $`O(N2^{-N})`$. This is a failure of the representative estimate. It supplies no negative averaged gap.

The replacement uses one **actual** receiver with minimum count. At fixed feasible counts let $f_b$ be the fraction of spanning $b$-subsets of the shared matrix divided by its mean. Given the matrix, mask selections are independent. If $a$ is the minimum count, weighting the matrix by $f_a$ is precisely conditioning on success of this receiver with its mask averaged. For every other count $b\ge a$, the key bound in the main range is

```math
\mathbb E[f_a\log f_b]\ge(1/2-o(1))(\mathbb E[f_a f_b]-1).
```

The integrand is zero off the common positive support. The error factor is uniform, including when the covariance is exponentially small. Summing the log gains now costs no factor depending on the number of different laws.

## Proof map

| Step | Argument |
|---|---|
| [Rank and count estimates](rank.md) | Expand spanning fractions in binary characters. Rank one captures the second moment to the required accuracy except for counts very near the full set, where variance about the full-rank mean is small. |
| [Weighted log gain](log.md) | Only rank two can give a positive correction to the weighted square of the rank-one part. Control its fourth moment by grouping at most four directions. Remove an exceptional zero word on the full-rank support. |
| [Upper bound for the redraw](thin.md) | Bound the redraw excess by a sum over actual pairs. Each mask outside a pair reduces the intersection. A pair of dense masks loses a constant fraction even to a receiver missing only one row. |
| [Complete case split](comparison.md) | An unbounded negative sequence is impossible. With three sparse counts the pair sums contract. With only one or two, retain almost the entire leading gain using a conditional union bound or the exact first pair. With all counts dense use the omission counts and, in one case, weight by two successes. |
| [Boundary cases](edges.md) | The estimates can also cover dimensions two and three and receiver counts three through five with minor changes. A direct version of the parent center argument treats $N-K\le3$. |

The [count-based parent](../sb-erasure-mean/uniform.md) at `baedee31fb2cdcf83f2ee19cdc805eea8895dece` gave the explicit sufficient condition $`N\ge2^{32}L^2(K+L)^2`$. Here the length threshold is independent of both $K$ and $L$. The [source comparison](prior.md) distinguishes this proof from the more general published statement, and the [negative fixed pattern](../sb-volume/decoder.md#the-fixed-pattern-product-inequality-fails) from the average. Priority remains open.

## Strictness in the stated interior model

For $L\le2$ the experiments coincide. For $N=K$ success requires that every receiver hear every row, also giving equality. For $L\ge3$ and $N\gt K$ in the proved range the averaged inequality is strict. Take one count vector with two receivers of count $K$ and all others full. It has positive probability. For these counts every pattern has nonnegative gap, since deleting the full receivers leaves the same pair in both experiments. Two $K$-subsets meeting in $K-1$ positions have positive probability. If their common rows are independent and their two other rows both complete the rank, all full receivers automatically succeed in the actual experiment. In the redraw each needs at least one of its $N-K+1$ private rows outside the common span, with a positive chance to fail. This gives positive slack on these counts. All other count vectors have nonnegative mean gap by the theorem.

## Verification and decision

The main proof uses hand estimates. [The fourth-moment obstruction](fourth.md) shows why the full-rank support matters even after the rank-one approximation. No computed sign or unproved literature assertion is needed. [Log.lean](Log.lean) verifies the deviation estimate, a support convolution inequality and aggregation of log gains. [Sparse.lean](Sparse.lean) verifies the product bounds and the conditional union calculation with loss at most six times the squared sum of the other receivers' marginal failure probabilities. The assumptions to these lemmas, the uniform asymptotics, the full probabilistic argument and the case coverage are not formalized. Both files passed at trust zero, reporting only `propext`, `Classical.choice` and `Quot.sound`.

[moments.py](moments.py) checks the weighted rank-one bound and log gains for 45 pairs of counts on four exact grids. [fourth.py](fourth.py) checks the fourth moment by counting images and by character sums in 26 cases. [controls.py](controls.py) checks 864 count profiles, six distinct-probability experiments and the adverse family. These examples check the mechanism in small instances. They do not determine a numerical threshold. See [the results](controls.md#exact-controls) and [the log checks](log.md#controls).

An independent review should first challenge the fourth moment after removing zero words, the relative error under minimum-count weighting, and the small $1/N$ margin in the singleton case. A failure of a sufficient estimate would reopen that case. A negative answer to the assigned question would need **averaged** failures at unbounded lengths. The remaining all-length question is separate.

For replay start in this directory, with the project's pinned Lean toolchain and the adjacent math dependencies built.

```sh
set -e
python3 -B moments.py
python3 -B fourth.py
python3 -B controls.py
ticket="$PWD"
cd "$(git rev-parse --show-toplevel)/lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
for name in Log Sparse
do
    "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "$ticket/$name.lean"
done
```
