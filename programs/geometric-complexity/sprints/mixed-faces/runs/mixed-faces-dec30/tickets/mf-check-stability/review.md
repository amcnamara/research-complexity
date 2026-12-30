# Stability with selection after the test

**Confirmed.** Under the stated joint hypotheses the width satisfies the slightly stronger estimate

```math
 B\gt\frac{\eta pT}{4(r+1)}\gt\frac{\eta pT}{8r+12},\qquad
 L=\ln(2e\gamma),\quad \tau=\frac{1}{1024\gamma L},\quad T=\frac{d\tau}{8}.
```

This checks [Mixed readings, section 4](https://github.com/amcnamara/research-complexity/blob/29c0c5cb148a9b95a744984604b98397a033c986/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-184502-mixed-readings.md) at `29c0c5cb148a9b95a744984604b98397a033c986`, linked to `mf-norm` under `slack`. I had seen the advertised stability statement in the brief during `mf-check-banks`, related context and a search excerpt. I froze that exposure and the adverse tests before reading this proof. The one-bank covariance method overlaps the source. My check uses exponential square moments, removes directions on the input side and counts adaptive selections by swapping a label.

Take $`n\ge384`$, $`p=m=\lfloor n/3\rfloor`$, $`d=m^2`$ and $`D=n(n+1)/2`$. Fix an integer $`r\ge0`$ and a list of $B$ real functions $`F_i(j,x,y)`$ on labels and pairs of $m$-bit words. Each of the $p$ labels independently draws a uniform side and a uniform word. The resulting fiber fixes that side and allows the whole opposite cube. Write $`H_i`$ for the number of labels where $`F_i`$ is nonzero somewhere on the fiber. At label $j$ let $`\alpha_{ij},\beta_{ij}`$ be the uniform measures of its full support projections $`U_{ij},V_{ij}`$. Set $`t_{ij}=\alpha_{ij}+\beta_{ij}`$. Since either side can be drawn,

```math
 \mu_i=\mathbb E H_i=\tfrac12\sum_j t_{ij}.
```

On at least a fraction $`0\lt\eta\le1`$ of tests, fix a witnessing set $I$ selected after seeing the test. Every member has $`H_i\le r`$. On at least half the labels of that same test, the selected features admit the recovery and budget below with $`\gamma\ge1`$. No joint choice across labels of the recovery coefficients is required.

## Can concentrated supports recover the identity?

Fix a successful test and one of those labels. Suppress $j$. Now expectations are over fresh independent uniform words $x,y$, **without conditioning on the test**. Write $`\sigma=2x-1`$, $`\omega=2y-1`$, $`Z=\mathrm{vec}(\sigma\omega^\top)`$, $`w_i=\mathbb E[f_i Z]`$ and $`z_i=(\mathbb E f_i^2)^{1/2}`$. Even allowing all pairs $`(f_i,v_i)`$ to change together, they must satisfy

```math
 \mathrm{supp}(f_i)\subseteq U_i\times V_i,\qquad
 \sum_{i\in I}v_i w_i^\top=I_d/4,\qquad
 \sum_{i\in I}z_i\|v_i\|_2\le\gamma d .
```

For a unit vector $a$ let $`S=a^\top\sigma`$. Comparing coefficients in $`\prod_j\cosh(a_j s)`$ with $`\exp(s^2/2)`$ gives $`\mathbb E S^{2k}\le(2k)!/(2^k k!)`$, since $`(2k)!\ge2^k k!`$ term by term and the even coefficients are nonnegative. Thus

```math
 \mathbb E e^{S^2/4}\le\sum_{k\ge0}\binom{2k}{k}8^{-k}\le2.
```

For any event $U$ of probability $`\alpha\gt0`$, conditional Jensen gives $`\mathbb E[1_U S^2]\le4\alpha\ln(2/\alpha)`$. For zero probability take zero. This is a bound on the operator norm of the unnormalized second moment. Independence makes $`\mathbb E[1_{U_i\times V_i}ZZ^\top]`$ the tensor product of the two such matrices up to coordinate order. Both are positive semidefinite, so the top eigenvalues multiply. Cauchy–Schwarz against any unit direction therefore gives

```math
 \|w_i\|_2 \le 4z_i\sqrt{\alpha_i\ln(2/\alpha_i)\,\beta_i\ln(2/\beta_i)}.
```

This allows strongly biased, unbalanced projections and arbitrary signed replacements inside the rectangle. For $`t_i\le\tau`$ each factor under the root is at most $`\tau\ln(2/\tau)`$ by monotonicity up to $`2/e`$. Set $`c=4\tau\ln(2/\tau)`$. Since $`L\ge1`$ and $`\ln(2/\tau)=L+\ln(1024/e)+\ln L\le9L`$, we have $`c\gamma\le36/1024\lt1/16`$.

If $`\sum_{i\in I}t_i\le T`$, the set $`A=\{i\in I:t_i\gt\tau\}`$ has size at most $`d/8`$. Compress the recovery identity to the orthogonal complement of the span of $`w_i`$ for $`i\in A`$. Each of those terms kills that input space regardless of its output norm. With $P$ the orthogonal projector, taking traces gives

```math
 \frac{7d}{32}\le\frac{d-|A|}{4}\le
 \frac{\mathrm{rank}(P)}4
 =\sum_{i\in I\setminus A} w_i^\top P v_i
 \le c\sum_{i\in I}z_i\|v_i\|_2\le\frac d{16}.
```

This contradiction proves $`\sum_{i\in I}t_{ij}\gt T`$ on every recovered label.

## Can adaptive selection evade the hit count?

On each successful test, summing the local conclusion over at least $`p/2`$ labels gives $`\sum_{i\in I}\mu_i\gt pT/4`$. Select nothing on failures. For a fixed feature suppress the index and let $`H^{(-j)}`$ omit label $j$ from the hit count $H$. Let $`h_j`$ be its hit indicator. No independence between selection and hits is available or needed. Independence of $`h_j`$ from the other labels gives

```math
 \begin{aligned}
 \mu\Pr(\text{selected}) &\le \sum_j\Pr(h_j=1)\Pr(H^{(-j)}\le r)\\[0pt]
 &=\sum_j\Pr(h_j=1,\ H\le r+1)
 =\mathbb E[H\,1_{H\le r+1}]\le r+1 .
 \end{aligned}
```

Equivalently, multiply the selection indicator of one full test by the hit count of a second independent test. In the summand for label $j$, exchange that coordinate between tests. This preserves the uniform law. Whenever the changed first test selects the feature, the original first test had at most $`r+1`$ hits. Sum over labels to obtain the same upper bound. Summing over features now yields

```math
 \eta pT/4\lt\mathbb E\sum_{i\in I}\mu_i\le B(r+1).
```

Strictness uses a positive success fraction on a finite space. The argument includes $r=0$, $`r\ge p`$, features with $`F_i\equiv0`$, and odd $p$.

**Pinned proof audit.** Its section 2 tail integral splits at $`2\ln(2/\alpha)`$ and gives $`2\alpha\ln(2e/\alpha)`$. The geometric mean of the two bounds is at most their arithmetic mean, then concavity gives $`t\ln(4e/t)`$. The section 3 trace estimate applies directly to the entire selected set when the hit cap is imposed. Indeed $`\ln(4e/\tau)=L+\ln(2048)+\ln L\le10L`$ since $`\ln(2048)\lt8`$. In section 4, for $`\mu_i\gt2r`$, applying Markov to $`2^{-H_i}`$ gives probability at most $`\exp(-\mu_i/8)`$ of at most $r$ hits, using $`\ln2\lt3/4`$. Hence the expected charge in units of $`2\mu_i`$ is at most $`16/e\lt6`$ there, and at most $`4r`$ otherwise. Charging all eligible features dominates any adaptive selection. This verifies the original denominator and the factor $`\eta`$ independently of the sharper counting step.

## Width and minimum norm

Since $`p=m\ge n/4`$ and $`D\le n^2`$, the bound implies

```math
 B\gt\frac{\eta D^{3/2}}{2^{21}(r+1)\gamma\ln(2e\gamma)} .
```

For fixed positive $`\eta`$ the lower bound is $`\Omega(D^{3/2}/((r+1)\gamma\ln(2e\gamma)))`$, allowing $r$ and $`\gamma`$ to vary. It does not assert a matching upper bound.

For each test keep **all** features with zero hits. At each label take the least admissible $`\gamma\ge1`$, or infinity if infeasible. A finite infimum is attained. Drop zero terms by setting both factors to zero, and rescale every other scalar function to unit second-moment norm, scaling its vector inversely. On a bounded cost sublevel the vector norms are then bounded, the scalar norms lie in $`\{0,1\}`$ and zero scalar terms may be required to have zero vector. This normalized feasible set is closed and bounded in finite dimension.

Suppose $`B\le C D^{5/4}/\sqrt{\ln D}`$ for fixed $`C\gt0`$ and put

```math
 G=\frac{D^{1/4}}{2^{22}(C+1)\sqrt{\ln D}} .
```

For sufficiently large $D$, $`G\ge1`$ and $`\ln(2eG)\le\ln D`$. If at least half the tests had minima at most $G$ on at least half their labels, the preceding estimate at $`r=0,\eta=1/2,\gamma=G`$ would give $`B\gt(C+1)D^{5/4}/\sqrt{\ln D}`$. Consequently **more than half the tests have more than half their labels with minimum exceeding** $G$. The integer rounding follows by complementing the two weak half thresholds separately.

## Finite recovery and the timing boundary

As an adverse example let $`k=\lceil\log_2(2p)\rceil`$, so $`3k\le m`$ for $`m=p\ge128`$. In each bank require the product of signs on each of $k$ disjoint triples to be positive. Denote the two events by $U,V$, each of probability $`a=2^{-k}`$. Conditional on either event the signs still have identity second moment by pairwise independence. Use the same $`B=d`$ features $`F_i=1_{U\times V}Z_i`$ on every label. All have the same hits. With probability $`(1-a)^p\ge1-pa\ge1/2`$ all are available. Otherwise none is available and recovery is infeasible.

When available, $`\mathbb E[1_{U\times V}ZZ^\top]=a^2 I_d`$, so $`f_i=F_i`$ and $`v_i=e_i/(4a^2)`$ work. Every allowed replacement obeys $`\|w_i\|_2\le a z_i`$, so trace forces the matching minimum $`1/(4a)\in[p/2,p)`$. Thus even genuinely feasible labels can be expensive.

If the original supports could be chosen **after** each test, at each label use just one triple on the fixed bank, prescribing the sign product opposite to the observed word. Leave the other bank unrestricted. All $d$ features of the same form now avoid every hit. The restricted second moment is $`I_d/2`$ and the normalized cost before flooring at one is $`1/(2\sqrt2)`$. This would violate the proposed bound for large $p$ at $`r=0,\eta=\gamma=1`$. It is excluded by the fixed-list premise. This review gives no transfer from changing optimizers or signed executions, no bound furnishing either hypothesis for a lift, and no verdict on later work by `mf-norm`.

## Checks and attribution

[Local.lean](Local.lean) verifies `input_trace` and `support_load` from the linear recovery identity, the small-support estimate and its scalar budget. [Selection.lean](Selection.lean) verifies `adaptive_count` and `width` for finite uniform product tests and arbitrary selection functions, given the cap and the successful-test lower bound on selected mean hits. All four report only `propext`, `Classical.choice` and `Quot.sound`. The covariance argument, identification of the hit probabilities, passage between local and test sums, constants, compactness and asymptotics are hand proofs. This is partial formal coverage.

[stress.py](stress.py) checks 2,560 combinations of hit laws and caps at three labels with two-bit words. It checks 25 pairs of ten-sign upper tails, including highly unequal projections. For these events the leading direction is the all-ones vector, and products of the restricted sign sums attain the exact covariance estimate before logarithmic relaxation. It also checks the triple moments and five choices of $m$ for the finite-minimum example. Replay with the repository toolchain and sibling Mathlib build.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-check-stability
python3 -B "$d/stress.py"
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for file in Local Selection; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$file.lean" || exit 1
  done
)
```

**Priority open.** The probability improvement is also a consequence of [Arratia and Baxendale, Lemma 2.1 (15) and Example 5.5](https://link.springer.com/content/pdf/10.1007/s00440-014-0572-x.pdf) ([v4](https://arxiv.org/pdf/1306.0157v4#page=5)). For a positive-mean sum of independent indicators take coupling bound one and evaluate at $r$. The zero-mean case is immediate. For the sign estimate compare [Ivanisvili and Tkocz, Theorem 1, attributed to Weissler](https://doi.org/10.4310/ARKIV.2019.v57.n1.a7) ([v1](https://arxiv.org/pdf/1807.04358v1#page=1)). The degree-two bound from input exponent two to $`q\ge2`$ costs $`q-1`$. Applied to a unit direction of $Z$ and combined with Hölder on a rectangle of measure $a$, this gives $`(q-1)a^{1/2-1/q}`$ for the restricted second-moment norm. These comparisons concern ingredients. Neither result is needed as an external premise.

Search covered mixed readings, available slots and restricted covariance in the project indexes, plus Rademacher chaos, hypercontractivity, sign tails and bounded size bias in the semantic and academic indexes. I checked both primary statements and queried references and citations under the preprint and journal identifiers. The local snapshots include arXiv through 29 December 2026, CS records from 10 November 2026 and Crossref links through July 2026. The journal IDs lacked local matches and the preprint citation queries returned no Crossref links. This leaves substantial citation and recent-work gaps.
