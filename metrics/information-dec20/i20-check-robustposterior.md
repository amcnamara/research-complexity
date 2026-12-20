# One capacity bound for every suffix test

CHECK · `i20-check-robustposterior` · 20 December 2026 · starting revision `744cd6911`

**Verdict.** I confirm [RANK (2)–(10)](i20-rank-robustposterior.md) at `9075e3db2` with the sampling clarification at `45c76f095`. In fact one comparator fixed before any prices or probes suffices. Its total excess load is bounded by the slack in the subset test after subtracting the mass never covered. The resulting coefficients of $`\tau`$ in (9) and (10) can be reduced from 23 and 82 to 16 and 61. This verifies the reverse law input to [the earlier transfer](i20-check-reverse.md) without repeating that compiler review.

I had seen the assignment synopsis and reviewed [exact posteriors](i20-check-exactpath.md) at `8696a7d39` and the transfer at `cf212a380`. I froze risks from selecting subsets after seeing a sample, repeated use of bad anchors, adaptive losses, rare histories, prices and numerical precision before opening the proof. I compared [the trimming controls](i20-synth-trim.md) at `0b2dc1e0f`. The setting here has a fixed alphabet, independent original words and fresh independent repeats at prefixes of those words only. At each internal cut there exists a joint probability fit of ordinary rank at most $r$ at TV distance at most $`\alpha`$. Fits may disagree, and no fit is provided. [Liu and Moitra v1, Definitions 1.1–1.2 and Theorem 1.3](https://arxiv.org/pdf/2411.07536v1#page=3) assume exact rank and allow chosen histories. This review makes no priority claim.

## From all subsets to one assignment

Write $`\pi,\mu`$ for true marginals and $`P_u`$ for the true suffix row given prefix $u$. Independently map each fitted marginal to the corresponding true marginal by its own maximal coupling kernel. Joint TV increases by at most the sum of the two mismatch probabilities, each at most $`\alpha`$. Matrix multiplication on the left and right preserves the rank bound. Thus the adjusted conditional rows $`x(u)`$ satisfy $`d(u)=\|P_u-x(u)\|_1`$, $`\delta=\mathbb E_\pi d\le6\alpha`$. Work on positive marginal supports. Conditional Jensen gives operator norm at most one for the adjusted matrix scaled by inverse square roots of the true marginals. Its squared Frobenius norm is at most $r$, proving the second moment in (4).

Sample $m$ anchors independently from $`\pi`$. For each index set $I$, let $`K_I`$ be the symmetric hull of its adjusted rows and zero. In its span, a maximal half-separated set of the polar ball in the polar norm has size at most $`5^r`$ by volume comparison. Intersecting the corresponding unit slabs with the span contains $`K_I`$. If a point there has gauge $g$, approximate a norming functional to get $`g\le1+g/2`$. Extend the functionals linearly to the full row space. The complement of this outer approximation has a description by at most $`k=2\cdot5^r+2r`$ open halfspaces, including equations for missing dimensions. For zero span just use the equations.

On any doubled list of size $`2m`$ the number of such union patterns is at most $`(4m+2)^{(r+1)k}`$ by the hyperplane region recursion, perturbing thresholds away from ties on that list. For any excess over the sample frequency greater than $`\tau`$, the independent second frequency of the selected set is within $`\tau/2`$ of truth with probability at least half for $`m\tau^2\ge8`$. Conditional on unordered pairs of draws, a difference of sample frequencies is a mean of independent signed terms bounded by one. The two-sided tail at $`\tau/2`$ is at most $`2e^{-m\tau^2/8}`$. Union over patterns proves the stated failure bound. Every indexed sample in $I$ lies in the outer approximation, so simultaneously

```math
\Pr_\pi(x(u)\notin 2K_I)\le 1-|I|/m+\tau .
```

Use $h$ for the probability of missing the hull even with all anchors, so $`h\le\tau`$. On covered rows consider **all** simplex actions with signed coefficients $`C_j=2(a_{j,+}-a_{j,-})`$ representing the adjusted row exactly. Put all probability on the null coordinate on uncovered rows. These constraints are feasible by the definition of twice the hull. The set $V$ of expected loads $`v_j=\mathbb E_\pi(a_{j,+}+a_{j,-})`$ is compact and convex, being a linear image of a finite product of closed simplex sections.

Fix prices $`w\in[0,1]^m`$. At a covered row use a representation on the first price sublevel containing that row in twice its hull. For $`0\le t\lt1`$ the mass of covered rows requiring level above $t$ is at most $`m^{-1}\#\{j:w_j\gt t\}+\tau-h`$. The unsigned load per row is at most one. Integration yields, with $`c=1/m`$,

```math
\min_{v\in V}\sum_j w_j(v_j-c)\le\tau-h .
```

Scaling prices by four and loads by two already gives (3). For a common solution, intersect $V$ with the closed convex set $`\{y:\sum_j(y_j-c)_+\le\tau-h\}`$. If disjoint, take the vector from the nearest point of the latter to the nearest point of $V$. Differentiating squared distance on segments gives strict separation with larger values on $V$. This vector is nonnegative since the latter constraint on $y$ allows arbitrary decreases. Normalize its largest entry to one. The separating maximum on the constrained set equals $`c\sum_j w_j+\tau-h`$ by putting the entire excess on one maximizer, contradicting the last display.

Choose one resulting load and its actions. At each overloaded anchor multiply both signs by $`c/v_j`$ everywhere, moving removed action mass to null. Call this fixed comparator $`a_*`$. Every mean usage is now at most $c$. In expected row norm, the uncovered loss is $h$, the change in represented clean rows costs at most twice the removed mass, and the loss from using true anchors is at most $`2c\sum_j d(u_j)`$. Writing $`\bar d=c\sum_j d(u_j)`$ gives

```math
\mathbb E_\pi\left\|P_u-\sum_j C_j(a_*(u))P_{u_j}\right\|_1\le \delta+h+2(\tau-h)+2\bar d\le\delta+2\tau+2\bar d .
```

This single estimate applies to every subsequent maximum over bounded suffix tests. It is an existence argument. No clean row or feasibility test is needed by the learner.

## Score detection and adaptive regret

Use the pin's notation for the remaining steps. For a fixed suffix let $`z=b_i\cdot a_i`$, $`v_i=[z]`$ and $`LH_i=\log(v_i/q_0)`$. The clipping sign gives $`(z-v_i)LH_i\ge0`$ even below the floor. The regularized gradient is strongly monotone with constant $`\kappa`$ and Lipschitz with constant at most $`M_0=RJ+\kappa`$. The damped step contracts by at least the fractional decrease $`\kappa^2/(2M_0^2)`$ in distance. At the gradient zero the inner product gives $`\kappa\|b\|^2\le RL`$, hence norm at most $`B/2`$. After contraction the iteration errors contribute at most $`a_*/(8M_0)`$ in the solver's notation for gradient tolerance. The final gradient bound implies $`\|\mathbb E_\pi a_i LH_i\|_\infty\le\kappa B+\zeta/(10B)\le\zeta`$. Also

```math
\mathbb E_\pi(v_i-q_0)\le\mathbb E_\pi v_i LH_i\le\mathbb E_\pi z LH_i\le \zeta/10.
```

This proves (5). Integrating the anchor reconstruction against the signed score and then over prefixes costs at most $`4m\zeta/L\le\tau`$, by summing the two coordinates per anchor against its fixed true suffix distribution.

After freezing this score, sample the linear forms $`x\mapsto x H_i(u',\cdot)`$ restricted to the span of the adjusted rows. They live in a space of dimension at most $r$. The all-index case of (2) in this dual space bounds evaluation on **any** clean signed residual by twice the largest sampled absolute evaluation except on prefix mass at most $`\tau`$. The residual may depend on the same prefix as the evaluated form. Its clean and true versions have norms at most three and differ by at most $`d(u)+D_i(u)`$. Thus for covered forms the true residual score is bounded by $`2M_i+3(d(u)+D_i(u))+6\tau`$ using the stored test precision. Failed coverage costs at most $`3\tau`$ in expectation. Adding the anchor contribution gives (6).

Write $M$ and $D$ for the round and population means of the observed maximum and contamination charge. Smooth each maximum at cost at most $`\tau/2`$ and perturb its anchor means at cost at most $`2\tau`$. Projection bounds the sum of the primal and dual average regrets on the realized objectives by

```math
\frac{2+4m}{2\eta T}+\frac{\eta}{2}(36J+4m)+6\tau+\tau/2\le10\tau .
```

The squared diameters give the first term. Each primal gradient coordinate is bounded by six including prices, each dual coordinate by two. The two action evaluations account for smoothing and perturbation. Dual estimation to $`\tau/(8m)`$ per usage paired with a price difference bounded by two gives the final term. This is the ordinary telescoping of squared distances to fixed comparison points, applied at each prefix before averaging. Both updates see the same old actions. Conditional adaptivity of future objectives imposes no independence requirement in this inequality.

Choose comparison prices $`d(u_j)\in[0,2]`$. Their contribution at the learner is $`D-2\bar d`$. At the comparator the learner's actual price contribution is nonpositive every round by the capacity bound. Thus on $`\bar d\le\delta+\tau`$,

```math
M+D\le\delta+4\bar d+12\tau\le5\delta+16\tau .
```

Equation (6) now bounds the mean absolute joint expectation by $`3(M+D)+3\delta+10\tau\le18\delta+58\tau`$. Choosing the largest estimated joint expectation costs at most $`2\tau`$. The loss difference is at most $`\tau-L\mathbb E_P H_i`$ by (5). Since $`L\ge1`$, the retained predictor satisfies

```math
\mathcal D(v)-\mathcal D(q_0)\le L(18\delta+61\tau).
```

## Access, precision and accumulated loss

* The projection defining the smoothed maximum gives $`\langle F(a-a'),z-z'\rangle\ge\tau\|z-z'\|^2`$ for its two maximizers. Expanding squared norms makes the action update nonexpansive since $`\eta\|F\|^2\le8\eta lJ\le2\tau`$. The additive effect per step of a unit sup perturbation of probe means is at most $`\eta\sqrt{8lJ}\sqrt{2l}/\tau`$. Thus the pin's linear bound over $T$ steps is sufficient. Here prices and anchor matrices are frozen. No stability under retraining is needed.
* To evaluate $`y_a`$ at a sampled prefix, estimate joint next-probe means and the child mass with the same repeats. For masses $`z\ge z'\gt0`$ and joint vectors $`x,x'`$ bounded in sup norm by their respective masses, $`z'\|x/z-x'/z'\|_\infty\le\|x-x'\|_\infty+z-z'`$. The zero case costs at most $`Rz`$. This verifies the perspective bound even when the child is absent from the sample. Later records already store all quantities needed to evaluate a probe at the new tail. This evaluation only uses repeats at the original prefix.
* I flagged that the normalizer tests can reach $R$, whereas the log tests are bounded by $L$. The amendment `45c76f095` uses $`\lceil32R^2s^{-2}\log(2D/\gamma)\rceil`$ originals for the former with $`s=\tau/Q`$ and $`D\le Qq^N`$. Aggregate usages are estimated directly. Fresh conditional batches, the suffix union bound and the coefficient mesh give simultaneous accuracy for the data-dependent solver steps. In the common Lipschitz bound $U$, the action bound above is multiplied by at most $`2BJ`$ in a dot product, by at most $`Q/\tau`$ in division by the fixed normalizer and by at most $R$ in a clipped logarithm. The bound covers the additional perspective term and the outer action product. Mesh interpolation twice, record perturbation and final rounding cost at most $`3s/16+s/8`$ beyond the $`s/4`$ sampling allowance. Each old round and each later cut has fixed records. Sorting projections enlarges a common denominator only by factors with polynomial bit lengths per step. Rounded coefficients and probe values at a suffix and its successive tails can be cached once per cut and round. The sample union counts enter through their logarithms. The stated work remains polynomial in $`N,2^r,1/\varepsilon`$ for the fixed-confidence reverse fit.
* For the interface to (12), the loss change before clipping plus removed letter loss is $`(c_a-B_a)(1-s_a/c_a)\le2\tau/Q`$, also at zero true letter mass. Summing removed losses dominates conditional reverse KL by normalization. The adjusted density second moment in (4) gives $`\Pr_P(p\gt R)\le2\delta+4r/R`$ by splitting where the adjusted density falls below half the true one. The ceiling costs at most $L$ times this mass and the floor costs at most $`1/R`$. Thus the per-cut addition including conditioning is at most $`L(20\delta+65\tau)+2\tau+1/R`$, within $`120L(\alpha+\tau)`$. The initial empty prefix only needs the conditioning allowance. For total cut error $`A=\sum_t\alpha_t`$, retain a residue of cuts modulo the block length $b$ with error sum at most $`A/b`$. The reverse chain rule under the true suffix marginals gives $`\mathrm{KL}(P\Vert S)\le120L(A/b+N\tau)`$ for the resulting law $S$ on the good training event, as in (12). Trying every residue includes such a candidate without knowing the errors. Fixed alphabet ensures $`L=O_q(b)`$ with polynomial block alphabet. The growing-alphabet copied words of `0b2dc1e0f` preclude silently extending this untrimmed comparison by the same grouping argument.

## Checks and limits

[Python](i20-check-robustposterior.py) uses four clean rows on three outcomes. The anchors comprise one row of Bernoulli parameter $`1/4`$ and fifteen copies of parameter $`3/4`$. Representing parameter zero requires signed totals $`3/2,-1/2`$. A third-outcome row of mass $`1/256`$ is uncovered. The first anchor has population mass $`2^{-k}`$ and its actual parameter is $`1/2`$, with a compensating shift on the majority row preserving the marginal. For $`k=12,100,1000,4096`$ the replay checks all subsets and binary prices up to permutation of duplicates, an actual overload, exact clipping and worst row-dependent sign tests in rational arithmetic. The omitted row retains error one. These are deterministic controls conditional on selected anchors, outside any assertion that such a sample is likely.

[Lean](i20-check-robustposterior.lean) checks extraction of total overload from simultaneous price inequalities, the cost of scaling both signs and the improved constants at trust zero with standard axioms. I replayed the parent's six Lean checks, 4,096 prices, adaptive tie and 207,324 letter and tail checks. Separation, coverage, online optimization, concentration and complexity remain hand proofs. No full training run at theoretical budgets. Reopen if fresh independent repeats are unavailable, if pointwise prediction at a specified rare row is needed, or if alphabet growth prevents the residue estimate. Forward compilation and linear error dependence are outside this review.

```sh
python3.13 -B metrics/information-dec20/i20-check-robustposterior.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-check-robustposterior.lean)
```
