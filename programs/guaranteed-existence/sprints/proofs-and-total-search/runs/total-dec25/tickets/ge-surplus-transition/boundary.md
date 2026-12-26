# Functional coefficient mass at every pigeon count

Take $`m=n+d`$ pigeons on $`n\ge1`$ holes with $`d\ge1`$. Define

```math
I(d,n)=\int_0^1 u^{d-1}(2-u)^n\,du,\qquad
A=n^2 m I(d,n),\qquad R=m+n\binom m2+m\binom n2.
```

**Claim.** The minimum total real coefficient mass $`T_F`$ with functionality satisfies

```math
\frac{A}{24e}\le T_F\le6A. \qquad (1)
```

The same lower bound holds without functionality. The proof of the lower bound uses one signed measure on maps. It applies to all identities on the Boolean cube, and even to identities required only on maps. Consequently (1) gives the order in both the functional cube and map models.

At bounded $`m/n`$ this matches $`R I(d,n)`$ to constant factors. In particular the scale $`d^2=3n\log n`$ presents no loss for the unrestricted functional optimum. At $`m=2n`$ the order is $`n^{5/2}`$, since $`I(n,n)=\int_0^1(1+v)(1-v^2)^{n-1}\,dv=\Theta(n^{-1/2})`$ by restricting to $`v\le1/\sqrt{2n}`$ for the lower and using $`1-v^2\le e^{-v^2}`$ for the upper. At diverging $`m/n`$ ignoring surplus rows is cheaper than paying $`R I(d,n)`$ on all rows.

The measure here generally changes even the two-row marginals. Preserving every tight projection is an additional constraint handled separately.

## Comparison and conventions

Use the question in [Potechin and Zhang, ICALP 2024](https://doi.org/10.4230/LIPIcs.ICALP.2024.117), §4 question 1, with Definitions 5–9 and 13 and Proposition 12. On any $mn$ bits return any violated clause. The sources are $m$ empty rows and $`n\binom m2`$ pairs in one hole, plus $`m\binom n2`$ within-row pairs under functionality. Each column multiplies a violation by any conjunction of either polarity of literals. Charge the sum of absolute real coefficients in a pointwise identity equal to one. Boolean and twin identities are free on evaluation. There are no auxiliary variables, degree restrictions, approximation or promises. For a signed measure of positive mass $M$ whose maximum absolute column mass is $b$, linearity forces cost at least $`M/b`$ even for integer proofs.

[Tripodo, Hexagon v1](https://hexagonmath.org/pdf/2611.01187v1), Proposition 14 and Lemma 15, bounds functional mass between $`m I(d,n)`$ and $`R I(d,n)`$ for $`n\ge4`$. Corollary 16 gives the exponential rate at fixed ratios below two and a polynomial criterion near two. The new lower estimate gains a factor of order $`n^2`$ over that matching-domain lower witness. Above two by a fixed ratio the order $`n^2`$ is already in Corollary 16. The uniform comparison includes the transition itself.

For completeness the upper proof counts marks after the first in each hole, adds empty rows and subtracts marks after the first in each row. This counts $`d+z`$ for $z$ empty holes on every board. Each later mark is counted by specifying it and the first mark and excluding all earlier positions than the first. Multiply these $R$ signed terms by

```math
\frac1{d+z}=\int_0^1 u^{d-1}u^z\,du
=\sum_{H\subseteq[n]}\frac{(-1)^{|H|}}{d\binom{d+|H|}{|H|}}
  \mathbf1_{\text{all holes in }H\text{ empty}} .
```

Indeed expand one factor $`1-(1-u)`$ for each empty hole and integrate. The new absolute coefficient sum per term is at most $`I(d,n)`$. Only consistent products survive. When $`m\le3n`$, $`R\le2n^2m`$. When $`m\gt3n`$, use the proof on $`3n`$ rows alone. The inequality $`u(2-u)\le1`$ gives $`I(2n,n)\le1/n`$, so this costs at most $`6n^2\le6A`$ since $`I(d,n)\ge1/d`$.

Writing $`m'=\min(m,3n)`$ and using primed parameters for the retained rows, this proof uses at most $`R'2^n`$ unmerged terms, degree at most $`m'n`$, coefficient magnitudes at most $`1/d'`$ and $`O(m')`$ coefficient bits each. Dense masks on the retained variables permit enumeration in $`O(R'2^n m'n)`$ bit operations including denominator preprocessing. Every denominator divides $`m'!`$, so merging only decreases or preserves cost and $`O(m'\log m')`$ bits per coefficient suffice. These rational upper bounds use the within-row sources. For the plain model the [earlier comparison](../ge-surplus-range/range.md) gives the baseline $`2^{5(n+1)}`$ by ignoring rows, and Tripodo gives stronger large-ratio results. No matching plain upper follows.

## A moving limit of integration

For a row function $f$ on the $n$ holes let $`v=\mathbb E_\ell f(\ell)`$. For $`0\lt r\le1`$ use the homogeneous polynomial

```math
P_r(f)=\binom mn d\int_0^{rv} s^{d-1}\prod_{\ell=1}^n(f(\ell)-s)\,ds. \qquad (2)
```

Polarize symmetrically on the $m$ rows. A product of $m$ linear forms acts by averaging their product over all bijections to the rows. Testing on singleton indicators gives the signed weights of words in $`[n]^m`$, with zero weight off these one-hot boards. Thus one polynomial handles all columns. Its total mass is

```math
P_r(\mathbf1)=\binom mn d\int_0^r s^{d-1}(1-s)^n\,ds
=\Pr[\mathrm{Bin}(m,1-r)\le n].
```

The equality follows by differentiating the binomial sum and matching the zero at $`r=0`$. Set $`F=\Pr[\mathrm{Bin}(m,1/2)\le n]`$. Substitution $`s=u/2`$ gives the integral identity of Tripodo, Lemma 15. For $`N=m-2`$, $`t=d-1`$ put

```math
I(d,n)=\frac{2^m F}{m\binom{m-1}n},\qquad
\beta=\frac{\binom Nt}{n^2 2^N},\qquad \beta A=\frac{4n}{m-1}F . \qquad (3)
```

At $`r=1`$ the substitution $`s=(1-q)v`$ and binomial integration give precisely the [centered polynomial](../ge-surplus-flexible/flexible.md). We will shorten the interval.

## Every collision equals a boundary expression

All empty rows and within-row pairs vanish even with additional literals. A collision fixes two pigeons to a hole $j$. On maps every further refinement either contradicts these pins or amounts to arbitrary allowed sets on the $N$ outside rows. Use indicators $`f_i`$ of these sets, permitting empty and whole sets.

Write $`V=rv`$, $`H_\ell=f(\ell)-V`$, $`G=\prod_\ell H_\ell`$ and $`G_\ell=\prod_{k\ne\ell}H_k`$. Use brackets for symmetric evaluation of degree $N$ polynomials on the doubled indicators $`2f_i`$. Define

```math
B_\ell=[V^t G_\ell],\qquad \overline B=\mathbb E_\ell B_\ell,\qquad
D=[V^{t-1}G]\quad(t\ge1),
```

taking $`D=0`$ at $`t=0`$. The mass of the refined collision $W$ in (2) is exactly

```math
\frac{P_r(W)}{\beta}=2r B_j+r^2\left(\frac tn D-\overline B\right). \qquad (4)
```

Indeed $`\partial_j^2`$ inserts the two pinned singleton functions with multiplicity $`m(m-1)`$. The doubling costs $`2^N`$. At fixed $s$ the integrand is linear in $`f(j)`$, hence its second derivative vanishes. The first derivative of the moving limit is $`r/n`$. The two cross terms and the derivative at the endpoint give

```math
\frac{\partial_j^2 P_r}{d\binom mn}
=\frac{2r}n V^t G_j+\frac{r^2}{n^2}
        \left(t V^{t-1}G-V^t\sum_\ell G_\ell\right).
```

Omit the term with coefficient $t$ when zero. Evaluating and using $`d\binom mn/(m(m-1)2^N)=n\beta`$ proves (4). This evaluates all refinements without a union bound.

## Choosing the endpoint

Take $`r=\max(n/m,1/2)`$, so the mass is at least $F$. For each doubled outside indicator write $`z_\ell=2f_i(\ell)-1`$ and $`x=\mathbb E_\ell z_\ell`$. The row has $n$ entries $`H_\ell=z_\ell+1-V`$ and $d$ entries $`V=r(1+x)`$. Their summed squares before deleting slots satisfy

```math
\sum_\ell H_\ell^2+d V^2
=n(1-x^2)+\big(n(1-r)^2+d r^2\big)(1+x)^2\le m. \qquad (5)
```

When $`d\le n`$, subtracting the right expression before the inequality from $m$ gives $`n^2(x-d/n)^2/m`$. When $`d\ge n`$, the slack is $`(1-x)(m(3+x)/4-n(1+x))\ge0`$ since $`m\ge2n`$ and $`x\le1`$.

Each bracket in (4) is the normalized permanent of a square matrix obtained by deleting two slots. By [Carlen–Lieb–Loss, Theorem 1.1](https://arxiv.org/abs/math/0508096v1), or the [smoothing argument](../ge-surplus/proof.md), its absolute value is at most the product of row root mean squares. This is at most $`(m/N)^{N/2}\le e`$ for $`N\gt0`$, with the empty permanent equal to one. Thus

```math
b\le e\beta(2r+r^2(1+t/n))\le 3e\beta m/n,\qquad
\frac{P_r(\mathbf1)}b\ge \frac{m-1}{12em} A .
```

This proves (1). In particular the functional upper and the witness agree to constant factors over the entire bounded-ratio range, regardless of the auxiliary estimates in the earlier projection argument.

## Exact representation and a limitation

For the occupancy vector $c$ of a word, let $`e_k(c)`$ be its elementary symmetric function. The word's weight in (2) is

```math
\frac{\binom mn d}{m!}\sum_{k=0}^n(-1)^{n-k}
        (m-k-1)!\,e_k(c)\,(r/n)^{m-k}. \qquad (6)
```

Expand the product at fixed $s$. Each choice of $k$ distinct holes can be assigned to the required rows in the product of their counts many ways. The remaining permutations contribute $`(m-k)!`$, and integration divides by $`m-k`$. This gives (6). All weights are rational with a common denominator dividing $`m!(n\,\mathrm{den}(r))^m`$. They have $`O(m\log m)`$ bits per atom, by (6) and $`e_k(c)\le\binom mk`$. Computing coefficients of $`\prod_\ell(1+c_\ell z)`$ gives polynomial-time evaluation of an atom. The [exact check](boundary.py) sums these weights directly and compares with (4).

For $`n\ge2`$ and $`d\ge2`$ a tight extension has zero bare collision by injection of the first two rows. Here (4) at all outside sets full gives a strictly positive value. Indeed $`H_\ell=2(1-r)\gt0`$, all $`B_\ell`$ coincide and $`2r-r^2\gt0`$. Thus a separate correction is necessary if tight projections are required.
