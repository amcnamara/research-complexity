# How large must a common set of conditional second moments be?

**MOMENT · [slack](../../../../../../OBLIGATIONS.md) · author candidate for a method obstruction.** A common lifted set which keeps all violating words and lets **each feasible state** successively condition $m$ specified bits can cost exponentially much, even if the designer gets arbitrary auxiliary variables, state changes, sharing and a small error. Only the **initial** representation is charged. For the exponential rate I use a stated external preprint on sparse matching. A separate established theorem already gives a stretched exponential rate. This concerns word moments, not conditioning a hidden mask law.

## Decision

For every sufficiently large $r$, take $`n=12r`$, $`k=3r`$ and $`s=\lfloor r/3\rfloor`$. There is one forbidden [grid input](../../../../MODEL.md) with nonnegative entries and PSD covariance. All its violating selections are inclusion-minimal. Fix **any** $m$ of its first $s$ data labels, where $`m\le s`$ tends to infinity. Consider a finite list of lifted sets of first and distinct second word moments. Each can be the affine image of a real affine slice of one or several positive semidefinite cones. Include scalar inequalities as blocks of order one. Linear equations and unrestricted auxiliary coordinates are allowed. Let $`p_j`$ be the total PSD order in component $j$.

Assume the following two conditions on the projections to these $m$ labels.

1. **Coverage.** For each violating word at least one component contains its evaluation moments to coordinate error at most $`1/(256m)`$. Different words may use different components.
2. **Extension.** For each point in each component the projected moments are within $`1/(256m)`$ per coordinate of the moments of **some probability law** on those $m$ bits. The law can depend arbitrarily on the point. A sufficient condition, proved below, uses successive approximate conditional branches and never requests such a law as input.

Then the following lower bounds hold, independently of the cost of the transitions.

| Premise | Lower bound on $`\sum_j(1+p_j)`$ |
|---|---|
| Established, [Lee, Raghavendra and Steurer](https://arxiv.org/pdf/1411.6317v1#page=17) | $`\exp(\Omega((m/\log m)^{2/13}))`$ |
| [Sparse shifted matching](#the-external-sparse-matching-premise), EXTERNAL-PREPRINT | $`\exp(\Omega(m))`$ |

More generally each component can have a **different** set of $m$ guaranteed coordinates among the $s$ named ones. In this case require coverage at a component on its own coordinates, for every full violating pattern. The bounds allow the components to be chosen **after** seeing the exact input, the encoding and the requested set. In particular a fixed order allowing all $s$ successive conditional steps already incurs these costs at $`m=s`$. For a genuinely shared representation, use one component if its **whole** projection meets the second condition. For a disjunction charge the distinct lifted sets. The number of possible paths through a smaller circuit is not a valid substitute for that charge.

The second hypothesis does real work. A test retaining each actual violation but unable to extend **every** surviving moment state is outside the claim. An early rejection by another rule is also outside. The grid separator itself need not represent the moment set of any word family. Thus this is a method obstruction and gives no lower bound for arbitrary redesign of the separator.

## A conditional branch sufficient for extension

A state has first moments $`h_i\in[0,1]`$ and pair moments $`z_{ij}`$ satisfying the Fréchet bounds $`\max(0,h_i+h_j-1)\le z_{ij}\le\min(h_i,h_j)`$. They refer to **word** bits here. Every square-positive Boolean state of base degree at least two has these bounds.

Starting at any point in a component, allow any finite tree of changes of state, equivalently any finite process obtained by expanding shared transitions in the proof. At each node use a distribution on successor states. We require just two estimates.

* For every moment coordinate, the current value differs from the mean at the next step by at most the specified step tolerance. Use a deterministic upper bound $E$ on the sum of step tolerances, with early terminal states held fixed.
* At the terminal state the expectation of $`\min(h_i,1-h_i)`$ is at most $B$ for each requested $i$.

If $`E+2B\le1/(256m)`$, extension holds. Indeed take each terminal bit to be its nearest Boolean value $`b_i`$ with a fixed tie rule. Then $`|h_i-b_i|=\min(h_i,1-h_i)`$ and $`|z_{ij}-b_i b_j|\le |h_i-b_i|+|h_j-b_j|`$ by the two Fréchet bounds. Average and telescope to the root. Only this proof expands the histories.

For example, querying a bit by the exact two outcome weights, preserving the conditional first two moments in the **mean** of its children, gives zero drift. This is the [convex reset](conditioning.md#a-common-test-for-a-proposed-reset) at `8583a812ad3bfce43489aa6e6434b71a9de77b76`. The queried bit becomes deterministic and remains so since a mean of numbers in $`[0,1]`$ at either endpoint forces that endpoint. Hence querying each of the $m$ bits once suffices, even in an adaptive order. With drift, if a bit is first pinned exactly except on paths of probability at most $`\beta`$, then $`B\le E+\beta`$ suffices by conditioning at the first pin and bounding the later expected distance from that endpoint. No independence between paths, coordinates or errors is needed. Exact sequential conditioning can therefore be substantially relaxed.

## The input and a large projection

Use [the second layer construction](layer.md#a-perturbation-retaining-covariance-and-local-minimality) at `0699625cb955a7fa55f1f9856599dc6629bf23a3` with $`s=\lfloor r/3\rfloor`$ in place of the smaller layer. The construction of the **second input** needs no primality, no line block and no square assumption on $r$. Take $`b=\lceil4\log_2 r\rceil`$ and $`e=2^{-b}`$. To check the change, $`d_0=2r(2s-1)/(2s^2-1)`$ and $`u=4r(r-1)/(2s^2-1)`$ now stay bounded. The covariance determinant is nonnegative for large $r$, the two contrast eigenvalues stay nonnegative, and the limiting filler coefficients and discriminants are unchanged. The loss when the anchor is on and no filler is selected is exactly

```math
                      e\,\frac{2(j-s)^2-1}{2s^2-1}
```

for $j$ data hits. For a positive filler count, the mixed coefficient still exceeds $`2e`$ and the two-filler coefficient exceeds $`2e`$. Thus the only negative selections are the anchor and **exactly** $s$ data labels. The earlier scaling uses $`O(\log r)`$ bits and is still protected by $`H_0`$ on the original body. At zero perturbation this layer ties in a genuine mixture. The negative loss can also be made exponentially small by increasing $b$ up to $k$. All arguments use decoded entries, including when the two fields cancel on a coordinate. The separate rectangle estimate for the smaller layer is not invoked here.

Pair each of the first $s$ data labels with a different data label outside those $s$. By taking one from each pair, all $`2^s`$ choices on the first members occur in the violating layer. Thus all $`2^m`$ patterns on the requested coordinates must be covered. Write $`C_l`$ for the convex hull of first and distinct second moments of the $l$-bit cube.

If the list has at least $`\exp(m/20)`$ members, both bounds follow. Otherwise some component covers at least $`2^s\exp(-m/20)`$ full patterns. At most $`2^{s-m}`$ of these agree on that component's chosen coordinates. It therefore covers a projected family $`\mathcal X`$ of at least $`2^m\exp(-m/20)`$ patterns. It realizes every bit pattern on some $`l\ge m/4`$ coordinates. Indeed the number of coordinate subsets shattered by $`\mathcal X`$ is at least $`|\mathcal X|`$. Induct on the last bit, counting the shattered subsets of the union of the two sections and the shattered subsets of their intersection with the last bit reattached. These sets of subsets are disjoint. The number of subsets of size below $`m/4`$ is at most $`2^m e^{-m/8}`$ by the independent fair-bit tail bound, or by the exponential moment argument of [the layer estimate](layer.md#what-is-counted) with increments bounded by $`1/2`$. This proves the assertion.

Project that one component to the shattered coordinates. Call the image $K$. It contains a point $`y_b`$ within $`\tau=1/(256m)`$ in each coordinate of each vertex $`v_b`$ of $`C_l`$, and is contained in $`C_l+[-\tau,\tau]^{l(l+1)/2}`$. Both statements allow arbitrary extensions of the bit patterns in the remaining coordinates. In the exact case $`K=C_l`$. The approximate case needs the next argument.

## Paying for exact numerical columns

Fix any family of Boolean quadratics $`q_i`$ nonnegative on $`\{0,1\}^l`$, identified with their affine forms $`c_i+a_i\cdot y`$ on the moments. Let $L$ bound all $`\|a_i\|_1`$. Then

```math
 \mathrm{rank}_{\rm psd}\big((q_i(v_b)+2L\tau)_{i,b}\big)
      \le p_j+2+2\binom{l+1}{2} .                                     \qquad (1)
```

Any larger common shift is allowed on the left. This avoids a robustness assumption about the imported rank theorem.

First $`q_i+L\tau`$ is nonnegative on $K$. Its value table at the selected $`y_b`$ has PSD rank at most $`p_j+1`$. To see this even with unbounded fibers, in each PSD block restrict to the span of the ranges of the feasible matrices. Averaging finitely many feasible points gives one positive definite on all remaining blocks. Impose the corresponding face equations. For each affine objective the infimum is finite and nonnegative. Standard finite-dimensional conic strong duality with this relative strictly feasible point gives its representation on the affine slice as the nonnegative infimum plus traces against PSD matrices. This uses dual attainment, with no assumption of primal attainment. The unconstrained coordinates cancel in the affine equations. Empty blocks need no factor. Evaluate at any one preimage per selected column.

Now let $`e_b=y_b-v_b`$. The missing correction $`L\tau-a_i\cdot e_b`$ is a sum of nonnegative products,

```math
  \tau(L-\|a_i\|_1)
  +\sum_h (a_{ih})_+(\tau-e_{bh})+\sum_h(-a_{ih})_+(\tau+e_{bh}) .
```

Absorb any extra uniform shift in the first product. Use diagonal factors for these products and add them by direct sum. This proves (1). No coefficient separation, bounded lifting variables or fixed preimages across different components are assumed.

## Established lower bound

Let $a$ be an odd integer growing like $`\kappa(l/\log l)^{2/13}`$ with a small positive absolute constant $`\kappa`$. Use every $a$-subset $S$ as a row and $`q_S=(\sum_{i\in S}x_i-a/2)^2-1/4`$. These quadratics are nonnegative on the cube by oddness. Their nonconstant coefficient norm is at most $`2a^2`$, so (1) gives the upper estimate there for the matrix with added shift $`1/8`$ eventually. Divide that table by $`a^2`$ to get $N$ with entries in $`[0,1]`$.

Apply [Lee, Raghavendra and Steurer, v1, Theorem 5.3](https://arxiv.org/pdf/1411.6317v1#page=31) to obtain a degree-$a$ pseudo-density $D$ of mean one with $`\|D\|_\infty\le a^{3/2}`$ annihilating the centered square. Hence $`\mathbb E_{S,x}D(x_S)N_{S,x}=-1/(8a^2)`$. Also $`\mathbb E N=(a/4-1/8)/a^2`$. Taking $`\epsilon=1/(16a^2)`$ in the contrapositive of [Theorem 3.1](https://arxiv.org/pdf/1411.6317v1#page=17), with degree and row width both $a$, gives

```math
 \mathrm{rank}_{\rm psd}(N)\gt
 \sqrt{\mathbb E N}\,
 \left(\frac{c\epsilon l}{a^3\|D\|_\infty\log l}\right)^{a/4}
 \left(\frac{\epsilon}{\|D\|_\infty}\right)^{3/2}.
```

Here $`l\gt2a`$. The base is at least an absolute positive constant times $`l/(a^{13/2}\log l)`$, exceeding two for sufficiently small $`\kappa`$. The other factors cost only a polynomial. This proves the first lower bound after the additive polynomial in (1).

## The external sparse matching premise

For the stronger result I use only this real matrix assertion. For all sufficiently large even $u$ there exists a simple graph on $u$ vertices of maximum degree three such that

```math
       \mathrm{rank}_{\rm psd}
        \big((|M\cap\delta(U)|-1/2)_{U,M}\big)\ge 2^{cu}/2             \qquad (2)
```

for an absolute $`c\gt0`$, with all odd vertex sets and perfect matchings. This is EXTERNAL-PREPRINT, Claude, *Perfect Matching Has No Small Semidefinite Program*, December 2026, Theorem 5.3(a) with Proposition 6.2, at `a9d52cd52f439085d5bcb306a8c318cd258878e9`. I checked the published [real matrix definitions](https://github.com/anthropics/crypto-notes/blob/a9d52cd52f439085d5bcb306a8c318cd258878e9/notes/000154-matching-no-small-sdp/lean/MatchingSDP/Definitions.lean#L40-L95), [statement](https://github.com/anthropics/crypto-notes/blob/a9d52cd52f439085d5bcb306a8c318cd258878e9/notes/000154-matching-no-small-sdp/lean/MatchingSDP/Statements.lean#L25-L38) and [theorem declaration](https://github.com/anthropics/crypto-notes/blob/a9d52cd52f439085d5bcb306a8c318cd258878e9/notes/000154-matching-no-small-sdp/lean/MatchingSDP/Matching.lean#L46-L56). I have not rebuilt the external proof. The [earlier sparse transfer](../../../../../../../algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-asymmetric/sparse.md) at `f75b06a52d06b1508cffcedcd2d57b3e86a0a377` provided the source and records the more general shift dependence. Only a fixed shift enters here.

Choose $u$ largest even at most $`2l/3`$, so the edge bits fit. For each odd $U$ use the following single quadratic on those bits,

```math
      q_U(x)=\sum_{e\in\delta(U)}x_e-1+
               \sum_v\left(1-\sum_{e\ni v}x_e\right)^2 .
```

On a perfect matching the last sum vanishes and the cut has odd positive size. Else at least one integral squared discrepancy is at least one. So $`q_U`$ is nonnegative on the **entire** Boolean cube. The nonconstant coefficient norm after reduction is at most $`|E|+9u\le 12m`$ since the degree is at most three. Thus $`2L\tau\lt1/2`$. Apply (1) with final shift $`1/2`$ and keep only the columns for matchings, setting unused bits to zero. This gives exactly the matrix of (2), proving the exponential bound. This is a transfer through a forced moment projection on one input. It does not assert any fixed positive shift in the optimized Hamming-rank test for the grid.

## Tightness of the scale and a remaining escape

For one specified set of $m$ bits there is a direct linear description of size $`O(2^m k^2)`$ for the two conditions alone. Use one nonnegative mass per assignment, summing to one. On each assignment take scaled first and pair moments with the stated Fréchet bounds, pin those $m$ bits and impose the scaled negative sign with grid gap. Output their sums. The pins give exact joint moments on the requested coordinates and every violating word lifts to its assignment. Conditioning a requested bit amounts to retaining the corresponding assignments and renormalizing. These are actual conditionals in the requested coordinates. The other moments are only constrained by the listed inequalities. Extra requirements on them could cost more. Generating all these rational inequalities by clearing the grid denominators takes $`2^m\mathrm{poly}(N)`$ bit operations on nonzero nonnegative arrays.

This comparison prices the root of the conditional proof. It does **not** by itself give a separator at that price. In particular an array whose sign test is easy by another argument can still have this expensive moment projection. A possible escape is to prove progress using a proper subset of the states or to give different transitions without preserving their conditional pair means. Another is to certify coverage on all genuine inputs while retaining only the individual violating evaluations needed for soundness on other inputs, without supplying extendibility of other feasible states there.

## Consequence for choosing inequalities at exact endpoints

Suppose a rule starts with bounded Boolean second moments and, at each new level, localizes **every** valid quadratic inequality on the preceding closed convex family against each coordinate literal, using the same preceding family for both outcomes. For a positive-probability outcome, division by that probability places the conditional first and second moments inside the preceding projection by separation. Use its closed convex hull if only that is represented. The zero-probability case has no weight. An original violating evaluation survives by induction. Reading the levels in reverse gives the exact branch criterion whenever the projected states have the required extensions to the level at which the inequalities were imposed. With complete finite Boolean moment slices the projections are compact and this issue disappears. Thus the lower bound applies to a lifted description of the final surviving set after $m$ such rounds. It also applies if a selected subset of the inequalities already forces the same containment. Merely localizing **some** valid inequalities at tight endpoints need not imply the containment.

More quantitatively, if each positive conditional vector satisfies every lower support bound of the preceding compact convex projection up to $`\epsilon`$ times the coefficient one-norm, it lies within $`\epsilon`$ coordinatewise of that projection. This follows by separating from the Minkowski sum with the $`\epsilon`$-box. Replacing the conditional state by such a nearby one costs at most $`\epsilon`$ drift per step. A queried bit is now within $`\epsilon`$ of its prescribed endpoint at the step of the query. After $m$ assigned steps, $`E\le m\epsilon`$ and $`B\le m\epsilon`$ by telescoping the expected distances to the pinned endpoints. Taking $`\epsilon\le1/(768m^2)`$ is enough. The lower estimate is therefore insensitive to the much finer precision available for the exact grid signs.

This consequence and the [margin obstruction](stability.md) concern different hypotheses. The latter lets the selection of inequalities be incomplete but requires reserve on the current slice. Here they can be arbitrarily tight but must force extension. Neither proof disposes of **selective, tight** tests that keep only particular conditional statistics.

## Verification and priority

[Exact controls](resets.py) together with [the layer functions](layer.py) check 2,268 loss probes for linear-size layers, the shattering count on 65,808 families through four bits, 16,896 quadratic signs, 216 two-sided column corrections, 546 interpolation coefficients and 2,178 Fréchet endpoints. The tested graphs are small controls. No rank conclusion is taken from them. Run `python3 -B resets.py` in this directory. [Projection.lean](Projection.lean) checks the rounding inequality, scalar product correction and full finite sum identity, the penalty alternative and the middle-square shift arithmetic. The [Lean replay command](stability.md#verification-and-comparison) with `Projection.lean` gives five `#print axioms` reports with only `propext`, `Classical.choice` and `Quot.sound`. The transfer, compactness, parameter selection, coverage and imported rank statements remain outside that check.

The exact containment argument uses classical shattering and the standard identification of the correlation polytope with the hull of second moments. For the conic step compare [Boyd and Vandenberghe, Section 5.9](https://web.stanford.edu/~boyd/cvxbook/bv_cvxbook.pdf#page=280). For the rank theorem I used [Lee, Raghavendra and Steurer, 24 November 2014, v1](https://arxiv.org/abs/1411.6317v1), [STOC edition](https://doi.org/10.1145/2746539.2746599), in the quantitative pseudo-density form. The argument avoids assuming exact coverage of the cube after perturbation. The [sprint source](../../../../SOURCES.md#oa113-and-oa126--matching-23-september-and-5-october-2026) and [its original theorem](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Exponential-PSD-rank-of-positively-shifted-matching-matrices-October-5-2026/build/source/sections/introduction.tex#L10-L40) concern complete graphs. Directly representing all their edge bits would only fit order $`\sqrt m`$ vertices. The sparse source changes this to linear order. Compare the [different shift problem](../cc-adversary/matching.md) at `530a1c85dd801d956ade1df61bfd36576cf40015`. Here the available shift comes from the specified approximation to **moments**, with no comparison of it to a choice of Hamming shift.

The local semantic, project and [dated academic searches](stability.md#verification-and-comparison) covered correlation polytope lifts, shifted matching rank, shattering and semidefinite relaxations. I checked reference and citation summaries for the Lee–Raghavendra–Steurer arXiv ID and DOI. The local S2 reference list was empty. The sparse source did not surface by exact academic title, so I used the published project link and external declarations. No complete later-edition audit, independent verdict or claim of priority.
