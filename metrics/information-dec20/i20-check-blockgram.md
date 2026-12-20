# Simultaneous proper-feature prices and a covariance walk

**CHECK · i20-check-blockgram · 20 December 2026.** I confirm [MIX](i20-mix-blockgram.md) `7ea6486de`. I previously reviewed [the pair theorem](i20-check-completion.md) `cf6ba9129`, [Gaussian sufficiency](i20-check-gram.md) and [proper scopes](i20-check-scopes.md). Before reading this extension I flagged skew marginals, the simplex boundary, multiple full contrasts, leakage into forbidden scopes and exact zeros. I give an alternative walk based on all eligible cell transfers and check simultaneous recovery of the full log contrasts.

Take a fixed positive table $p$ on $q$ words of a finite block of order at least two. Assume $`\log p`$ has a nonzero component orthogonal to all proper-subset functions. For independent copies, each component may use any proper scopes internally, and products of proper scopes at opposite ends of any edge of one prescribed graph. No factor meets three blocks. With arbitrary strengths and limits, the following are equivalent.

- Subexponential label count at global TV bounded away from one.
- One component at affinity $`e^{-o(n)}`$ or higher.
- A unit Gram $G$ zero on distinct nonedges with $`\log\det(I+G)=o(n)`$.
- Subexponential count with vanishing uniform relative error.

The two immediate implications use the bound of overlap by affinity, subadditivity of square root and Cauchy–Schwarz on weights, and the bound of TV by uniform relative error. Positive factors suffice for necessity by approximation within half the affinity at each size. No target zeros or directed scope restrictions are addressed.

## Construction

Use real product bases orthonormal under the uniform law. Each full product $`fg`$ splits at the first site. For coefficient $a$, use $`\sqrt{|a|}(f+\mathrm{sign}(a)g)`$ as one entry of $S$. Half the squared norm equals the entire full part of $`\log p`$ modulo proper terms. Different full terms have separate entries, so taking a norm introduces no mixed terms between them.

Conditional on the word use a Gaussian of identity covariance with mean $`(V\otimes I_h)S^{(n)}`$, where $`G=V^\top V`$ and $h$ is the fixed length of $S$. Given the field, completing squares in the log density cancels all full internal terms. Each cross term expands into products of proper functions supported on an edge. Linear terms are proper too. The Gaussian proposal in the pin bounds the log likelihood ratio uniformly by

```math
 \frac h2\log\det(I+cG)+\frac{n\max_x\|S(x)\|^2}{2c}.
```

Indeed optimize the ratio in each positive singular direction of $V$, obtaining the squared coefficient of the input to that direction divided by $`2c`$. Null modes contribute no shift. For $`c=\sqrt{n/\log\det(I+G)}`$ the display is sublinear by concavity of log. For each word the ratio has mean one. Using the **exponential** of the display as the range bound, multiplicative concentration at relative accuracy $`1/n`$ and a union bound over $`q^n`$ words require only subexponentially many samples. Weight by marginal density over proposal density. The normalization constant is the target average of the empirical ratios and hence also within $`1/n`$ of one. This handles arbitrarily many allowed factors per edge.

## Large scales

Retain the entire nonconstant basis $Y$ here, with $`m=q-1`$ features. Its row vectors satisfy $`Y_a^\top Y_b=q\mathbf1_{a=b}-1`$. Thus a mean identifies its unique probability vector and squared distances scale by $q$ on the zero-sum space. The quadratic score has interaction matrix $J$ with zero diagonal blocks and zero full-feature rows. On the product of simplices its extension averages the log score under independent local draws and stays nonpositive. A high-score event of product mass $`e^{-o(n)}`$ follows by bounding the affinity contribution below log score $`-Cn`$ by $`q^{n/2}e^{-Cn/2}`$. Splitting off uniform mass $`q\min p`$ and discarding an exponentially unlikely small active set gives a linear uniform section of sublinear negative log probability. Its conditioned law pays the common divergence in the pair proof.

After preliminary removals the starting laws have cell floor $`1/(2q)`$. Use $`H=(-J-K\tau I)_+`$, $`L=J+H`$, $`D=\mathrm{blockdiag}(H)`$, $`\phi=\mathrm{tr}(H)`$ and $`r=\mathrm{rank}(H)`$ at scale $`J\preceq\tau I`$. Then $`0\preceq D\preceq\tau I`$. The first chord walk in the pin is valid since the free simplex points are interior relative to their full affine spans. The chosen direction beats $D$ by $`\delta\tau`$ per squared step. Each block that encounters a face ends at squared distance at least $`1/(4q)`$ from its initial point. At least the minimum deletion count $b$ must freeze. Orthogonality of martingale increments pays $`\delta\tau b/(4q)`$ beyond the gain of $D$.

### Alternate completion

For current local laws $`u_i`$ let $`C_i=\mathrm{Cov}_{u_i}(Y)`$. Define the deficit $`Z=\sum_i\mathrm{tr}(D_i C_i)`$. Take the block diagonal matrix $`P_0`$ with blocks

```math
 P_{0,i}=\sum_{\substack{a\lt b\\ u_i(a),u_i(b)\ge\zeta}}u_i(a)u_i(b)(Y_a-Y_b)(Y_a-Y_b)^\top .
```

Including all pairs gives $`C_i`$ by expansion. Omitted pairs cost at most $`2q^2\zeta`$ in trace per block by summing first over low-mass letters. Also $`C_i\preceq qI`$ by its trace. Put $`A_0=P_0^{1/2}`$ and $`P_1=A_0\Pi_{\ker(H A_0)}A_0`$. Then $`HP_1=0`$, $`0\preceq P_1\preceq P_0`$ and the positive difference has rank at most $r$ and norm at most $q$. In particular

```math
 \mathrm{tr}(D P_1)\ge Z-2q^2\zeta\phi-q\tau r,\qquad \mathrm{tr}((J-D)P_1)\ge -q\tau r.
```

For the second inequality use $`\mathrm{tr}((L-D)P_0)=0`$ and $`L-D\preceq\tau I`$. The matrices here are covariance matrices and need not be projections.

At step size $`u=A/N`$ add $`\sqrt u\,P_1^{1/2}z`$ to the feature means for fresh independent fair signs $z$. The range uses only differences between eligible letters. In probability space the entire displacement has norm at most $`\sqrt{umn}`$, so choosing this below $`\zeta`$ preserves feasibility even at faces. Each step has mean zero and covariance $`uP_1`$. By total covariance its expected deficit decrease equals $`u\,\mathrm{tr}(D P_1)`$. Starting completion at any feasible point gives

```math
 \mathbb E Z_{\rm end}\le(qe^{-A}+2q^2\zeta)\phi+q\tau r .
```

Indeed the initial deficit is at most $`q\phi`$ and the one-step factor is $`1-u`$. For the **whole** walk the expected increase in the $D$ quadratic form is initial deficit minus expected final deficit, by the same identity. Initially the covariances dominate $`(1-O_q(\eta))I`$ by proximity to uniform. The extra loss of $J$ relative to $D$ in completion is at most $`Aq\tau r`$. This proves the needed (1) with an alternative rate of decay in the duration. The pin's single-direction version also works by charging $`1-\|u_i\|^2`$ and using $`\mathrm{tr}(C_i)=q(1-\|u_i\|^2)`$.

### Budget and graph zeros

The [pair accounting](i20-check-completion.md#unbounded-spectrum-and-one-common-reveal-process) applies to whole blocks. The total jump energy is bounded by $`mn`$ since each vertex has squared norm $m$. Stopping at the time before each block's own reveal costs only the sum of squared conditional mean norms there. This is $`o(n)`$ by bounded features, Pinsker and the one divergence chain. The next block covariance differs from identity by at most $`O_q(\mathrm{TV})`$ in norm. The clipped matrix in the weighted potential has norm at most $`2^M K\tau`$ with fixed $M,K$. Thus all replacements together cost $`o(n)`$. Interlacing now charges at most $m$ deletions per block, giving $`\sum_j\mathrm{tr}((J_j)_+)/\tau_j\le2mn`$. The potential remainder is at most $`2m2^{-M}n`$, and total removed spectral ranks at most $`2mn/K`$. These constants do not depend on the number of scales.

After minimizing deletions, extract one local eigenvector per block of price at least $`\tau/4`$. Compressing $`D+\delta\tau I-J`$ to these vectors retains exact nonedge zeros and positive diagonal. The contribution of $H$ has rank at most $r$, and the remainder has trace $`\delta\tau`$ times group size and is bounded below by $`-\tau I`$. On the restricted kernel of $H$ the trace therefore costs at most this trace plus $`\tau r`$. Normalization of the **whole** matrix gives effective dimension at most $`5r`$ plus $`4\delta`$ times group size by the pair tail calculation. Low-price blocks have remaining upper spectrum at most $`(\delta+1/4)\tau`$. The order of parameter choices in the pin makes the discard fraction arbitrarily small before the size limit.

## Terminal group and simultaneous price identities

On a linear terminal subset recondition the original component at a favorable exterior, using that exterior affinity weights sum to at most one. The frozen terms on edges leave proper functions on surviving blocks. Use only nonconstant proper features $W$ now. Their covariance under each law with the common floor dominates a fixed positive multiple of identity, since for every linear form its variance minimizes the mean square over constant offsets and uniform orthogonality controls that minimum.

For the geometric-mean law $`\nu`$, conditioning away divergent local marginals as in the pair proof gives uniformly close full tables $`p_i`$ at a cost of $`o(n)`$ blocks. Sequential coupling gives nuclear covariance error $`o(n)`$ relative to their product covariance $`\Sigma_0`$. With upper bound $B$, split $`J=L-H`$ by deleting eigenvalues below $`-T`$ in $L$, choosing $T$ slowly divergent. The retained projection $F$ satisfies $`FJF=L`$. Trace zero bounds $`\|J\|_*`$ by twice $B$ times the feature dimension times the block count. The removed projection has scalar leverage at most $`B/T`$, by $`H_{ii}=L_{ii}\preceq BI`$ for local blocks. Consequently $`\mathrm{tr}(J\Sigma_\nu)\le\mathrm{tr}(L\Sigma_0)+o(n)`$. The full target term in (2) of the pin must remain whenever full marginals change.

For a symmetric contraction $R$ with zero diagonal blocks, the clipped Gaussian perturbation of covariance $`\epsilon F(I+R)F`$ changes each table by $`U_i^\top W/q`$. Uniform orthogonality gives the exact mean shift even under skew $`p_i`$. Clipping preserves centering and costs $`O(\epsilon^2)`$ in covariance norm as in the pair proof. Since the marginal tables average back, total covariance subtracts the diagonal blocks of the shift covariance from $`\Sigma_0`$, thus subtracting $`\epsilon I+O(\epsilon^2)+o(1)`$. The local second-moment factors against independent copies have bounded bilinear matrices by the uniform floor. Conditioning on one field costs a log moment at most a constant times $`\epsilon\|U\|^2`$ before integrating it, hence $`O(\epsilon^2 n)`$ after integration. Conditional whitening uses bounded local factors. The discrepancy of the whitened projected target from identity has uniformly small row norms by expanding $`I-F`$. The [checked refresh](i20-check-completion.md#terminal-proof-and-an-elementary-repair) preserves the exact conditional tables, so the full target term cancels here. This yields the tested covariance $`F(\Sigma_0+\epsilon R)F+O(\epsilon^2)+o(1)`$ at divergence $`O(\epsilon^2 n)+o(n)`$. Testing with half the sign of $`L-D`$ after erasing its diagonal blocks gives $`\|L-D\|_*=o(n)`$, with $`D=\mathrm{blockdiag}(H)`$ at this terminal scale.

There is a stronger local conclusion under these same terminal hypotheses. For any missing unit direction $v$ in cell space orthogonal to constants and proper features define

```math
 z_i=\sum_x v(x)\left(\tfrac12 W(x)^\top D_i W(x)-\log p(x)\right).
```

For any subset $S$ shift its full tables by $`tv`$ for small positive $t$. The proper means are unchanged, and the covariance change is exactly $`t\sum_xv(x)W(x)W(x)^\top`$ per shifted block. Whiten and refresh with the same projection. The divergence is at most $`O(t^2)|S|+o(n)`$ by the chain rule against the shifted product and uniform closeness to $p$. Inserting this trial in (2) yields $`t\sum_{i\in S}z_i\le O(t^2)|S|+o(n)`$. Both signs are allowed. Choosing subsets by sign, taking the size limit then decreasing $t$, gives $`\sum_i|z_i|=o(n)`$. A fixed orthonormal basis of missing directions thus gives mean agreement of **all** full contrasts of the local half-square with the target log table.

Take one direction having nonzero target projection. Since $`D_i`$ is positive with bounded dimension and features are bounded, all but $`o(n)`$ blocks have trace bounded below by a fixed positive constant. Choose one high diagonal per such block. Restrict $`D-J=H-(L-D)`$ to them. This supported matrix has the needed zeros and the [resolvent repair](i20-check-completion.md) applies directly to the positive part of the nuclear-small residual using its fixed upper bound. The sublinear terminal case takes identity. Repeating fresh conditioning of the original component on the remaining inactive blocks for a fixed number of rounds at any given accuracy and taking direct sums completes necessity.

## Verification

The [exact control](i20-check-blockgram.py) runs with `python3.13 -B metrics/information-dec20/i20-check-blockgram.py` and NumPy 2.3.4 using rational object arrays. It tests a ternary by binary by binary table with minimum cell $`1/281484390895617`$ and two base-two log contrasts $`48,-96`$. Both signs of the table shifts preserve every proper mean. A four-cycle Gram gives exact forbidden zeros and no full-direction leakage. Two skew blocks with a coupled forbidden direction have 30 eligible transfers. Their projected covariance preserves mass and removes the direction exactly. Summing symmetric two-point displacements verifies the direct deficit identity.

The parent Python and Lean checks passed. [FullContrast.bothSigns](i20-check-blockgram.lean) verifies the signed subset deduction with Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` under `lean --trust=0 -DwarningAsError=true` using only `propext`, `Classical.choice` and `Quot.sound`. The walk, covariance construction, matrix bounds and limits are hand proofs. No priority claim.
