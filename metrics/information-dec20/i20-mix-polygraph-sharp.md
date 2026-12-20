# A sharp squared logarithm for the clique obstruction

MIX · i20-mix-polygraph · Extends [the first proof](i20-mix-polygraph.md) at `80003f772` within the same lease. Hand argument.

## Decision

Keep the same fixed positive dependent binary sign pair $p$, repeated independently at the vertices of an $n$-vertex graph $F$. One label selects an arbitrary Gibbs law with unary fields and pair interactions across neighboring vertices, no internal pair terms and no further hidden variables. There are no strength bounds. Use natural logs and write $`r=n/\omega(F)`$ where $`\omega`$ denotes clique number. For **every** single allowed component $Q$,

```math
 -\log\mathcal A(p^{\otimes n},Q)\ \ge\space
 c_p\left[\log(1+n)+\log^2 r\right]. \qquad (1)
```

Here $`\mathcal A`$ is affinity. Thus allowing free sampling randomness, any mixture of $M$ components with global TV error at most fixed $`0\lt\epsilon\lt1`$ satisfies

```math
 \log M\ge 2c_p\left[\log(1+n)+\log^2 r\right]+2\log(1-\epsilon).
```

This follows by the same overlap and Cauchy–Schwarz argument as [before](i20-mix-polygraph.md#conditioning-graph-tests-and-a-partition-obstruction). Both tests also apply to every induced subgraph by exterior conditioning. The dependence on $r$ alone is sharp up to constants on a family where $`\log r=\Theta(\log n)`$, and the price agrees there with the minimum supported Gram cost $`L(F)=\min_G\log\det(I+G)`$ for positive semidefinite $G$ with diagonal one and zeros on distinct nonedges. The $n$ term is attained in order by complete graphs. We do not assert sharpness for all joint choices of $n$ and $r$.

The structure of the proof matters. Grouping low covariance modes by a deterministic Euclidean net at absolute accuracy would cost $`\exp(O(k\log k))`$ cells for a budget of $k$ modes. Randomized rounding controls the operator norm of the error with only $`\exp(O(k))`$ cells. This closes the gap to the Gram examples.

## Growing information budget

The first term of (1) is [`0b69a5f69`, (2)](i20-mix-strength.md), checked at [`757dd72ae`](i20-check-strength.md). If the combined bound fails we therefore have a sequence with $`r\to\infty`$ and affinity loss $`o(\log^2 r)`$. Pass to positive components with at most constant extra loss. Use the [conditional potential and notation of `80003f772`](i20-mix-polygraph.md#a-section-with-uniformly-small-information-at-each-vertex). Its initial value $`\Phi_0`$ is at most four times the affinity loss by the geometric-mean tilt. Set

```math
 k=1+4\Phi_0/\log r=o(\log r).
```

At each section of size $m$, if any $`d_j=D(u_j\Vert p)+\sum_{i\ne j}I_u(X_i;X_j)\gt k/m`$, remove it with an outcome reducing the potential by at least $`d_j`$. The harmonic sum stops us at $`m\ge n/\sqrt r`$. Thus $`m\ge\sqrt n`$ and $`k=o(\log m)`$. On this section $u$ is the conditional tilted law and $q$ the conditional component. The covariance of the signs is $`\Sigma=D+E`$, where $D$ consists of the diagonal pair blocks. The same Pinsker bounds yield

```math
 cI\preceq D\preceq2I,\quad
 \|E\|_F=O(\sqrt k),\quad
 \max_a\|E_{a,*}\|_2=O(\sqrt{k/m}). \qquad (2)
```

Indeed all $`u_i`$ tend uniformly to $p$. For every trial $v$ with the same sign means as $u$, covariance $`\Gamma`$ and remaining symmetric score matrix $A$ of $q$ (convention $`x^\mathsf T A x/2`$), we have

```math
 H(v)-H(u)+\tfrac12\mathrm{tr}(A(\Gamma-\Sigma))\le \Phi_0=o(m).\qquad (3)
```

All diagonal pair blocks and cross blocks on nonedges of $A$ vanish. Whenever we use the projection onto eigenvalues below $`c/2`$ of $`\Sigma`$ or a principal restriction to whole pairs, (2) gives rank $`O(k)`$ and **row lengths** $`O(\sqrt{k/m})`$ for an orthonormal basis matrix $U$. For the row estimate apply $`(D_i-\gamma I)z_i=-(Ez)_i`$ to each eigenvector of eigenvalue $`\gamma\lt c/2`$ and sum squared lengths at the pair, using Bessel on both rows of $E$.

## Bounded nuclear norm per vertex

Suppose along a subsequence $`\|A\|_*\le C_0m`$. Use the full section's $U$. Round each entry of $`\sqrt m U`$ independently to the two enclosing multiples of a fixed mesh $`\eta\in(0,1)`$ with its original expectation. Divide by $`\sqrt m`$ to get $`\widetilde U`$.

* Each rounded double row before division lies in a ball of radius $`C\sqrt k`$ in dimension $`O(k)`$. The number of possible double rows is $`\exp(O_\eta(k))`$. Indeed after dividing by the mesh, count integer points of squared length at most $`C^2k/\eta^2`$ by weighting each with the exponential of minus its squared length. The sum over the lattice is a fixed finite constant to the power of the dimension.
* Some outcome has $`\|\widetilde U-U\|_{\rm op}\le 2\eta`$. The expected Gram matrix of this error is diagonal with entries at most $`2\eta^2`$. Each Gram entry has variance at most $`2\eta^4/m`$ by row independence. The expected squared Frobenius deviation of the error Gram from its mean is $`O(k^2\eta^4/m)=o(\eta^4)`$.

In each cell of identical rounded double rows, greedily pair nonadjacent vertices until the unpaired vertices form a clique. At most $`\omega(F)\exp(O_\eta(k))=o(m)`$ are unpaired, since $`m/\omega(F)\ge\sqrt r`$. As in [the matched-site calculation](i20-mix-polygraph.md#bounded-score-norm-per-vertex), take small fixed $`t\gt0`$ and change every paired vertex table by $`-\mathrm{sign}(J)txy/4`$, with $J$ the nonzero coefficient of $xy$ in $`\log p`$. Denote its covariance change by $`\Delta`$. This has zero diagonal and off-diagonals $`-\mathrm{sign}(J)t`$. Let $`F_*`$ have $`\Delta`$ on these vertices' diagonal blocks and $`-\Delta`$ on their mutual partner blocks, zero elsewhere. It has operator norm at most $2t$ and $`F_*\widetilde U=0`$, so $`\|F_*U\|_{\rm op}\le4t\eta`$.

### Projection and restoring exact marginals

Use [CHECK's congruence](i20-check-polynomial.md) at `3f2bfc436` on **merged** sites. Treat partners as one site and every unpaired vertex as its own site. Write $`P=UU^\mathsf T`$ and

```math
 S_0=\Sigma+(I-P)F_*(I-P),\qquad
 T_*=\Sigma+F_*.
```

Then $`S_0\succeq0`$ for $`2t\le c/2`$ since the perturbation acts only above the low modes. Also $`\|S_0-T_*\|_{\rm op}\le 8t\eta`$. Every row of this difference has length $`O(\sqrt{k/m})`$ by the row lengths of $U$ and boundedly many entries per row of $`F_*`$. Its Frobenius norm is $`O(\sqrt k)`$.

Use the exact diagonal **site** blocks of $`T_*`$ as target covariances. For partners $`i,j`$, the joint law is the product of the two changed tables plus

```math
 2^{-4}\sum_{a,b=1}^2(E_{ij}-\Delta)_{ab}\,w_{ia}w_{jb}
```

at signs $w$. These tables have a uniform floor by (2) and small fixed $t$, and they realize the desired covariances by sign orthogonality. Unpaired vertices retain their original tables. The changed single-pair entropies increase by at least $`|J|t/2`$ per paired vertex, while the grouping cost per match is at most $`O(t^2+k/m)`$ by the divergence to the product. Thus total site entropy exceeds $`H(u)`$ by at least $`|J|tm/4`$ for small fixed $t$ and large $m$.

For each site $a$, let $`C_a=(T_*)_{aa}^{1/2}(S_0)_{aa}^{-1/2}`$. These bounded-size positive definite blocks have a uniform eigenvalue floor by the table floor and the row estimate. Thus $`C_a=I+O(\sqrt{k/m})`$ uniformly. For example the difference of the two square roots solves a Sylvester equation with eigenvalue sums bounded below, giving the bound in Frobenius norm by diagonalizing left and right separately. Write $C$ for their direct sum and $`S=C S_0 C^\mathsf T`$. It has exactly the desired site blocks, and

```math
 \|S-T_*\|_{\rm op}\le 8t\eta+o(1)
```

since $`\|S_0\|_{\rm op}=O(\sqrt k)`$. Across sites, its Frobenius norm is $`O(\sqrt k)`$ and maximum row length $`O(\sqrt{k/m})`$, because blocking groups at most four signs.

Adapting [SYNTH (1)](i20-synth-round.md) at `f033a1203`, one can realize the site laws with covariance error $`o(1)`$ in operator norm and entropy loss $`o(m)`$. Here one must handle growing norm, so we detail the rates directly from the [Frobenius construction](i20-mix-featurecap.md#turning-the-matrix-into-a-law). After whitening the site tables, let $T$ be the corresponding target and $Y$ the independent centered whitened features. Each row of $`I-\sqrt T`$ has length $`O(\sqrt{k/m})`$ by the squared matrix inequality against $`(I-T)^2`$. Clip $`(I-\sqrt T)Y`$ at a small fixed constant times $`\delta=m^{-1/8}`$ and recenter. By the independent fourth moment estimate the discarded vector $`H_0`$ satisfies $`\mathbb E\|H_0\|^2=O(k^2/(m\delta^2))`$. The same conditional refresh has exact site margins, entropy loss $`O(m\delta)`$ and conditional mean $`(1-\delta)(\sqrt T Y+H_0)`$. Across sites its covariance error in Frobenius norm is bounded by a constant times

```math
 \delta\sqrt k + k^{1/4}\sqrt{\mathbb E\|H_0\|^2}+\mathbb E\|H_0\|^2=o(1)
```

using Bessel on $Y$ and $`\|\sqrt T\|_{\rm op}=O(k^{1/4})`$. Undoing the bounded site whitening preserves this conclusion.

Now $`\mathrm{tr}(A F_*)=0`$ by the forbidden blocks. The score loss is at most $`4C_0 t\eta m+o(m)`$ by nuclear duality. Fix $`\eta`$ small enough that this is less than the entropy gain by a linear margin, contradicting (3).

## Arbitrarily large nuclear norm

In the remaining subsequence let $`\|A\|_*/m\to\infty`$ and $`K_0=A/\|A\|_*`$. We give all changes needed to the [large branch in `80003f772`](i20-mix-polygraph.md#unbounded-nuclear-norm-per-vertex). The starting comparison is

```math
 \mathrm{tr}(K_0\Gamma)\le\mathrm{tr}(K_0\Sigma)+o(1)=O(\sqrt k)
```

by (3) and the entropy bound $`m\log 4`$. The [signed trial (5)](i20-mix-polygraph.md#unbounded-nuclear-norm-per-vertex) uses only uniform site floors and vanishing projection row lengths, so the constant there stays fixed. In particular the comparison trace is at least a fixed positive constant by taking zero projection and testing half the spectral sign of $`K_0`$ with diagonal pair blocks erased. This lower bound lets us trim heavy rows without losing the entire matrix.

Delete pairs containing any row of $`K_0`$ longer than $`m^{-1/4}`$. There are $`O(\sqrt m)`$ by the unit nuclear norm. The deleted part of $E$ has Frobenius norm $`O(\sqrt k\,m^{-1/4})=o(1)`$, so the trace comparison still holds with additive $`o(1)`$ by extending trials independently on those pairs, and $`\mathrm{tr}(K_0 E)`$ remains bounded below by a positive constant. We continue to use $`K_0,\Sigma,D,E`$ for restrictions, and $m$ for the original section size.

The largest eigenvalue of $`K_0`$ is at most $`m^{-1/8}`$ for large $m$. Otherwise a corresponding unit eigenvector $v$ has entries at most $`m^{-1/8}`$ in absolute value. Conditional on a common fair sign, give the individual signs independent means $`\mu\pm b m^{1/8}v`$ for a sufficiently small fixed $`b\gt0`$, with $`\mu`$ the current means. The uniform pair floor ensures feasibility. This gives trial trace above $`b^2 m^{1/8}`$ since the diagonal blocks of $`K_0`$ vanish, contradicting the upper bound $`O(\sqrt k)`$.

Project by $`\Pi`$ onto eigenvalues below $`-m^{-1/8}`$, with maximum diagonal at most $`m^{-1/4}`$ by the row bound. Let $`B=I-\Pi`$, $`L=BK_0 B`$, $`H=L-K_0\succeq0`$ and $W$ the matrix $L$ with diagonal pair blocks erased. Then $`\|L\|_F\le m^{-1/16}`$ by $`\|L\|_*\le1`$, so $`\mathrm{tr}(LE)=o(1)`$. In particular

```math
 c_0\le\mathrm{tr}(K_0 E)=-\mathrm{tr}(HE)+o(1)
 \le \mathrm{tr}(HD)+o(1)\le 2\mathrm{tr}(H)+o(1),
```

where $`\mathrm{tr}(H\Sigma)\ge0`$ gives a bound independent of $k$. Use the signed trial now with $B$ and half the spectral sign of $W$ with diagonal pair blocks erased. As in the first proof this yields for every sufficiently small fixed $`s\gt0`$,

```math
 s\|W\|_*/2+\mathrm{tr}(H\Sigma)\le C_2s^2+o(1).
```

The operator error in the trial is paired with a matrix of nuclear norm at most one. Taking $m$ to infinity and then $s$ to zero gives $`\|W\|_*=o(1)`$ and $`\mathrm{tr}(H\Sigma)=o(1)`$.

Let $`P_0`$ project onto eigenvalues below $`c/2`$ of the restricted $`\Sigma`$. Then $`Z=P_0 H P_0`$ has rank $`O(k)`$, trace bounded below and diagonal at most $`C k/m`$ by (2). Indeed $`\|Z-H\|_*=o(1)`$ by factoring through $`H^{1/2}`$ as in the first proof, using $`\mathrm{tr}((I-P_0)H)\le2\mathrm{tr}(H\Sigma)/c`$. Across distinct pairs $`K_0=-Z+R'`$ with $`\|R'\|_*=o(1)`$ for $`R'=W+Z-H`$.

Keep positive diagonal entries of $Z$ for which the corresponding diagonal of the spectral absolute value $`|R'|`$ is at most **one fourth of that entry**. This loses at most $`4\|R'\|_*=o(1)`$ in trace. Keep a largest surviving entry per vertex. The result has trace bounded below and therefore $`\Omega(m/k)`$ entries. On their indices $`a,b`$ we have $`|R'_{ab}|\le\sqrt{Z_{aa}Z_{bb}}/4`$ by spectral Cauchy–Schwarz. Normalize the corresponding Gram vectors of $Z$ individually. Cover their unit sphere by $`\exp(O(k))`$ cells of diameter at most one, for instance using a maximal half-separated set and disjoint balls of radius one quarter. Within each cell the normalized inner products are at least $`1/2`$, so distinct chosen vertices are adjacent. This gives

```math
 \omega(F)\ \ge\ \Omega(m/k)\exp(-O(k)),
```

contradicting $`m/\omega(F)\ge\sqrt r`$ and $`k=o(\log r)`$. This proves (1).

## Matching graph family

For a prime $a$, take all $`(2a-1)`$-subsets of a $`(4a-1)`$-element set. Represent them by sign membership vectors with one fixed sign appended, normalized to unit length in dimension $4a$. Join vertices when the corresponding vectors have nonzero inner product. Two distinct vertices are nonadjacent exactly at intersection size $`a-1`$. A clique therefore avoids the residue $`2a-1`$ modulo $a$ in all its distinct intersections, since those intersections are between zero and $`2a-2`$. By [Frankl and Wilson, *Intersection theorems with geometric consequences*, Theorem 1](https://www.cs.umd.edu/~gasarch/TOPICS/CRT/FW.pdf#page=2),

```math
 n=\binom{4a-1}{2a-1},\qquad
 \omega(F)\le\binom{4a-1}{a-1}.
```

Stirling gives $`\log r=\Theta(a)=\Theta(\log n)`$ by strict maximality of binary entropy at one half. The displayed vectors supply a legal Gram of rank at most $4a$, hence $`L(F)=O(\log^2 n)`$. By the [mutual information construction](i20-mix-polygraph.md#sufficiency-at-determinant-cost), this implies $`\log M=O_{p,\epsilon}(\log^2 n)`$ at fixed error. Equation (1) gives a matching lower bound on $`\log M`$, hence also on $`L(F)`$, and the affinity-to-mixture inequality gives the matching upper order on minimum single-component affinity loss. The intersection result itself is classical. The comparison here concerns unrestricted mixture costs.

## What approximate Gram zeros imply

A related comparison for [SYNTH's construction](i20-synth-leakage.md) at `592e3f24a`, checked at [`0e2c34274`](i20-check-leakage.md), helps locate the unresolved step. Let $G$ be any unit Gram with $`l=\log\det(I+G)`$ and let $`D_f`$ be its restriction to distinct nonedges, zero elsewhere. Then

```math
 L(F)\le C\, l^2/\log(2+l)+\|D_f\|_F^2 .\qquad (4)
```

To see this, take the entrywise square $`G\circ G`$ and add the weighted Laplacian with off-diagonal weights $`(D_f)_{ij}^2`$. This erases forbidden entries exactly and costs at most the trace $`\|D_f\|_F^2`$ in log determinant. Scaling down to unit diagonal only decreases the cost by eigenvalue comparison after transferring the diagonal scalings between the two square roots. For any PSD sum the increase from adding a PSD term is at most its trace by differentiating log determinant.

Split $`G=G_1+G_0`$ spectrally above and below $l$. The low part has trace at most $`l^2/\log(1+l)`$ by concavity of the logarithm. The two Schur products $`G_0\circ G`$ and $`G_1\circ G_0`$ together cost at most twice that trace. The remaining $`G_1\circ G_1`$ is a principal submatrix of $`G_1\otimes G_1`$. Its log determinant price is at most $`2\,\mathrm{rank}(G_1)\,l`$ by $`1+xy\le(1+x)(1+y)`$ for nonnegative eigenvalues, and $`\mathrm{rank}(G_1)\le l/\log(1+l)`$. This proves (4) since $`l\ge\log2`$.

The squaring step itself can need the larger order. Take independent signs in $d$ coordinates, uniform over a finite list of $`N=\Theta(d^4)`$ rows with exact fourth-order uniformity, each divided by $`\sqrt d`$. For an elementary list take the smallest power of two $`N\ge 2d^4`$ and select $d$ vectors in the binary vector space of size $N$, greedily avoiding sums of at most three previous vectors, including the empty sum. This is possible by the count of sums. Any four chosen vectors are independent over the binary field. Use their sign characters evaluated at every element for the rows. The Gram has $d$ equal nonzero eigenvalues $`N/d`$. Its square under entrywise multiplication has one eigenvalue $`N/d`$ from the constant function and $`\binom d2`$ eigenvalues $`2N/d^2`$ from the mutually orthogonal pair characters. Thus $`l=\Theta(d\log d)`$ yet the squared Gram costs $`\Theta(d^2\log d)`$. This example limits the repair rule. It gives no lower bound on the optimal exact completion.

There is also a sharper qualitative requirement at logarithmic cost. If $`l+\|D_f\|_F^2=O(\log n)`$, then for every fixed $`\delta\gt0`$ a bounded number of cliques cover all but $`n^\delta`$ vertices for large $n$. Discard endpoints of forbidden entries with magnitude above $`1/4`$, at most $`O(\log n)`$ vertices. Keep modes of $G$ above $`n^{\delta/2}`$, of bounded count. The sum of discarded eigenvalues is $`O_\delta(n^{\delta/2})`$ by the same concavity bound. Discard vertices whose lost squared length exceeds $`1/8`$. In the retained bounded dimension, cover the remaining projected vectors by boundedly many cells of diameter at most $`1/2`$. Within a cell their projected inner products are at least $`3/4`$ and restoring tails changes these by at most $`1/8`$. Every cell is therefore a clique.

The polynomial criterion for general graphs is still open. In particular (1) forces $`\omega(F)\ge n\exp(-O(\sqrt{\log n}))`$ at polynomial count, which by itself does not give the bounded cover just derived. Reopen on a proof that controls the whole graph through different conditional sections, or on a family where a cheap approximate Gram forces expensive exact zeros even after arbitrary changes to its allowed entries.

## Verification boundary

The [Python tests](i20-mix-polygraph-sharp.py) use `python3.13 -B` and NumPy. They cover 1,157 matched updates under 21 randomized roundings, all 107,086 distinct vertex pairs for primes two and three, and 55,932 repaired nonedges on 36 Grams. The [Lean checks](i20-mix-polygraph-sharp.lean) verify the relative trace deletion, scalar rounding variance bound and trace transfer using nonnegativity. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero and only standard axioms. The probabilistic, spectral and asymptotic implications are hand arguments. Independent verification of this extension and priority remain open.
