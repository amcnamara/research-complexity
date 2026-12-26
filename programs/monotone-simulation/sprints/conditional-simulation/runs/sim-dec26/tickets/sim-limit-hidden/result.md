# LIMIT handback · support with the draw hidden

**Candidate decision.** In the direct linear placement, the support scale for forcing common-score divergence is $`b^2/\sqrt R`$. At the proposed $`m=\Theta(b^2/R)`$ the implication for all laws can hold only vacuously. More precisely, if any admissible family achieves divergence on that support, some admissible family achieves it while failing common-score divergence. Given growing positive bands the construction yields HC laws with **zero** common score. Whether ordinary polynomial HC size suffices for growing bands or for restricted divergence remains open.

## Scope

Use [the direct source comparison](compression.md) of [the earlier question (13)–(15)](../sim-limit-support/result.md#a-precise-nonvacuity-statement) at `5c4f99a677945eb69f7b8e32e519309ab6a47043`. Native HC asks for a clique on at least half the vertices rounded up. At order $`V`$ write $`N=\binom V2`$, $`R=(\log_2 N)^{3/2}`$, $`b=\lfloor\delta V\rfloor`$ for sufficiently small fixed $`\delta\gt0`$. Keep one finite input-independent law per length, polynomial mean binary AND, OR and unary NOT size, at most $`\lfloor\log_2 N\rfloor`$ NOTs per draw including input negations. Count positive depth-at-most-two descriptions of NOT inputs under every prefix including unreachable ones, with unbounded fan-in for descriptions and polynomial mean total cost. Positive continuations may have arbitrary depth. Constants, wires, sharing and fan-out are free.

Compare yes and no populations on $`b`$ vertices after the same join, safe nested filling to middle weights and hidden data relabelling. **Only weight is disclosed.** Each population precedes the choice of weight and is fixed across the entire comparison. Average everything else before taking the positive part of the mean difference at each weight, then average uniformly over weights. Minimize over pairs of populations with arbitrary masses, getting $`H_m`$ for at most $`m`$ atoms per side and $`H`$ without a cap. By minimax $`H`$ is the best gap with one common selector. All conclusions concern structural nonuniform size.

## Sharp orders

1. **Same law, same source order.** [Compression (1)–(4)](compression.md) at `03e91443c73a2baba991ce7f35e8b82b84c5a845` gives

```math
0\le H_m-H\le O\left(\min\{m^{-1/2},\sqrt R/m\}\right) . \qquad (14)
```

Each source response curve has total variation $`O(R)`$ by the earlier slice estimate. When the support is $`n`$, preserve averages in $`\lfloor n/8\rfloor`$ bins and as many leading singular coordinates of the residuals. Moving only light masses to box endpoints gives a constant-factor reduction at cost $`O(\sqrt R/n)`$. The compression uses unequal masses. The corresponding improvement for uniform multisets remains open here.

2. **Matching examples.** For $`m\le cN`$ with a sufficiently small fixed $`c\gt0`$, [paired groups (8)–(13)](groups.md) at `5dc61eff95c89c9440d72bd5c5e2289ea464dd1c` give

```math
H=0,\qquad
H_m=\Theta\left(\min\{DR/N,m^{-1/2},\sqrt R/m\}\right). \qquad (15)
```

These are actual HC laws assuming exact positive width $`D`$ on **every** ambient band start with one polynomial size bound and $`1\le D\le(\log_2 N)^{O(1)}`$. The [phase selector (5)–(7)](phases.md) uses the charged search and fresh guards once. It selects the right interval with constant probability, with wrong choices contributing the same mean on both labels. A uniform band inside each interval charges unmarked no mass. In the other branch, nested marker sets encode signs in groups of size $`\Theta(\min(m,R))`$. The three cumulative counts in (11) cancel the influence of earlier groups. Complementary sets in reverse order keep the favorable sign after averaging the hidden draw. An extra probability $`N^{-5}`$ of accepting any marker absorbs the decoder loss on the comparison pair. The costs are polynomial even per draw and over all its prefix descriptions.

Equation (8) tests one fixed law up to full marked support. With $`L=kG`$ markers arranged in $`G`$ groups of even size $`k`$, omitting $`r`$ of $`L`$ support slots for $`1\le r\le L/2`$ costs order $`\min(DR/N,\max(\sqrt r,r/\sqrt k)/(GL))`$. Concentrating the omitted masses and doubling others inside the same groups attains the marker bound. An unmarked multipartite no that passes the extension test attains the other bound. For a separate abstract table of variation $`O(R)`$ the saturation term $`DR/N`$ can be omitted without any HC hypothesis.

## Divergence and the first missing implication

Fix a support schedule. Consider the rule for every admissible family, always comparing **the same law** on the two sides,

```math
\frac{b^2H_m}R\longrightarrow\infty
\quad\Longrightarrow\quad
\frac{b^2H}R\longrightarrow\infty . \qquad (16)
```

For $`m=\Omega(b^2/\sqrt R)`$ the normalized loss in (14) is bounded. More quantitatively one can insert the resulting lower bound on $`H`$ into [the earlier band implication (16)](../sim-limit-averages/result.md#decision-rule) and [its source version (11)](../sim-limit-averages/paths.md#fixed-source-distributions) at `f317360fbcbf746bfb0ccd82abd9e96da436311c`. That hand argument gives exact positive circuits at every band start on $`v=\lfloor b^\beta/128\rfloor`$ vertices, if $`H\ge C/b^2`$, the band width satisfies $`1\le d\le\binom v2+1`$ and $`(d-1)R\le c' b^2H`$. It uses one polynomial degree and a sufficiently small fixed reciprocal integer $`\beta`$. The change of order occurs only in this earlier transfer to circuits. Both scores in (14)–(16) use the original $`b`$.

Now suppose $`m=o(b^2/\sqrt R)`$ and some family satisfies the premise of (16). If its common score fails the conclusion we are done. Otherwise that earlier transfer supplies growing widths at one degree. The integer order map $`V\mapsto v`$ is unbounded and increases by at most one eventually. Thus the supply holds at every sufficiently large order, in particular at the original ambient orders. Trim to $`D\le\lfloor\log_2 N\rfloor`$ while retaining $`D\to\infty`$ by using enclosing bands. Apply (15) at those orders to obtain a family with $`H=0`$ and

```math
\frac{b^2H_m}R
=\Theta\left(\min\left\{D,\frac{N}{R\sqrt m},\frac{N}{m\sqrt R}\right\}\right)
\longrightarrow\infty . \qquad (17)
```

At $`m=\Theta(b^2/R)`$ this order is $`\min(D,\sqrt R)`$. The separation persists above that support, for instance at $`m=\lfloor b^2/R^{3/4}\rfloor`$. For any schedule failing $`m=\Omega(b^2/\sqrt R)`$, use the construction along a subsequence where $`m\sqrt R/b^2\to0`$ and retain the premise family elsewhere. This still witnesses failure of (16). One common polynomial degree may increase in the construction.

Ordinary polynomial HC size supplies $`D=1`$ by computing each missing input polarity at a known weight with a threshold on the other bits and using dual rails. This gives only a bounded normalized margin from (15). I obtain no growing width, improved K3 budget or nonvacuous divergence from ordinary size alone. A failed common selector does not decide whether some redesigned law or another reduction could turn the premise of (16) into growing exact bands.

## Prior work and checks

The first term in (14) is standard. See [Mirrokni et al., conference Theorem 3.4](https://proceedings.mlr.press/v70/mirrokni17a/mirrokni17a.pdf#page=4), [preprint Theorem 3.5](https://arxiv.org/pdf/1512.08602#page=11), at exponent two. [Reis and Rothvoss, Theorem 2](https://arxiv.org/pdf/2207.03614#page=4) reduce approximate Carathéodory to a sum of vector balancing estimates. [Carrell et al., Theorem 1 (2)](https://arxiv.org/pdf/2502.12063#page=3) bound sub-Gaussian thinning error using a leading rank term and the next eigenvalue. Here one can impose leading coordinates exactly on a partial reduction by allowing unequal weights.

For the inner product kernel on response rows, positive quadrature is approximation of a mixture in the probability norm. [Hayakawa, Oberhauser and Lyons, Theorem 1 (5)](https://proceedings.neurips.cc/paper_files/paper/2022/file/2dae7d1ccf1edf76f8ce7c282bdf4730-Paper-Conference.pdf#page=3) use a low-rank kernel and bound expected squared error by a residual trace term plus sampling error. [Hayakawa, Theorem 6](https://arxiv.org/pdf/2605.05705#page=5) bounds error on an independent sample pool by a square root of a spectral tail plus a dimension-dependent term. In (3) the bin residual trace controls the next singular value and the cap controls movement, giving the additional factor in (2) when one may select from the full finite population. The [sign estimate (9)](groups.md#the-matrix) is classical. See [Artstein-Avidan et al., Theorem 9](https://arxiv.org/pdf/math/0601369#page=16).

I searched program and historical records, semantic paper matches and local formal declarations including lexical fallback for support compression, discrepancy, bounded variation and Euclidean sections. I checked primary statements and citation or reference leads using S2AG CS v2 of 2026-11-10, arXiv 316 with updates through 2026-12-25, Crossref to arXiv through 2026-07 and targeted external searches. Identifiers included arXiv 1512.08602, 2207.03614, 2107.09597, 2502.12063, 2605.05705 and math/0601369, their preprint DOI records where available, and 10.1007/BF02773829. The Bernoulli paper lacked a resolved local S2AG record and the proceedings and older reference lists were incomplete. Priority is open. The proposed steps for review are the bounded-variation reduction in this score, the phase implementation, the grouped marker comparisons and their use in (16).

**Verification.** The three local Python checks passed. Run `python3.13 -B compression.py` with NumPy 2.3.4 and `python3 -B` on each of `phases.py` and `groups.py`. I also replayed the parent path, placement, variation, nested search, tag and margin scripts. Each proof note specifies its local coverage. All 14 declarations in `Compression.lean`, `Phases.lean` and `Groups.lean` passed with Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, `--trust=0` and warnings fatal. I checked the compiled imports before read-only verification. Printed axioms were within propext, Classical.choice and Quot.sound. The full construction, variation application, geometric argument and transfer remain hand proofs. The [earlier independent review](../sim-check-scattered/review.md) at `c64a5ad16e66c10e83a4cdf5731da4417c913639` covers the underlying variation estimate within its original scope.

**Review decision.** Try unequal address probabilities and mixtures on both marked and unmarked no graphs in (12). Then check the order of quantifiers in (16)–(17), especially the return to the original ambient orders. A separate question is the cost of insisting on equal atom weights with repetitions. The box argument leaves fractional masses, so (14) does not settle that variant.
