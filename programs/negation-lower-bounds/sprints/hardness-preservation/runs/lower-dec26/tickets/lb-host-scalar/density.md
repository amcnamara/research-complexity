# How sparse can the deterministic rank argument go?

**Decision after SYNTH.** The [alternating criterion](https://github.com/amcnamara/research-complexity/blob/01c32161baa7157015daa8db9f5464d6f91a59ce/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-ranks/alternation.md) needs order $`m/L`$ forward transitions for the target. Here $`L=\log_2 n`$. The [drift constraint](https://github.com/amcnamara/research-complexity/blob/1ab3c05579bf27d0278ff0c39805a40fb34cb174/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-ranks/drift.md#two-consequences) permits only $`O_C(L)`$ transitions built by the specified common maps from the reviewed multislice laws. Our reweighting after adaptive probes changes the laws. We tested the cost directly, staying with **deterministic** scalar comparisons. Two separate obstructions result.

## Even a reweighted leaf needs many fresh coordinates

In [the leaf test](restriction.md#retaining-enough-positive-mass), every surviving image has at least $`k/2-\lfloor\lambda k\rfloor`$ unprobed positions. In fact, on a typical path **all** true completions need $`\Omega(k)`$ further ones. The installed ones are dominated by a product set of density $b$ by the same uniform coupling. For each image of size at least $`k/2`$, fix any $`\lceil k/2\rceil`$ of its positions. The chance that fewer than $`\beta k`$ of these are still missing from the installed ones is at most

```math
b^{k/2}\sum_{i\le\beta k}\binom{\lceil k/2\rceil}{i} b^{-i}
\le b^{k/2} 2^{O(\beta\log(1/\beta))k}.
```

Use $`m^c b^{k/2}\le2^{-\eta k}`$ and choose a small fixed $`\beta\gt0`$. A union bound proves the assertion except with probability exponentially small in $k$. The same conclusion holds simultaneously at all prefixes by monotonicity of the installed ones.

Thus any inference that forces constant acceptance just from a cheap test accepting the residual true examples must handle the count threshold at $`\lceil\beta k\rceil`$ on **fresh** positions. This threshold even serves as the first odd cut of its own Boolean rank on the residual cube, since it majorizes the residual seed. Each such addition needs expected fresh weight $`\Omega(k)`$. At most $`O(m/k)=o(m/L)`$ additions at that cost fit in the cube. This concerns an isolated test on each background. It gives no obstruction to exploiting consistency with other cuts.

## An obstruction even to a smaller improvement by thinning

Write $Y$ for the [unconditioned image](restriction.md#two-tests-for-a-leaf), $`\tau=k/m`$ and $`N_q`$ for an independent product set of density $q$. Take a DNF width bound $`w=\Theta(L)`$, so $`w=o(c)`$ and $`c=o(k)`$. The [proof of repeated increases](rise.md#a-one-sided-estimate-at-small-density) uses $`q=\Theta(w\tau)`$ and two properties.

1. For a binary gate on monotone DNFs of width at most $w$, write $f$ for the gate applied to those inputs. There is a monotone DNF $D$ of width at most $w$ with both local errors exponentially small in $w$,

```math
\Pr[f(Y)=1,\ D(Y)=0],\qquad
\Pr[D(N_q)=1,\ f(N_q)=0]. \qquad (1)
```

2. Every output DNF of width at most $w$ accepting essentially all images has at least constant acceptance on $`N_q`$. For the obstruction below we can require image rejection as small as $`2^{-\Omega(k)}`$.

**Candidate method bound.** These two properties cannot both hold eventually for $`q=o(w\tau)`$. The claim allows arbitrary DNF sizes and a separate choice of replacement for each local gate. It does not preclude a different kind of approximator, an invariant restricting which two input DNFs can meet, or a global error calculation.

### Below image density the output test fails

Suppose along a subsequence $`q\le(1-\epsilon)\tau`$ for fixed $`0\lt\epsilon\lt1`$. Let $`z=\lceil(1-\epsilon/2)k\rceil`$. Cover every $z$-set by inclusion of some term in a family of at most

```math
1+2m\binom m w\big/\binom z w
```

terms of size $w$. Choose independent uniform terms, round the second summand up and use the union bound over at most $`2^m`$ sets. The DNF then hits $`N_q`$ with probability at most

```math
q^w+2m\left(\frac{mq}{z-w+1}\right)^w=2^{-\Omega_\epsilon(w)}
```

as $`\log m=o(w)`$. Meanwhile $`|Y|\lt z`$ has probability at most $`2^{-\Omega(k)}`$. Indeed losing that many distinct values gives at least $`\lfloor c/2\rfloor`$ disjoint equal pairs by pairing within each fiber. For $`j=\lfloor c/2\rfloor`$ a union bound over disjoint pairs and independence at $2j$ points give $`k^{2j}/(2^j j! m^j)=2^{-\Omega(k)}`$. Compare [the earlier collision calculation](https://github.com/amcnamara/research-complexity/blob/0d9447e2abc5cd42cccce0f0bbf6b3618b9ce922/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host/faces.md). The covering DNF violates the output test.

### At or above image density one binary gate defeats all replacements

It remains to consider $`q\ge(1-o(1))\tau`$, still $`q=o(w\tau)`$. We will use the following estimate proved below. For a monotone DNF of width $w$,

```math
\Pr[D(Y)=1]\ge 2^{-o(w)}
\quad\Longrightarrow\quad
\Pr[D(N_q)=1]\ge 2^{-o(w)} . \qquad (2)
```

Choose $`H\to\infty`$ so slowly that $`Hw=o(c)`$ and $`Hq/\tau=o(w)`$. Take $2w$ disjoint groups of $`g=\lceil H/\tau\rceil`$ positions each. They fit since $`2wg/m=O(Hw/k)=o(1)`$. Let $f$ be the AND of the $2w$ group ORs. This is one binary AND of two DNFs of width $w$ by splitting the groups equally. Both inputs even have small positive circuits.

First, $`\Pr[f(Y)=1]\ge2^{-o(w)}`$. For independent uniform evaluations this follows by drawing a Poisson number of evaluations of mean $`k/2`$. Independent group counts give success at least $`(1-e^{-H/2})^{2w}`$. The chance of drawing more than $k$ is $`e^{-\Omega(k)}`$. By coupling with the first $k$ draws this gives the required lower bound. For the actual polynomial, expand the event that every group is hit by inclusion-exclusion on the groups missed. For a union of groups of density $`a\le2wg/m`$, the chance no evaluation hits it differs from the independent probability by at most $`\binom{k}{c}a^c`$. Indeed the two Bonferroni bounds through orders $`c-1,c`$ agree between models. The total error is at most

```math
2^{2w}\left(\frac{2\mathrm e k w g}{mc}\right)^c=2^{-\omega(w)}.
```

If the first error in (1) is exponentially small, $D$ must hit $Y$ with probability at least $`2^{-o(w)}`$. Apply (2). Every matched term on $`N_q`$ avoids some whole group. For each group $i$ let $`E_i`$ mean that some term avoiding group $i$ is matched. This event is independent of that group being empty. By the union bound some $`E_i`$ has probability at least $`\Pr[D(N_q)=1]/(2w)`$. For this group we obtain

```math
\Pr[D(N_q)=1,\ f(N_q)=0]\ge
\frac{\Pr[D(N_q)=1]}{2w}(1-q)^g\ge 2^{-o(w)} .
```

Here $`q=o(1)`$ and $`gq=o(w)`$. This defeats the second error requirement in (1).

## Proof of the estimate for short terms

For $`q/\tau\to\infty`$ the second moment before the last inequality of [SYNTH (3)](https://github.com/amcnamara/research-complexity/blob/1ab3c05579bf27d0278ff0c39805a40fb34cb174/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-ranks/drift.md#a-small-term-comparison) suffices directly. With $`\alpha=\Pr[D(Y)=1]`$ the nonnegative weighted sum there has expectation $`\alpha`$, vanishes on misses and has second moment at most $`\alpha(1+(1/q-1)\tau)^w`$. Cauchy–Schwarz gives a lower bound of $`\alpha/(1+(1/q-1)\tau)^w`$ on the product hit probability. This loses a constant in the exponent at bounded $`q/\tau`$.

Here is a proof for the **whole range** of (2). It adapts the centered witness calculation in [Sheshadri v2, Theorem 8, §§3.1–3.2](https://arxiv.org/pdf/2608.07611v2#page=13). We work on the $k$ evaluation slots with an alphabet of $m$ letters. Damping the contribution outside the matched slots gives a subexponential loss when $`c/w\to\infty`$. No independence of the image membership bits is used.

Write $X$ for the vector of evaluations and $Z$ for $k$ independent uniform letters. Let $E$ be the event that the set of letters matches some term of $D$, with $`\Pr[E(X)]=\alpha`$. On this event pick a set $`C=C(X)`$ of at most $w$ slots demonstrating a matched term. Use one slot for each distinct required letter. Take $`C=\varnothing`$ off the event. Put

```math
t=\lfloor c/3\rfloor,\qquad a=t/w,\qquad
\rho=1-\lceil a^{1/3}\rceil^{-2},\qquad
K_i(x,z)=m\mathbf 1_{\{x_i=z_i\}}-1 .
```

Eventually $`a\to\infty`$, $`2(t+w)\le c`$ and $`\rho\ge1/2`$. Write $`K_S`$ for the product over $`i\in S`$. Define

```math
P(z)=\mathbb E_X\left[
\mathbf 1_{E(X)}\prod_{i\in C}(1+K_i(X,z))
\sum_{\substack{S\subseteq[k]\setminus C\\[0pt]|S|\le t}}
\rho^{|S|}K_S(X,z)\right].
```

The product forces agreement on the selected slots, so $P$ vanishes off $E$. Also $`\mathbb E_Z P(Z)=\alpha`$ by independence. We bound its second moment.

Take an orthonormal basis for the uniform letter, consisting of the constant one and $`m-1`$ centered real functions. Then $`K_i`$ is the sum over the centered basis of the product of that function at $`x_i`$ and $`z_i`$, by the identity kernel expansion. Write $`\phi_{S,\nu}`$ for the tensor taking a specified centered basis function on each slot of $S$ and one elsewhere. The tensors through degree $`t+w`$ are orthonormal under **both** laws since each pair involves at most $`2(t+w)`$ slots.

For $`|S|=r\le t+w`$, the coefficient of $`\phi_{S,\nu}(z)`$ in $P$ is

```math
\rho^r \mathbb E_X[\mathbf 1_{E(X)}\phi_{S,\nu}(X) F_r(|S\cap C|)],
\qquad F_r(i)=\rho^{-i}\mathbf 1_{\{r-i\le t\}}.
```

Expand $`F_r(i)=\sum_{j=0}^i\binom i j b_{rj}`$ by binomial inversion. For $`r\le t`$, $`b_{rj}=(\rho^{-1}-1)^j`$ exactly. For all $r$, $`|b_{rj}|\le(1+\rho^{-1})^j\le3^j`$.

For fixed $`r,j`$ form the vector indexed by $`S,\nu`$ of degree $r$ with entries

```math
\sum_{\substack{J\subseteq S\\[0pt]|J|=j}}
\mathbb E_X[\mathbf 1_{E(X)}\mathbf 1_{\{J\subseteq C\}}\phi_{S,\nu}(X)] .
```

Its squared Euclidean norm is at most $`\binom r j\binom w j\alpha`$. Indeed apply Cauchy–Schwarz over the $`\binom r j`$ summands, then for each fixed $J$ use Bessel's inequality on the function $`\mathbf 1_{E(X)}\mathbf 1_{\{J\subseteq C\}}`$. The sum of these squared function norms is at most $`\binom w j\alpha`$. This estimate avoids a factor for the alphabet or for the number of possible certificates.

By the triangle inequality the norm of the degree $r$ coefficients is bounded by

```math
\sqrt\alpha\,\rho^r\sum_{j=0}^{\min(r,w)}
|b_{rj}|\,\frac{(\sqrt{rw})^j}{j!} .
```

For $`r\le t`$ this is at most $`\sqrt\alpha\exp((\rho^{-1}-1)\sqrt{tw})=\sqrt\alpha\exp(O(w a^{-1/6}))`$. For $`r\gt t`$ the terms using $`3^j`$ in place of $`|b_{rj}|`$ increase through $w$. The bound is at most

```math
\sqrt\alpha\,\rho^t (w+1)(3\mathrm e\sqrt{a+1})^w
\le\sqrt\alpha\exp(-\Omega(w a^{1/3})+O(w\log(a+1))).
```

Since $`\log k=o(w)`$, summing squares over all degrees gives $`\mathbb E_Z P(Z)^2\le\alpha\exp(o(w))`$. Cauchy–Schwarz on the support of $P$ yields $`\Pr[E(Z)]\ge\alpha\exp(-o(w))`$.

Finally draw a Poisson number of independent letters of mean $`k(1+k^{-1/4})`$. The count reaches $k$ with probability at least $`1/2`$ eventually, independently of the first $k$ letters. The set seen is product at density $`q'=1-\exp(-(1+k^{-1/4})\tau)\le(1+o(1))\tau`$. Hence $`\Pr[D(N_{q'})=1]\ge\Pr[E(Z)]/2`$. For $`q\ge q'`$ use monotonicity. Otherwise thin independently, retaining any chosen matched term with probability at least $`(q/q')^w=\exp(-o(w))`$. This proves (2).

## Checks

[Density.lean](Density.lean) checks binomial inversion via finite differences and the coefficient growth bound in integer form. For $`F_r`$ through index $j$ clear a common denominator and use the growth parameter two. The two axiom reports for `Scalar.Density.expansion` and `growth` are `propext` and `Quot.sound`. [The exact checks](density.py) use uniform words conditioned to sum to zero modulo the alphabet size in the dependent law. They check 3584 coefficient expansions, 35568 word pairs and seven energy bounds, plus 1026 tests of group erasure on four bits. The small models check algebra and counting, without asserting asymptotic parameters. The analytical arguments, including orthogonality under the polynomial law, are pencil proofs. Priority and independent review are open.
