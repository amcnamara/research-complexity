# A fixed rounding record gives a cheap table with zero addition

The [diagonal](height.md) uses copied active totals. Here even that assumption can be removed. Suppose at every smaller price one can find a larger retained price satisfying [the loss embedding (9)](transfer.md), using (8) when slacks are needed. Fix the embedding for the entire domain. Define a record to comprise the initial and all updated rounded indices of [the chord test](../overlapping-columns/chords.md), for every label and selector, with its fixed tie rules. Allow a finite list of versions and include the version in the record. This leaves the weight matrix, phase and real final cut values free.

If $T$ such records suffice throughout $K_s$, then the smaller family has a common nonnegative table **with no addition** of width

```math
        O(TN^2\log(2N))+g_*,\qquad\space
        g_*=\begin{cases}0&\text{for plain loss preservation},\\[0pt]
         g_0&\text{with the slack corrections in (9)}.\end{cases}     \qquad (14)
```

Here plain preservation permits a fixed convex combination of words. With constant positive contrast and $s=\Theta(n)$, it follows that

```math
         O(TN^2\log(2N))+g_*\ \ge\ \Omega(N^3/\log^3(2N)).            \qquad (15)
```

In particular $T=\Omega(N/\log^4(2N))$ when $`g_*=o(N^3/\log^3(2N))`$. There is no phase regularity premise in (14).

## A linear test per record

Fix one realized record. Each rounded estimate $z$ is its integer index times $\eta$, with $\eta=1/(4096N)$. Thus the sorted orders, nearest clipped counts and the guessed opposite prefixes from the old list in every update are constants. In the larger price variables impose the box, balance, incident and sign requirements. Impose also

```math
 |z^0_u-b_u|\le2\eta,\qquad\space
 \left|z^{h+1}_u-b_u+\sum_{j\in M^h_u}(X_{uj}-1)\right|\le2\eta       \qquad (16)
```

for each selector (suppressed), vertex and round. Here $M^h_u$ is the opposite prefix specified by the old list and weights use either orientation. There are $2\lceil\log_2(2N)\rceil+3$ rounds. These are linear inequalities, two per estimate. Every larger point giving this record satisfies them.

For the final right order $\rho$ (positions from one) and left nearest counts $H_a$, put

```math
 d_a=\sum_{\rho(j)\le H_a}X_{aj}-b_a,\qquad\space
 e_j=\sum_{H_a\lt\rho(j)}X_{aj}-b_j .
```

Introduce $u_a\ge0$, $u_a\ge d_a$. For each length $l$ from zero through the right part size impose

```math
     \sum_{\rho(j)\le l}e_j+\sum_{H_a\lt l}d_a+\sum_{H_a=l}u_a\le0.   \qquad (17)
```

Repeat with left and right reversed. With $u_a=(d_a)_+$ this is the maximum of the cut violation $X(A,J)-b(A)-b(J)$ with $J$ the prefix, $A$ required to contain labels with $H_a\lt l$, exclude those with $H_a\gt l$, and free at equality. Indeed a forced label receives its first $H_a$ terms in $d_a$ and all later ones through $e_j$. Thus the original prices in the record satisfy these tests. There are only $O(N^2)$ final inequalities. The lengths of the fixed linear forms are free.

Conversely these relaxed checks guarantee nonnegative larger losses. The exact implication needed from [the contraction (29)–(31)](../dense-mixtures/contraction.md) at `663628d156324a360a8616f0441af114a80999f9` is that the error bound on **each** update suffices. In detail, take a maximizer $(A,J)$ of the violation at arbitrary putative totals passing the linear bounds. Let $Q_u$ be its opposite set for vertex $u$, $r_u$ its size and $g_u=b_u-X(u,Q_u)$. The sign is nonpositive inside and nonnegative outside. Simultaneous addition or removal of two sets on opposite parts gives (29), so some part has every outside gap at least $(1-\delta)/2$. Define

```math
 E_h=\sum_u\big(|z_u^h-r_u-g_u|-|g_u|/4\big)_+ .
```

The estimate (31) charges the raw estimate error additively, by the triangle inequality. If $m$ labels of $J$ are missing from the first $`|J|`$ opposite positions, writing $e^h_u$ for the summand above, the updated left error at $a$ is bounded by

```math
  2\eta+2\delta e^h_a+\left(2\delta m-(1/4-5\delta/2)|g_a|\right)_+ .
```

Indeed the symmetric difference from $J$ is at most $`2m+2e^h_a+5|g_a|/2`$. The last term requires $`|g_a|\lt m/4`$. Pair missing labels with intruders, whose old estimates are no larger. The sum of their absolute gaps is at most $4/3$ times their total old error. Applying (29) to the small-gap inside labels with the missing labels and separately to the small-gap outside labels with the intruders bounds $m$ times the number of such left labels by twice that sum of absolute gaps. This gives at most $`(16\delta/3)\sum_{j\ \mathrm{right}}e^h_j`$ for the misordering term. Repeat with the parts exchanged. Consequently

```math
 E_0\le N(\delta N+2\eta),\qquad E_{h+1}\le E_h/8+2N\eta.
```

The final error is below $1/16$. On the part with the outside gap, inside estimates are at most $r_u+1/16$ and outside ones at least $r_u+3(1-\delta)/8-1/16$. Thus the required side is a prefix. On the opposite part nearest counts are at most $r_u$ inside and at least $r_u$ outside. One of the two directions of (17) therefore bounds the actual maximum violation, even at ties. The penalty covers all other selector counts. No estimate needed to be obtained by an actual phase calculation in this soundness direction.

## Convexification without any added support

For each record homogenize that linear system with a nonnegative scale. At zero scale all its prices are zero by the box and incident bounds. Take the sum of these price variables over the $T$ systems as $v$, with scales summing to one. The system accepts every required larger point by putting all mass on one record. Every accepted $v$ has all larger word losses nonnegative by affinity. This step uses $O(TN^2\log(2N))$ inequalities, including the scales.

Take free variables for the smaller price $w$ with unit scale and impose all equations (9). Their finite span suffices. With no slack corrections **delete (8)** in this auxiliary proof. The equalities alone transfer nonnegativity for every word and the smaller prices still all have witnesses. With corrections include (8) once on the summed price for $g_0$ extra inequalities. Do not impose the smaller fractional feasibility constraints. The resulting polyhedron has a lift of every smaller tested price, and throughout it each smaller loss is an affine nonnegative function. Affine Farkas represents each as a nonnegative combination of the inequality slacks and one constant, modulo equations. Evaluating at one lift per price gives (14). Every word gets one fixed column. The constant row is absorbed in the first term.

Apply [the dense sign bound (20)](../dense-mixtures/contrast.md) with $`Q=\{0\}`$, confirmed in [the assigned review](../check-dense/review.md) at `4db23f33a857f0f106d51c23b520aa7f1006587b`. The smaller domain includes every prescribed whole-payment subset tuple and every independent sign matrix. The zero point is one optimizer everywhere and each column pattern count is one. If the resulting width exceeds $N^3$ there is nothing to prove, otherwise its logarithm contributes at most $O(\log(2N))$. This proves (15). Its use of numerical width is essential here.

## Consequence for the minimum

With (3) and one fixed version, if good minimizers existed throughout the smaller family, (6) would force their complete checked records to agree at each price. The sets of prices admitting each record at the minimum are closed by [the projection argument](height.md#forcing-simultaneous-changes-at-tied-prices). They are disjoint and finite in number. The full smaller price family is convex, hence connected. Only one record could occur. This contradicts (15) for plain preservation regardless of the cost of (8), and also for subcritical slack corrections. The conclusion still holds if one takes a fixed tolerance strictly below $M/2$ since even one changed bit forbids such a pair.

This obstruction is specific to a support forcing those recorded decisions. Without that premise, many records across the box could be compatible with a single cheap table. Counting them as physical factors would lose the quantifiers of the question.
