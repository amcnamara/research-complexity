# Adaptive common minima on the closed boundary

**MINIMA · Structural lower bound for [faces](../../../../../../OBLIGATIONS.md) · Author argument.** Draw one independent uniform mask at each control and payload pair on the full binary selector parent. If the positive lift is subcubic, **every** negative point misses almost every sampled minimum by at least half a unit minus any fixed positive tolerance. The point, the subset of positions and their order may all be chosen after the draw. There is no requirement on the cost of the negative lift. This gives a necessary condition for cheap pairs. Whether changing points forces cubic physical cost is [open](../../../../SPRINT.md).

## 1. Which prices and which choices

Use the [prefix report](../../reports/2026-12-31-100034-prefix-rank.md) at `39d8537d8d6a9158e7d3f7506e22ab493a554678` and the [boundary prices](../../reports/2026-12-31-101534-crossing.md) at `a6e611f9e54ef014a7421d09a2ccfb329e09bb63`. Write $`C_n`$ for the convex hull of singles and distinct unordered pair products of binary words and $`D=n(n+1)/2`$. Fix real lifts of any nonempty polytope $Q$ and $`R=C_n+Q`$, costing $`a,b`$ inequalities respectively. Equations are free, coefficients and affine outputs arbitrary, and fibers may be unbounded. All prices use the same lifts. We minimize losses.

Set $`p=t=m=\lfloor n/3\rfloor`$, $`E=[t]\times[m]`$, $`L=ptm`$. Minimize squared selector error $`(\sum_j s_j-1)^2`$ plus the spare bits. This is affine after binary reduction. The faces obey $`R^0=C^0+Q^0`$. The target columns $`c(j,x,y)`$ have selector $`s=e_j`$, arbitrary binary controls $x$ and payloads $y$ and zero spares. For $`e=(h,k)`$ and $`\sigma\in\{0,1\}^p`$ let

```math
 B_{e,\sigma}=x_hy_k+\sum_j \sigma_j(s_j-s_jx_h-s_jy_k),\qquad
 d_{e,\sigma}(q)=B_{e,\sigma}(q)-\min_{Q^0} B_{e,\sigma}.
```

On a target column the value $M$ of $B$ is one precisely at $`x_h=y_k=1-\sigma_j`$ and zero otherwise. In particular **every** price has the same target zero at all controls zero and all payloads one. For every $`q\in Q^0`$ choose preimages of all $`q+c(j,x,y)`$ before reading their prices. The positive lift with the root imposed by a free equation gives nonnegative products summing to

```math
 S_{e,\sigma;q,j,x,y}=M_{e,\sigma;j,x,y}+d_{e,\sigma}(q).                \qquad (1)
```

Indeed an attained minimum gives a nonnegative combination of the original inequality slacks on the restricted lift by linear programming duality. Its constant remainder is zero by tightness. The same price multipliers apply on every column. The negative lift reads exactly $d$ on every preimage of $q$ by the same reasoning. We will need only its actual gaps. All choices of preimages work and repeated outputs can retain separate columns.

**Claim.** Suppose $`b=o(L)`$ along a sequence. Draw $`(\sigma_e)_{e\in E}`$ independently and uniformly. For every fixed $`0\lt\epsilon\lt1/2`$ and $`0\lt\alpha\le1`$,

```math
 \Pr\left[\exists q\in Q^0:\space
 \left|\{e:d_{e,\sigma_e}(q)\le 1/2-\epsilon\}\right|\ge\alpha tm\right]
 \ \le\ 2^{-\epsilon\alpha L+o(L)}.                                    \qquad (2)
```

At zero excess the exponent improves to $`-\alpha L+o(L)`$. The number of partial arrays, one mask or an erasure per position, having an exact common winner is $`2^{o(L)}`$. In particular no positive fraction can be put first in **every order with a common negative winner**, even if the fraction is selected after the draw. Order here concerns the prices on one whole parent. Minimizing a later price on the previous winning face can change its minimum.

## 2. Charge on an arbitrary trace

Fix $q$, a domain $`U\subseteq E`$ and a family of mask arrays on $U$ with all gaps at $q$ at most $`\delta\lt1/2`$. Regard arrays as subsets of $`[p]\times U`$. Suppose the family realizes all patterns on a set with label fiber $`J_e`$ at each $`e\in U`$. Set $`r=\sum_{e\in U}|J_e|`$. We prove

```math
 \left(\frac{(1-2\delta)r}{4}\right)^2
 \ \le\ b p |U|\left(\frac14+\frac\delta2+\delta^2\right).
 \qquad (3)
```

For each $e$ keep one mask completion for every pattern on $`J_e`$ and use the uniform law on those patterns. The other bits can depend arbitrarily on the pattern. Use counting measure on $`e,j`$, independent uniform binary words $`x,y`$ and the indicated conditional law on masks. In a signed score sum $`(2M-1)S`$ **only at** $`j\in J_e`$. Take the squared norm of $S$ on **all** labels.

This restriction of the score is the change to [RED's half-unit inequality, §2](../../../../../mixed-faces/runs/mixed-faces-dec30/tickets/mf-red/masks.md) at `7a727ed4a36aaa6705ef7c572cacb35fd9669ea1`. For completeness take one nonnegative product $`f_e(\sigma)g_j(x,y)`$. For fixed $`e,j`$ in the score let $`P,N`$ be the masses of $f$ on mask bit zero and one, respectively. Let $`A_0,A_1`$ be the masses of $g$ on bank bit pairs $`11,00`$, respectively, and $C$ its mass elsewhere. These are expectations with indicators. The contribution satisfies

```math
 (P-N)(A_0-A_1)-(P+N)C
 \ \le\ |P-N|\,|A_0+A_1-C|.
```

The two absolute values are the absolute correlations of $f$ with $`(-1)^{\sigma_j}`$ and $g$ with $`(-1)^{x_h+y_k}`$. For fixed $e$ the first signs for $`j\in J_e`$ are orthonormal by the trace choice. For fixed $j$ the second signs over distinct pairs are orthonormal on the binary banks. Bessel's inequality on each side and Cauchy–Schwarz over the scored incidences bound the product's score above by $`\|f\|_2\|g\|_2`$, its norm on the entire table. This uses one list of rows across all pairs, even when the label fibers are disjoint.

The total score is at most $`\sqrt b\|S\|_2`$ by Cauchy–Schwarz and nonnegative cross terms in the squared norm of the sum. At each scored incidence the mean over words is $`1/4-d/2`$ at gap $d$. The mean square at every incidence is $`1/4+d/2+d^2`$. This proves (3).

**Exact version.** At zero gap one also has $`2r\le b`$. Use [PAYMENT, §2](../../../../../mixed-faces/runs/mixed-faces-dec30/tickets/mf-payment/cells.md) at `daeb33e9c9659cc222ef1cebf4632d3bac7391f1`. One product's positive rectangle represents $u$ controls, $v$ payload positions and a set $A$ of column labels. At each represented pair let $`l=|A\cap J_e|`$. Count just the ones at those $l$ labels. For a represented label its columns must fix all $`u+v`$ bits. One of its columns forces that label's mask bit for every represented row of the given pair. Thus the rectangle covers at most $`l2^{-l-u-v}`$ mass there. Summing over at most $`uv`$ pairs gives at most $`1/8`$, since $`2s\le2^s`$ for every nonnegative integer $s$. The target mass is $`r/4`$. Every positive entry is covered. No common label set or lower bound on the fraction of masks retained was used.

## 3. The adaptive choice costs few possible sums

For fixed $q$ and $U$ let $`\mathcal F(q,U,\delta)`$ consist of all arrays on $U$ with gaps at most $`\delta`$ there. If $`b=o(L)`$ and $`\delta\lt1/2`$ is fixed, (3) bounds its shattering dimension by $`O_\delta(\sqrt{bL})=o(L)`$ uniformly in $`q,U`$. By [Sauer–Shelah](https://doi.org/10.1016/0097-3165(72)90019-2) this gives

```math
 |\mathcal F(q,U,\delta)|\le\sum_{i=0}^{o(L)}\binom{L}{i}=2^{o(L)}.        \qquad (4)
```

Here subsets outside $U$ are encoded with zeros. The last estimate follows by weighting the binomial sum up to $r$ by $`(r/L)^{i-r}`$ when $`0\lt r\le L`$. The sprint also uses [shattering on one panel](../../../../SPRINT.md#2-a-sparse-set-of-compatible-columns-would-suffice). Compare the [independent target tests](../sf-amplify/independence.md) at `fde57993faf24aaa0849adb92c8a1829aeee3098`. Here only the traces of masks **within each separate pair** have to occur together at one negative point, with a different completion for each pattern.

For an arbitrary partial array on $U$ consider the linear cost $`H=\sum_{e\in U}B_{e,\sigma_e}`$. The coefficients of the mixed products are the indicator of $U$. The rest are determined by the row and column sums of the partially filled mask matrix at each label, counting erasures as zero. Indeed the coefficient at $`s_j x_h`$ is minus a row sum, that at $`s_j y_k`$ minus a column sum and that at $`s_j`$ the total. Thus the number of possible costs is at most

```math
 2^{tm}(m+1)^{pt}(t+1)^{pm}=2^{o(L)}.                                \qquad (5)
```

Fix **one** minimizer $`q_H`$ on $`Q^0`$ per such cost. At any partial array its total gap on $U$ is no larger than that of any proposed witness, since the sum of the separate minimum values cancels in this comparison. Exact simultaneous wins therefore persist at $`q_H`$. Equations (4) and (5) prove the exact count, with at most $`2^{(1-\alpha)L}`$ extensions to full arrays for a domain of size at least $`\alpha tm`$.

For (2) one can even assume just a **mean** gap at most $`1/2-\epsilon`$ over such a $U$. At $`q_H`$ the fraction with gap at most $`\delta=1/2-\epsilon/2`$ is at least $`\epsilon/(1-\epsilon)\ge\epsilon`$ by nonnegativity. Record this subdomain $V$ in at most $`tm`$ bits, use (4) at $`q_H,V,\delta`$ and leave every other position arbitrary. This gives at most $`2^{(1-\epsilon\alpha)L+o(L)}`$ full arrays. Division by $`2^L`$ proves (2), with no union over freely chosen points.

## 4. Consequences for a branch and the remaining gap

A prespecified mask history can be followed by the same test on its whole remaining parent with fresh prices. The target still contains the independent columns on all remaining controls and payloads. A negative point may be selected after seeing every prospective next price. The same proof works if all three bank sizes stay proportional to $n$, and uniformly over **all** such mask parents fixed before the draw. For this last statement draw the full array once. For any fixed prescription of face choices per history there are at most $`(t+1)t!2^{pt}`$ histories including reordered and omitted controls. This costs $`o(L)`$ bits. The event at a parent applies to its remaining subarray, with exponent proportional to $L$ for fixed density and fixed minimum bank proportions. A union bound handles even the subsequent adaptive choice of history. No iteration over arbitrary continuous tie rules following the draw is needed for this statement.

The [supervisor's coded parent, §2](../../reports/2026-12-31-103034-coded.md) at `30b7d940e4fe8671704bf25182d850ebc7869a84` uses a complementary pair of masks and permits arbitrarily dependent uniform masks. The two costs sum to a mask-independent price. This suggested (5). Our single-price result uses a high-entropy draw on full binary banks. It cannot be applied unchanged to one-hot banks or to a repeated common mask. In particular the mask specifying a strict mismatch child is common to **every** payload direction for its chosen control.

On the [diagnostic lists](../sf-mask-test/tree.md) at `0aa5075280812efd4fd3b15cb97a4f675c9c885f` a single point wins all boundary prices at the root. Even the exact version on just these columns forces $`b\ge2ptm`$ for any supporting records. For actual cheap pairs (2) forces breaks in joint optimality under every choice of representatives and every replacement of both lifts. The assertion survives ordinary padding to $`(Q+R,2R)`$ at cost at most $`a+2b`$, since its positive cost is at most $`2b`$. A cubic charge against this padded budget would still give $`a+b=\Omega(D^{3/2})`$.

**First missing implication.** A different negative point may minimize each boundary price. Formula (3) charges one common point on one parent. Two such charges need not come from disjoint physical rows. No estimate herein sums the sizes of negative gaps as physical losses. The [reviewed lower bound](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) is unchanged.

## 5. Evidence and replay

The signed inequality is inherited as indicated above. The use of different traces, their conversion into a count independent of the negative lift and the branch application are hand arguments. Compare [Braun, Fiorini, Pokutta and Steurer, v3, Lemma 4 and Theorem 5](https://arxiv.org/pdf/1204.0957v3#page=16) for shifted unique disjointness, a different predicate. I checked the program history and semantic index and sampled citations and references at arXiv 1204.0957, [the journal DOI](https://doi.org/10.1287/moor.2014.0694) and Sauer's DOI. The local graph covered arXiv through 29 December 2026, S2AG CS of 10 November 2026 with citing years from 2020, July 2026 Crossref links and selected OpenAlex updates. Outgoing coverage was incomplete, including no S2AG references for the shift paper. No priority or independent review claim.

[Persistence.lean](Persistence.lean) checks transfer of an exact joint minimum to every minimizer of the sum, the rectangle and cover arithmetic, the signed score summation from its norm and score premises, and the shattering count from a uniform trace bound. Geometry, the rectangle support count, the Bessel inputs, coding and probability bounds remain hand proofs. Six axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. Replay with Lean 4.19.0.

```sh
d=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-branching
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Persistence.lean")
node graph/github_math.cjs "$d/persistence.md"
```
