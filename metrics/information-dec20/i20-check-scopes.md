# Shared neighbors with dependent features inside a block

**CHECK · i20-check-scopes · 20 December 2026.** I confirm [MIX](i20-mix-scopes.md) `81534c225`. Prior exposure includes [my nested suffix review](i20-check-triangle.md) `cd7edc571` of `0ddfe3c92` and the common-neighbor result for pairs. I froze leakage between different subsets, dependence of the physical features and large common neighborhoods before reading this extension. The independent test replaces the response Walsh expansion by revealing auxiliary signs one physical block at a time.

For fixed $`d\ge2`$ let $p$ be a strictly positive law on $d$ visible signs with nonzero alternating log contrast. Inside a block permit any factors on proper subsets. Across an edge permit arbitrary factors meeting just those two blocks, each in a proper subset. Require each edge of the block graph to belong to at most a fixed $b$ triangles. With $`P=p^{\otimes n}`$, uniformly over graphs and factor strengths, every normalized component $Q$ satisfies

```math
\mathcal A(P,Q)=\sum_x\sqrt{P(x)Q(x)}\le e^{-cn}
```

for all sufficiently large $n$ and a constant $`c=c(p,d,b)\gt0`$. The graph may vary with the hidden label chosen before sampling. All other randomness is for drawing the specified visible component. No further latent variables are used.

## The two sets of signs

Put $`m=2^d-2`$. In one physical block write $Y$ for its $m$ nonconstant Walsh characters on proper subsets, and $\pi$ for the product of all $d$ signs. Expanding the **logarithm** of each positive factor gives a linear form in the concatenated features plus terms from the matrix $A$ supported strictly above the block diagonal, and a constant. A factor spanning two blocks contributes one character from each side in every mixed term. Products of factors add in this expansion. No three-block term or within-block full character can appear. For triples all nine pair-product couplings fit in the same six-by-six coefficient matrix. Zero factors are covered by adding a positive number before normalization and passing to the limit on each fixed table.

The vector $Y$ has only $`2^d`$ possible patterns. A trial with perturbed means must still be a law on the physical block. With natural entropy the derivative along $\pi$ at $p$ is $`-\sum_x\pi(x)\log p(x)\ne0`$. Choose a signed nonzero $\delta$ giving a positive law and strictly larger entropy. By continuity on a sufficiently small closed neighborhood of $p$, there exist fixed $`\eta,\alpha,\gamma\gt0`$ so for TV $`D(q,p)\le\eta`$ and every $`u\in[-1,1]^m`$,

```math
q'(x)=q(x)+\delta\pi(x)+2^{-d}\alpha u^\mathsf T Y(x)
```

is positive with entropy at least $`H(q)+\gamma`$. Uniformity follows from the bound $`|u^\mathsf T Y|\le m`$. Character orthogonality under counting measure gives unit mass and feature shift exactly $\alpha u$. No orthogonality under $q$ is assumed.

## A separate estimate of the response term

Fix any restricted symmetric coefficient matrix $K$ on the features of currently good blocks, with no diagonal blocks. Write $`r_a`$ for its scalar row norms and $`D=mb`$. For independent auxiliary uniform signs $z$ set $`f_a=\mathrm{sgn}((Kz)_a)`$, zero at ties. These signs only choose the vector of trial means. They can be independent because every vector in the cube is permitted. Each response has mean zero by global negation.

Reveal the auxiliary signs in whole blocks in any deterministic order. Write $`c_{aj}`$ for the change in the conditional expectation of $`f_a`$ on revealing block $j$. If $`a`$ belongs to block $i$, this increment vanishes unless $i$ is adjacent to $j$ by locality and independence of unrevealed auxiliary signs. Orthogonal increments yield

```math
\mathbb E f^\mathsf T K f=\sum_j\mathbb E[c_{\cdot j}^\mathsf T Kc_{\cdot j}],\qquad \sum_j\mathbb E c_{aj}^2=\mathbb E f_a^2\le1 .
```

At any fixed reveal and outcome keep only edges with nonzero product of their two increments and their weight. For an active row in block $i$, every retained neighbor lies in a block adjacent to both $i$ and $j$. The pair $i,j$ is itself an edge, hence at most $b$ such blocks and at most $D$ indices contribute. No condition on nonadjacent pairs was used. Cauchy–Schwarz bounds the retained absolute row sum by $`\sqrt D\,r_a`$. Symmetry and $`2|xy|\le x^2+y^2`$ therefore give

```math
|c_{\cdot j}^\mathsf T Kc_{\cdot j}|\le\sqrt D\sum_a r_a c_{aj}^2,\qquad
|\mathbb E f^\mathsf T K f|\le\sqrt D\sum_a r_a .
```

[Lean](i20-check-scopes.lean) checks the first inequality for each reveal given the local cardinality cap. This implies the parent's estimate including $`D=0`$. The bound depends on the number of triangles **per edge**, even if their total grows rapidly.

Take $`\lambda=1/(2(D+1))`$ and $`u=(z+\lambda f)/(1+\lambda)`$ on good blocks, zero elsewhere. The mean vanishes. Since $`K=A+A^\mathsf T`$ there and the diagonal vanishes, the two mixed terms and the response bound give

```math
\mathbb E[u^\mathsf T A u]\ge
\frac{2\lambda/\sqrt3-\lambda^2\sqrt D}{2(1+\lambda)^2}\sum_a r_a
=:c_D\sum_a r_a .
```

Indeed a sign sum of second moment $`r_a^2`$ has fourth moment at most $`3r_a^4`$ by expansion, giving first absolute moment at least $`r_a/\sqrt3`$ by interpolation. Also $`\lambda\sqrt D\le1/4`$, so $`c_D\gt0`$.

## Transfer to the original product and arbitrary fields

Suppose some sequence has affinity $`e^{-o(n)}`$. The normalized geometric mean $\nu$ has divergence $`o(n)`$ from each of $P,Q$. Apply the [verified ordering and record](i20-check-triangle.md) to $`J=A+A^\mathsf T`$ with $m$ coordinates per block. Ordinary removals at reciprocal remaining maximum row Frobenius norm above one have outgoing scaled squared mass one. On reaching incoming mass four force removal without updating, at that same scale. Give residual blocks scale one. The ordering depends only on coefficients. Write $`O,F,U`$ for these three classes and $`d_i`$ for the nondecreasing scales. If $`B=\mathrm{diag}(d_i I_m)A`$, then $`\|B\|_F^2\le n`$. Ordinary contributions have column sums at most five and $`4|F|\le|O|`$.

Here are the precise changes to the integrated covariance estimate. Choose the same dyadic cutoff $T$ tending to infinity and round singular coordinates of $BY$ above $T$ to integers for a record $R$. The previous rounding entropy estimate holds with $`\|Y\|^2=mn`$, since $m$ is fixed. Thus $`D_*:=D_{\rm KL}(\nu\Vert P)+H(R)=o(n/T^2)`$. Reveal $R$ then **whole physical words**. Let $`v_i`$ be the conditional feature mean increment at block $i$, with strictly later portion $`w_i`$. Orthogonality, Pinsker applied to the word marginals and integer rounding respectively imply

```math
\sum_i\mathbb E\|v_i\|^2\le mn,\qquad
\sum_i\mathbb E\|w_i\|^2\le2mD_*,\qquad
\sum_i\mathbb E\|B_hv_i\|^2\le n/(4T^2),
```

where $`B_h`$ retains the high singular terms. Each feature mean changes by at most twice the block TV. At threshold $t$ condition on $R$ and blocks of scale below $t$, with conditional feature mean $\mu_t$. The integral of the expected centered score is the sum of $`d_i\mathbb E[v_i^\mathsf T A v_i]`$, since the remaining increments form the residual. Move the row scale into $B$ using the left contraction with block entries $`\min(1,d_i/d_j)`$. High terms cost $`O_m(n/T)`$. Replacing both increments by their own-block parts in the low terms costs $`O_m(T\sqrt{nD_*})`$. The remaining low diagonal is canceled by the high diagonal for the full matrix. The high diagonal contraction costs at most $`4m\sum_{\sigma>T}\sigma\le4mn/T`$ since each own-block jump has squared norm at most $`4m`$. Thus the integrated signed covariance is $`o(n)`$.

Use the trial above independently between active blocks at each fixed threshold and fixed auxiliary perturbation. Good blocks have TV within $\eta$ of $p$ in the current section. Other active blocks keep their own marginals. Subadditivity gives entropy gain $\gamma$ per good block. The centered perturbations cancel all linear score changes after averaging, including terms from revealed sites and arbitrarily large fields. The integrated score gain thus equals the integrated quadratic response gain times $`\alpha^2`$, up to $`o(n)`$.

For each block let $`b_i`$ be its mean conditional divergence from $p$ just before its own reveal. The sum equals $`D_*`$. Whenever active, its bad probability is at most $`b_i/(2\eta^2)`$ by conditioning on less information and applying Pinsker. Each ordinary block's sum of retained scalar row norms dominates its outgoing Frobenius norm toward later good endpoints when it is good. On $`0\lt t\le d_i`$ multiply by $`d_i`$ to obtain at least the retained scaled squared mass, since that mass is at most one. Integrating cancels $`1/d_i`$. As in the earlier fixed-threshold argument, the two endpoint failure probabilities lose at most $`6\sum_i b_i/(2\eta^2)=o(n)`$ by the row and column caps.

This yields integrated gain at least $`\gamma|U|+\alpha^2 c_D|O|-o(n)`$, linear in $n$. But comparison to the conditional law of $Q$ given just the revealed prefix bounds entropy plus log score improvement at each threshold by $`D_{\rm KL}(\nu\Vert Q)+H(R)=o(n)`$ on average. The record may change in a trial. This contradiction proves the uniform claim.

For $M$ labels, summing component affinities with square roots of label weights costs at most $`\sqrt M e^{-cn}`$ by Cauchy–Schwarz. Affinity dominates overlap. Thus at TV $`\epsilon\lt1`$ the count is at least $`(1-\epsilon)^2e^{2cn}`$, even when every component selects its own graph. The $`2^{dn}`$ point masses give exponential order. [Montúfar and Rauh v2, Theorem 8](https://arxiv.org/pdf/1508.03606v2#page=9) bound approximation by restricted Boltzmann machines using ordered covers of interaction sets. The present test concerns arbitrary component strengths with visible edge interactions. No priority finding or conclusion for unbounded edge triangle counts.

## Exact controls

[Python](i20-check-scopes.py) uses rational and integer comparisons.

* For triples in lexicographic order with positive signs first take weights $`1,2,3,4,5,6,7,64`$ divided by 92. Even to odd parity weight product ratio is $`7/80`$. With denominator 11776 add 16 counts times parity and one times the signed feature sum. At each of the 64 vertices of the perturbation cube all counts stay positive and feature means shift by $`8u/11776`$. Comparing products of counts raised to their counts gives entropy gain above $`24/11776`$ bits everywhere at the vertices, hence throughout by concavity.
* Start with $`K_{s,s}`$ and adjoin a distinct third vertex to each edge making a triangle. Every edge has exactly one common neighbor. Two original vertices on the same side share $s$ neighbors. For $`s=1,2,11,31`$ set every pair-product coupling to minus one on every edge, giving all nine four-sign terms. Repeat with all 36 feature pairs. Conditional on the auxiliary signs of the shared third vertex, endpoint responses are independent. Exact binomial convolution gives negative pure response in all eight cases, with magnitude exceeding the mixed expectation for six features at $`s=1,2`$. At $`\lambda=1/14`$ the actual oriented gain is always greater than one fiftieth of the scalar row norm sum.

The parent Python and Lean checks passed. `ScopeReview.charge` reports only `propext`, `Classical.choice` and `Quot.sound`. The probabilistic, entropy and limiting arguments are handwritten.

```sh
python3.13 -B metrics/information-dec20/i20-check-scopes.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-check-scopes.lean)
```
