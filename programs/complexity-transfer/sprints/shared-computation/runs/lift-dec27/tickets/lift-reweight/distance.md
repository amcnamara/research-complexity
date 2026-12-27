# How far can the supported words be from exact uniformity?

Consider the sets $E$ of [threshold.md](threshold.md) at `63f54ea7ed8404d89f1183a21d1f8b0f51225bcc`. The upper and lower projection ratios through $`K=\lfloor\delta N\rfloor`$ differ from one by at most $`2^{-cb}`$. In a different experiment let $`\rho`$ be **any** law with exactly uniform projections through $k$. Constants below depend only on $`\delta`$.

**Robust separation.** There are $`C,c_2,c_3\gt 0`$ such that on these same examples, simultaneously for $`Cb\le k\le N`$,

```math
       \rho\{y:\mathrm{dist}(y,E)\le c_2\sqrt{kN}\}
                    \le 2^{-c_3 k} .\qquad (1)
```

Distance counts sign changes. Thus the total variation distance from **any** law on $E$ to **any** such exact law is at least $`1-2^{-c_3 k}`$. Under every coupling of these two laws the expected number of changed signs is at least $`c_2\sqrt{kN}(1-2^{-c_3k})`$. Some coordinate therefore changes with probability at least $`c_2\sqrt{k/N}(1-2^{-c_3k})`$.

Take degree $`d=k`$ and the largest available block count $B$ with $`rB\le k`$ from [the scalar proof](threshold.md). Thus $`B\ge k/(WL)`$. Write $`w=\lfloor N/B\rfloor\ge N/(2B)`$. At a word $`x\in E`$ choose a winning phase vector. Its product of positive $f$ factors is at least $`2^{(1-\zeta)B}`$, with $`\zeta=(1-\delta)/12`$. A single sign flip changes the natural log of this product by at most $`H/\sqrt w`$, since at most one factor changes. This is where the positivity and smoothness of the block densities enter. For

```math
       \mathrm{dist}(x,y)
       \le c_2\sqrt{kN}
       \le \frac{\zeta\ln2}{8H}\,B\sqrt w
```

choose $`c_2`$ small enough using $`B\sqrt w\ge\sqrt{kN/(2WL)}`$. The same entry remains within a factor $`2^{\zeta B/8}`$ of its lower bound. The corresponding polynomial product majorizes it everywhere. Therefore at **every** such $y$, the single list polynomial normalized in uniform second norm has value at least

```math
       \frac{2^{(1-\zeta-\zeta/8)B}}
            {2^{R B+1}\,2^{5\zeta B/2}}
         = 2^{3\zeta B/8-1}\ge 2^{\zeta B/4}
```

for large enough $C$, where $`R=1-4\zeta`$. The polynomial is positive throughout the cube. Since its degree is at most $k$, its **first moment** under $`\rho`$ is exactly its uniform mean, at most one by Cauchy–Schwarz. Markov gives (1) with $`c_3=\zeta/(4WL)`$. In particular we do not need exact uniformity through $`2k`$. The same estimate bounds the probability of crossing this polynomial threshold and the entire neighborhood lies above it.

## Receiving this as a formula test

Let a monotone two-rail disjunction accept exactly when it is possible to select a word of $E$ among the offered signs. With $`y\sim\rho`$, one can force acceptance with up to $l$ stars exactly when $`\mathrm{dist}(y,E)\le l`$. Thus (1) gives a bound against **adaptive** erasure of up to $`\lfloor c_2\sqrt{kN}\rfloor`$ signs even with only exact $k$-wise uniformity in the initial signs. At fixed linear $k$ this is exponential rarity for a fixed positive erasure rate. Independent per-bit erasures of rate at most $`c_2\sqrt{k/N}/2`$ add at most $`\exp(-\Omega_\delta(\sqrt{kN}))`$ by the binomial upper tail. This concerns ordinary acceptance. The signed argument in [transport.md](transport.md) needs uniform signs in its column estimates.

The full disjunction has $`O(N|E|)`$ leaves. With genuinely uniform initial signs, an exponential acceptance bound also follows by direct ball counting for small positive linear erasure counts. The point of (1) is uniformity over exact laws of a possibly much smaller order. A near-uniform law can itself give probability **one** to acceptance without any erasures. No bound on the minimum size of an arbitrary accepting formula follows from this gap.

## Comparison on the small-degree side

Let $`\mu`$ be any law with relative projection errors at most $`\theta`$ through $K$, and $`k\le K/2`$. Set $`q_k=\binom Kk/\binom Nk`$. The marginal Parseval calculation in [threshold.md](threshold.md) bounds the sum of squared nonconstant character means through degree $k$ by $`\theta^2/q_k`$. For an upper cap alone use $`\theta/q_k`$ instead. [O'Donnell and Zhao, Theorem 1.1 and the mixture argument in Section 3](https://arxiv.org/pdf/1806.03569v1#page=4) imply distance at most

```math
               e^k\theta/\sqrt{q_k}
                 \le \theta (e\sqrt{2/\delta})^k
```

to some exact $k$-wise law, with $`\sqrt\theta`$ in place of $`\theta`$ in the one-sided case. This is an application of their theorem. A short self-contained version with $3$ in place of $e$ follows.

For a nonnegative function $P$ of degree at most $k$, Hölder and the fourth norm estimate (3) of [threshold.md](threshold.md) give $`\|P\|_{2,u}\le\|P\|_{1,u}^{1/3}\|P\|_{4,u}^{2/3}`$ and then $`\|P\|_{2,u}\le3^k\mathbb E_uP`$. Pair its nonconstant coefficients with the character means. Thus $`\mathbb E_\mu P\le(1+\omega)\mathbb E_uP`$ with $`\omega=3^k\theta/\sqrt{q_k}`$. Consider the vector of moments of the signed measure $`(1+\omega)u-\mu`$ through degree $k$, including the constant. It lies in the cone of moment vectors of nonnegative measures. Otherwise separation from this finitely generated closed cone would give a polynomial nonnegative on every word and negative on this vector, contradicting the inequality. The nonnegative measure has mass $`\omega`$. Adding it to $`\mu`$ and dividing by $`1+\omega`$ thus gives an exact $k$-wise law at total variation distance at most $`\omega/(1+\omega)`$ from $`\mu`$. The same proof works with the upper cap alone after the indicated change.

For $`\theta=2^{-cb}`$ tending to zero, small enough constant multiples of $b$ are therefore compatible with small correction in total variation. Beyond a larger constant multiple of $b$, (1) shows almost complete separation on one support, even after changing its law. The different constants leave a gap at the transition. This comparison concerns two distinct orders, approximate through $K$ and exact through $k$.

The first-moment principle in (1) is the easy direction of [Benjamini, Gurel-Gurevich and Peled, Section 3.1, equation (2)](https://arxiv.org/pdf/1201.3261v1#page=4) applied to a polynomial majorizing the neighborhood indicator. [Neighborhood.lean](Neighborhood.lean) checks this last finite implication from moment agreement and pointwise domination. The simultaneous support, log-change and degree estimates are hand arguments.
