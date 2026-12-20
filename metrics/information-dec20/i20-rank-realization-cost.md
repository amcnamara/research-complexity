# Sequential generation from inconsistent cut fits by storing representative histories

RANK · `i20-rank-realization` · 20 December 2026 · starting revision `583b42e1b` · [bounded ranks alone do not give constant memory](i20-rank-two.md)

**Guarantee.** Let $P$ be a law on $N$ successive finite alphabets, $`N\ge2`$. For each proper nonempty prefix cut $t$, suppose a nonnegative probability table $`F_t(u,v)`$ on entire prefixes and suffixes has ordinary real rank $`r_t`$ and TV distance $`\alpha_t`$ from the corresponding table of $P$. The tables may disagree with one another. Total variation is half the absolute sum. A classical sequential generator, hence also a quantum one, can achieve

```math
\mathrm{TV}(P,Q)\le 4\sum_{t=1}^{N-1}\alpha_t+\varepsilon,
\qquad 0\lt\varepsilon\le1,
```

using at most the following number of persistent labels at any site. Set $`\delta=\varepsilon/(2(N-1))`$ and let $`b_t=r_t`$ if any fit from $t$ onward has error and $`b_t=r_t-1`$ otherwise. The bound is

```math
\max_{1\le t\lt N} B(b_t,\delta),\qquad
B(0,\delta)=1,\qquad
B(b,\delta)=2b\left(1+2\sqrt{b/\delta}\right)^{b-1}
\quad(b\ge1).
```

Thus at fixed ordinary rank $`r\ge2`$ exact fits give $`O_r((N/\varepsilon)^{(r-2)/2})`$ labels. In particular real PSD fits of size two give ordinary rank at most three and $`O(\sqrt{N/\varepsilon})`$ labels in the exact case. Real PSD size $k$ in general gives $`r\le k(k+1)/2`$, and complex PSD size $k$ gives $`r\le k^2`$, by expanding the pairing.

Transition tables can depend on the position and horizon. Only a current label is stored, local randomness is fresh, and there is no free past access, hidden branch memory or shared seed. If one homogeneous instrument is wanted, a position label costs a factor of at most $`N+1`$, including a final sink. Construction uses the target law and the fits offline. It is a bound on paid memory, with no claim of efficient learning or preprocessing in $N$.

## Convex approximation by actual representatives

For a finite set of diameter at most one in a norm, of affine dimension $b$, some subset of size at most $`B(b,\delta)`$ has convex hull within $`\delta`$ of every point. We give the argument because using actual members matters.

The singleton case is immediate. Translate one point to zero and choose a maximum absolute determinant basis from the unit ball in the difference space. By replacing one basis vector, every unit ball point has all coordinates bounded by one in absolute value. Conversely the norm of a vector is at most the sum of its absolute coordinates. Thus the set is in a Euclidean ball of radius $`R=\sqrt b`$ and norm error is at most $R$ times Euclidean error.

Starting with any support maximizer in a unit Euclidean direction, keep adding a point maximizing support in a direction $w$ where the selected hull falls short by more than $`\delta/R`$. This stops with the desired approximation by separation from the Euclidean neighborhood of the hull.

For each selected point $v$ with direction $w$, mark $`y=v+tw`$ on the sphere of radius $`2R`$, where $`t\ge R`$. For an earlier selection $`v',w',y'`$, set $`h=v-v'`$. The new gap gives $`w\cdot h\gt\delta/R`$ while $`w'\cdot h\le0`$. Hence

```math
\|y-y'\|_2\|h\|_2\ge (y-y')\cdot h
\gt \|h\|_2^2+\delta\ge 2\sqrt\delta\,\|h\|_2 .
```

The disjoint balls of radius $`\sqrt\delta`$ about the marks fit inside the shell of radii $`2R\pm\sqrt\delta`$. Subtracting the powers of the radii bounds the volume ratio by $`B(b,\delta)`$. The bound is nondecreasing in the dimension. The exterior sphere is related to [Dudley's construction as presented by Har-Peled and Jones, Section 1](https://arxiv.org/pdf/1912.01977#page=1). Their halfspace approximation is external. Here we select an inner hull by support deficits.

## One extra real coordinate for future fit errors

Keep only prefixes $u$ with $`P(u)\gt0`$. Let $`p_u`$ be the true conditional law of the remaining word and $`q_u`$ the row of $`F_t`$ normalized to mass one. For a zero fitted row use any normalized nonzero row at the same cut. Then, with $`e_u=\mathrm{TV}(p_u,q_u)`$,

```math
\sum_{|u|=t}P(u)e_u\le 2\alpha_t .
```

Indeed, inserting $`F_t(u,v)`$ between the true row and $`P(u)q_u(v)`$ costs the original error plus the prefix marginal error. This works also on the replaced rows. If the prefix masses already agree, use $`\alpha_t`$ instead.

Set $`c_u=0`$ and set the terminal error to zero at full words. Define the costs recursively at internal cuts

```math
c_u=\min\left\{1,\ e_u+\sum_a P(a\mid u)(e_{ua}+c_{ua})\right\}.
```

Children of zero probability are omitted. Now $`\sum_a P(a)(e_a+c_a)\le 2\sum_{t,u} P(u)e_u\le 4\sum_t\alpha_t`$ by telescoping the weighted inequalities. Storing these costs in the construction addresses the risk of frequently selecting a representative whose descendants are poorly fitted, even if that representative is rare under $P$.

At each cut apply the approximation lemma to points $`(q_u,c_u)`$ with distance $`\max\{\mathrm{TV}(q_u,q_w),|c_u-c_w|\}`$. The first coordinates lie in the mass-one hyperplane within a row span of dimension $`r_t`$. The cost adds at most one dimension. At an exact cut the cost may still vary because later fits can be inexact, so exactness at this cut alone does not justify dropping it.

For each $u$ choose weights $`\lambda_{uw}`$ on selected representatives $w$ summing to one with

```math
\mathrm{TV}\left(q_u,\sum_w\lambda_{uw}q_w\right)\le\delta,\qquad
\sum_w\lambda_{uw}c_w\le c_u+\delta .
```

When all fits from this cut onward are exact, all these costs vanish and the first coordinates alone suffice.

## The generator and the error induction

Emit the first letter $a$ from its true marginal and choose a label $w$ by $`\lambda_{aw}`$. At any internal label $w$, emit the next letter $a$ from $`P(a\mid w)`$, then choose the next label from $`\lambda_{wa,\cdot}`$ if any outputs remain. The update is defined entirely by the current label. A representative need not equal the prefix already emitted.

Let $`Q_w`$ denote the continuation starting at the actual stored label $w$. For any positive target prefix $u$, write $`\widehat Q_u=\sum_w\lambda_{uw}Q_w`$. Define the terminal continuation and fitted row to be the point mass on the empty word. We show by backward induction that

```math
\mathrm{TV}(q_u,\widehat Q_u)\le c_u+2(N-t)\delta.
```

The terminal assertion is exact. At a selected $w$, conditional on emitting the first remaining letter $a$, the subsequent continuation is $`\widehat Q_{wa}`$.

Use the triangle inequality first at $w$, then at each child. By induction,

```math
\begin{aligned}
\mathrm{TV}(q_w,Q_w)
&\le e_w+\sum_a P(a\mid w)\mathrm{TV}(p_{wa},\widehat Q_{wa})\\[0pt]
&\le e_w+\sum_a P(a\mid w)(e_{wa}+c_{wa})+2(N-t-1)\delta .
\end{aligned}
```

The left side is at most one, so the bound can be replaced by $`c_w+2(N-t-1)\delta`$. Approximating $`q_u`$ by the mixture of the $`q_w`$ costs $`\delta`$. The weighted costs of the representatives exceed $`c_u`$ by at most another $`\delta`$, proving the induction. From the true first-letter marginal the resulting TV is at most

```math
\sum_a P(a)(e_a+c_a)+2(N-1)\delta .
```

This proves the claimed bound. If all prefix masses agree with their fits, the fit contribution drops to $`2\sum_t\alpha_t`$. In the fully exact case every $`e_u,c_u`$ vanishes, so one can also double $`\delta`$.

**Alternative for mismatched prefix masses.** One extra dimension suffices to recover the same $`2\sum_t\alpha_t`$ fit contribution. Use the unnormalized fitted row divided by $`P(u)`$ instead of $`q_u`$, replacing it by zero if its mass exceeds two. This replacement never increases its half absolute distance from $`p_u`$, so $`\sum_u P(u)e_u\le\alpha_t`$. Interpret all distances to these rows as half absolute sums. Cap costs at $`3/2`$ since that bounds the distance to any probability vector. The same proof uses dimension at most $`r_t+1`$ and diameter at most two, so $`B(r_t+1,\delta/2)`$ suffices by scaling.

## Scope and checks

[Mahajan and coauthors, Theorems 1–2](https://proceedings.mlr.press/v195/mahajan23a/mahajan23a.pdf#page=5) study learning from conditional data. Here even exact preprocessing does not grant the simulator random access to a growing history. The fit matrices can be inconsistent and the construction pays for all persistent labels. This does not settle optimal rates at fixed rank or supply a lower bound for an individual process. Literature priority is open.

[Lean](i20-rank-realization-cost.lean) checks the two weighted steps `FitCost.charge` and `FitCost.mix` using `propext`, `Classical.choice` and `Quot.sound`. [Rational checks](i20-rank-realization-cost.py) cover all prefixes of a seven-bit two-coin mixture. They use the lower convex chain in posterior and cost coordinates, with exact interpolation of the posterior. The exact case uses two labels at every internal cut and has zero error. Rounding posteriors and zeroing one fitted prefix mass gives at most four labels, TV about $`0.00337`$ and fit bound about $`0.06766`$. These are controls on the recursion. The geometric argument and general theorem are handwritten, pending independent review.

```sh
python3.13 -B metrics/information-dec20/i20-rank-realization-cost.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-rank-realization-cost.lean)
```
