# A fixed false positive with probability close to one half

Use the [definitions and finite dimension bound](span.md) at `4ffaf75917f58dc1fa2b963bc2baa9e5dfbc3135`. A schedule fixes its entire acceptance set by the deadline on all words of length $N$ **before** the input is chosen. Each such set is empty or a binary affine subspace of the word space. There are no restrictions on codimension, advice or the distribution on these sets. The law can depend on $`n,S`$. The same law must give probability at least $`\alpha`$ on every transformed donor, without being supplied its hidden change.

## The bound

Fix $`1\le t\le\ell`$ with $`nB(d,t)\ge 2H`$, and write $`e=2^t-1`$. There exists one word $`x\notin Y`$ with

```math
\Pr_{\text{schedule}}[\text{accept } x]
\ \ge\ \alpha-\delta_t-\eta_t,\qquad
\delta_t=\frac{4e}{M},\qquad
\eta_t=2^{H-nB(d,t)}\le 2^{-H}.
\qquad (1)
```

In fact uniform sampling on $`V_t\setminus Y`$ achieves at least this **mean** acceptance for every such law. This input distribution does not depend on the law. The particular word attaining the mean can depend on it.

* Throughout the December window we can use $`t=\min(\ell,\lfloor d/2\rfloor)`$, giving $`\delta_t\le4/\sqrt{M}`$. At $`\alpha=1/2`$ the result exceeds $`1/3`$ at every admissible length.
* At $`S=2^{21}n^3`$, eventually $`t=3`$ works, giving $`\delta_t=28n/N`$. The lower bound is then $`1/2-O(n/N)`$. Here $`r=2^{15}n`$, $`g=p+15`$, $`f=3p+21`$, so $`H/(nK)=\Theta(n)`$ and $`H/n=\Theta(n^2\log n)`$. Equation (1) implies both requested exponential lower bounds and the fixed inverse polynomial bound in $N$.

## One distribution of positive inputs

Choose a uniform ordered binary basis $v$ of $U$ and a uniform scalar $`a\in F`$, independently. Take the donor

```math
D_t=a(1+L_v^e).
\qquad (2)
```

The row order is unchanged. This is a distribution of words with possible repetitions. Only completeness under (2) on average is needed. The preceding [polynomial identity](span.md#exact-closure) identifies $`V_t`$ with a tuple space over $F$ indexed by the subsets $J$ of size at most $t$. Write $`C_\varnothing=1`$. The coefficient tuple of (2) is $`(a C_J(v))_J`$. The constant polynomial and the nonempty $`C_J`$ are linearly independent as formal polynomials, because the latter have positive degree and disjoint supports. Hence (2) alone also spans $`V_t`$.

Fix a nonzero binary linear functional $`\lambda:F\to\mathbb F_2`$. Every binary linear functional on the tuple space can be written uniquely as

```math
x\longmapsto\lambda\left(\sum_J w_J x_J\right),\qquad w_J\in F.
```

Indeed multiplication by a nonzero field element permutes $F$, so the map from a weight to a functional on one coordinate is injective. The two finite sets have the same size. Add the coordinate restrictions.

Write $`\chi_w(x)`$ for the sign obtained by raising $`-1`$ to this bit. If $`w\ne0`$, conditioning on $v$ gives

```math
\mathbb E_a\chi_w(D_t)
=\mathbf 1\left\{\sum_J w_J C_J(v)=0\right\}.
```

When the sum is nonzero the two signs occur equally often. By [the basis-conditioned root bound](span.md#restricting-to-invertible-changes) we obtain

```math
0\le\mathbb E\chi_w(D_t)\le\delta_t,\qquad
\mathbb E_{x\in V_t}\chi_w(x)=0 \quad (w\ne0).
\qquad (3)
```

This is small bias **relative to $`V_t`$**. There are nontrivial ambient parities that vanish identically on this space. The degree bound alone would give no estimate like (3). For instance with the basis disclosed and fixed, the sample (2) lies in a single field line and every binary parity zero on that line has sign one.

For $`t=\ell`$ the uniform choice of **all** $K$ field coefficients independently and a uniform change also satisfies (3) for $`V_\ell`$. Indeed one may add an independent uniform multiple of $`1+X^e`$ to a uniform polynomial without changing its conditional law. At a fixed basis, a character averaged on this linear space is zero or one, and can be one only if it is one on (2). This version gives $`\delta_\ell\lt 4K/M`$ and uses multiplicities exactly as drawn. The smaller $t$ used for (1) need not work for this different source.

## From signed tests to the same outside word

Pull an affine event back to coefficient space via the binary linear evaluation map. It is empty or an intersection of any number of equations $`\chi_z(x)=s`$, with $`s\in\{-1,1\}`$. Each equation has indicator $`(1+s\chi_z)/2`$. For the empty conjunction, (3) bounds the difference of expectations under (2) and the uniform law on $`V_t`$ for its indicator times **any** $`\chi_w`$. The constant sign has difference zero. Appending an equation averages the differences twisted by $w$ and by $`w+z`$, multiplying the latter by $s$. Induction bounds the absolute discrepancy by $`\delta_t`$ independently of the number of equations. Take $`w=0`$. The empty set also satisfies the bound.

Average over schedules, merging identical events so that even an arbitrary law gives a finite sum. Let $`q(x)`$ denote the resulting acceptance probability. The distribution (2) is independent of the schedule. Thus

```math
\alpha\le \mathbb E q(D_t)\le \mathbb E_{x\in V_t}q(x)+\delta_t .
```

At most an $`\eta_t`$ fraction of $`V_t`$ belongs to the **whole** catalogue, including its members outside the donor family. Since $`0\le q\le1`$, the uniform mean on $`V_t`$ is at most $`\eta_t`$ plus the conditional mean on $`V_t\setminus Y`$. This proves (1). There is no choice of a different word for each schedule and no efficiency assertion for sampling from the conditioned distribution.

## How sharp is one half?

Choosing the full and empty events with equal probabilities gives the upper benchmark $`1/2`$ for the minimum worst outside acceptance. In fact one can dip strictly below it. Let $`m=|\mathrm{GL}(d,2)|`$. Choose a basis uniformly. Write $`W_v`$ for its $K$-dimensional field space of donors. Draw a uniform binary functional from the annihilator of $`W_v`$ in the entire word space and take its zero set. This contains $`W_v`$, and any given word outside $`W_v`$ passes with probability exactly $`1/2`$ by pairing functionals that differ there. Every donor is in at least one such space. Each NO word is outside every one.

Use that law with probability $`m/(m+1)`$ and the empty event otherwise. The donor probability is at least $`1/2`$ and every NO probability is $`m/(2m+2)`$. This is an abstract distribution of affine sets. It establishes asymptotic optimality of the leading constant in (1), leaving the optimal finite deficit open.

## Checked transfer

[Grid.lean](Grid.lean) proves the conditioned grid inequality using the mathlib Schwartz–Zippel lemma, scalar cancellation and the parity estimate for a family of independent polynomials. [Flats.lean](Flats.lean) proves the conjunction indicator and the rank-independent bound, including redundant or inconsistent equations. [Mixtures.lean](Mixtures.lean) proves `SpanSource.fixedWord` with arbitrary real weights and any smaller catalogue in tuple space. Its additive catalogue term is the actual relative size. All seven axiom checks returned only `propext`, `Classical.choice` and `Quot.sound`. The input to these three files includes coefficient independence, the dense grid, a nontrivial sign and the smaller catalogue. The proofs above explain their instantiation.

Use Lean 4.19.0 with built mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Put the built libraries and a clean scratch directory on `LEAN_PATH`. Copy the three Lean files there and from that directory run

```sh
lean -j2 -t0 -DwarningAsError=true -o Grid.olean Grid.lean
lean -j2 -t0 -DwarningAsError=true -o Flats.olean Flats.lean
lean -j2 -t0 -DwarningAsError=true -o Mixtures.olean Mixtures.lean
```
