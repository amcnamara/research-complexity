# Clipped mass, unequal labels and an exact threshold failure

CHECK · `j20-check-clipped` · 20 December 2026 · start `a6b1cfbcf`

**Confirmed** the [coordinator test](j20-representation-test.md) at `55bee6c0e`, (1), its count criteria and matched continuum. The comparison allows a common component to serve several levels. The slack is essential for general compact families even with all point masses available. For the matched example even the limiting clipped value can take every value in the unit interval with the same observation tables.

Prior exposure was to the title and ticket, [level access](j20-check-representation.md), [matched tables](j20-check-matched.md) and [clipped private trees](../information-dec20/i20-check-side-seed.md). I froze zero masses, unequal weights, shrinking slack and identifiability. I use separation by total deficit, deterministic approximation in a weighted norm, and a family where one coordinate's mass deficit per unchosen atom is small but decisive.

## A finite comparison

Fix an exact finite target $P$ and nonempty compact component family $C$. Charge the number of components, allowing arbitrary weights, and use whole-word overlap $`O(P,Q)=\sum_x\min(P_x,Q_x)`$. Denote the maximum with at most $k$ labels by $`O_k`$. For $`B\ge1`$ let $`r_q(x)=\min(q_x,BP_x)`$. The parent's test value is

```math
V(B)=1-\max_{0\le a\le1}\left\{a\cdot P-\max_{q\in C}a\cdot r_q\right\}.
```

Consider the compact convex hull $D$ of clipped vectors. For $`t\ge0`$ let $`U_t`$ be all real vectors $u$ with $`\sum_x(P_x-u_x)_+\le t`$. If $D$ misses $`U_t`$, strict separation gives a direction $a$ with $`\sup_D a\cdot r\lt\inf_{U_t}a\cdot u`$. The latter set is upward closed so $a$ is nonnegative. Normalize its maximum coordinate to one. Spending the entire deficit on that coordinate shows the infimum is $`a\cdot P-t`$. This proves that the test deficit exceeds every infeasible $t$. Conversely, intersection bounds every test deficit by $t$. Thus

```math
V(B)=\max_{r\in D}O(P,r).
```

An attaining $r$ is a finite convex combination of clipped vectors. Zeros of $P$ force all of them to vanish there.

### Construct a list from a decomposition

On the positive target support use $`\|v\|^2=\sum_x v_x^2/P_x`$. Every clipped vector has squared norm at most $B$ since its mass is at most one. Starting at zero, add a vector $`r_q-r`$ at each step to minimize the next squared norm among the members of the given decomposition. Under the decomposition weights the average increment is zero and its mean squared norm is at most $B$. Hence the minimum squared norm after a step is at most the previous squared norm plus $B$. After $k$ steps the list mean differs from $r$ in this norm by at most $`\sqrt{B/k}`$. Cauchy bounds its absolute sum error by the same quantity. Using the equally weighted **unclipped** list can only increase overlap. Thus $`O_k\ge V(B)-\sqrt{B/k}`$.

This is existential without the optimal decomposition and exact entries. Compare [Liu, Cuff and Verdú v2, Theorem 24](https://arxiv.org/pdf/1511.07829v2#page=9), a random codebook bound for excess information relative to the induced output law. Here the approximation is to a clipped subprobability, with a separately prescribed reference $P$.

### Unequal weights

For a component of weight $w$ at a coordinate with target mass $p$ and component mass $x$,

```math
\min(p,wx)\le w\min(x,Bp)+wx(1-Bw)_+.
```

For $`x\gt Bp`$ and $`Bw\lt1`$, the difference of the right side from the left is $`(1-Bw)(wx-p)`$ if $`wx\ge p`$, and $`Bw(p-wx)`$ otherwise. The remaining cases follow directly. In a mixture the joint overlap on a coordinate is bounded by $p$ and by the sum of the separate minima. Apply the inequality, taking the minimum with $p$ before charging the errors, and sum. For weights $`w_i`$ this gives

```math
O\left(P,\sum_i w_i q_i\right)\le V(B)+\sum_i w_i(1-Bw_i)_+\le V(B)+\frac{k}{4B}.
```

The final step is the scalar square bound. For $`B\gt1`$ the charge is also at most $`H(w)/\log B`$, since it comes only from weights below $`1/B`$. This entropy concerns the chosen label. It is distinct from the entropy of a prescribed collective statistic. Equal weights cost zero in the correction at $`B=k`$. For unequal weights even two point masses can require the correction. Take $`P=(3/4,1/4)`$ and the two coordinate atoms as $C$. At $`B=k=2`$ the clipped vectors are $`(1,0),(0,1/2)`$, giving $`V(2)=7/8`$ by optimizing their segment. Exact overlap one is possible and the charge is $`1/8`$.

After freezing the derivation and exact controls I saw [the supervisor calculation](j20-supervisor-clipping.md) at `4e3d17607`. It independently gives this weight bound via proportional shares and the same two-atom control up to permutation. Its separate binomial refinement is outside this check.

## Thresholds and their quantifiers

The two bounds imply (1), including the stated choices $`B=k/\eta`$ and $`k=\lceil B/\eta^2\rceil`$. With $`\eta=1/n`$, polynomial growth or subexponential growth survives these changes. Monotonicity in $B$ absorbs constants into a fixed polynomial exponent. For subexponential budgets the existence of a sequence with vanishing TV is also equivalent to such fits with label entropy $`o(n)`$. One direction uses $`H(w)\le\log k`$. For the other take $`\log B_n=\sqrt{n(1+H(w))}`$ in the entropy bound and apply list approximation.

For each fixed positive overlap, exponential necessity means an eventual lower bound with an exponent allowed to depend on that overlap. Failure at one overlap selects an unbounded subsequence of sizes with normalized log count tending to zero. Use $`B_n=nk_n`$ there and one elsewhere. Conversely, if some subexponential sequence has clipped value bounded below on a subsequence, take constant slack below half that bound to contradict exponential necessity. Thresholding an optimal test at one half yields a set losing at most $`2V(B)`$ target mass with each clipped respondent contributing at most $`2V(B)`$ on it. An indicator proves the converse. This is a separate set choice for each budget sequence.

## A discontinuity even with point masses

Set $`N=2^n`$. The target is half uniform on a set $A$ of size $N$ and half uniform on a disjoint set $D$ of size $`N^2`$, with a dummy point $o$ of mass zero. Allow every point mass and the following $N$ laws,

```math
q_i=\tfrac12\delta_o+\tfrac12\left((1-1/N)U_A+\delta_i/N\right),\qquad i\in A .
```

At $`B=2`$ each survives clipping everywhere on $A$. Their mean clipped vector is $`U_A/2`$, so $`V(2)\ge1/2`$. Each $`q_i`$ alone overlaps by $`1/2-(N-1)/(2N^2)`$. For any $k$ labels, at least $`N-k`$ points of $A$ receive no singled-out mass. At each such point the deficit is at least $`1/(2N^2)`$. At most $k$ points of $D$ can be hit. Hence

```math
O_k\le\frac12-\frac{N-2k}{2N^2}.
```

Exact half overlap needs at least $`N/2`$ labels and $N$ suffice. Even a loss allowance $`1/(4N)`$ still needs at least $`N/4`$, while $`1/(2N)`$ permits one. This refutes a slack-free implication for the general finite comparison. It does not establish this discontinuity for the pairwise family.

## Sharing and observable information

In the level identity the factor $`Bp_t/q_t`$ may be below one. This is just a pointwise minimum, so the identity needs no assumption that this is an admissible budget for a new call to the comparison. If either mass vanishes the contribution is zero. The **same** component must supply every positive level. An invariant finite group permits averaging the minimizing test by convexity without averaging the responding component. On a transitive support a constant test gives a linear objective with slope equal to the largest total clipped mass minus one, hence the choice one is optimal.

For [the matched construction](j20-check-matched.md) at `e798c0977` over `44671df52`, take the positive easy and hard laws $`E_n,H_n`$ on the stated subsequence and $`P_\theta=(1-\theta)E_n+\theta H_n`$. All count and individual triple tables agree by linearity. At every subexponential label budget permitting vanishing TV on the easy law, overlap against $`P_\theta`$ tends to $`1-\theta`$. Indeed the easy approximation loses at most its own error plus $`\theta`$ TV. Every mixture $Q$ has overlap at most $`1-\theta+O(H_n,Q)`$ by splitting the target, and the hard term vanishes uniformly at these budgets.

In fact for **every** diverging subexponential $`B_n`$,

```math
V_{P_\theta}(B_n)\longrightarrow 1-\theta .
```

Use $`k=\lceil n^2B_n\rceil`$ for the upper bound on the test value and $`k=\lfloor\sqrt{B_n}\rfloor`$ for its lower bound. Each count diverges and is subexponential. The easy law has bounded count for each fixed positive tolerance, so either count suffices for vanishing error by diagonal choice. The clipped limit itself is therefore unidentified by these exact tables in the enlarged positive family. Intermediate laws need not be quartic. This says nothing about drawing all triples from the same word, nor about computing the response from a short description.

[Exact Python](j20-check-clipped.py) checks 3780 mixture losses, 900 greedy lists of length ten and four discontinuity sizes. [Lean](j20-check-clipped.lean) checks the label charge, quadratic bound and threshold implication at trust zero with standard axioms. Separation, existence and the asymptotic arguments are hand proofs. No efficient evaluation, general residual criterion or priority claim follows.
