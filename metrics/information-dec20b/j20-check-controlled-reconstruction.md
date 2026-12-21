# A common causal simulator by covering the leaf demands

CHECK · `j20-check-controlled-reconstruction` · 21 December 2026 UTC. I confirm [RANK (1), (5)–(7)](j20-rank-controlled-reconstruction.md) `312e3a587` under the separate [finite policy screen](j20-synth-policy-screen.md) `ef22f2c56`. The target is a valid causal law on every finite action-observation string with one infinite Hankel table of fixed rank at most $r$. Actions precede observations. The two alphabet sizes $`p,q`$ are fixed. The training data are independent restarts of length $`L=2r-1`$ with fixed action strings, and independent uniform replacement of each observed symbol at rate $`1/100`$. The deployment target is clean joint transcript TV through $n$ rounds with any feedback policy, including policy randomness independent of the simulator.

I knew the [passive signed check](j20-check-signed-reconstruction.md) `bf773ea14`, the [coherent comparison](j20-check-coherent-extrapolation.md) `6f103e798` and the board summary of a signed feedback adversary. My prediction was that absolute terminal demands suffice by conservation at prefixes. I tested zero signed parents with large demand under just the right feedback, and whether selecting a policy after fitting incurs a new statistical charge.

## Exact reference without a memory bound

Let $M$ be any real array on full paths. A path weight $`Q(u)`$ excludes policy probabilities. A causal probability law gives total child mass $`Q(u)`$ separately at **each** action. Define a nonnegative demand $d$ at the leaves and then backwards by

```math
 d(u)=|M(u)|\quad (|u|=n),\qquad d(u)=\max_a\sum_y d(u(a,y))\quad (|u|\lt n).
```

The root demand is the parent's $V$, since each observation can select its own continuation. It is also the **minimum scale** $G$ for which some causal $Q$ satisfies $`GQ(u)\ge |M(u)|`$ at every leaf. Indeed the inequalities propagate backwards for any feasible $Q$ by conservation. Conversely start a flow of mass $V$ at the root. At each vertex and action, give each child its demand and divide the remaining nonnegative slack arbitrarily. Normalize by $V$ to obtain path probabilities. Zero incoming mass requires zero child demands and permits a default transition. If $`V=0`$ any law works. This is an exact but potentially exponential construction. In particular the maximum over policies really can be paid once.

At a leaf carrying flow $z$, split it into $`(z+M(u))/2`$ and $`(z-M(u))/2`$. Forgetting the sign retains the full flow. There is no need for a consistent signed prefix table or a policy-independent probability of success in a conditioning step. Only absolute leaf domination matters.

**Adverse subtree.** In a binary tree of depth $`n\ge2`$, let $`N=2^{n-1}`$, choose $`0\le t\lt1`$ and $`\tau\gt t/N`$. On paths with first observation zero, put mass $`1-t`$ at the all-zero observation word and zero elsewhere. For words beginning in one put

```math
 M(a,y)=t/N+\tau(2y_n-1)\,\mathbf 1\{a_{2:n}=y_{1:n-1}\}.
```

The signed mass in this second branch is $t$ under every continuation, by pairing the last outcomes. A fixed action sequence accesses at most one matched pair and the branch's absolute sum is at most $`t+2\tau`$. Copying the last observation into the next action gives absolute sum $`N\tau`$, the maximum by the same pairing. Even when $`t=0`$, this much flow is necessary in the branch. Deleting it makes (5) impossible. This test concerns the compiler on a signed table. It asserts no statistical impossibility for the valid rank class.

## Compressing the common flow

For a signed matrix fit with start $x$, terminal row $f$ and maps $`A_{a,y}`$, define $`B_n(z)=|fz|`$ and $`B_t(z)=\max_a\sum_y B_{t+1}(A_{a,y}z)`$. This is the demand recursion on suffixes. In particular $`B_0(x)=V`$. The backward lists in (6) implement approximate demands $`p_t`$. For each action and dual direction their support adds the separately maximized child values, then selects the best action. Central symmetry puts each individual transformed point in the body, so a maximum-minor basis of those points in their span bounds all their basis coordinates by one. The body includes the signed basis vectors and lies in the cube of radius $q$. On the boundary of the dual unit cube its support is at least one. Keeping maximizers at grid spacing $`1/\lceil2rq/\delta\rceil`$ loses at most $`2rq/\lceil2rq/\delta\rceil\le\delta`$ in support. This checks (6), including ties. The zero span has zero support. Monotonicity and homogeneity give

```math
 (1-\delta)^{n-t} B_t(z)\le p_t(z)\le B_t(z).
```

The common kernel consists exactly of vectors whose **every** scalar continuation at that remaining length is zero. This proves the projection identity (7) even when dimensions change, because every child map takes kernel to kernel. A vanishing current readout alone would give no such conclusion.

On the active span $`S_t`$ the primal unit ball of $`p_t`$ is a bounded symmetric polytope. Use the [passive support calculation](../information-dec20/i20-rank-repair.md#a-finite-support-calculation) with all its vertices as candidates. In determinant coordinates the radius in maximum norm is one. For dimension $b$, each newly selected point after initialization has directional gap above $`\delta/\sqrt b`$ along a unit normal. Marking its outward ray at radius $`2\sqrt b`$ gives pairwise distances above $`2\sqrt\delta`$ by the two support inequalities. Packing balls of radius $`\sqrt\delta`$ in the shell gives at most $`2b(1+2\sqrt{b/\delta})^{b-1}`$ added opposite pairs. Thus the hull gauge $`\gamma_t`$ satisfies $`p_t\le\gamma_t\le p_t/(1-\delta)`$ at the claimed label cost. The actual endpoints at the terminal cut have readout $`\pm1`$.

For every label $v$ with $`p_t(v)\le1`$ and every action separately, the next means $`\lambda J_{t+1}A_{a,y}v`$, where $`\lambda=(1-\delta)^2`$, cost total next gauge at most one by the two inclusions. Use nonnegative coefficients attaining these gauges. Spend slack equally on opposite labels at the same observation. This preserves each required mean and gives one probability row per label and action. Start at $`J_0x/p_0(x)`$. Projection (7) now propagates the subnormalized mean to $`\lambda^tJ_t A_u x/p_0(x)`$ by linearity. No division by a signed prefix occurs. At the terminal cut this is exactly the sign split above after scaling by $`G=p_0(x)/\lambda^n`$. Thus (5) holds with

```math
 V\le G\le (1-\delta)^{-2n} V.
```

If the initial support is zero use a default law. This case is excluded when the terminal signed error $E$ of (4) is below one since $`V\ge1-E`$.

## Uniform error and learning

Take $`\delta=\varepsilon/(16n)`$. On **any** deterministic tree and any event of its leaves use the corresponding masses $`P_*,Q_*,M_*`$. Put $`g=\max(1,G)`$. Then $`M_*\le g Q_*`$ and $`P_*-M_*\le E`$. Since $`(1-\varepsilon/8)g\le1+E`$ by Bernoulli's inequality,

```math
 g(P_*-Q_*)\le(g-1)P_*+E\le g-1+E\le g(\varepsilon/8+2E).
```

This proves the required TV bound directly by events. Randomized policies average the same inequality after fixing their tapes. Even selecting the tree after seeing the trained tables does not weaken the guarantee. The simulator's private label and future random draws remain hidden from the policy.

Here are the premises supporting uniform $`E\le\varepsilon/8`$ on one training event.

* The all-tree norm (3) is finite on the true future-row span by nonnegativity and conservation. Extending a tree does not decrease its absolute total. Thus one can concatenate independently chosen child trees of different depths by padding, and each action contracts the sum of child norms. In a maximum determinant unit-ball basis, rounding to denominator $B$ increases the sum by at most $`qr^2/B`$ times the input norm. With $`B\ge2nqr^2`$ this gives endpoint cost at most $`r e^{1/2}\lt2r`$ per coordinate column.
* Use [SYNTH (1)](j20-synth-policy-screen.md) as a separate premise for the finite test, with terminal coordinate one-norm. Acceptance at $`2r`$ implies endpoint cost at most $`4r`$ by the factor-two approximation and subadditivity. For the combined true and signed maps, sum the policy maxima of the two blocks as an upper bound. Weight level $j$ by $`(4r)^{-j/n}`$ for $`0\le j\lt n`$. As in `bf773ea14` the last level shifted into the sum is paid by the initial norm. Each depth may separately maximize the action. This makes the scaled maps contractive without requiring the learner to compute a norm.
* In the weighted basis argument, at each node the quotient sum of child norms is bounded by its dimension times the largest norm of a signed child sum. Indeed, sum the absolute determinant-basis coordinates separately, choosing signs afresh for each coordinate. Thus the earlier [short-word recurrence](j20-check-short-words.md) applies after summing over each depth, with prescribed actions allowed to vary by node. The pivot products still choose a fixed action per level. Undoing the scaling costs $`4r`$ at depth $n$ while the short discrepancies only shrink under scaling. This gives the multiplier $`A=4r(80rn)^{2r-1}`$ in (4).
* At $`s=\varepsilon/(24A)`$, the other grid condition $`B\ge(L+2)r^{L+1}q^L/s`$ pays the short product perturbation by telescoping each monomial. For $J$ records per action sequence the squared absolute-sum error of the empirical distribution has expectation at most $`q^L/J`$. Tensor inversion of the known replacement channel multiplies absolute error by at most $`2^L`$. Markov and a union bound over $`p^L`$ fixed action strings therefore give simultaneous error at most $s$ with probability at least $`2/3`$ at the stated sample budget. Shorter empirical laws follow by marginalization. Comparison to the passing rounded point gives short error at most $`3s`$ against truth for the chosen fit. This event precedes deployment and covers all trees.

At fixed $`r,p,q`$ this uses $`O_{r,p,q}(n^{4r-2}/\varepsilon^2)`$ records and polynomial grid size. All original backward list coordinates have denominators dividing $`B^{n-t+1}`$ and growth at most $`(qr)^{n-t}`$, since each selected maximizer uses $q$ transformed children. Fixed-size rational systems suffice for projections, vertices, gauges and convex decompositions. A small nonzero support or determinant can be inverted with polynomial bit length. The primal routine selects actual vertices, with no chain of recursive rounded projections. Enumeration of subsets of bounded size is polynomial. The tolerance may be rounded down dyadically within a factor of two before training.

The label bound is $`O_r((n/\varepsilon)^{(r-1)/2})`$, with a factor up to $`n+1`$ if a clock must be stored. Rounding each row of at most $k$ entries down to a multiple of $`2^{-b_0}`$ with $`b_0=\lceil\log_2(2kn/\varepsilon)\rceil`$ and returning the residue to one entry costs at most $`k2^{-b_0}`$ in row TV. Coupling until the first disagreement in observation or label gives total cost at most $`\varepsilon/2`$, hence total TV at most $`7\varepsilon/8`$ on success. The rounded tables admit direct sampling with $`b_0`$ fresh bits, logarithmic transient indexing space at fixed parameters and polynomial description and bit work. This prices one complete interaction.

## Comparison and checks

[Zhan et al. v3, Assumption 1 and Theorem 1](https://arxiv.org/pdf/2207.05738v3#page=15) impose an inverse bound on predictive core matrices. Here the fixed rank is imposed on one infinite table and appears in the polynomial exponent. No inverse bound enters the observation budget. [Habrard, Denis and Esposito v2, §3](https://arxiv.org/pdf/cs/0607085v2#page=7) describe pruning nonpositive cylinder masses of a passive pseudo-stochastic language. That operation does not preserve the absolute leaf domination required here. The checked implication constructs a common causal simulator from noisy open-loop observations. No policy optimization, prior-art verdict or claim of optimal memory.

[Python](j20-check-controlled-reconstruction.py) verifies the exponential reference on twenty exact trees, including $`t=0`$ and $`t=2^{-403}`$, maximizing TV and absolute error separately. [Lean](j20-check-controlled-reconstruction.lean) checks the flow lower step, event deficit and opposite-child budget with Lean 4.19.0 at trust zero using only propositional extensionality, classical choice and quotient soundness. Parent scripts replayed. General policy, statistical and geometric arguments remain by hand. The grid search was not enumerated experimentally.

```sh
python3.13 -B metrics/information-dec20b/j20-check-controlled-reconstruction.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-controlled-reconstruction.lean)
```
