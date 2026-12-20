# The supported Gram criterion for unrestricted visible pair interactions

MIX · i20-mix-gram · Hand proof, pending independent verification. This extends [the bounded upper spectrum converse](i20-mix-gram.md) at `cf52d0f8f`. The main new step is to pass through the arbitrarily many large positive spectral scales with a single divergence budget.

## Statement

Fix a strictly positive nonproduct law $p$ on a pair of signs. For each $n$ prescribe a simple graph on $n$ pairs. In a component allow arbitrary unary factors and arbitrary two-sign factors between adjacent pairs, with **no** factor on both signs of a single pair. The graph is prescribed across all labels. Parameters and strengths may vary arbitrarily. Allow normalized products and their limits. The following conditions on the sequence are equivalent.

1. There is a mixture of $`\exp(o(n))`$ such components at global TV distance bounded away from one from $`p^{\otimes n}`$. A single hidden label selects the component before sampling. There are no other latent variables and sampling randomness is free.
2. There is one component $Q$ per graph with $`\mathcal A(p^{\otimes n},Q)\ge e^{-o(n)}`$.
3. There are real positive semidefinite matrices $G$ of diagonal one and zero on distinct nonedges with $`\log\det(I+G)=o(n)`$.
4. A mixture as in the first condition achieves vanishing uniform relative error.

Overlap bounds affinity from below. Cauchy–Schwarz on the square roots of the weights gives the implication from 1 to 2. The [Gaussian construction](i20-synth-gram.md) and [its check](i20-check-gram.md) give 3 to 4, and 4 implies 1. We prove 2 to 3. We may approximate each component by positive factors, losing at most a factor two in affinity. Logs are natural.

Write $`e(G)=\mathrm{tr}(G(I+G)^{-1})`$. For unit Gram matrices, $`e(G)=o(n)`$ is equivalent to condition 3 by the [elementary spectral estimate](i20-synth-gram.md#exact-limitation-of-the-gaussian-information-test). This cost is additive on direct sums. We can therefore ignore edges between disjoint groups while constructing the certificate. Also, for every subset of pairs there is a conditioning of $Q$ on all other pairs with at least the original affinity to the corresponding product. Sum the conditional affinities against the exterior geometric mean to see this. Such conditioning changes only the constant and linear terms of the restricted log score.

## Uniform sections

Write $`\log Q(x)=c+h^\mathsf T x+x^\mathsf T Jx/2`$ on all scalar signs. The matrix $J$ is symmetric with zero diagonal blocks. On a set of $`p^{\otimes n}`$ probability $`e^{-o(n)}`$ the score is at least $`-Cn`$ for an absolute constant $C$. Indeed the contribution to affinity outside this event is at most $`2^n e^{-Cn/2}`$, and the contribution inside is at most the square root of the event probability.

Split each target pair independently as a uniform pair of mass $`s_*=4\min p\gt0`$ plus the residual. By the binomial lower tail one can fix a mask and the inactive words so that at least $`s_*n/2`$ pairs are active and the event has uniform probability $`e^{-o(n)}`$ on them. Let $`\nu`$ be uniform conditioned on that event on active signs. Then $`D(\nu\Vert\mathrm{uniform})=o(n)`$. Keep the original log score with the inactive signs fixed. It is nonpositive everywhere on the continuous cube by independent rounding of the multi-affine function. On $`\nu`$ it is at least $`-Cn`$.

We will construct a supported unit Gram on **these active pairs** with $e$ at most $`\epsilon n+o(n)`$ for any fixed $`\epsilon\gt0`$. The inactive pairs will be treated by repeating the argument, as described at the end. Constants in little-oh terms may depend on fixed proof parameters. Matrix inequalities are in the positive semidefinite order.

## The comparison at one scale

Fix $`0\lt\delta\lt1/4`$, $`K\gt1`$, and $`0\lt\eta\lt1/4`$. Suppose some pairs have already been revealed under $`\nu`$. On the remaining scalar coordinates denote the principal matrix still by $J$, and assume $`J\preceq \tau I`$ and all conditional sign means $`m_i`$ satisfy $`|m_i|\le\eta`$. Put

```math
 H=(-J-K\tau I)_+,\quad L=J+H,\quad h_i=H_{ii}=L_{ii},
 \quad r=\mathrm{rank}(H),\quad \phi=\mathrm{tr}(H).
```

The positive part uses spectral calculus. Here and below $`h_i`$ denotes a diagonal price, distinct from the original unary coefficients now absorbed into the conditional score. We have $`0\le h_i\le\tau`$ since $`L\preceq\tau I`$. Let $`D_h`$ denote this diagonal. Write $b$ for the **minimum number of whole pairs to remove** to ensure on the remaining principal restriction that

```math
 J\preceq D_h+\delta\tau I. \qquad (1)
```

The price is computed before these removals and stays fixed. If $V$ is the conditional expectation of $`(X-m)^\mathsf T J(X-m)`$ under $`\nu`$, then for any $`A\gt0`$ and $`0\lt\zeta\lt1/4`$,

```math
 V+2Cn\ge
 (1-\eta^2-2\zeta-e^{-A})\phi
 +\tfrac14\delta\tau b
 -(A+2)\tau r. \qquad (2)
```

To see this, any random cube point $Y$ with mean $m$ gives $`V+2Cn\ge\mathbb E[(Y-m)^\mathsf T J(Y-m)]`$ by the score comparison. Construct it as a bounded martingale starting at $m$. For a mean-zero conditional increment $v$ the quadratic gain is $`\mathbb E[v^\mathsf T Jv]`$, and $`\mathbb E[v_i^2]`$ is the increase of the second moment at $i$.

**First walk.** While (1) fails on the free pairs, take a direction on them along which $`J-D_h`$ has Rayleigh quotient above $`\delta\tau`$. Travel to one of the two endpoints of its chord through the current point in the sign cube, choosing probabilities for mean displacement zero. Freeze each pair in which a coordinate hits the boundary. The walk terminates in at most the number of pairs, and at least $b$ pairs have been frozen. Its expected quadratic gain is at least the sum of the increases in coordinate second moments weighted by $`h_i`$, plus $`\delta\tau b/4`$. Indeed each frozen pair has a final coordinate at distance at least $`1-\eta`$ from its starting value. The expected sum of squared increments equals expected squared displacement. This use of a martingale avoids choosing many bounded eigenvectors simultaneously.

**Completion.** Unfreeze all coordinates except those within $`\zeta`$ of the boundary, now treating coordinates singly. Once close to the boundary they remain frozen. At each step let $`P_0`$ be the diagonal projection onto free coordinates and $`P_1`$ the orthogonal projection onto the intersection of that subspace with $`\ker H`$. Then $`P_0-P_1`$ is a projection of rank at most $r$. Use increments $`\sqrt u P_1 z`$ with fresh independent uniform signs $z$. Choose an integer $N$ large enough that $`u=A/N\le1`$ and $`\sqrt{2nu}\le\zeta`$, so all $N$ steps stay in the cube. The conditional gain per step is

```math
 u\,\mathrm{tr}(JP_1)
 =u\,\mathrm{tr}(LP_1)
 \ge u\,\mathrm{tr}(D_h P_0)-u\tau r
 \ge u\,\mathrm{tr}(D_h P_1)-u\tau r .
```

The last positive term is the coordinate second moment increase weighted by the prices. For remaining deficit $`Z=\sum_i h_i(1-Y_i^2)`$ at any current point, the frozen part is at most $`2\zeta\phi`$. The next conditional expected deficit is at most $`(1-u)Z+u(2\zeta\phi+\tau r)`$ since $`\mathrm{tr}(D_h P_1)\ge Z-2\zeta\phi-\tau r`$. After $N$ steps the expected deficit is at most $`(e^{-A}+2\zeta)\phi+\tau r`$. Adding both walks and subtracting the initial weighted second moment at most $`\eta^2\phi`$ proves (2), with room in the rank term.

## Nested scales and the common budget

Take a fixed bottom scale $`B\gt1`$. Use the finite descending list $`\tau_0,\ldots,\tau_s=B`$ with $`\tau_{j+1}=\tau_j/2`$, starting at a power-of-two multiple of $B$ at least the largest initial eigenvalue. There is no bound on $s$. At each scale reveal and remove whole pairs with any sign mean exceeding $`\eta`$ in absolute value, one at a time and recomputing the conditional means, until none remains. These are the preliminary removals. They have expected total number $`o(n)`$ by Pinsker and the divergence chain rule against independent uniform pairs. Every choice in this actual reveal process is a deterministic function of the revealed history, with fixed tie breaking. The two walks are only comparison arguments.

Denote the active matrix after preliminary removals by $`J_j`$. Apply the comparison at $`\tau_j`$, with the corresponding $`H_j,h^{(j)},r_j,\phi_j,b_j,V_j`$. Remove and reveal a minimizing set of $`b_j`$ pairs for (1). Next remove and reveal as a group all other pairs with at least one price $`\ge\tau_j/4`$, calling this group $`C_j`$. The remaining matrix has largest eigenvalue at most $`\tau_j/2`$ by (1). This proves inductively the upper bound needed at each scale. After the bottom stage set aside the remainder as the terminal group and reveal it as well for accounting. Empty stages contribute zero.

Write $`F_j=\mathrm{tr}((J_j)_+)`$, also the trace of its negative part since the diagonal vanishes. For each sample path

```math
 \sum_j F_j/\tau_j\le 4n,\qquad
 \phi_j\le F_j,\qquad K\tau_j r_j\le F_j. \qquad (3)
```

Indeed put $`F_{s+1}=0`$. By eigenvalue interlacing, removing one scalar coordinate reduces positive trace by at most $`\tau_j`$. Thus $`F_j-F_{j+1}`$ is at most $`\tau_j`$ times the number of scalar coordinates removed between these two stages, including preliminary removals at the next scale. Expand each $`F_j`$ in the drops and use $`\sum_{i\le j}1/\tau_i\le2/\tau_j`$. At most $2n$ coordinates are removed in all.

The comparison weights are $`w_0=1/\tau_0`$ and $`w_j=1/(2\tau_j)`$ for $`j\ge1`$. They sum to $`1/B`$. We claim, for every fixed positive integer $M$,

```math
 \sum_j w_j\mathbb E V_j
 \le \sum_j w_j\mathbb E\phi_j+4\cdot 2^{-M} n +o(n).
 \qquad (4)
```

This is where using a single reveal order matters. Write $`v_k`$ for the jump in the conditional mean vector of all active signs when the next pair is revealed. Its earlier revealed coordinates vanish. Decompose $`v_k=e_k+q_k`$ on the newly revealed pair and on still later pairs. For this adaptive order,

```math
 \sum_k\mathbb E\|v_k\|^2\le 2n,\qquad
 \sum_k\mathbb E\|q_k\|^2=o(n). \qquad (5)
```

The first bound is martingale orthogonality. For each coordinate stop its mean martingale immediately before its own reveal. The decision to reveal it next is known at that time. The stopped second moment bounds the sum of expected squared jumps of this stopped process. Summing those terminal second moments over signs costs $`o(n)`$ by Pinsker on the next-pair law and the chain rule. The chain rule holds directly by factoring the probability along each path, whose next pair is determined by prior outcomes. This proves the second bound.

For a jump occurring after the start of stage $j$ and before the start of $`j+1`$, set $`J'`$ equal to the principal matrix just before that jump. The terminal reveals are counted at stage $s$. The preliminary reveals before stage zero have weight zero. Conditional martingale orthogonality starting at each stage gives

```math
 \sum_j w_j\mathbb E V_j
 =\mathbb E\sum_{j=0}^s \frac1{\tau_j}
       \sum_{k\text{ in stage }j} v_k^\mathsf T J' v_k . \qquad (6)
```

Indeed the term of each jump contributes to all already started stages, with total weight $`\sum_{i\le j}w_i=1/\tau_j`$. The matrices agree on its support. Equivalently use the initial fixed matrix and condition at the stopping time starting each stage. This reasoning does not charge a new divergence for every scale.

### A weighted spectral potential

For any current principal matrix $D$ with $`\lambda_{\max}(D)\le\tau`$ put

```math
 H_\tau(D)=(-D-K\tau I)_+,\qquad
 U_\tau(D)=\sum_{\ell=0}^{M-1} 2^{-\ell-1} H_{2^\ell\tau}(D)
       +2^{-M} H_{2^M\tau}(D),\qquad
 \Psi_\tau(D)=\mathrm{tr}(U_\tau(D)).
```

The coefficients sum to one, so $`D+U_\tau(D)`$ has norm at most $`2^M K\tau`$. Replace $`J'`$ by $`J'+U_{\tau_j}(J')`$ in (6) for an upper bound. Then replace $`v_k`$ on both sides of the quadratic form by $`e_k`$, at total error $`o(n)`$ by (5), Cauchy–Schwarz and the norm bound after division by $`\tau_j`$. Given the past, the second moment matrix of $`e_k`$ on its pair differs from identity by at most a constant times the TV distance of the next-pair law from uniform. These distances sum in expectation to $`o(n)`$ by the same divergence budget. Thus each conditional quadratic expectation can be replaced, at total weighted cost $`o(n)`$, by the trace of the indicated two-coordinate principal block. Since the original diagonal is zero this is just the sum of the two prices from $`U_{\tau_j}(J')`$.

The sum of these two diagonal entries is no larger than the drop in $`\Psi_{\tau_j}`$ upon deleting the pair. In fact for any compression to remaining coordinates the trace of the positive part of a compressed matrix is at most the trace of the compression of its positive part. This follows by taking the trace on the positive eigenspace and using the original positive part as a positive majorant. Apply to each shifted negative matrix in the potential.

Telescoping the drops in (6) gives an upper bound, apart from $`o(n)`$, of

```math
 \mathbb E\left[\frac{\Psi_{\tau_0}(J_0)}{\tau_0}
 +\sum_{j=1}^s \frac{\Psi_{\tau_j}(J_j)-\tfrac12\Psi_{2\tau_j}(J_j)}
                         {\tau_j}\right].
```

The first potential is at most $`\phi_0`$. For subsequent stages all intermediate coefficients cancel, leaving

```math
 U_\tau(D)-\tfrac12 U_{2\tau}(D)
 =\tfrac12 H_\tau(D)
   +2^{-M-1}\left(H_{2^M\tau}(D)-H_{2^{M+1}\tau}(D)\right).
```

The last trace is bounded above before its coefficient by $`\mathrm{tr}(D_+)`$ for zero-diagonal $D$. This and (3) prove (4).

Combining (2)–(4) with $`w_j\tau_j\ge1/2`$ now gives

```math
 \frac\delta8\,\mathbb E\sum_j b_j
 \le n\left[
 4(\eta^2+2\zeta+e^{-A})+\frac{4(A+2)}K+
 4\cdot 2^{-M}+\frac{2C}B\right]+o(n). \qquad (7)
```

## Extracting the certificate

For group $`C_j`$ choose one coordinate of price at least $`\tau_j/4`$ from each pair. On the resulting $`m_j=|C_j|`$ coordinates the restriction

```math
 Z_j=\left.(D_{h^{(j)}}+\delta\tau_j I-J_j)\right|_{C_j}
```

is positive by (1), with zeros at all distinct nonedges. Write it as the restriction of $`H_j`$ plus a remainder $`E_j`$ of trace $`\delta\tau_j m_j`$. Since $`J_j+H_j\preceq\tau_j I`$ we have $`E_j\succeq-\tau_j I`$. On the kernel of the restricted $`H_j`$ the compression of $`Z_j`$ therefore has trace at most $`\delta\tau_j m_j+\tau_j r_j`$, by subtracting the trace on the complementary space of dimension at most $`r_j`$ from the trace of $`E_j`$.

Consequently the sum of eigenvalues of $`Z_j`$ after its top $`r_j`$ is at most that same bound by the minimum trace principle. Normalize $`Z_j`$ to a unit Gram by diagonal congruence. The congruence multiplies the trace of the positive spectral tail by at most $`4/\tau_j`$ since the diagonal of $`Z_j`$ is at least $`\tau_j/4`$. The top part still has rank at most $`r_j`$. Thus the normalized matrix has $e$ at most $`5r_j+4\delta m_j`$. Indeed for any sum of a positive rank-$r$ matrix and a positive remainder the tail sum after $r$ is bounded by the trace of the remainder by compression to the kernel, and $`x/(1+x)\le\min(1,x)`$ for $`x\ge0`$. Summing gives a total at most $`20n/K+4\delta n`$ by (3).

Use new orthogonal directions for preliminary removals and the $`b_j`$ discarded pairs. Choose a sample path on which their combined count is at most its expectation. By (7) and the preliminary bound this costs at most an arbitrarily small fixed multiple of $n$ plus $`o(n)`$. In detail first choose $`\delta`$ small, then take $`\eta,\zeta`$ small and $A$ large, finally $`K,M,B`$ large, keeping all fixed as $n$ grows.

The terminal group has largest eigenvalue at most $B$. If its size is sublinear we may use an identity matrix. If along a subsequence it has size at least a fixed positive fraction of $n$, condition the **original** $Q$ on a suitable exterior to retain the original affinity lower bound to the product of $p$ on this group. Its interactions are precisely the terminal restriction. The [bounded upper spectrum theorem](i20-mix-gram.md#result) gives cost $`o(n)`$ on that subsequence. This proves the minimum terminal cost is $`o(n)`$ by contradiction, irrespective of whether the actual sizes have a limiting fraction. The argument uses no affinity assertion about the uniform section itself.

Taking the direct sum proves the promised $`\epsilon n+o(n)`$ cost on the active group. To finish, repeat on the remaining pairs with fresh conditioning of the original $Q$ to retain affinity. At each repetition involving at least a fixed fraction of the original pairs the log loss is still sublinear in the current size. For any desired accuracy $`\gamma\gt0`$, stop when fewer than $`\gamma n`$ pairs remain. Each repetition extracts at least an $`s_*/2`$ fraction of the current pairs, with $`s_*=4\min p`$, so a fixed finite number of rounds suffices. Use per-round accuracy small enough to make their combined cost at most $`\gamma n+o(n)`$ and give the last pairs distinct new directions. Since $`\gamma`$ is arbitrary, minimum cost is $`o(n)`$. This proves condition 3 and the equivalence.

## Scope

The result concerns a fixed graph for the label family at each size, with no restriction on the graph itself. It gives a criterion for subexponential count. It does not identify the sharp exponential rate. If minimum normalized Gram cost stays bounded below along a subsequence, affinity on that subsequence must decay exponentially uniformly over components, since otherwise a further subsequence would violate the implication just proved. For graph-varying components the single-component implication still applies to any selected sequence of graphs. The [neighborhood stress test](i20-mix-gram.md#stress-test-with-arbitrarily-many-triangles-per-edge) supplies a four-clique-free example with no linear subset of bounded edge codegree where both sides fail. The present argument does not decide whether every four-clique-free graph sequence precludes the Gram condition. No priority or class claim.

## Verification boundary

[GramScales.cancel](i20-mix-gram-full.lean) proves the two-scale potential cancellation for an arbitrary scalar sequence, applied entrywise or after taking traces. `GramScales.step` and `GramScales.deficit` check the algebra of the projected walk recurrence and its geometric iteration. Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` with prebuilt imports and `lean --trust=0 -DwarningAsError=true` give only `propext`, `Classical.choice` and `Quot.sound`. Choosing directions and projections, probabilistic arguments, matrix bounds, the spectral estimates and the terminal transfer are handwritten.

Run `python3.13 -B metrics/information-dec20/i20-mix-gram-full.py` with NumPy 2.3.4. The [finite checks](i20-mix-gram-full.py) sum both sides of (6) exactly with rational weights on 24 full four-pair trees where the next pair depends on the conditional mean. Floating-point checks on 48 signed matrices test the scale descent, potential drops and cost bounds. Two disjoint negative cliques with scales one and $`2^{-120}`$ exercise 121 levels and retain all 24 pairs in the extracted groups. These checks do not verify the limiting estimates. Prior work and scope of the Gaussian, rounding and bounded-spectrum inputs are recorded at the linked parents. No external priority claim.
