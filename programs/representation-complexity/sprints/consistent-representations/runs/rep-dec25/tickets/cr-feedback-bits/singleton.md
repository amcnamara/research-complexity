# Exact feedback with a bounded smaller first pool

MIX · cr-feedback-bits · candidate hand proof

Fix any integer $`a_0\ge1`$. If every first shot has a pool of size at most $`a_0`$, **even using both counts**, the exact feedback price for duration $`O(n^{3/2})`$ is $`\Theta(\sqrt n)`$. There is no restriction on second pools. The conclusion holds in particular for first shots isolating a single site. Hence any improvement to little-oh of square-root feedback in the unrestricted experiment must use growing smaller pools in the first batch.

For sufficiency use [the capped message](coding.md), moving the entire [group procedure](groups.md) into the second list. Its list was fixed by the partition and tape alone. The first list now contains only singletons and complementary counts. On code overflow abort everything remaining as before. Costs and the coupled success argument are unchanged.

## Changes in the angle test

Use [the path of priors and notation](angles.md#a-smooth-path-of-priors) including $`D=100(C_0+1)nN^2`$, but set $w$ to a **large constant** to be chosen after $`C_0,a_0`$. The physical and Fourier estimates still hold uniformly for $w$ sufficiently large. In the first batch enhance the smaller pool to individual bits. Keep the other pool split as before into sides and fillers. It has at least $`\lfloor n/20\rfloor-a_0\ge c n`$ active sites on **each** side. Pass only the original counts to the policy. Call the two parts of the enhanced first observation the labeled data and the dense counts. They are independent given angles, signs and tape.

Keep the per-coordinate charges $`v^3/k`$ and use $`k=1`$ for each labeled bit. Use $`T_0=(a_0+4)D/(nw^3)`$, bounding the total charges of either list. Take $w$ large enough that $`T_0\le\sqrt n`$. Reveal the angles at deterministic first charge above **one** to the test. Their prior score costs $`O(T_0)`$. We will recover the joint Fisher bound $`C(1+b+T_0)`$ with constants uniform for these $w$. The resulting test needs $`b=\Omega(N^2)`$. The main issue is that replacing $`1/\log n`$ by one in [the earlier simultaneous bound (4)](curvature.md#a-simultaneous-bound-for-the-record) is unjustified.

## Labeled observations give a cheap exceptional set

For a remaining coordinate let $`e_i`$ here denote its labeled charge, at most one. Let $`L_i(x)`$ be the log likelihood of the labeled observations at this coordinate as a function of a trial angle, with the true signs fixed. Define

```math
 U_i=\sup_x(|L_i'(x)|+|L_i''(x)|),\qquad
 F=\{i: U_i> B_0\}.
```

$F$ is fixed by signs, tape and labeled record, independent of the **trial** angles in every posterior differentiation. For a sufficiently large absolute $`B_0`$, uniformly at any true angles,

```math
 \mathbb E U_i^2\le C e_i,\qquad \Pr(i\in F)\le C e_i^2 . \qquad (11)
```

For details, the first three derivatives of a summand in $L_i$ are $`O(v)`$ on a hit and $`O(v^2)`$ on a miss by the physical bounds. At true angle $z$ the expected first derivative at $x$ is
$`(q(z)-q(x))q'(x)/(q(x)(1-q(x)))`$.
This and its next two derivatives are $`O(v^3)`$. For each fixed $x$ and derivative order one through three, the centered sum has independent terms bounded by an absolute $B$ with total variance $`O(e_i)`$. Its second moment is therefore $`O(e_i)`$. Its exponential moment for either sign at $`s\ge0`$ is at most
$`\exp(C e_i(e^{Bs}-1-Bs))`$,
by expanding each exponential, bounding moments of order $`m\ge2`$ by variance times $`B^{m-2}`$, and multiplying.

Bound each supremum by the value in absolute value at zero plus the integral of the absolute next derivative. Cauchy–Schwarz gives the first assertion. For the second, center before this step and pay $`O(e_i)`$ for the means. The sum of the four absolute terms with integration can be written as a fixed constant times an average of absolute centered derivatives. By Jensen its exponential moment after dividing by that constant is bounded by twice the preceding bound. Use $`s=B^{-1}\log(1/e_i)`$ and take the threshold sufficiently large. Zero charge gives $`U_i=0`$. This proves (11).

In particular $`\mathbb E|F|\le C T_0`$ and the entropy of $F$ given the tape is at most $`C T_0`$, by summing the binary entropies and using $`x^2\log(1/x)\le Cx`$ for $`0\lt x\le1`$. No index is sent by the protocol. The set is used in the proof.

## The projected direction

In [the regularized minimum](angles.md#a-regularized-direction-for-every-message) force $`y_i=0`$ also on $F$. Keep the second-charge zeros. Write $`\mathcal V`$ for the maximum of $`\|u\|^2+\|r_*\|^2`$ across the menu with this same $F$. It is fixed given tape, signs, angles and **only the labeled data**. Then

```math
 \mathbb E\mathcal V\le C(1+T_0+b). \qquad (12)
```

Indeed at fixed tape and angles, for each *fixed* set $f$ the trace in the exponential bound of (8) is at most $`C T_0+|f|`$. The log moment for the maximum has the extra term $`(b+1)\log2`$. To use $`F=f`$ under the actual conditional sign law add its KL divergence from the sign law given only tape and angles, by the entropy inequality. Averaging adds at most $`I(S;F\mid x,\mathrm{tape})\le H(F\mid\mathrm{tape})`$. Together with (11) this proves (12). This step avoids any independence assumption on the exceptional signs. As before $`\mathbb E\|A_1H\|^2\le C T_0`$ for the unprojected direction. Below we can charge a random factor of bounded conditional expectation from the dense data against either $`\mathcal V`$ or $`\|A_1H\|^2`$ by conditioning on the labeled data, signs, tape and angles.

## Dense counts have bounded maximal fluctuations here

Let $`G_d,B_d`$ be the score and negative log Hessian of the dense counts on the remaining coordinates. At fixed tape, signs and angles, even conditional on the labeled observations, there is a nonnegative random $R$ with $`\mathbb E R\le C`$ such that simultaneously

```math
 \|G_d\|_\infty^2\le R,\qquad
 J B_d J\preceq C A_1^T A_1+R I . \qquad (13)
```

Here is a proof using [the deletion estimates (3)](curvature.md#deletion-bounds). Write $`e_i^d`$ for the dense charges. Each is at most $`C T_0/n`$ and their sum is at most $`T_0`$.

* Each coordinate of the score, and each sum of diagonal terms $`q_i'' d_i`$ in the Hessian formula, is a sum of independent centered variables. Their single-pool fourth moments are at most $`C(v^6/k^2+v^5/k^3)`$ and their second moments at most $`Cv^3/k`$. The summed fourth moments of the coordinate sums, by expansion, are at most
  $`C\sum_i((e_i^d)^2+e_i^d/n)\le C(T_0^2+T_0)/n\le C'`$.
  Thus each maximum has bounded second moment.
* For each such pool use $`K,a`$ as in (3), with $`a_i=q'_i`$. Average $`K_{ij}`$ over ordered distinct pairs to obtain $`\bar K`$. At observed count $h$,
  $`0\le\bar K\le Ch/(kv)^2`$.
  Indeed the conditional off-diagonal covariances are nonpositive, and the sum of their absolute values is the sum of the conditional variances, at most $h$. The denominators are bounded below by $`c v^2`$.
* Subtract $`\bar K aa^T`$ from $`\mathrm{diag}(a)K\mathrm{diag}(a)`$ to obtain $W$. Then $`\mathbb E\|W\|_{\rm F}^2\le C v^5/k`$. For $`kv\lt1`$ this follows from the entry fourth-moment calculation in (3) and Jensen. For $`kv\ge1`$ the diagonal contributes at most $`C k v^8/(kv)^2`$. The off-diagonal entries of $K$ differ in mean square by at most $`C v^2/(kv)^3`$, since one can change one index at a time using the anchor difference in (3) and symmetry. Thus their scaled contribution is at most $`C k^2 v^{10}/(kv)^3`$. This proves the claim. Summing the **centered** independent $W$ gives expected squared Frobenius norm at most $`C T_0/n`$. For the sum of their expectations, discarding the subtracted positive rank-one expectations gives the upper bound by the Fisher matrices from (3), since the other diagonal term is centered. After scaling by $J$ this is at most $`C A_1^T A_1+C I`$ by (6).
* For the subtracted rank-one terms themselves, if $`kv\ge C_1\log n`$, the independent-bit upper tail gives $`h\le C kv`$ simultaneously except with probability $`n^{-40}`$ for large $`C_1`$. Thus their scaled sum on this event is bounded by $`C A_1^T A_1`$ as in (6). On the exceptional event use $`h\le k`$, giving norm at most $`Cv^2`$ per term and hence negligible expected exceptional norm. For $`kv\lt C_1\log n`$, $`t\le C w\log n`$ since $`k\ge cn`$. The same deterministic $`Cv^2`$ bound summed over these shots costs at most $`C D\log n/(n^2 w)=o(1)`$ at fixed $w,C_0$.

These four estimates prove (13). The full first score still obeys $`\mathbb E\|G\|^2\le C T_0`$ by (3).

## Finish the posterior bound

Use [the derivative and score calculation (9)–(10)](angles.md#derivative-cost-under-selection) with the additional fixed zeros. Their derivative cost is $`O(|F|)`$. On the free coordinates the labeled gradient and Hessian entries are bounded by $`B_0`$. Consequently

```math
 \sum_{\rm free} G_i^2 y_i^2\le C\|G\|^2+C(1+R)\mathcal V .
```

Its expectation is $`O(1+T_0+b)`$ by conditioning as in (12). This is the only use of the maximal gradient bound in (9). For the curvature term of (10), the scaled dense part is at most
$`C(\|A_1 H\|^2+\mathcal V)+R\mathcal V`$
by (13). The labeled part outside $F$ costs at most $`C\mathcal V`$. On $F$ we have $`u_i=H_i`$ bounded, so it costs at most $`C\sum_i U_i \mathbf 1_{\{U_i>B_0\}}`$, of expectation $`O(T_0)`$ by (11). This proves the required replacement of (7) in both integrations by parts. The second-list estimate (6) still holds, since additional zeros only reduce the diagonal charge on $y$.

The resulting full Fisher bound is $`C(1+T_0+b)`$. Squared TV between the endpoints is therefore at most

```math
 C K^2\left(\frac{w^2(1+b)}{N^2}
       +\frac{(a_0+4)(C_0+1)}{w}\right)
```

where $K$ is the fixed separation multiplier in the angle prior. Taking $w$ sufficiently large and constant gives the claimed lower bound from the same endpoint test. This restricted theorem uses the full first complementary count. For intermediate first pool sizes the labeled enhancement may multiply total charge by a growing factor, and the dense maximal estimate no longer follows from $`T_0^2/n`$.
