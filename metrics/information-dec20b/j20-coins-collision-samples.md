# Fixed binary collision reports require logarithmically many users

COINS · `j20-coins-collision-samples` · 20 December 2026 · start `c3d1566ba`

For any fixed $`0\lt\eta\le1/256`$, estimating $`F_2(p)=\sum_x p_x^2`$ on $S$ symbols with worst-case mean squared error at most $`\eta`$ costs **$`\Theta_\eta(\log S)`$ independent one-bit reports**. Each user receives one fresh iid sample, applies a fixed channel of local privacy parameter $`1/2`$ with independent coins and sends one bit. Channels can differ by user. There is no shared random seed or interaction.

The arbitrary-report price is $`\Theta_\eta(\sqrt{\log S})`$ by [VALUE (1) and (4)](j20-value-private-folds.md) `f3804a332` and [TIMING's reduction](j20-timing-private-status.md) `5d3796584`. [The previous report bound](j20-coins-collision-bit.md) `df31c93f5` rules out one bit at that scale. Here the full logarithm follows from a standard volume argument and the use of the midpoint of two input laws.

## Exact ambiguity

With $n$ users let $`v_x\in[0,1]^n`$ be the vector of their probabilities of sending one on letter $x$. Let $`C=\mathrm{conv}\{v_x\}`$ have affine dimension $r$. The complete report law depends on $p$ only through $`v(p)=\sum_x p_x v_x`$, since it is a product of Bernoulli laws. This holds without any privacy assumption.

Consider the $S$ subsets of $C$ given by

```math
 C_x=\frac45 v_x+\frac15 C.
```

If $`C_i`$ and $`C_j`$ intersect for distinct $i,j$, there exist laws $p,q$ with $`p_i,q_j\ge4/5`$ and $`v(p)=v(q)`$. The midpoint $`w=(p+q)/2`$ has the very same report law. Any estimator, even with extra independent referee coins, has one common mean for these three laws. Risk at most $`\eta`$ forces all three target values to be within $`\sqrt\eta`$ of that mean. Yet

```math
 \frac{F_2(p)+F_2(q)}2-F_2(w)  =\frac14\sum_x(p_x-q_x)^2  \ge\frac14\left((3/5)^2+(3/5)^2\right)  =\frac9{50}\gt 2\sqrt\eta.
```

This contradiction makes the subsets pairwise disjoint. For $`S\ge2`$ it already excludes $`r=0`$. Otherwise compare volume in the affine hull, where $C$ has positive finite volume. Every subset has volume $`5^{-r}`$ times that of $C$, so

```math
 S\le5^r\le5^n .
```

The two concentrated endpoints alone can have equal collision probability. Using their midpoint avoids needing a power gap between the endpoints. Arbitrarily fine grading of the channels' biases does not change the volume comparison.

The same comparison also gives the report lower bound in `df31c93f5` directly. For alphabet sizes $`d_1,\ldots,d_n`$ concatenate the users' output probability vectors, dropping one redundant entry per user. The full product law is still determined by this affine image, giving $`\log_5 S\le\sum_i(d_i-1)`$.

## Paired sign reports

Take the fixed sign table from [VALUE (5)](j20-value-private-folds.md#fixed-accuracy-control-by-collision-probability) at one seed. For $`d=\lceil C_\eta\log S\rceil`$ and $S$ sufficiently large there are signs $`a_{jx}`$ with distinct columns having absolute normalized inner product at most $`\sqrt{\eta/2}`$, by independent signs and a union bound. Fix them before sampling.

Use two separate users per row $j$. Each sends a sign with mean $`\beta a_{jx}`$ on input $x$, with $`\beta=1/8`$. Each output ratio is at most $`9/7\lt e^{1/2}`$. Write $`Z_j,Z'_j`$ for the two independent signs. The estimator and its mean are

```math
 T=\frac1{d\beta^2}\sum_{j=1}^d Z_j Z'_j,\qquad  \mathbb E T=\frac1d\sum_{j=1}^d\left(\sum_x p_xa_{jx}\right)^2.
```

The diagonal terms give the desired collision probability, and the total absolute bias is at most $`\sqrt{\eta/2}`$ by the code guarantee. Independence gives variance at most $`1/(d\beta^4)`$. Increase $`C_\eta`$ to put this below $`\eta/2`$. Row identity is specified by user position. No index is sent.

## Comparison and checks

* [Arrazola and Touchette, Theorem 2](https://arxiv.org/pdf/1607.07516v1#page=10) lower-bound information leakage for simultaneous equality. The direct comparison at fixed privacy gives the square-root sample obstruction. [Nelson, Nguyễn and Woodruff, proof of Theorem 8](https://arxiv.org/pdf/1206.5725v1#page=8) compare volumes of translated, scaled images for deterministic sparse recovery. Their [Corollary 16](https://arxiv.org/pdf/1206.5725v1#page=13) concerns norm estimation on signed vectors with additive error scaled by the input norm. The elementary argument here applies their volume method directly on the probability simplex through the affine parametrization of the independent replies. Treat this as a short consequence. No priority claim.
* Prior exposure includes `df31c93f5` and its primary references. The initial packing test predicted exponent one up to logarithmic factors. The exact affine comparison removes the remaining loss. Reopen if the product experiment fails to be determined by its mean vector under the specified hypotheses. A shared random choice of channels or access to previous replies changes those hypotheses.
* [Python](j20-coins-collision-samples.py) verifies all eight transcript cells in an intersection with distinct columns and 768 paired sign records. [Lean](j20-coins-collision-samples.lean) checks the finite midpoint gap at trust zero with `propext`, `Classical.choice` and `Quot.sound`. The volume and sampling arguments are by hand. Independent review is open.

```sh
python3.13 -B metrics/information-dec20b/j20-coins-collision-samples.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-coins-collision-samples.lean)
node graph/github_math.cjs metrics/information-dec20b/j20-coins-collision-samples.md
node --test graph/test_markdown_math.cjs
```
