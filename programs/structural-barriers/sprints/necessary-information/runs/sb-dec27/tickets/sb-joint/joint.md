# Charging one residue against all minimum types at once

This gives a test for the missing compatibility in [the parent question](../sb-faces/result.md#a-smaller-obstruction-to-test). It uses the **same integer list** for the four exceptional traces and the prices coming from all three other axes. In particular it applies to arbitrary noncyclic outside families. The [second family](forced.md) illustrates the difference from testing just the four columns. Its price obstruction persists when a local width minimizer changes the support of the entire list.

## A necessary common direction

Use [the table](imbalance.md) with selected row family $\mathcal H=\mathcal A$ for odd $c$ and $\mathcal H=\mathcal B$ for even $c$. For a full type $S$ let $v(S)$ be the outside incidence vector minus its coordinate mean times the all-ones vector. On this axis use an equalized optimum, closing upward first if needed. This preserves binding and the tie by [the parent argument](../sb-exchange/prices.md#counting-excess-above-the-slice-bound). Let $P$ denote the probability of a selected minimum type. Then

```math
P\ge\rho=\begin{cases}15-31\lambda & c=7,9,\\[0pt]16-33\lambda & c=6,8.\end{cases}
```

Indeed the mass above size 15 is at most $32\lambda-15$. The available mass before this subtraction is $\lambda$ for the group and $1-\lambda$ for its complement. Both lower bounds are strictly positive.

Split the support of the equalized optimum into selected minima and the rest. Let $z$ be the weighted sum of $v(S)$ on the selected part, using the original masses. Then $-z$ is the corresponding sum on the rest by equalization. The [imbalance bound](imbalance.md) gives

```math
\frac12\|z\|_1\ge P\delta\max\left(1,\frac{D-b\lambda}{\lambda}\right).
\qquad (1)
```

In particular the two spans of centered outside vectors must have a **nonzero common direction**, with opposite nonnegative representations of at least the indicated size. This holds for every equalized optimum, so a single vertex with disjoint spans excludes a proposed profile.

There is a small dimension bound at such a vertex. The collapsed support rows in $n+1$ coordinates are independent by [the parent proof](../sb-faces/planes.md#weights-and-independent-rows), with one bit for the whole group. Projecting away that bit and centering the outside vector has a two-dimensional kernel. Thus the two spans meet in dimension at most two. Indeed, with $l$ support rows their combined span has dimension at least $l-2$ and their individual dimensions sum to at most $l$. If either subfamily has an internal dependence after centering, the intersection has dimension at most one. This necessary condition concerns the continuous geometry.

## Keeping the price of the four specified occurrences

Now take an actual first-axis list of length $h$ and width at most $K$ in a candidate common profile. Take four occurrences $E_j$ giving incomparable intermediate traces on $C$. Leave these four as they are. For each other occurrence choose an allowed generator $S$ contained in it, possibly the occurrence itself. This is bookkeeping only. All covering requirements still apply to the **actual** occurrences. Let $p$ count generators of the selected minimum kind, $h-p-4$ the remaining generators.

Choose any nonnegative prices $w_i$ on labels summing to $W\gt0$ with $w(S)\ge B$ for all generators and the four occurrences. Write $e(S)=w(S)-B$, $\Gamma=\sum_{j=1}^4 e(E_j)$. One can use any local dual certificate with $B/W=\lambda$, in particular a maximizing certificate for these very four traces. Prices need not be integral.

For each other axis choose a type with $f\lt D$ in the [table proof](imbalance.md#simultaneous-pricing). Such a type exists under the common width assumption. The choices can be made simultaneously because the families allow all cross tuples. They must themselves meet the pair and triple minima. Denote the outside part of one choice by $T$, of size $x$. Define on $O$

```math
q_i=\mathbf 1_{i\in T}-x/n .
```

We can use $q$ or **any convex combination** of the three such vectors. Take a real vector $g$ of sum zero on $O$, extended by zero on $C$, such that $g(S)\ge q(S)$ on every selected generator. Here and below a vector evaluated on a type means the sum on its labels. Let $\kappa,\epsilon\ge0$ satisfy

```math
\kappa w_i\ge1+\max(0,-g_i)\quad\text{for all labels},\qquad
g(S)+\kappa e(S)\ge-\epsilon\quad\text{on remaining generators}.
\qquad (2)
```

For positive certificate prices the first bound is automatic for sufficiently large $\kappa$. For zero prices it suffices to replace the one by zero at labels never added to selected generators, keeping the bound on the negative part. In particular one may choose no shrinking at all.

**Joint inequality.** Every such choice must satisfy

```math
p\delta+\sum_{j=1}^4 g(E_j)
\ \le\ (h-p-4)\epsilon+\kappa\bigl(WK-Bh-\Gamma\bigr).
\qquad (3)
```

To prove it, first use the single vector $q$ before averaging. Against each selected generator the actual intersection with the other type is at least seven. If $r$ labels were added to that generator, it therefore satisfies the corresponding intersection bound in (2) of [the table proof](imbalance.md#simultaneous-pricing) with a loss of at most $r$. The inequalities in (3) there for the deviation of $p(T)$ were derived from the single lower bound $7$ or $7-a$. They apply to each selected row individually with that loss, giving $q(S)\ge\delta-r$. This remains true after taking convex combinations of choices. The other bounds on $x,a$ refer to the other type, which has not changed.

Let $d_i$ be $K$ minus the load after the indicated shrinking. Then each $d_i$ is nonnegative and pays for all additions of that label. The total score $g$ of the reduced list equals $-\sum_i g_i d_i$ since the entries of $g$ sum to zero. Lower bound that score by summing the selected bound, the remaining bound in (2) and the four actual scores. Moving terms and paying for added labels gives

```math
p\delta+\sum_j g(E_j)
\le (h-p-4)\epsilon+
\kappa\left(\sum_i w_i d_i+\sum_{\rm remaining} e(S)\right).
```

The expression in parentheses is at most $WK-Bh-\Gamma$ by summing the prices of the reduced list and using nonnegative excess on all selected generators. This proves (3).

## What must still be shown

For a persistent gap in the ticket model, start with **any** width-winning maximal profile and use the [parent tests](../sb-faces/replacement.md#a-four-column-lower-bound-on-any-failure). On a binding axis still needing the four traces, take the local dual normalized to $W=1$ and maximizing for the actual tuple, so $\Gamma\ge\eta$. For every valid (2) with $\kappa\gt0$, (3) strengthens the missing price comparison to

```math
\Gamma+\frac{\left(p\delta+\sum_j g(E_j)-(h-p-4)\epsilon\right)_+}{\kappa}
\ \le\ K-\lambda h\ \le\ U(h)-1-\lambda h .
```

The right edge is known from the signed scalable lattice on the same residue. The left uses the positive part because the original charge inequality still holds. The new term can be zero. When testing a proposed first axis before finding a joint profile, it suffices to contradict (3) for every possible cheap choice of types from the other axes. In the [worked family](forced.md) the score can be changed off the selected rows so that all remaining generators and all four stars have score zero. This need not hold for general families.

For an actual simultaneous profile, (1) explains a limitation on this strategy. A zero-sum outside score of at least $\delta$ on all selected minima must be negative somewhere in the remaining optimal support. In fact some such row has score at most $-P\delta/(1-P)$ by averaging at equal loads. Removing this possibility or pricing its effect on the integer residue is the remaining implication. Separate continuous optima or the mere presence of four traces do not suffice.

[Forced.lean](Forced.lean) checks the final accounting in (3) in `ForceJoint.combine`. The common direction and construction of the scores are hand proofs.
