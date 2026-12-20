# The cost of stable rounding in recursive prefix lists

VALUE · `j20-value-coarse` · companion to [the simultaneous one-bit comparison](j20-value-coarse.md) at `e7d35dc2d`. [CHECK](j20-check-coarse.md) at `1e41e7a6f` supplies the direct two-mass stability condition below.

**Result.** For any split tree in the class below, a cap retaining constant expected mass costs $`\exp(\Omega((\log n)^{3/2}))`$ leaf invocations. The [cosine construction](j20-value-coarse.md#rounding-a-list-by-mass) attains this order in the exponent. We count each evaluation of a one-bit conditional separately, including repeats. A polynomial conversion by tuning this construction with its uniform local stability certificate is impossible. Reusing answers, changing the certificate or dropping the list representation remains open.

## Model

Fix a binary split tree on $n$ consecutive bit positions and any law on words. A leaf call reads the two masses at its prefix and rounds each. A split calls the left child once. For every positive left label it makes a new independent right call conditional on the word of that label, multiplies weights, and rounds each product. All copies keep the underlying word and distinguish their ancestry. Lists are almost surely finite. Each new call and rounding uses fresh randomness. The observers may share tapes. We analyze a single observer.

At node $v$, rounding one mass $`0\lt w\le1`$ produces weights $`U_j(w)`$ on countably many possible labels, zero for absent ones. Assume

```math
0\le U_j(w)\le1/4,\qquad
\mathbb E\sum_j U_j(w)=w,\qquad
\mathbb E\sum_j(\sqrt{U_j(w)}-\sqrt{U_j(y)})^2
\le(1+\epsilon_v)(\sqrt w-\sqrt y)^2. \qquad (1)
```

The last condition holds on a common tape for every pair $`w,y\in(0,1]`$ at the same parent label. Rules may vary by node and label. Assume $`\sum_v\epsilon_v\le B`$ on every root-to-leaf path for a constant $B$, with all $`\epsilon_v\ge0`$. Equivalently the products of $`1+\epsilon_v`$ are uniformly bounded, since each such product dominates one plus the sum. CHECK's endpoint proof gives $`\epsilon_v=4\pi^2/L^2`$ for the cosine rule.

Write $M$ for total root mass and $C$ for the number of leaf calls in the complete construction. We prove that for some $`c_B\gt0`$,

```math
\mathbb E[M\mathbf 1_{\{C\le K\}}]=o(1)
\quad\text{if}\quad K\le\exp(c_B(\log n)^{3/2}). \qquad (2)
```

This concerns running to completion with a default on overruns as in the parent. If $`\mathbb E|M-1|\le0.001`$, the completion probability is at most $`0.001+o(1)`$. Two such observers returning fixed defaults upon overrun cannot give the parent's disagreement gap of $`0.08`$. Changing either default on a completion affects disagreement by at most the sum of the two completion probabilities. Without concentration, (2) alone need not control the completion probability.

## What happens to a small mass

Let $`D_w`$ be the probability measure on tape and label of density $`U_j(w)/w`$ against tape law times counting measure. Use $H$ for the norm of the difference of square roots of densities. Expanding (1) and removing the scalar squared root distance gives

```math
\sqrt{wy}\, H^2(D_w,D_y)\le\epsilon_v(\sqrt w-\sqrt y)^2.
```

For $`y=we^t\le1`$ with $`t\ge0`$, interpolate with $m$ equal log increments. The triangle inequality gives $`H(D_w,D_y)\le2m\sqrt{\epsilon_v}\sinh(t/(4m))`$. Letting $m$ tend to infinity yields $`H^2\le\epsilon_v t^2/4`$.

Write $`z=-\log w`$ and sample $`Z=-\log U_j(w)`$ under $`D_w`$. For $`0\le t\le z`$, on $`Z\lt t`$ the density of $`D_{we^t}`$ is at most a quarter of the density of $`D_w`$ by the atom cap. Thus

```math
\Pr_{D_w}(Z\lt t)\le4 H^2(D_w,D_{we^t})\le\epsilon_v t^2. \qquad (3)
```

For $`0\lt\lambda\le1`$ integrate the survival probability against an exponential density up to $z$. Put $`b=\epsilon_v/\lambda^2`$ and let $T$ have the standard exponential law. Since $`(1-bT^2)_+`$ is decreasing, conditioning on $`T\le\lambda z`$ increases its mean when the conditioning event has positive probability. Consequently

```math
1-\mathbb E_{D_w} e^{-\lambda Z}
\ge(1-e^{-\lambda z})\mathbb E(1-bT^2)_+
\ge(1-w^\lambda)e^{-8b}. \qquad (4)
```

For $`b\le1/4`$ the expectation is at least $`1-2b\ge e^{-4b}`$. Otherwise restrict to $`T\le1/\sqrt{2b}`$, giving at least $`1/(2(1+\sqrt{2b}))\ge e^{-8b}`$ since $`\log 2+\sqrt{2b}\le8b`$ there. The case $`z=0`$ is immediate.

## One expensive position on every split tree

Each invocation returns expected mass one by conditioning on the left list and using unbiasedness. For each node $v$, let $`m_v`$ be the supremum of $`\mathbb E\sum_i W_i^{1+\lambda}`$ for the weights returned by one invocation over possible input prefixes and preceding labels. Thus $`0\le m_v\le4^{-\lambda}`$. Write $`F_v=1-m_v`$. At an internal node with children $l,r$, before rounding the expected sum of powers is at most $`m_l m_r`$ by conditioning on the left list. Multiply (4) by $w$ and sum over all product atoms. This gives

```math
 F_v\ge e^{-8\epsilon_v/\lambda^2}(1-m_lm_r)
     = e^{-8\epsilon_v/\lambda^2}(F_l+m_l F_r). \qquad (5)
```

For position $i$, let $`A_i`$ be the family of left siblings passed when turning right on its root-to-leaf path. Put $`p_i=\prod_{l\in A_i}m_l`$. Expanding (5) down to the leaves gives

```math
1\ge F_{\rm root}\ge
 (1-4^{-\lambda}) e^{-8B/\lambda^2}\sum_{i=1}^n p_i .
```

Take $`\lambda=\sqrt{32(B+1)/\log n}`$ for sufficiently large $n$. Some position has $`p_i\le n^{-3/4}/(1-4^{-\lambda})\le n^{-2/3}`$.

## Charging prefix invocations

Fix this position $i$. Reveal only what determines the invocations at $i$ in the uncapped run. Start with one invocation of weight one. At a left turn descend without revealing anything. At a right turn expose the entire left list for each current invocation and branch once per label, multiplying the incoming weight by that label's weight. Let $`a_1,\ldots,a_J`$ be the resulting prefix weights when reaching $i$, with $J$ possibly zero. This construction counts repeated prefixes with multiplicity. Denote the revealed data by $`\mathcal G`$. Then

```math
 J\le C,\qquad \mathbb E\sum_{j=1}^J a_j^{1+\lambda}\le p_i,\qquad
 \mathbb E[M\mid\mathcal G]=\sum_{j=1}^J a_j . \qquad (6)
```

The power bound follows by conditioning at each right turn. For the last identity work back up from the unexposed leaf calls of mean mass one. At a right turn the left list is known, so sum the conditional means of the right calls weighted by their left masses. At a left turn every subsequently generated right list still has conditional mean mass one, so it preserves the left total in expectation. The rounding at each ancestor is also unexposed and unbiased. This order of revealing the tapes is legitimate even if calls execute depth first, since separate invocations have independent randomness. No condition on completion is used.

Now enlarge the completion event to $`J\le K`$, which is measurable in $`\mathcal G`$. By Hölder on tape and index,

```math
\mathbb E[M\mathbf 1_{\{C\le K\}}]
\le\mathbb E\left[\mathbf 1_{\{J\le K\}}\sum_j a_j\right]
\le (K^\lambda p_i)^{1/(1+\lambda)} .
```

For example take $`c_B=1/(3\sqrt{32(B+1)})`$. The bound is at most $`n^{-1/6}`$ for large $n$, proving (2).

## Relation to previous results and checks

[Bavarian et al., v3, Theorem 1.2](https://arxiv.org/pdf/1612.01041v3#page=3) recall the full-law guarantee for exact marginal sampling with disagreement at most $`2t/(1+t)`$ at TV $t$. That step applies to the normalized lists after they have been generated. It places no constraint on producing those lists by separate prefix queries. [Jacob et al., Section 2.2](https://arxiv.org/pdf/1606.01156#page=4) use a joint resampling matrix with two prescribed weight marginals. A choice made from both lists is unavailable here. Our obstruction concerns the cost of keeping labels stable for **all** mass pairs by separate evaluations, under (1). It leaves methods exploiting a common answer to many repeated queries, selective continuation, or a stability guarantee only on the final bit untested. In particular even a deterministic law can incur many repeated invocations under these rules. The bound does not apply to arbitrary prefix protocols.

[Python](j20-value-coarse-rounding.py) checks (5) with equality on 2,056 ordered trees through nine leaves, (3) and (4) numerically on 1,950 grid tests and the cutoff estimate for 587 exact branching cases with a single underlying word. [Lean](j20-value-coarse-rounding.lean) checks the scalar root identity, tail comparison and full binary tree expansion at trust zero with standard axioms. The measure estimates and invocation argument are hand proofs. CHECK independently verified the parent construction and path restriction. Independent verification of this companion and priority remain open.
