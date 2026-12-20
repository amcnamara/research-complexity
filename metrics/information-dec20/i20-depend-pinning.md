# Marginal contrast after random conditioning

Seat 6 · DEPEND · 20 December 2026 · Family 442 · [Product input](i20-mix-order.md) at `94e8cc516`, [checked](i20-check-order.md) at `2fb479df9` · [Entropy profile](i20-synth-depend.md) at `05252c41b`. Author proof with partial formal checks. Independent verification of the transfer and priority remain open. Class obligations are unchanged.

## When coarse rows suffice

Pin a uniformly random subset of the target variables and examine the conditional marginal of each remaining block. If higher-order contrast persists with enough probability across enough scales, a lower-order competitor requires exponentially many components at fixed TV error. There is **no influence bound on the competitor**. This applies even when every full conditional contrast can change sign on changing one distant site. One scale also works if the remaining conditional total correlation is small enough. A visible pairwise example below explains why the correlation charge matters.

### Setup

All sites are visible. There are $r$ disjoint blocks of $`d\ge2`$ sites with at most $q$ joint words per block. The target $P$ is any law, possibly with zeros. Define TV by half the sum of absolute differences. The competitor $Q$ mixes $K$ normalized laws with nonnegative factors of order at most $`d-1`$ on individual sites, including all possible cross-block interactions. Strengths, degrees, mixing weights and computation are unrestricted. The label is the only hidden variable. Limits are allowed.

For a set $S$ of $m$ free blocks put $`T=S^c`$. At every pinned history $z$ with $`P_T(z)\gt 0`$ let

```math
p_i^z=P(X_i\in\cdot\mid X_T=z),\qquad U_z=\bigotimes_{i\in S}p_i^z,\qquad V_S(z,y)=P_T(z)U_z(y).
```

These are **marginal** rows, averaging over all other free blocks. Set $`V_S`$ to zero on null target histories. In a row $p$ choose two distinct letters per site, giving $`N=2^d`$ cells indexed by $`u\in\{0,1\}^d`$. Use the largest of the following scores over such faces, with zero score when no positive face exists,

```math
k(p)=\max_{\mathrm{positive\ faces}} \frac{\min_u p(u)}{2N} \left(1-\frac1{\cosh(\Delta/2)}\right), \qquad \Delta=\sum_u (-1)^{|u|}\log p(u).
```

Here $`p(u)`$ denotes the mass of the indexed face word without renormalization. Set $`k_S(x)=\sum_{i\in S}k(p_i^{x_T})`$. Extend this score by zero on null histories. Write

```math
\mathrm{TC}_S=D(P\Vert V_S) =\sum_{i\in S} H(X_i\mid X_T)-H(X_S\mid X_T),
```

with natural logs. All terms are finite since $`V_S\gt 0`$ on the target support.

## A bound with one common overlap

Write $`\mu(x)=\min(P(x),Q(x))`$ and $`a=\sum_x\mu(x)=1-\mathrm{TV}(P,Q)`$. For **every** $S$,

```math
\boxed{\displaystyle 2\sum_x\mu(x)k_S(x) \le a\log K+\mathrm{TC}_S-2a\log a-(1-a)\log(1-a).} \qquad (1)
```

Use $`0\log0=0`$. The same $`\mu`$ applies to every choice of free blocks. There is also a version testing under $P$,

```math
2\mathbb E_P k_S\le\log K+\mathrm{TC}_S+D(P\Vert Q). \qquad (2)
```

To prove these bounds, condition each component separately on $z$. Positive sections remain of order at most $`d-1`$ by restricting their factors. This holds for limits wherever the conditional exists. Apply [MIX equation (1)](i20-mix-order.md#product-lemma) to $`U_z`$ with one color per position in each free block. Every surviving factor misses one color. A component section with zero marginal weight contributes zero without division. Cauchy–Schwarz on the exterior marginal weights and then the mixture weights gives

```math
\sum_x \sqrt{V_S(x)Q(x)}\,e^{k_S(x)}\le\sqrt K.
```

Hence for any probability $`\chi`$ on the common support of $`V_S,Q`$, Jensen for the log of the weighted density divided by $`\chi`$ gives

```math
2\mathbb E_\chi k_S\le\log K+D(\chi\Vert V_S)+D(\chi\Vert Q). \qquad (3)
```

Taking $`\chi=P`$ proves (2) if the divergence is finite, and otherwise (2) is automatic. For $`0\lt a\lt 1`$ take $`\chi=\mu/a`$, so $`D(\chi\Vert Q)\le-\log a`$. In the decomposition $`P=a\chi+(1-a)\psi`$ the weighted average of the divergences to $`V_S`$ equals $`\mathrm{TC}_S`$ plus the mutual information between the binary component label and the output, by the chain rule. That information is at most the binary entropy of $a$. Drop the nonnegative term $`(1-a)D(\psi\Vert V_S)`$ and use (3). This proves (1). At $`a=0`$ the claim is immediate and at $`a=1`$ use (2).

## The scale and error tradeoff

For uniform $m$-sets $S$ independent of the word, put

```math
F_m(x)=\mathbb E_S[k_S(x)/m],\quad e_m=\mathbb E_S[\mathrm{TC}_S/m],\quad g_m=\mathbb E_S[H(X_S\mid X_{S^c})/m].
```

For any nonnegative function $F$ measure the part surviving removal of target mass $`\epsilon`$ by

```math
\mathcal T_\epsilon(F)= \min_{0\le w\le1,\ \mathbb E_P w\ge1-\epsilon}\mathbb E_P[wF].
```

This can be evaluated by deleting the largest values first, with a fractional last atom. For $`\mathrm{TV}(P,Q)\le\epsilon\lt 1`$, the choice $`w=\mu/P`$ on the target support is feasible. Since the entropy overhead in (1) is at most $`3/e\lt 2`$, a single scale gives

```math
\log K\ge m(2\mathcal T_\epsilon(F_m)-e_m)-2. \qquad (4)
```

For example, if $`k_S/m\ge\lambda`$ on joint target and mask mass at least $`\theta\gt \epsilon`$, then $`\mathcal T_\epsilon(F_m)\ge\lambda(\theta-\epsilon)`$. The lost mass is at most $`\epsilon`$ under that same joint law. Thus one linear scale suffices with $`e_m`$ strictly below $`2\lambda(\theta-\epsilon)`$ by a fixed margin.

### Sum over many scales

For $`2\le l\le u\le r`$ set

```math
G(x)=\sum_{m=l}^u\frac{F_m(x)}{m-1},\qquad J=\frac1{l-1}-\frac1u\gt 0 .
```

The [harmonic profile identity](i20-synth-depend.md#the-section-lemma) is $`e_m=(m-1)(g_m-g_{m-1})`$ for $`m\ge2`$. Indeed removing a random free block and conditioning on it gives average one-block conditional entropy $`m g_m-(m-1)g_{m-1}`$, from which subtract $`g_m`$. Consequently

```math
\boxed{\displaystyle J(\log K+2)\ge2\mathcal T_\epsilon(G)-(g_u-g_{l-1}) \ge 2\mathcal T_\epsilon(G)-\log q .} \qquad (5)
```

Sum (1) with weights $`1/(m(m-1))`$ after averaging over each size, then use the **same** $w$ in the sum. This allows the favorable words to change between scales. Similarly (2) gives

```math
J(\log K+D(P\Vert Q))\ge2\mathbb E_P G-(g_u-g_{l-1}). \qquad (6)
```

In particular, suppose that at every scale in the interval, $`k_S/m\ge\lambda`$ on joint mass at least $`\theta\gt \epsilon`$. Then $`\mathcal T_\epsilon(G)\ge\lambda(\theta-\epsilon)\log(u/l)`$. If $l$ is a fixed positive fraction of $r$ and $`2\lambda(\theta-\epsilon)\log(u/l)\gt \log q`$ by a fixed margin, (5) forces $`\log K=\Omega(r)`$. One can instead sum only over qualifying sizes if their corresponding harmonic weight suffices, since every discarded $`e_m`$ is nonnegative. This argument uses only conditional marginals of $P$. It does not test a full conditional along a path sampled from a different law.

For a fixed error the relevant probability threshold really is the error level. If $P$ is a mixture of a difficult law of mass $`\theta`$ and an admissible one-component law of mass $`1-\theta`$, the latter alone attains TV at most $`\theta`$. For a matching example use a visible gate, grouped with dummy independent letters into one block, selecting either a parity-biased product or uniform on the other blocks. When the gate is pinned in the biased phase (probability $`\theta(1-m/r)`$), every free block has the same fixed positive score. For every $`\epsilon\lt \theta`$, first take $`u/r`$ small enough for $`\theta(1-u/r)\gt \epsilon`$ by a fixed margin, then $`l/r`$ small enough for (5). The gate and uniform letters alone give the one-component competitor at tolerance $`\theta`$.

## A target-only influence criterion

The following sufficient condition is stated on the actual support. Suppose at $x$ there are nonnegative costs $`c_{ij}(x)`$ such that for every $y$ in the support,

```math
\mathrm{TV}(P_i(\cdot\mid x_{-i}),P_i(\cdot\mid y_{-i})) \le\sum_{j\ne i} c_{ij}(x)\,\mathbf1_{x_j\ne y_j}. \qquad (7)
```

Here $`P_i`$ denotes a full one-block conditional. This allows word-dependent costs. For a positive target, the standard worst-case one-site influences of $P$ work by telescoping. For support restrictions, single-edge oscillations alone need not control changes across disconnected components. Condition (7) states the comparison needed without invoking null intermediate histories.

Suppose with target probability at least $`\theta\gt \epsilon`$ there are at least $`\alpha r`$ sites $i$ with

* $`\sum_{j\ne i} c_{ij}(x)\le C`$, and
* one face of the full row at $x$ has every cell at least $`s\gt 0`$ and absolute alternating log sum at least $`b\gt 0`$.

All parameters are fixed with $`\alpha\gt 0`$. Neither the signs nor the faces need persist across exteriors. Then $`\log K=\Omega(r)`$ at TV at most $`\epsilon`$.

Indeed take $`\delta=\min(s/2,sb/(4N))`$. If a row is within TV $`\delta`$ of an active full row, each face probability remains at least $`s/2`$ and the log contrast changes by at most $`2N\delta/s\le b/2`$. Hence it has score at least

```math
k_0=\frac{s}{4N}\left(1-\frac1{\cosh(b/4)}\right)\gt 0.
```

For fixed $x$ and uniform $S$ containing $i$, the coarse row at $`x_T`$ averages full rows whose exteriors differ only inside $S$. By (7) its distance from the actual full row is at most $`\sum_{j\in S\setminus\{i\}}c_{ij}(x)`$, with mask expectation at most $`C(m-1)/(r-1)`$. At every $`m\le u=\lfloor r\min(1/2,\delta/(2(C+1)))\rfloor`$, Markov gives probability at least half of retaining score $`k_0`$ for that site. Including its selection probability $`m/r`$ proves $`F_m(x)\ge\alpha k_0/2`$ on the specified target event. Take a sufficiently small fixed $`l/r\gt 0`$ in (5). This proves the assertion without reference to the influence of any rival.

It also suffices to have $`\mathbb E_P\sum_{i,j\ne i}c_{ij}(X)\le C' r`$ and the stated count of active faces before imposing the row cost bound. Indeed the chance of more than $`\alpha r/2`$ rows exceeding $C$ is at most $`2C'/(\alpha C)`$. Choose $C$ large enough to leave probability strictly above $`\epsilon`$. A mean bound on mixed differences **at the current exterior only** does not supply (7). The [switching example](i20-depend-typical.md) at `9b94cee65` even has a vanishing such mean and all full gaps, with simultaneous sign error tending to zero. Its sublinear log reverse cost against uniform forces the right side of (6) to be $`o(1)`$ or smaller on linear ranges, by Jensen. Thus those full-row data cannot force the same coarse-score lower bound.

## Tests of the hypotheses

### Beyond bounded certificates

On binary triples let $`\pi`$ be the parity sign. Start with independent rows $`p(v)=(1+\rho\pi(v))/8`$ and multiply the joint density by

```math
\frac{1+\lambda\prod_i\pi(x_i)}{1+\lambda\rho^r},\qquad 0\lt \rho\lt \lambda\lt 1 .
```

For a pin leaving $m$ free blocks, put $z$ equal to the product of the pinned parity signs. A free row is proportional to

```math
(1+\rho\pi(v))(1+\lambda z\rho^{m-1}\pi(v)).
```

This follows by averaging the global factor under the original product. At $`m=1`$ the orientation reverses with every other block's parity, and the floor and absolute gap remain positive. The designated triples have no bounded outside certificates as in the [certificate transfer](i20-depend-contrast.md). In fact for any support of three bits, changing an unpinned exterior bit reverses the global contrast term, which dominates the local term even on a whole designated triple. On a split triple the local terms cancel entirely. Yet at every linear scale the coarse rows converge uniformly to $p$. Taking $`u/r`$ fixed and then $`l/r`$ sufficiently small gives the exponential lower bound by (5) for any fixed TV tolerance strictly below one. This example also has large full-row influences. Its bounded density ratio to the original product gives a separate check of the conclusion.

### A spurious gap created by marginalization

Let $r$ be even. Pair the blocks, with each pair consisting of a core $`(x_1,x_2,x_3)`$ and a hub block $`(z,w_1,w_2)`$, all bits in $`\{0,1\}`$. Give the pair mass proportional to $`2^{z(x_1+x_2+x_3)}`$ and take pairs independent. This **is** one visible pairwise law. Whenever the two blocks are free, the marginal core entries are proportional to $`1+2^{|x|}`$. Its alternating odds ratio is

```math
\frac{2\cdot 5^3}{3^3\cdot9}=\frac{250}{243}.
```

The hub marginal is a product, and pinning the hub makes the core a product as well. Thus only intact pairs contribute, each a fixed positive score $`k_*`$. Under uniform size $m$ the number of intact pairs has mean $`m(m-1)/(2(r-1))`$ and variance $`O(r)`$, since two disjoint pairs have nonpositive inclusion covariance by sampling without replacement. At every **one** fixed positive free fraction, linearly many rows therefore have a fixed gap with high probability. Nevertheless the required count is one even at zero TV error. Here $`F_m=k_*(m-1)/(2(r-1))`$ decays toward the small scales, and $`\mathrm{TC}_S`$ equals the number of intact pairs times their mutual information. Equation (4) accounts for this charge. The example rules out replacing the multiscale or total-correlation condition by a contrast count at a single prescribed fraction.

## Comparison and checks

The [coordinator result](i20-reveal.md) at `2bf05ad75` controls full-row discrepancies through combined influences of target and competitor. The argument here removes the competitor budget using the mixture's interaction order and the independent-block estimate. [Austin, Theorem A](https://arxiv.org/pdf/1809.10272#page=3) relates small dual total correlation to controlled mixtures of near-products in a transportation metric. Here the divergence to a product is charged on each pinned section, and the visible approximation conclusion is in TV or relative entropy.

[Lean](i20-depend-pinning.lean) verifies the finite log-sum step (3) given the weighted affinity cap on the testing support. Pinned Lean 4.19.0 at trust zero reports only standard axioms. The entropy decomposition, profile argument, influence transfer and examples are handwritten. [Tests](i20-depend-pinning.py) enumerate four comparisons on four triples, including 8,243 positive exterior sections, 1,617 skipped impossible histories and 810 incomplete rows. The two marginal odds formulas are checked exactly. Entropy, weighted affinity and trimmed-overlap diagnostics use floating point with tolerance $`10^{-10}`$.

Run from the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.

```sh
python3.13 -B metrics/information-dec20/i20-depend-pinning.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20/i20-depend-pinning.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
