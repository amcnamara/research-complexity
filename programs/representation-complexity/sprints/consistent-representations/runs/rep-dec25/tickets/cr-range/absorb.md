# Absorbing signed changes into one positive path

**COINS · cr-range · simulation · 26 December 2026 UTC.** The entire strictly positive source in [the probe test](probes.md) at `91b847ce940647052b49b04bf423fcce10db7ebb` has an exact $`O(n^3)`$-edge sum of compatible real squares, **including all choices of the mixing bits**. Consequently the scale separation in that test must actually occur in small circuits. This note gives a sufficient condition that allows perturbations at every site and uses neither rounded labels nor a bound on the original diagonal ratios.

## A reserve for the changes

Use the two-vector $`e=(1,1)^\top`$. At position $i$ the observed bit selects matrices $`T_i,S_i`$ of order two. Suppress this dependence in the formulas. Every baseline matrix $`T_i`$ is nonnegative and either diagonal or of rank one. The type may depend on the bit. Assume its first diagonal entry $`a_i`$ is strictly positive and put

```math
A=\prod_{i=1}^n a_i,\qquad
P_0=e^\top T_n\cdots T_1e,\qquad
P=e^\top S_n\cdots S_1e .
```

In the assigned model $`S_i`$ is nonnegative, but $`S_i-T_i`$ can have either sign. Choose positive bounds $`c_i`$ and nonnegative bounds $`d_i`$ such that on both letters

```math
\max\{\lVert T_i\rVert_F,\lVert S_i\rVert_F\}\le c_i a_i,
\qquad \lVert S_i-T_i\rVert_F\le d_i a_i .
```

The sufficient condition is

```math
2n\,d_t\prod_{i\ne t}c_i\le 1
\quad\text{for every }1\le t\le n. \qquad (5)
```

We will spend the single path of weight $A$ on the correction and represent the remaining baseline separately. All uses of square roots below are of nonnegative local constants or singleton tables. The target may use real numbers of arbitrary precision.

## The remaining baseline

Classify paths other than the all-first-state path by their **first visit to state two**, at hidden index $`t\in\{0,\ldots,n\}`$, with index zero before the first table. For each class mask the hidden indices to state one before $t$, state two at $t$ and either state afterward. Form the complex sum of paths on this support by replacing all weights by their positive square roots and using the following phases.

* Assign phase $`\mathrm i`$ to initial state two.
* At each rank-one table, assign phase $`\mathrm i`$ on entering state two. Use phase one otherwise. Treat a diagonal table as diagonal even if it also has rank one.

For any word, separate the path into stretches of equal state connected by diagonal tables, breaking at every designated rank-one table. This includes stretches consisting of a single hidden index. At a break the matrix factors as a nonnegative column times a nonnegative row. Assign the column to the following stretch and the row to the preceding one. For example one may use the first column and the first row divided by $`a_i`$. The weights therefore factor across stretches, and so do the masks. Each stretch contributes $`\sqrt u+\mathrm i\sqrt v`$ for its two allowed weights, with forbidden choices set to zero. Its squared modulus is $`u+v`$. Multiplication gives exactly the mass of the class, also when some mask is impossible. Summing the two real squares per class yields $`P_0-A`$.

This is a single chronological calculation for all words. The transition type and incoming phase are applied locally. The masks depend on position and the designated class. Complex entries use two real coordinates, so each real or imaginary output uses real width at most four. No table of stretch values is needed.

## One product of contractions for each change

Let $`P_t`$ use $S$ through position $t$ and $T$ afterward, so $`P_n=P`$. For each fixed $t$ form the following real matrices on the same letters.

```math
C_i=
\begin{cases}
 S_i/(a_i c_i) & i\lt t,\\[0pt]
 (2n\prod_{j\ne t} c_j)(S_t-T_t)/a_t & i=t,\\[0pt]
 T_i/(a_i c_i) & i\gt t .
\end{cases}
```

Their Frobenius norms are at most one by (5). Starting at $`v_0=e`$, set $`v_i=C_i v_{i-1}`$. By cancellation of the constants,

```math
e^\top v_n=2n(P_t-P_{t-1})/A .
```

The following equality is pointwise exact.

```math
\frac{A}{n}+P_t-P_{t-1}
=\frac{A}{4n}\left(
 \lVert e+v_n\rVert^2+
 \sum_{i=1}^n(\lVert v_{i-1}\rVert^2-\lVert v_i\rVert^2)
\right). \qquad (6)
```

To implement every loss use the two-dimensional Lagrange identity. For rows $`(a,b),(c,d)`$ of $C$ and input $`v=(x,y)^\top`$,

```math
\lVert v\rVert^2-\lVert Cv\rVert^2=
(1-\lVert C\rVert_F^2)(x^2+y^2)+(ay-bx)^2+(cy-dx)^2 .
```

Thus each loss has four real squares with local coefficients. For a selected loss carry the two prefix coordinates to that position, take the indicated linear form, and pass a scalar through the remaining positions. For the two terminal squares carry an additional constant coordinate. Restore $`\sqrt{A/(4n)}`$ by multiplying each position's tables by $`\sqrt{a_i}`$ and using one final constant. The common factor, including at positions after a readout, is charged in these tables. Summing (6) over $t$ gives $`A+P-P_0`$, as required.

The complete list has at most $`2(n+1)+n(2+4n)`$ real amplitudes of width at most four. All live on the same prefix tree. The prefix DAG of each scalar train and its ordered paired self-product each use $`O(n)`$ edges, including the real singleton products and the links to repeated prefix states. Even compiling every output separately and adding an edge per output gives $`O(n^3)`$ edges. The estimate concerns structural size only.

## Application to the positive source

Take $T$ from [the probe construction](probes.md#a-positive-source-with-a-product-restriction) by setting $`\epsilon=0`$ on **all** words. The first diagonal entries are at least $`B^{-2W}`$. Every entry of a baseline matrix is at most $`B^{2W}`$ and the changes have magnitude at most $`\epsilon`$. Thus $`c_i=4B^{4W}`$ and $`d_i=2\epsilon B^{2W}`$ suffice. In (5) the left side is bounded by

```math
4n\,4^{n-1} B^{-10nW+2W+4(n-1)W}\lt1 .
```

The two mixing choices are independent at every gap and differ by order one. The small perturbation is measured relative to their own respective baselines. This distinguishes the argument from dropping every non-dominant transition. A general position-dependent matrix need not be sufficiently close to either allowed type. For example replacing a prescribed identity by $J$ at a single one-step site already has difference of Frobenius norm $`\sqrt2`$, so (5) fails for that choice. This is a failure of the specified budget, with no lower-bound implication.

## Checks and attribution

The complex two-square identity is classical. Compare [the paired product construction](../cr-build/lift.md#an-exact-change-of-lists) at `920affd4871ad26e48b977431fb8a757bc85bc3e`. Here the factor boundaries are selected by the input. The first-visit masks and (6) allow spending just one path on every transfer change together. The contraction identity is elementary. No unverified external result is a premise.

[Absorb.lean](Absorb.lean) checks the local loss identity, the single-product telescope, the accounting given the transfer equalities and the real two-square identity. Use the [same Lean command](probes.md#verification-status) with `Absorb.lean`. The four reports at trust zero list only `propext`, `Classical.choice` and `Quot.sound`. The matrix factorization across breaks, bounds and circuit accounting are hand arguments.

Run `python3 -B absorb.py` here. [The exact replay](absorb.py) uses smaller rational exponents to exercise the same calculation. It checks the two real coordinates of every first-visit class, each local loss budget, each separate replacement and the final equality with ordinary matrix multiplication. Every mixing choice is included on 32 five-site and 128 seven-site words with positive changes, and on another 32 five-site words with changes of both signs. All passed. The oversized one-site change was rejected by the contraction test. These finite examples do not instantiate the asymptotic weight sizes.
