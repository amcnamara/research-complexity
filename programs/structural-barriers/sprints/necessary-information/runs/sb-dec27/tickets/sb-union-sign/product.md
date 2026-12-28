# The row product survives the negative total

**Candidate hand proof.** For every prefix in [the balanced construction](total.md#a-single-list-of-positions), the needed last-row product inequality holds for **every** feasible list of counts, including unbounded multiplicities. At the very same exposure, one of the normalized character magnitudes decreases as the number of omissions increases. The decrease therefore cannot by itself decide the product comparison.

## Scores as signed sums

Use two positions of label $x$ and $s\ge2$ independent classes modulo $x$, with $k\ge1$ copies of each label $z_i,z_i+x$ in class $i$. The negative-total examples have $s\ge5,k=3$. Write $X$ for the fixed spanning prefix and $F_j(y)$ for the number of spanning masks omitting $j$ positions from the list completed by a uniform row $y$. All counts $0\le j\le s+2$ are allowed. Dividing by $\binom Nj$ gives each receiver's success probability conditional on the matrix.

Choose independent uniform bits on all prefix positions, forming a column $\eta$. We can use $y=\eta^\top X$ since $X$ has full column rank. For each position let its sign be $(-1)$ raised to its bit. Suppose an omitted prefix subset has nullity one and unique nonzero supported relation $C$ among its labels. Then $C$ is the support of a column combination $Xv$. The last row completes the rank exactly when $yv=1$, that is, when the product of the signs on $C$ is negative. The contribution to $2F_j$ is one minus that product. All other terms are constant in $y$. This represents every score on the same probability space.

Write $R$ for the sum of the two signs at $x$ in this note only. Let $A_i,B_i$ be the sums of the signs of the two colors in class $i$. Set

```math
U=\sum_i (A_i^2+B_i^2-2k)/2,\qquad
V=\sum_i A_i B_i,\qquad
Z=\sum_{i\lt l}(A_i B_i)(A_l B_l).
```

A unique relation is minimal. If a label repeats in it, the relation is just the repeated pair. Otherwise, by reduction modulo $x$, each participating class must supply both its colors. These two labels sum to $x$. The only remaining minimal relations consist of one mixed pair with one copy of $x$, or two mixed pairs from distinct classes. The permutations of classes and switches $z_i\mapsto z_i+x$ preserve the label relations and position multiplicities. Therefore the number of subsets of each size giving a particular relation depends only on which of the four types it has. Using $`\sum_{a\lt b}\epsilon_a\epsilon_b=((\sum_a\epsilon_a)^2-k)/2`$ for $k$ signs gives

```math
2F_j=Q_j-P_j(R^2-2)/2-H_j U-B'_j R V-C_j Z . \qquad (1)
```

Here $Q_j=2\mathbb E F_j$ and $P_j,H_j,B'_j,C_j$ are the nonnegative numbers of extensions of one specified relation of each type. They correspond to the two positions at $x$, a repeated label away from $x$, a mixed pair with one $x$, and two mixed pairs, respectively. Take a coefficient to be zero if the type does not occur.

## Averaging one scalar at a time

For nonnegative functions of a common finite scalar, all nonincreasing, the mean product dominates the product of the means. Indeed two functions have nonnegative covariance by multiplying their differences on independent copies. The product of any sublist is again nonnegative nonincreasing, so induction suffices. [Union.lean](Union.lean) verifies the step for factors $a_i-b_i z$ with nonnegative $b_i$ and centered $z$, including arbitrary finite multiplicities and rational weights.

1. Condition on the absolute value of $R$ and the full values of all $A_i,B_i$. In (1) the only remaining dependence is through the centered scalar $RV$. The sign of $R$ is fair when nonzero. Apply the scalar comparison. In the resulting product of conditional means the $RV$ term is gone.
2. Now keep only the absolute values of $R,A_i,B_i$. The conditional means from the first step depend on the remaining signs only through $Z$. It is centered since distinct classes have independent symmetric signs even after fixing the magnitudes. The scalar comparison removes $Z$.
3. What remains is a product of nonnegative functions nonincreasing in each of $(R^2-2)/2$ and $U$. These are independent and centered, so two more scalar comparisons give the product of the $Q_j$.

Each factor at each step is a conditional mean of a nonnegative score. Repeated counts are just repeated factors. Canceling the powers of two proves

```math
\mathbb E_y\prod_i F_{j_i}(y)\ge \prod_i\mathbb E_y F_{j_i}(y) .
```

This is precisely the [one-exposure test](../sb-finite-counts/omissions.md#one-fresh-row). It uses the balanced multiplicities and the special prefix. It gives no automatic ordering at other prefixes in the experiment.

## The model comparison

One can realize the decreasing coefficient with **only** the two counts $K$ and $K+1$ in the original probability experiment. For example choose a center and a second receiver of count $K$, and a third receiver of count $K+1$. The same prefix can arise on exposing the other rows after the center succeeds. Yet the true average dominates the redraw for this count list and for any multiplicities of the two counts. Here is the argument for that last assertion.

Use the [fixed-mask minimum-center comparison](../sb-erasure-mean/center.md) at `baedee31fb2cdcf83f2ee19cdc805eea8895dece`. It suffices to dominate the intermediate experiment that shares the center's positions and completes every other occurrence privately. Conditional on the successful center, expose each remaining row successively, averaging the later rows inside each score. Each of the two resulting factors as a function of the current row is a nonnegative mixture of constants and indicators of avoiding a hyperplane. To see this, fix the receiver's mask and all remaining rows before averaging. Thus their nonconstant binary character coefficients are nonpositive and the covariance is nonnegative by orthogonality.

For two nonnegative scores $f,g$ normalized to mean one, with multiplicities $u\ge v\ge1$, arithmetic-geometric mean gives $u f g\le f^u g^v+(u-v)g+(v-1)$. Use one copy of $f^u g^v$, then $u-v$ copies of $g$ and $v-1$ ones. Taking expectations gives the product inequality. A single score uses Jensen. Iteration proves the claim, as in the [parent two-count proof](../sb-erasure-mean/responses.md#two-different-counts-suffice-for-the-covariance-step). This argument covers all the prefixes for the two-count experiment, separately from (1).

## Exact controls

[scores.py](scores.py) builds the distribution in (1). A mixed triple or two mixed pairs span $x$ and the class representatives involved. Each further position of a subset with the same unique relation must come from a new class, at most one per class. This also holds starting from the two copies of $x$. Consequently $P_j,B'_j,C_j$ are the numbers of ways of taking $j-2,j-3,j-4$ single representatives from $s,s-1,s-2$ available classes, respectively. Subtract their contributions from the count of nullity-one subsets to recover $H_j$ by symmetry.

The program counts the distribution of $U,V,Z$ by adding each class, updating $Z$ by the old $V$ times the new mixed product. It checks the entire histogram against explicit final rows and spanning subsets at $(s,k)=(2,1),(3,1),(2,2)$. It then tests the top two normalized scores and a product with omission counts $2,\ldots,s+2$ followed by another $s+2$.

For $s=5,k=3$ it finds 356 distinct score lists. With $f_j=2F_j/Q_j$ the exact rational calculations give

```math
\left\lfloor 10^9(\mathbb E[f_7/f_6]-1)\right\rfloor=-1356605,\qquad
\left\lfloor 10^6\,\mathbb E[f_7\prod_{j=2}^7 f_j]\right\rfloor=1051607 .
```

The first number is a check that even the weaker reciprocal criterion succeeds for this pair despite the negative full coefficient sum. No claim about that criterion for other prefixes is needed. The second tests one list with a repeated weakest count. The proof above covers every list on this family of prefixes.
