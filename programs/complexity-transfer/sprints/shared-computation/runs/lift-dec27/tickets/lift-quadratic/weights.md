# Pricing the row and column restrictions separately

**Extension of the [adaptive-coordinate barrier](barrier.md).** The same cubic ceiling holds when the two densities are raised to different powers. Its leading coefficient bound is unchanged. The powers may depend on the target parameters and one can even tend to zero. This tests whether the asymmetry of the mask law can make the one-rectangle induction substantially cheaper.

## Accounting for the powers

Keep all the extension freedoms and the projected tail requirement of the preceding argument. With positive powers $`u,v`$ take the potential of a rectangle of row density $`\alpha`$ and column density $`\beta`$ under $`\nu_p`$ to be $`\alpha^u\beta^v`$. Normalize $`\max\{u,v\}=1`$ by taking a common power of the entire step, including its charge and loss factor. Use the same powers throughout each induction. This normalization corresponds to bounding the ordinary product using just the potential and the trivial density bounds.

Let $D$ be the smallest factor bounding the parent potential by $D$ times the best child potential charged by $`s^e`$. The induction gives $`\alpha^u\beta^v\le D^n s^{k(R)}`$. As before set $`\lambda=-\ln s`$ and $`\delta=h/n`$. Since $`\alpha\beta\le\alpha^u\beta^v`$, the rate for ordinary mass at $`k(R)\ge h`$ is $`E=\delta\lambda-\ln D`$. On the exact layer apply the potential to the rectangle cut to the layer. Only the column density picks up the binomial atom. Thus the relevant rate is

```math
E_t=E+\frac v n \ln\Pr_p[|C|=t] .
```

**Claim.** With $`L=(5+\sqrt{13})/4`$ as before and $`0\lt q=t/n\lt\delta`$ for the second inequality,

```math
E\le(L+o(1))\frac4{27}\delta^3,\qquad
E_t\le L(\delta-q)q^2+o(\delta^3) . \qquad (10)
```

The errors are uniform over both powers, bias and charge as $`\delta\downarrow0`$. If a power were exactly zero, a singleton zero row with even orientation parity, or full rows with all tables constant zero, respectively, would give $`D\ge1/s`$ by taking roots and limits. These have parity-constrained or singleton images and the side of positive power has density bounded below independent of dimension.

### Three tests for positive rate

Consider only $`E\gt0`$. The first test of [equation (3)](barrier.md#two-global-tests) still gives $`D\ge s^{-p}`$ since the potential dominates ordinary mass. The all-mixed parity test has potential $`2^{-u-v}(1-p)^{nv}`$. The singleton zero row with unrestricted mask and even orientation parity has potential $`2^{-nu-v}`$ and output of even parity. Taking roots gives

```math
p\lt\delta,\qquad
(1-\delta)\lambda\lt-v\ln(1-p),\qquad
(1-\delta)\lambda\lt u\ln 2 . \qquad (11)
```

In particular $`\lambda\to0`$.

## Unequal amounts of rigidity

Use the same paired parent and coupling as in the [hand proof](barrier.md#a-parent-hard-at-every-position). Replace $r$ in the row threshold by $f$ and in the column threshold by $g$, with $`0\lt f,g\lt1`$. In particular

```math
\kappa=(1-f)/2,\qquad
\zeta=\frac{\eta(1-g)(1-p)}{(1-g)(1-p)+2g(1-\eta)},\qquad
\eta=\frac{1+2p-2p^2}{2-p^2}.
```

The binomial ratios there still give limiting rigid fractions $f$ and $g$ in the respective normalizations. That calculation requires only $`0\lt\kappa\lt1/2`$ and $`0\lt\zeta\lt\eta`$. We impose $`\kappa+\zeta\lt1`$ when using the coupling. As in (7) take

```math
\rho^2=\max\left\{\frac{\kappa\zeta}{(1-\kappa)(1-\zeta)},\frac{2p(1-p)}{1/2+p-p^2}\right\},\qquad
d=\rho^{-2}-1 .
```

Choose $`uf=vg=a`$, and put $`\tau=(1/u+1/v)^{-1}`$ and $`M=f+g=a/\tau`$. Here $`0\lt\tau\le1/2`$. Divide out the two normalizing masses from the paired construction to the corresponding powers. First take the limit of large parent dimension at fixed parameters. The normalized parent log potential tends to $`-B`$ and the normalized child log potential before charging is at most $`\Phi(x,y)+o(1)`$, where $`x,y`$ denote retained fractions of rigid tails and

```math
\begin{aligned}
B&=-v\ln(1-pg-p^2(1-g)/2),\\[0pt]
\Phi(x,y)&=u\ln(1+f(2x-1))+v\ln(1+g(2y-1)).
\end{aligned}
```

For a fixed extension $`x+y\le1`$, so $`\Phi\le2a(x+y-1)\le0`$ by the tangent bound on the logarithm. For a free extension the coupling forces $`1-x-y\ge dxy`$. Put $F$ equal to the minimum of $`-\Phi`$ over that constraint in the unit square. Therefore

```math
\ln D\ge \min\{\lambda,F\}-B . \qquad (12)
```

Here $F$ is a bound derived from the necessary condition, with no requirement that its minimizer occur as a feasible child.

### Two estimates for the free extension

**Small rigid fractions.** Suppose $`M\to0`$ and $`p\le bM`$ for a fixed $`b\lt1/2`$. We claim

```math
F\ge a\big(\min\{M/2,M-2p\}-O(M^2)\big). \qquad (13)
```

Indeed $`\zeta=1/2+p-g/2+O(M^2)`$, so $`1-\kappa-\zeta=M/2-p+O(M^2)\gt0`$ for small parameters. The first term of $`\rho^2`$ dominates and $`d=2M-4p+O(M^2)`$.

Here is a finite version for $`M\le1/2`$. Write $`R=1-x-y\ge dxy`$. For $`|z|\le1/2`$, the log series gives $`\ln(1+z)\le z-z^2/2+2|z|^3`$. Also $`(2x-1)^2=1-4xy-4xR`$ and likewise for $y$. Consequently

```math
\begin{aligned}
-\Phi/a+2(f^2+g^2)
&\ge 2R+\frac{f(2x-1)^2+g(2y-1)^2}{2}\\[0pt]
&\ge 2(1-M)R+\frac M2(1-4xy)\\[0pt]
&\ge \frac{(1-M)d}{2}(4xy)+\frac M2(1-4xy)\\[0pt]
&\ge\min\{(1-M)d/2,M/2\}.
\end{aligned}
```

The last line uses $`4xy\le1`$. Substituting the expansion of $d$ proves (13) uniformly in the powers. The finite inequality is checked in [Weights.lean](Weights.lean).

**Very small row power.** Suppose $`u\to0`$, so $`v=1`$, and take $`f=1-p`$, $`g=uf`$. Then $`\kappa\to0`$, $`\zeta\to1/2`$ and $`\rho^2\to0`$. We have

```math
F\ge(1-\ln 2-o(1))u . \qquad (14)
```

Indeed along any convergent subsequence of feasible points the limiting product $`xy`$ is zero. In the bound

```math
\Phi/u\le \ln(1-f+2fx)+f(2y-1)
```

the right side tends to minus infinity if $`x\to0`$. Otherwise $`y\to0`$ and the upper limit is at most $`\ln2-1`$. Apply this to minimizers using compactness.

## Uniform charge bound, including degenerating powers

Consider a sequence with $`E\gt0`$ and $`\delta\to0`$. We prove

```math
\lambda\le (L+o(1))p^2,\qquad
\lambda=o(p^2)\ \text{if}\ v\to0. \qquad (15)
```

Pass to subsequences with limits for $`u,v`$, $`\lambda/\tau`$ and $`w=\lambda/p^2`$, allowing an infinite limit for $w$. By (11), $`\lambda/v=O(p)`$ and $`\lambda/u\le(\ln2)/(1-\delta)`$, so $`\lambda/\tau`$ stays bounded. In the choices below $p$ tends to zero, and

```math
B\le(1+O(p))(ap+vp^2/2).
```

It suffices to exclude a limit of $w$ greater than $L$, and in the case $`v\to0`$ any positive limit of $w$. In each case we obtain $`\ln D\ge c'\lambda`$ for some fixed $`c'\gt0`$ along the subsequence, contradicting $`E\gt0`$.

1. Suppose $`\lambda/\tau`$ has positive limit. Then $`\lambda/u`$ has the same limit, $`u\to0`$ and $`v=1`$. Use (14). We have $`ap=O(\lambda p)`$ and hence $`B/\lambda\le 1/(2L)+o(1)`$ under the limit being excluded. Meanwhile $`F/\lambda\ge (1-\ln 2)/\ln 2-o(1)`$ by (11), strictly larger in the limit. Equation (12) gives the contradiction.

2. Suppose $`\lambda/\tau\to0`$ and $`w\to\infty`$. Choose $`M=\sqrt{\lambda/\tau}`$ and $`a=\tau M`$, so $`f=a/u`$ and $`g=a/v`$ are at most $M$. Then $`p=o(M)`$ and (13) gives $`F\ge(1/2-o(1))\lambda`$. We have $`ap=o(\lambda)`$ and $`p^2=o(\lambda)`$, so (12) again suffices.

3. Suppose $`\lambda/\tau\to0`$, $w$ has a finite positive limit and $`\tau\to0`$. Choose $`M=2p/\sqrt{\tau}`$, $`a=\tau M`$. Then $`M\to0`$, $`p=o(M)`$ and (13) gives $`F\ge(2-o(1))p^2`$. We have $`B\le(v/2+o(1))p^2`$. When $`v\to0`$ this excludes every positive limit of $w$ by (12). Otherwise it excludes a limit above $L$.

4. Finally suppose $`\tau`$ has positive limit and $w$ has a finite limit above $L$. Choose $`(3+\sqrt{13})/4\lt c\lt2`$ with $`c+1/2`$ below that limit. Take $`a=cp`$, so $`2cp\le M=O(p)`$. Both $`M/2`$ and $`M-2p`$ are at least $`2(c-1)p`$. Thus (13) gives $`F\ge(2c(c-1)-o(1))p^2`$. Here $`B\le(c+1/2+o(1))p^2`$, and $`2c(c-1)\gt c+1/2`$. This completes the contradictions.

From (11), (15) and $`D\ge s^{-p}`$ we have $`E\le(\delta-p)\lambda`$, giving the first bound of (10). For positive $`E_t`$ the conditioning loss is at least $`v(q-p)^2/(2\delta)`$ as in the [original rate calculation](barrier.md#rate-calculation). Along any subsequence where $v$ tends to a positive limit, this forces $`|q-p|=O(\delta^2)`$. Along one with $`v\to0`$, (15) already gives $`E_t\le o(\delta^3)`$. This proves the uniform second bound.

The extension uses one common pair of powers for all parents within an induction and converts the potential to mass by the density bounds alone. It still permits new input representatives for each output and an adaptive coordinate at each step. Potentials depending on the changing rectangle or conditional mask distribution remain outside the argument. The same minimum label codimension requirement applies to using this calculation for a full-product cover. The passage to limits and optimization are hand arguments.
