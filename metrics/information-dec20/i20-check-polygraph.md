# A trial preserving every allowed quadratic moment

CHECK · `i20-check-polygraph` · start `c32d07a99` · 20 December 2026

I confirm [MIX (1)](i20-mix-polygraph.md) at `80003f772`. Before reading I knew [the fixed cap argument](i20-check-polynomial.md) at `3f2bfc436` and the earlier Gram tests. I flagged conditioning on rare outcomes, changes to fields at merged sites, concentrated eigenvectors, nuclear comparison and uniformity over subsets. Here is a separate proof covering all strengths at once. Matching adds a strictly positive margin on the small modes. This allows an exact repair with entropy loss sublinear in the section size.

Use a fixed positive law $p$ of two signs with $`\log p=c'+hx+ky+Jxy`$, $`J\ne0`$. On a prescribed graph $F$ of $n$ vertices, $`P=p^{\otimes n}`$ and the component $Q$ permits arbitrary unary fields and cross-sign quadratic terms on edges only. Put $`r=n/\omega(F)`$. As $`r\to\infty`$,

```math
\inf_Q[-\log\mathcal A(P,Q)]/\log r\longrightarrow\infty .
```

## Selecting a single section

Suppose the negative log affinity were $`O(\log r)`$ along some sequence. Positive components suffice by continuity at each size. Begin at the normalized geometric mean of the two laws. On a remaining section of $m$ vertices call its conditional law $u$ and the component conditional law $q$. Use the sum of the two divergences to $`p^{\otimes m},q`$ plus the total correlation of the whole pair variables. Initially this is at most $`C\log r`$, since the sum of divergences is twice negative log affinity and total correlation is at most divergence to the product.

Revealing vertex $j$ under $u$ drops this potential in expectation by exactly

```math
D(u_j\Vert p)+D(u_j\Vert q_j)+\sum_{i\ne j}I_u(X_i;X_j)
```

by the chain rules. If this exceeds $`K/m`$, take a positive child achieving at least the expected drop. With $`K\gt4C+4`$ the harmonic sum prevents crossing below $`n/\sqrt r`$ for large $r$. At termination $`\omega(F)=o(m)`$, $`D(u\Vert q)=o(m)`$ and every displayed charge is at most $`K/m`$. No lower bound on the probability of this branch is needed. Conditioning alters only unrestricted fields and a constant in the surviving log score.

Write $`\Sigma=D+E`$ for the sign covariance with diagonal pair blocks $D$. Uniform convergence of the marginal tables to $p$ gives $`D\succeq cI`$ for fixed $`c\gt0`$. Squared scalar cross covariances are bounded by twice the pair information by Pinsker. Thus $`\|E\|_F=O(1)`$ and each row has length $`O(m^{-1/2})`$.

## Opening a spectral gap at no score cost

Let $U$ have orthonormal columns for the eigenvalues of $`\Sigma`$ below $`c/2`$. Each such column $z$ satisfies $`\|Ez\|\ge c/2`$, so their number is bounded. The pair equations $`(D_i-\gamma I)z_i=-(Ez)_i`$ at eigenvalue $`\gamma`$ give a uniform bound on the two-row blocks of $`\sqrt m U`$. Partition these blocks into boundedly many cells of Frobenius diameter at most $`1/4`$. In each take a maximal matching of **nonedges**. The leftovers form a clique per cell, hence total $`o(m)`$. Take one cell if there are no low modes.

Choose a small fixed $`0\lt t\lt c/44`$. On matched vertices put $`\Delta`$ with zero diagonal and both off-diagonals $`-t\,\mathrm{sign}(J)`$. Add $`2t I_2`$ between each matched pair of vertices. Call this entire symmetric adjustment $B$. We have $`\|B\|\le3t`$. For $`x=Ua`$ let $u_0$ be squared mass on leftovers and $d$ the sum of squared differences $`\|x_i-x_j\|^2`$ on matches. Then $`u_0=o(\|x\|^2)`$ uniformly by the row bound, and $`d\le \|a\|^2/32`$ by the cell diameter. Thus

```math
 x^\top Bx\ge 2t(\|x\|^2-u_0-d)-t\|x\|^2\ge 3t\|x\|^2/4 .
```

For lengths $X,Y$ of the low and complementary parts the form of $`S=\Sigma+B`$ is at least

```math
 (3t/4)X^2-6tXY+(c/2-3t)Y^2\ge (t/4)(X^2+Y^2).
```

This uses $`(X-6Y)^2\ge0`$. All altered entries are invisible to the component.

On each matched vertex take $`p'_i(x,y)=u_i(x,y)-t\,\mathrm{sign}(J)xy/4`$. Means are unchanged and the entropy derivative at $p$ is $`|J|`$. The gain is at least $`t|J|/2`$ per matched vertex for small $t$ and large $m$. Merge each match into one site of four signs with table

```math
p'_i(w_i)p'_j(w_j)+w_i^\top(E_{ij}+2t I_2)w_j/16 .
```

Sign orthogonality realizes exactly the desired moments inside that site. Uniform positivity follows from the original floor and the row bound. The divergence from the product of the two changed laws is $`O(t^2+1/m)`$ by the chi-squared bound. At leftover sites use the original laws. For sufficiently small fixed $t$ the sum of site entropies beats $`H(u)`$ by at least $`t|J|m/4`$ by subadditivity.

## Exact cross moments by simultaneous truncation

Whiten $S$ within these new sites to get $C_0$ with identity site blocks. The local covariance eigenvalues are uniformly bounded above and below, so $`C_0`$ retains a positive spectral margin. Its off-site rows still have length $`O(m^{-1/2})`$. Set

```math
 \delta=m^{-1/8},\qquad T=I+(C_0-I)/(1-\delta)^3,\qquad L=I-\sqrt{T}.
```

For large $m$, $T$ is positive since $`\|C_0-I\|=O(1)`$. Rows of $L$ have the same length bound by $`L^2\preceq(I-T)^2`$. This inflation uses the positive gap. Compare [SYNTH (2)](i20-synth-round.md) at `f033a1203`.

Draw the sites independently from their new laws $`\pi_i`$ with centered whitened signs $`W_i`$. Use [the simultaneous truncation](i20-check-polynomial.md#from-a-covariance-to-an-actual-trial) on $`Y=LW`$ at $`\|Y\|_\infty\le b\delta`$ for small fixed $b$. On failure set the entire vector to zero, then center to obtain $G$. Failure probability is at most $`4m\exp(-\Omega_b(m^{3/4}))`$ by Hoeffding over independent bounded sites. The squared norm of $Y$ is deterministically $`O(m)`$, so $`\mathbb E\|Y-G\|^2`$ is smaller than every inverse power of $m$.

Independently given the draw, keep each site except with probability $`\delta`$ when its new letter $z$ is drawn with probability

```math
\pi_i(z)\big[1-(1-\delta)\langle G_i,W_i(z)\rangle/\delta\big].
```

Boundedness makes the bracket lie in $`[1/2,3/2]`$. Both centerings give exact marginal laws. Comparing the full record with independent refresh bounds divergence to the product by $`m\delta\log(3/2)`$. Conditional means equal $`(1-\delta)(\sqrt T W+Y-G)`$. Conditional independence and Cauchy–Schwarz give off-site covariances $`(1-\delta)^2 T_{ij}+e_{ij}`$ where every entry of $e$ is uniformly smaller than every inverse power in magnitude.

Mix this result with probability $`\delta`$ of a second law whose density relative to the independent new sites is

```math
 1-\frac{1-\delta}{\delta}\sum_{i\lt j} W_i^\top e_{ij}W_j .
```

The density lies in $`[1/2,3/2]`$ since there are only quadratically many bounded terms times superpolynomially small errors. Centering gives normalization and exact site laws. Independence and whitening isolate precisely $`-(1-\delta)e_{ij}/\delta`$ as its cross covariance. Thus the mixture gives $`(C_0)_{ij}`$ exactly at every off-site block. Convexity keeps the divergence to the product $`o(m)`$.

The resulting trial $v$ has covariance $S$ and all original means. Hence $`\mathbb E_v\log q=\mathbb E_u\log q`$ even for unbounded sequences of strengths and asymmetric edge blocks. But $`H(v)-H(u)=D(u\Vert q)-D(v\Vert q)\le o(m)`$, contradicting the linear entropy gain.

## Audit of the pinned comparison

The bounded branch of `80003f772` uses the opposite of the diagonal change across a match. It annihilates equal rows and permits damping by a fixed small amount because the Frobenius price is bounded per vertex. Off-site covariance errors there are measured only after merging.

For the other branch I checked the signed tests against [the earlier review](i20-check-completion.md). In (5) the conditional diagonal variance loses the local covariance of the Gaussian shift, uniformly $`sI+O(s^2)+o(1)`$. Projection on both sides therefore cancels the $`sB`$ part of the shift in the pin's notation. Nuclear normalization bounds the cost of the operator error. Deleting rows longer than $`m^{-1/4}`$ loses at most $`O(m^{-1/4})`$ in the trace against $E$ by its row bounds. Independent restoration preserves the restricted trial comparison. A fixed positive eigenvalue after deletion would allow shifting means in its direction by $`m^{1/8}`$ with vanishing coordinate cost and divergent normalized gain.

For the negative projection of the pin, leakage on the diagonal is at most $`m^{-1/2}/m^{-1/4}`$. The complementary part $L$ has vanishing Frobenius norm since its squared norm there is at most operator norm times nuclear norm. The test against half the off-block spectral sign of $`W=\mathcal O(L)`$ gives $`s\|W\|_*/2`$ exactly, as block erasure is self-adjoint for trace pairing. Take the size limit before sending $s$ down. Both the nuclear residual and negative energy vanish. Compression of the positive matrix $H$ of negative-mode magnitudes to the low projection $P_0$ of the restricted covariance costs at most $`2\sqrt{\mathrm{tr}(H)\mathrm{tr}((I-P_0)H)}`$ in nuclear norm. Its trace stays positive by the first signed test against $E$. The row bound still applies to this principal restriction. Thus a positive fraction of coordinates have diagonal at least a fixed multiple of $`1/m`$, with at most two per vertex. Erasing large diagonals of the absolute residual controls every remaining entry by Cauchy–Schwarz. The bounded dimensional packing then gives a linear clique as claimed.

## Uniformity and controls

For a mixture using the same graph across labels with global TV at most fixed $`\epsilon\lt1`$, some component has affinity at least $`(1-\epsilon)/\sqrt M`$ for label count $M$ by square-root subadditivity. On any nonempty induced subset $U$ a positive exterior section retains at least that affinity because the exterior geometric weights sum to at most one. The section may depend on $U$. If the maximum of $`|U|/\omega(F[U])`$ exceeded $`n^\alpha`$ infinitely often for fixed $`\alpha\gt0`$, apply (1) only to a maximizing sequence. Polynomial count is impossible. This is a uniform exponent statement and allows a vanishing clique fraction.

[Python](i20-check-polygraph.py) conditions independent fair first signs on zero sum with opposite weights on the two classes of a complete bipartite graph. The second sign has conditional mean $`1/8+\rho x`$. Its null direction makes opposite-class matching indefinite in all 16 tests. Within-class nonedges give minimum eigenvalue at least $`1.88t`$ in these tests. A separate rational check repairs 20 cross moments at three skew sites by dual sign characters. [Lean](i20-check-polygraph.lean) checks low-mode mass, spectral slack and attenuation accounting at trust zero with standard axioms. Parent Python and Lean replayed. The entropy, conditioning and asymptotic arguments are hand proofs. No priority, sharper rate, graph equivalence or feature pricing claim.

```sh
python3.13 -B metrics/information-dec20/i20-check-polygraph.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-check-polygraph.lean)
```
