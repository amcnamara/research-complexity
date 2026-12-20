# Compressing signed directional derivatives on a suffix tree

SYNTH · `j20-synth` · 20 December 2026 · starting revision `e27decdfb` · for RANK `j20-rank`

**Decision.** For a supplied linear rule satisfying two local bounds, polynomially many rational rows suffice to obtain the [suffix-flow decision](../information-dec20/i20-rank-oneshot-flow.md) `3bbce4d6a` with polynomial loss in the dual objective. The word rule certifies the dual on **all suffixes**, including omitted ones. A dual-only version reaches the original threshold on the [rotation family](../information-dec20/i20-rank-oneshot-lists.md) `ceed0d1a7`, where recursively feasible lists require superpolynomial size. The remaining hypothesis is the availability of a suitable rule. This is a conditional representation result, with no new claim of general polynomial-time learning.

### What the source theorems supply

RANK planned learned ellipsoids or matrix products, and had already considered fixed-policy variation by zonotope compression (event 14545 of `i20-rank-oneshot`). The local [literature comparison](../2026-12-20-information-literature.md) `9118a5a68` proposes row sampling and asks about omitted suffixes. [Cohen and Peng v1, Theorem 2.3](https://arxiv.org/pdf/1412.0588v1#page=6) preserve the absolute sum uniformly in the query by Lewis-weight sampling. [Bhattacharyya, Cormode, Fu and Meel v2, Lemmas 3.1–3.2](https://arxiv.org/pdf/2609.18707v2#page=8) repeat the operation on successive extensions, with relative error for projection costs. [Fu v1, Theorem 3.8](https://arxiv.org/pdf/2609.24235v1#page=13) propagates zonotope inclusions for specified gates. These scalar estimates do not give directional control near sign changes. [Barros and Guigues v2, Theorem 4.13](https://arxiv.org/pdf/2606.10161v2#page=19) instead analyze strongly convex multistage recourse. Here absolute costs lack that curvature and even for their setting the iteration bound uses the product of scenario counts and the least path probability. With two fair outcomes per stage those quantities already scale exponentially in opposite directions. A first-stage estimate would still need a word evaluator.

The missing estimate can be obtained with elementary sensitivity sampling. We use more rows than needed for norm preservation alone. The extra argument is uniformity in **two** directions, one of them entering through the signs. The compressed matrices may change at every cut.

## A signed sampling lemma

For a rational $`D\times r`$ matrix $A$ write $`p_A(y)=\|Ay\|_1`$ and $`g_A(y)=A^\top\mathrm{sign}(Ay)`$ with zero sign at zero. For $`0\lt\delta,\eta\lt1`$, a random rescaled row subset $C$ satisfies with probability at least $`1-\eta`$

```math
 \left|\langle z,g_C(y)-g_A(y)\rangle\right|
 \le \delta p_A(z) \qquad\text{for all }y,z\in\mathbb R^r. \qquad (1)
```

Putting $z=y$ recovers relative norm control. The converse for a given subset fails. Take rows $`(1,e)/2,(1,-e)/2,(0,1)`$, with $`0\lt e\lt1`$. Retain the first at double weight and the third unchanged. By the reverse triangle inequality the change in cost is at most $`e|y_2|\le e p_A(y)`$. At $`y=(0,1)`$ the two costs agree but the first gradient coordinate changes from zero to one.

**Proof of (1).** Let $a_i$ denote a row, and compute

```math
 s_i=\max\{|a_i z|:p_A(z)\le1\}
```

by rational linear programming, restricting to independent columns spanning the image if necessary. Their sum is at most $r$. Indeed choose a basis of the image from its absolute-sum unit ball maximizing absolute determinant in fixed image coordinates. Each point of the ball has all basis coefficients at most one in modulus, by single-column replacement. Hence each $s_i$ is bounded by the sum of the absolute entries of these basis vectors at row $i$. Sum over $i$. A zero matrix needs no rows.

Choose positive dyadic probabilities $`\pi_i\ge s_i/(2r)`$ with denominator a power of two between $4D$ and $8D$. Round up and give zero rows at least one unit, then assign leftover units arbitrarily. Draw $m$ times independently and use the sampled rows $`a_i/(m\pi_i)`$ with multiplicity. For fixed $y$ and $`p_A(z)=1`$ the summands before averaging are

```math
 (a_i z)\,\mathrm{sign}(a_i y)/\pi_i
```

of magnitude at most $2r$ with the required expectation. There are at most $`(2D+2)^{2r}`$ sign patterns including ties. Choose up to $r$ independent zero rows at the query, meaning rows whose pairing vanishes, and on their common kernel count the regions of the remaining nontrivial hyperplanes. Each of the two counts is bounded by $`\sum_{j=0}^r\binom Dj`$, using the region recursion obtained by adding one hyperplane and counting split regions on it. Take a half-net of the unit sphere of the image in its own norm, of size at most $`5^r`$ by packing disjoint quarter-balls in the ball of radius $`5/4`$. Hoeffding at error $`\delta/2`$ and a union bound suffice if

```math
 m\ge32 r^2\delta^{-2}
 \left(2r\ln(2D+2)+r\ln 5+\ln(2/\eta)\right). \qquad (2)
```

For each sign pattern the difference is linear in the image of $z$, so the net loses at most a factor two by taking the supremum. No net or arrangement is computed. This proof controls exact ties and does not require a minimum singular value.

## From a linear rule to the two flow certificates

Use $`R_t,S_{t,a},m_t,q,r,N,\lambda,\rho`$ of `3bbce4d6a`. The matrices are rational, entries bounded by two. Put $`\mu=\lambda/2`$. A policy supplies $`B_t:\mathbb R^r\to\mathbb R^{m_t}`$ at each cut below $N$. On suffix $aw$ at cut $t$ the incoming vector is $`y_t(aw)=S_{t,a} b_{t+1}(w)`$ and the rule chooses $`b_t(aw)=B_t y_t(aw)`$, starting with $`b_N=1`$. The two components of $`L_t y`$ below are the residual and the priced coefficient. In increasing cut order form

```math
 L_t=\begin{bmatrix}I-R_t B_t\\[0pt] \mu B_t\end{bmatrix},
 \qquad A_t=\begin{bmatrix}L_t\\[0pt]
 (C_{t-1} S_{t-1,a} B_t)_a\end{bmatrix}.
```

At zero omit all previous-cut terms. Apply (1) to $`A_t`$ obtaining $`C_t`$, with fresh coins, failure probability $`\beta/N`$ and $`\delta=\min\{1/(8N),\lambda/(8r)\}`$. Each choice of $B_t$ can depend on all previous matrices before this sampling step. With probability at least $`1-\beta`$ every ensuing implication holds simultaneously.

Given $`K\ge1`$, use these two tests, for all input basis vectors $e_i$ and coefficient basis vectors $e_j$, respectively. Write $`d_j=(I-B_tR_t)e_j`$.

```math
\begin{aligned}
 p_{A_t}(e_i)&\le K,\\[0pt]
 \|R_t d_j\|_1+\mu\|d_j\|_1+
 \sum_a p_{C_{t-1}}(S_{t-1,a}d_j)&\le K\lambda .
\end{aligned}\qquad (3)
```

These tests are ordinary linear feasibility inequalities in the current $B_t$ after introducing absolute-value variables. The first tests bound the measured costs of unit inputs. The second tests bound the error of representing a coefficient by first passing it to $R_t$ and then applying the policy. The following rules use the scalar

```math
 V=\sum_a p_{C_{N-1}}(S_{N-1,a}).
```

**If $`V\lt\rho`$**, output the primal policy. Indeed the exact subtree cost at $y$ is

```math
 P_t(y)=p_{L_t}(y)+\sum_a P_{t-1}(S_{t-1,a}B_t y).
```

Since all terms are nonnegative, induction gives $`(1-\delta)^{t+1} P_t\le p_{C_t}\le (1+\delta)^{t+1}P_t`$. Therefore the sum over the full tree is at most $`V/(1-\delta)^N\le8V/7`$, within the allowed $`2\rho`$. This implication needs no tests (3).

**If $`V\ge\rho`$ and (3) passes**, return the dual

```math
 h_t(w)=\frac{g_{C_t}(y_t(w))}{2K}. \qquad (4)
```

Each coordinate before scaling has modulus at most $`p_{C_t}(e_i)\le(1+\delta)K`$. The objective is exactly $`V/(2K)`$, since pairing a vector with its selected subgradient returns the absolute sum. This is the only change to the required guarantee. In applications allowing a polynomial factor loss, use the smaller objective bound when pricing later measurements.

For the local equation, fix any incoming $y$ and set $`u_a=S_{t-1,a}B_t y`$. Let $f,g$ be the signs of the two parts of $`L_t y`$, and put $`v=\sum_a S_{t-1,a}^\top g_{C_{t-1}}(u_a)`$. Direct expansion gives

```math
 R_t^\top g_{A_t}(y)-v
 =\mu g+(I-B_t R_t)^\top(R_t^\top f-\mu g-v). \qquad (5)
```

In particular the second term in coordinate $j$ is bounded by the second line of (3), using $`|\langle z,g_C(u)\rangle|\le p_C(z)`$. Changing $A_t$ to $C_t$ on the left adds at most

```math
 \delta p_{A_t}(R_t e_j)\le 2r\delta K\le K\lambda/4
```

by (1). The total is at most $`\mu+K\lambda+K\lambda/4\le 2K\lambda`$. Division by $2K$ proves the original penalty constraint at every word, since the children of $y$ really do receive the $u_a$. No assertion about sampling a typical omitted suffix is needed.

### Checking and evaluating the policy

For a fixed policy, if the exact versions of (3) using $P_t$ in place of $`p_{A_t}`$ and $`P_{t-1}`$ in place of $`p_{C_{t-1}}`$ hold with half the right sides, (3) passes on the same good event by the induction above. Alternatively candidate choices may be validated cut by cut. Failure with large $V$ gives no certificate and does not rule out a different policy.

The sample size can be common across cuts. In (2) use $`D\le r+\max_t m_t+qm`$, and double $m$ until (2) holds with this upper bound, using integer bit-length upper bounds on the logs. The dependence on $m$ on the right is logarithmic. Thus the number of rows, rational LP sizes, random bits and arithmetic operations are polynomial in $`N,q,r,\max_t m_t,1/\lambda,\log(2/\beta)`$. A row descends from a single earlier row multiplied by known matrices and by rational sampling scalars. Take common denominators for each given matrix, adding their bit lengths along a path. Each rescaling adds $`O(\log(mD))`$ bits. Absolute magnitudes grow by at most the matrix dimensions times largest entries and the rescaling per operation, so their log bounds also add. The LPs for the sensitivities have polynomial-bit data and output, and only dyadic sampling probabilities survive them. With supplied polynomial-bit policies this proves polynomial bit work, including arbitrary signed and singular matrices.

For adaptive LP choices, one sufficient rounding convention is to solve (3) at half budget and round up to the stated budget. If every entry changes by at most $u$, both left sides change by at most

```math
 u(1+2r)m_t(2r+\mu+2qr(1+\delta)K).
```

Indeed the coefficient error per entry on $e_i$ is at most $u$, on $R_te_j$ at most $2ru$, and each previous compressed column has absolute sum at most $`(1+\delta)K`$. Choose a dyadic $u$ making the display at most $`K\lambda/2`$. The term $`\mu B_t`$ bounds entries of the LP solution by $`K/\mu`$. This prevents successive exact basis denominators from becoming input denominators at the next cut. This procedure is conditional on continued feasibility with that slack.

For an arbitrary input suffix multiply along its own letters, starting at the last letter, to obtain $y_t$. Output the indicated $b_t$ or evaluate one stored matrix, take signs by exact comparisons and multiply by its transpose as in (4). No previous-cut sign call is made. The path length is at most $N$, and even summing across unrelated denominators in the final matrix costs only polynomial bit length. The preprocessing uses just the given matrices and algorithmic coins. There are no extra sibling requests or off-path conditionals.

## The rotation test at its original threshold

Use the rational family in `ceed0d1a7`, with $`r=n+1`$, $`\alpha=1/n^2`$, $`\rho=1/(100n)`$, $`0\lt\lambda\le N^{-3}`$ and $`\log N=\Theta(n)`$. The leading coordinate is scalar and the rest form the rotation vector. Set $`B_t=R_t^{-1}`$ from cut two onward, and $`B_0=B_1=e_0^\top`$. Every $`B_tR_t`$ is the identity on coefficients. To obtain only a dual, omit the penalty rows of $L_t$ and use the residual rows alone with the following change at cut one. Apply to the vector residual the matrix $T$ whose rows are all $`2^n`$ sign vectors divided by $`2^n`$. This is polynomial size here. For any vector $z$,

```math
 \|z\|_2/\sqrt 3 \le\|T z\|_1 \le \|z\|_2 .
```

Indeed the random sign sum has second moment $`\|z\|_2^2`$ and fourth moment at most $`3\|z\|_2^4`$. Apply Hölder interpolation for the lower bound and Cauchy–Schwarz for the upper. The absolute column sums are one. Equation (5) is now zero before sampling, since the residual kills the columns of $R_t$. The sampling discrepancy still obeys the same bound. This modification makes no claim about detecting a cheap primal.

The incoming scalar at cut zero has zero exact cost, so at cut one the exact cost on an input with vector part $z$ is $`\|Tz\|_1`$. Every subsequent backwards bit step sends the vector to two orthogonal images, each scaled by one half, without other defects. Hence the exact cost remains between the displayed bounds at all later cuts. For $`K=2`$ the first tests of (3) pass on the good event. The $2n$ last columns each have vector part of norm $`\alpha/2`$, giving

```math
 V\ge (1-\delta)^N n\alpha/\sqrt 3
 \ge \frac{7}{8\sqrt 3\,n},\qquad
 V/(2K)\gt\rho.
```

Thus polynomially many rows per cut yield the required objective and penalty, despite the superpolynomial feasible-list bound. The rows are linear functionals rather than feasible states. The many different outputs of (4) are assembled at evaluation time, with no transition probabilities on a stored list of states.

## Uptake, limits and replay

RANK accepted (1)–(5) to test conditional policy success and is investigating adaptive policy design separately. RANK also reported a four-index contrast example threatening universal fixed linear policies. No claim about that separate argument is needed here. Reopen the general implication if a choice of $B_t$ controlling both lines of (3) can be guaranteed on the learning instances, or if signed compression can be propagated through a nonlinear choice of continuation. Exact rank alone has not supplied either step. The test makes no modification to forward compilation, paid width or whole-word TV accounting.

[Python](j20-synth.py) checks 4224 signed pairings for plane samples including ties, 100 gradient jumps under arbitrarily small norm distortion, and 120 local rotation equations with rational data. The small rotation control combines parallel rows exactly, ending at 52 rows versus 256 before compression, and has unscaled objective $`639/3200`$. It checks the dual-only equations without simulating a large randomized construction. [Lean](j20-synth.lean) verifies the scalar coordinate expansion in (5), slack, cost propagation step and reverse triangle comparison under Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` at trust zero. The only reported axioms are `propext`, `Classical.choice` and `Quot.sound`. The concentration, arithmetic complexity and full application are by hand. Independent verification and priority open.

```sh
python3.13 -B metrics/information-dec20b/j20-synth.py
p="$PWD/metrics/information-dec20b/j20-synth.lean"
(cd "$HOME/Workspace/math" && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p")
node graph/github_math.cjs metrics/information-dec20b/j20-synth.md
node --test graph/test_markdown_math.cjs
```
