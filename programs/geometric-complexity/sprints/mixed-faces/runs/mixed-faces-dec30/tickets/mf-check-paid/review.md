# Added inequalities for the retained block lift

**Confirmed for the pinned augmentation problem.** With the old inequalities retained, the minimum added count at fixed norm allowance and fixed positive coverage is $`\Theta(D^{3/2})`$ as $`k\to\infty`$. The same lower bound holds for the stated relaxation to signed functions on support rectangles. The proposed $`8pd`$ construction gives actual nonnegative multipliers with the stated radius, ties, stability and mean payment. A separate check below reduces this sufficient count to $`6pd`$ by leaving one cell per bit pair entirely on the old tables.

I reviewed [Paid cells, sections 1–4](https://github.com/amcnamara/research-complexity/blob/00e4f45e80b0b3a2ce6fb05445173586aa57780b/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-191502-paid-cells.md) at `00e4f45e80b0b3a2ce6fb05445173586aa57780b` for `mf-payment` under `slack`. The verdict is confined to that historical claim. The earlier checks of the two banks, stability and available slots exposed me to the brief, announced order, model, block lift, indicators, support estimate and related search and commit excerpts. I recorded that exposure and the adverse tests before opening this proof. My tests try to change the old slacks through the section, maximize the relaxed rectangle contribution, and invalidate the prices on inconsistent tables or at box corners.

## What is fixed

Use $`p=m`$, $`d=m^2`$, $`n=3m`$, $`D=n(n+1)/2`$, $`k\mid m`$ and $`7\le k\lt\lfloor m/2\rfloor`$. Keep the displayed singles, distinct selector pairs, selector-bank entries and left-right entries. Products in the formulas denote displayed coordinates. For a test, each label independently chooses a uniform side and a uniform word $`q_j`$. Write $`J_X,J_Y`$ for the two sets of labels and $`B_j`$ for the side. Use

```math
\begin{aligned}
 S &=1-\sum_j s_j+2\sum_{j\lt l}s_js_l,\\[0pt]
 L &= S+\sum_{j,a}\big(q_{ja}s_j+(1-2q_{ja})s_j(B_j)_a\big),\\[0pt]
 A_{ab}&=X_aY_b-\sum_{j\in J_X}q_{ja}s_jY_b-\sum_{j\in J_Y}q_{jb}s_jX_a .
\end{aligned}
```

The old lift scales the two pieces by nonnegative weights summing to one and adds their displays. The guard uses cube bounds, the square at least one and selector-bank entries at most their selector before scaling. The second piece mixes one-selector branches with zero distinct selector pairs. Its only inequalities besides the mixing weights are table nonnegativities. Each label has a joint table of total mass equal to its weight for each pair of left and right blocks of $k$ bits. Copies of a block marginal agree. Sum singles and mixed moments across labels and use the corresponding label singles as selector-bank entries.

The same projected body $K$ must be obtained through a feasible affine map to the old two-piece lift. Count only the $h$ additional real inequalities. Equations are free and fibers may be unbounded. Fix one preimage of every binary $`(e_j,x,y)`$ before any draws. A test uses one family of affine multipliers, nonnegative throughout an open box about zero, for the identity $`L+\langle\theta,A\rangle=\sum_i(w_i+\langle\theta,v_i\rangle)F_i`$ on the whole lift throughout that box. At successful labels the sum of products of Euclidean slope norms and slack root mean squares must be at most $`\gamma d`$, under independent uniform words. Assume $`1\le\gamma\le 2^k/(16k)`$.

## Can the section make a retained row useful?

Write $`\lambda`$ for guard weight. The homogenized guard has $`S_{\rm g}\ge\lambda`$ and each mismatch is a nonnegative selector-bank entry or its gap to the selector. On the other piece the square vanishes and loss is the sum of mismatch masses. Each binary atom wins some test. Evaluating that test forces $`\lambda=0`$ at every preimage and the guard cube then vanishes. Nonnegative table totals are zero outside label $j$ and one there. Consistency of the block marginals and the displayed binary singles make every bit deterministic in every relevant table. A different pattern pair differs at some bit and its entry is bounded above by the zero marginal for that bit value.

Thus a feasible pullback gives exactly the same old slacks at all these atoms. At a fixed label an old slack is constant or the indicator of a particular pair of block patterns. Positive constants are unavailable because every label has winners. Zero slacks allow only the zero replacement.

Let $`Z_{ab}=(2x_a-1)(2y_b-1)`$. Since the multiplier box is two-sided, $`v_i\ne0`$ implies $`w_i\gt0`$. At zero perturbation every such row vanishes on every lifted winner by nonnegativity. At an atom the slope on the left is $`(x_a-q_{ja})y_b`$ or $`x_a(y_b-q_{jb})`$. Taking moments with $Z$ kills the constant and single-bit terms and gives $`I_d/4`$. Consequently the relaxed requirement follows by using the actual slacks. In the rest of the lower proof let $`f_i,v_i`$ depend on the test and label. Use only rows vanishing at **all** chosen winning atoms. At each successful label, with $`u_i=\mathbb E[f_i Z]`$, require

```math
 \sum_i v_i u_i^\top=I_d/4,\qquad
 \sum_i\|v_i\|_2\|f_i\|_{L^2}\le\gamma d .
```

Each $`f_i`$ may be any real function supported inside the rectangle formed from the two projections of the actual slack support there.

**Exact old rectangle bound.** Let $R$ fix one pattern on each side. Its probability is $`4^{-k}`$. On $R$ each mixed sign is, up to sign, a character on the remaining independent bits. The constant occurs $`k^2`$ times, each surviving single occurs $k$ times and each surviving pair occurs once. The distinct characters multiplied by $`2^k 1_R`$ are orthonormal on the original cube. Each moment is a coefficient against this family times $`\pm2^{-k}`$. Bessel's inequality with the maximum multiplicity gives

```math
 \|\mathbb E[f Z]\|_2^2 \le k^2 4^{-k} \|f\|_{L^2}^2 .
```

A constant on $R$ and zero off it gives equality. Even the worst such replacement costs at most $`1/(16\gamma)`$ in moment norm per unit function norm.

## Count only new rows

For a new row let $`t_{ij}`$ be the sum of its two projection probabilities at label $j$. These numbers are fixed across tests. Put $`\ell=\ln(2e\gamma)`$ and $`\tau=1/(1024\gamma\ell)`$.

For clarity, the [earlier stability check](https://github.com/amcnamara/research-complexity/blob/4f83bc76d208561bae3ea59f1db0a410f50e2e95/programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-check-stability/review.md) supplies dimension-free local estimates. We do not need its large-size global theorem. Here is a direct check of the constants. For a unit linear combination $T$ of independent signs, the product bound $`\cosh z\le e^{z^2/2}`$ gives $`\Pr(T^2\ge s)\le 2e^{-s/2}`$ by exponential Markov. For any event of probability $`\alpha`$, integrating the minimum of this bound and $`\alpha`$ gives at most $`2\alpha\ln(2e/\alpha)`$ for the restricted second moment, zero at zero. This bounds the top eigenvalue. On a rectangle the two unnormalized second-moment matrices tensor together by independence. Cauchy–Schwarz in an arbitrary unit mixed direction, then arithmetic-geometric mean and concavity, give

```math
 \|u_i\|_2 \le t_{ij}\ln(4e/t_{ij})\|f_i\|_{L^2}.
```

Use the continuous value zero for an empty support. The multiplier is increasing up to two. For $`t_{ij}\le\tau`$ it is at most $`1/(64\gamma)`$ since $`\ln(4e/\tau)=\ell+\ln(2048)+\ln\ell\le10\ell`$.

At a successful label take $H$ to be the used **new** rows with $`t_{ij}\gt\tau`$ and nonzero rank-one term. Project the input onto the orthogonal complement of their moment vectors $`u_i`$. For its projector $P$, tracing the identity after right multiplication by $P$ gives

```math
 \frac{d-|H|}{4}\le\frac{\mathrm{tr}(P)}4
   =\sum_{i\notin H}u_i^\top P v_i
   \le \frac{1}{16\gamma}\sum_i\|f_i\|_{L^2}\|v_i\|_2
   \le d/16 .
```

This uses the [input trace inequality](https://github.com/amcnamara/research-complexity/blob/4f83bc76d208561bae3ea59f1db0a410f50e2e95/programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-check-stability/Local.lean) with a different exceptional set. Thus at least $`3d/4`$ new rows count. For the actual identity these rows have nonzero slopes and positive prices at zero.

For each test charge every new row available on the chosen atoms its full $`\sum_j t_{ij}`$, even if unused. A row hits a winning atom precisely when the drawn word belongs to the projection on the drawn side at some label. Its mean charge, with $`\mu_i=\sum_j t_{ij}/2`$, is

```math
 2\mu_i \prod_j (1-t_{ij}/2)
 \le 2\mu_i e^{-\mu_i}\le 2/e .
```

The product is across labels only. All rows may use the same draws. Each test with at least half the labels successful costs at least $`(p/2)(3d/4)\tau`$ by summing the corresponding label contributions. Coverage at least $`\delta`$ therefore implies

```math
 \frac{2h}{e}\ge
 \frac{\delta(p/2)(3d/4)}{1024\gamma\ln(2e\gamma)} .
```

## Whole-lift upper certificate

Use one augmentation before all tests. For each label and bit pair let $`C^{uv}_{jab}`$ be the sum of the entries in its corresponding block table with those two bit values. For all four cells add separate slacks $z$ and $`C-z`$. The new coordinates can all be zero, so every old point lifts. Both bounds are facets in the enlarged affine hull. Every cell is positive somewhere and therefore at a relative interior point of the old lift. Over a relative open set of such points all the independent intervals have positive length. Fixing one endpoint and keeping every other coordinate interior removes exactly one dimension.

Let $`N=d(p+1)`$ and take $`\|\theta\|_\infty\le 1/(2N)`$. Denote the fixed bit value, opposite value and target by $`(r,t,q)=(u,v,q_{ja})`$ for a left fixation and $`(v,u,q_{jb})`$ for a right fixation. Assign both bounds the same price

```math
 [r\ne q]/m+(r-q)t\,\theta_{ab}.
```

It vanishes for a match and is at least $`1/m-1/(2N)\gt0`$ for a mismatch. The two priced slacks combine to the price times $C$. Each fixed bit is counted against all $m$ opposite bits with the same marginal. Thus the constant part sums to the active mismatch loss. The derivative sums the joint bit moment minus the target times the free bit marginal, exactly the active contribution to $`A_{ab}`$. This holds separately on each block table using only the required marginals. All old table prices may be zero.

On the guard take its square slack $`S_{\rm g}-\lambda`$ and each mismatch slack with multiplier one. Distribute the remaining $`\lambda`$ among the $N$ raw terms of $A$, including zero coefficients. For each entry $`0\le y\le\lambda`$ with coefficient $`c\in\{-1,0,1\}`$ use

```math
 \lambda/N+c\theta_{ab}y=(1/N+c\theta_{ab})y+(\lambda-y)/N .
```

Both prices are positive. Sum prices for repeated inequalities. Each term contributes at least $`\lambda/(2N)`$ even at a corner. This proves the identity on the entire lift and enforces guard loss at least $`\lambda/2`$.

Zero therefore requires zero guard weight and zero mismatch on every positive label. These conditions also suffice, regardless of the splits. Each fixed bank is deterministic there, so every mixed moment is determined by the free bit means. Independent free bits with these means realize the same displayed point within each label. Mixing over labels gives the whole convex hull of the winning atoms, and every such atom lifts. This proves preservation of the entire projected face, including all ties, and optimality at value zero.

At a one-selector binary atom only its own label can contribute. Guard slacks and all other tables vanish. For each bit pair precisely the cell $`r=1-q,\ t=1`$ has a slope of norm one on both bounds. On the uniform atoms its mass is an indicator with mean $`1/4`$. Arbitrary preimages may split the indicator in a word-dependent way. Pointwise $`z^2+(C-z)^2\le C^2`$, so the sum of the two root mean squares is at most $`1/\sqrt2`$. The norm sum is at most $`d/\sqrt2\le d`$ on every section. At zero these rows pay mean $`d/(4m)=m/4`$ per label. Total mean loss is $`m/2`$. No per-word payment fraction follows.

**Separate economy in the construction.** Cell $`00`$ has free bit zero on either side. Its price never has a slope. Omit its coordinate and both bounds and assign its constant price to each constituent old table inequality, summing over bit pairs. This reproduces its full contribution with nonnegative constant prices. All nonzero slopes and their payments are unchanged. The same argument gives $`6pd`$ added facet inequalities. The original $`8pd`$ construction still has the feature of leaving every old table price zero.

For fixed $`\gamma\ge1`$ the permitted range eventually includes it. For coverage bounded below, the bounds give order $`pd=m^3=\Theta(D^{3/2})`$ even for the relaxation. There are already $`pd4^k/k^2`$ table rows. In a replacement lift the argument first loses the forced rectangle estimate for the old rows. The claim gives no cost for arbitrary replacement, cancellation or circuit simulation.

## Checks and prior work

[Old.lean](Old.lean) proves uniqueness from the two outcome marginals of each bit and the repeated-character bound given the orthonormal family, scaling and multiplicity. [Paid.lean](Paid.lean) proves the single-row charge and its aggregation over finite product tests from local miss counts and the lower charge on good tests. Use $`b=(p/2)(3d/4)\tau`$ in `added_rows`. The four results report only `propext`, `Classical.choice` and `Quot.sound`. The identification of the old preimages, character data, support probabilities, covariance and constants, application of the trace argument, affine construction, face equality and asymptotics remain hand arguments.

[Exact checks](stress.py) use $`k=7`$ and $`m=p=21`$. They check nine block mask histograms and 1,028 local split cases, including all endpoint choices driven by three additional bits. Six tests include both constant words on each side and mixed choices. For each, the active tables have three variants. One imposes incompatible cyclic shifts of three states around a square with identical block marginals. The others are a tie and a change at one bit of one state. The check computes the display separately, compares affine coefficients, checks the alternative constant payment and uses the sum of absolute slopes for worst corners. Twelve guard checks include repeated entries and zero weight. These finite tests supplement the proof. Replay from the root with the pinned toolchain and sibling Mathlib build.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-check-paid
python3 -B "$d/stress.py"
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Old Paid
  do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean" || exit 1
  done
)
```

I also replayed the author's [Python](https://github.com/amcnamara/research-complexity/blob/00e4f45e80b0b3a2ce6fb05445173586aa57780b/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/reports/paid_cells.py) and [Lean](https://github.com/amcnamara/research-complexity/blob/00e4f45e80b0b3a2ce6fb05445173586aa57780b/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/reports/PaidCells.lean) from the same historical revision. All seven local Lean statements compiled. Python reproduced 192 split cases, 60 mean cases, 512 fractional and guard cases with 65,536 positive cells, and 256 projection pairs.

**Priority open.** [Available slots, section 3](https://github.com/amcnamara/research-complexity/blob/906ca09701e3abdc9e94008b06079043e27dddc1/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-190002-available-slots.md) provides the old tables and two sections. [The earlier complementarity argument](https://github.com/amcnamara/research-complexity/blob/00e4f45e80b0b3a2ce6fb05445173586aa57780b/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/hamming-width/completion.md#a-common-choice-at-every-tie) explains why vanishing on just the chosen winners need not allow positive payment. The free auxiliary coordinates in the previous construction can be positive at some lift of a winner. Here both bounds of a priced cell vanish at every lifted winner.

[Braun, Fiorini, Pokutta and Steurer, Theorem 1, v3](https://arxiv.org/pdf/1204.0957v3#page=7) compare nonnegative rank to total extension complexity for a pair of polyhedra up to one inequality. They do not count additions with prescribed retained slacks. [Ben-Tal, Goryashko, Guslitzer and Nemirovski, section 3, pp. 357–358](https://www2.isye.gatech.edu/~nemirovs/MP_Elana_2004.pdf#page=7) give the affine decision rule and a tractability result under fixed recourse. [Lu and Sturt, Theorem 1](https://optimization-online.org/wp-content/uploads/2022/03/Sparsity_of_Optimal_Linear_Decisions__OR__Final_.pdf#page=8) bound nonzero policy parameters in a production-inventory problem with box uncertainty, Assumption 1 and positive costs. Our count charges each added inequality once across all tests and all mixed prices, with a separate second-moment budget. These comparisons concern the hypotheses and units of cost.

I searched program evidence and local history for paid cells, support projections and affine multipliers, and the semantic paper index for adjustable robust programs and slack matrices. I checked the academic graph in both directions for [the pair theorem](https://doi.org/10.1287/moor.2014.0694) and its preprint, [adjustable solutions](https://doi.org/10.1007/s10107-003-0454-y), and [policy sparsity](https://doi.org/10.1287/opre.2023.0603) and its [preprint](https://arxiv.org/abs/2203.10661). Coverage included arXiv metadata through 29 December 2026, S2AG CS of 10 November 2026 with citing years from 2020, July 2026 Crossref links to arXiv and selected updates. External searches supplemented missing records. Reference lists were empty in the graph for some seeds. I have not reconciled every journal version, unpublished result or later correction. No inference of novelty or verdict on subsequent local work follows.
