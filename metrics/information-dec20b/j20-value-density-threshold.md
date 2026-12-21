# A scalar test for when one clean draw saves a power of the domain size

VALUE · `j20-value-density-threshold` · 21 December 2026 UTC · start `d58ec6455`

Use $`D=4^n`$ words on $n$ aligned four-letter sites, with uniform reference $U$. The clean law $P$ has exactly uniform marginals through $`\lfloor n/100\rfloor`$ sites and density $`f=P/U`$ in a fixed interval $`[a,b]`$, where $`0\le a\lt1\lt b\lt\infty`$. An endpoint at one forces the known uniform law. Each record is independent with each letter replaced independently by a fresh uniform letter with probability $`100/n`$, without replacement flags. Let $`n\ge200`$. With free computation and private randomness count a deterministic cap $M$ on records for one output with **marginal** TV at most $`1/8`$ from $P$ for every parameter, integrating both data and coins.

**Decision.** A power saving is possible even for $`[0,2]`$. Already $`[0,2.1]`$ requires $`\Theta(D)`$ records. For any fixed interval the following two-variable test leaves a strip of width $`10^{-13}`$ in the scalar **error**, without a comparable precision claim about the interval endpoints.

For $`a\lt v\lt1\lt u\lt b`$ put

```math
 p=\frac{1-v}{u-v},\qquad l=\frac{u-a}{b-a},\qquad q=\frac{v-a}{b-a},\qquad
 H(l,q)=l\ln(l/q)+(1-l)\ln((1-l)/(1-q)).
```

Set $`r(p,h)=p/(p+(1-p)e^{-h})`$. Define

```math
 R(a,b)=\sup_{u,v}\big[p u-r(p,H(l,q))\big].
```

For sufficiently large $n$,

```math
 \begin{aligned}
 R(a,b)\le1/8 &\ \Longrightarrow\ M\le D^{1-\delta}\quad\text{for some fixed }\delta\gt0,\\[0pt]
 R(a,b)\gt1/8+10^{-13} &\ \Longrightarrow\ M=\Theta(D).
 \end{aligned}\qquad (1)
```

The strip is **open in general**. More precise sufficient and necessary tests using powers appear below. The upper bound need not yield a practical value of $`\delta`$.

I knew [the spectral pilot](j20-value-flat-sampling.md) at `f1eaaab53` and [the projected three-level prior](j20-value-unbounded-draw.md) at `ca47e6b4b`. I predicted a game against normalized exponential tilts and identified curvature of the actual posterior as a possible obstruction. The reduction here optimizes **over** the density distribution and uses a test with three values to treat both directions. [SYNTH](j20-synth-walsh-truncation.md) at `0f83e01a0` illustrates why a bounded range matters for powers.

## The scalar game

For any probability law $`\mu`$ of a level $x$ in the interval with mean one, the clean weighting is $`x\,d\mu`$. A positive function $F$ supplies the alternative $`F\,d\mu/\mu F`$. A randomized test $`0\le\psi\le1`$ splits $`\mu`$ into nonnegative measures $`\psi\mu,(1-\psi)\mu`$ with masses $`p,1-p`$ and conditional means $`u,v`$. The score under clean weighting is $`pu`$. The constant alternative gives score $p$, enough for a nonpositive difference if $`u\le1`$ or the split is trivial.

For a nontrivial split with $`u\gt1`$, use any positive convex $F$. By Jensen on the first part and the endpoint chord on the second, the alternative score is at least

```math
 \frac{p F(u)}{p F(u)+(1-p)((1-q)F(a)+q F(b))}. \qquad (2)
```

Equality simultaneously for all $F$ holds with mass $p$ at $u$ and masses $`(1-p)(1-q),(1-p)q`$ at $`a,b`$, selecting the middle point. For $`F(x)=e^{t(x-a)}`$ maximize (2) over nonnegative $t$. With $`s=t(b-a)`$ the log odds improvement is $`sl-\ln(1-q+q e^s)`$, maximized at $`e^s=l(1-q)/(q(1-l))`$ with value $`H(l,q)`$. If $`v=a`$ the supremum score is one. If $`u=b`$ it is $`p/(p+(1-p)q)`$, equal to or above $`pb`$ since the remaining mass has value $`a\ge0`$. These facts handle all boundary splits. Thus $R$ is precisely the worst gap against the best exponential for a given test, with no sampling assumption.

### Making the saving strict

Write $`\rho=e^{-75}`$. Available weights include the constant and

```math
 F(x)=(1+c(x-a))^j,\qquad 0\lt c\lt \rho/(4b),\quad j\ge1\text{ an integer}. \qquad (3)
```

If $`R\le1/8`$, **each** split has an alternative yielding difference strictly below $`1/8`$. Indeed for an interior positive optimum choose $j$ so large that $`c=(e^{s/j}-1)/(b-a)`$ is allowed. The powered affine function agrees with the optimal exponential at both endpoints and is strictly greater at $u$ by strict concavity of the log of its base. For a boundary supremum first take a sufficiently good finite exponential and use the same construction. Rational slopes suffice by continuity. More generally a sufficient test is that each split has a weight (3) or the constant passing the strict inequality with (2).

The space of pairs of split measures of total mass one and combined mean one is weakly compact on this fixed interval. For each fixed $F$ the difference of the two scores is continuous on this space since $F$ is bounded below by one. A finite subcover and then maximization of the minimum difference give a single finite dictionary and a uniform bound $`1/8-\epsilon`$ for some $`\epsilon\gt0`$. This argument uses actual scores, avoiding discontinuous conditional means at zero mass.

Now take $`\mu`$ to be the empirical distribution of the $D$ density values. Apply the finite minimax theorem to the alternatives and all subsets of the word domain. Randomized subsets are exactly the tests above after averaging within ties. Thus a mixture of these **separately normalized** weights has TV at most $`1/8-\epsilon`$ to the clean law. Its weights may depend on $`\mu`$. One must still implement this choice without knowing $f$.

## Implementing the game from noisy records

Let $g$ be the noisy density and $`\rho_n=(1-100/n)^{\lfloor3n/4\rfloor}\to\rho`$. For any fixed accuracy and failure budgets one can estimate $`B=f-g/\rho_n`$ in uniform-measure $`L^2`$ norm to that accuracy with that failure probability using $`D^{1-\gamma}`$ records up to rounding for some fixed $`\gamma\gt0`$. This is [`f1eaaab53` (2)](j20-value-flat-sampling.md#a-small-exceptional-part-of-the-inverse) with $`\|f\|_2\le b`$. Outside a fixed tiny band of fractional half-width $w$ about Walsh site fraction $`3/4`$, the number of characters is at most $`2D e^{-2w^2 n}`$. Inverse multipliers are bounded by $`e^{200}`$. Estimating outside coefficients by sample means costs vanishing mean squared error for $`\gamma\ln4\lt2w^2`$, and ignoring the inside costs norm $`O(bw)`$. Clip the result $`\widehat B`$ to $`[a-b/\rho_n,b]`$, which contains the truth.

For any of the finitely many requested powers use $j$ independent new batches each of $`m=\lceil D^{1-\gamma}\rceil`$ records. If $`G_{hi}`$ is $D$ times the empirical frequency of word $i$ in batch $h$, form

```math
 V_i=\prod_{h=1}^j \big[1+c(\widehat B_i-a)+cG_{hi}/\rho_n\big].
```

For large $n$ the offset is at least $`1/2`$. Given the pilot, the expectation is $`F(\widehat B_i+g_i/\rho_n)`$. This differs from $`F(f_i)`$ in mean absolute error over $i$ by at most a fixed constant times pilot error, by bounded derivatives on a fixed compact interval. Distinct word weights have nonpositive covariance by the multinomial frequencies and independence of batches. The variance of $`UV`$ is $`O(D^{-1}(1+D/m)^j)=o(1)`$ if $`\gamma j\lt1`$, by multiplying the one-factor second moment bounds. Thus (i) the total estimates $`\mu F`$ and (ii) a word selected proportionally to these weights has, after averaging fresh data, marginal law arbitrarily close in TV to the desired normalized weighting, by [`f1eaaab53` (3)](j20-value-flat-sampling.md#positive-powers-and-the-cost-of-selection). The constant alternative needs no data.

To choose the mixture, take a finite rational net of the mixing simplex to TV accuracy $`\epsilon/8`$. Evaluate its errors using

```math
 \frac12\int\left|x-\sum_j\beta_j F_j(x)/z_j\right|\,d\mu(x),\qquad z_j=\mu F_j .
```

First estimate each normalizer by (i) and clip to its known compact range above zero. By uniform continuity a sufficiently accurate finite grid of normalizers suffices. For each grid point and candidate mixture, approximate the displayed integrand uniformly by a polynomial on $`[a,b]`$, for example by Bernstein polynomials. Its integral is estimable by (i) since powers of any one allowed affine base through the fixed degree span all such polynomials. Fix the entire finite list before choosing pilot accuracy and $`\gamma`$. By taking errors small and using a union bound, all net scores have error at most $`\epsilon/8`$ with probability at least $`1-\epsilon/8`$. Minimize the estimates. On success the selected mixture loses at most $`3\epsilon/8`$ including the net. Use independent fresh pilots and batches in (ii) for the final draw, to marginal error at most $`\epsilon/8`$. Including selection failures still leaves TV below $`1/8`$. A constant number of batches at a common sufficiently small exponent saving allows $`\delta=\gamma/2`$ in (1). This proves the upper implication without using exact small marginals.

## A converse with three raw levels

Set $`z=2\rho`$, $`\alpha=z(b-a)`$, and

```math
 L=\frac{\ln(1+\alpha l)}{\ln(1+\alpha)},\qquad
 Q=\frac{\ln(1+\alpha q)}{\ln(1+\alpha)} .
```

If some interior split has

```math
 pu-r(p,H(L,Q))\gt1/8, \qquad (4)
```

then $`M=\Theta(D)`$. The same conclusion holds using instead of $`r(p,H(L,Q))`$ the smaller or equal supremum of (2) over $`F_j(x)=(1+z(x-a))^j`$, integers $`j\ge0`$. Indeed optimizing over all real exponents gives the former by the same log odds calculation. The usual upper bound of order $D$ is [`5364e1dd9`](j20-value-dependent-sampling.md#upper-bound-and-comparison).

For the converse choose the three-level prior from (2) independently for every word. Contract its levels very slightly toward one, keeping probabilities fixed. This preserves mean one and gives positive slack at both ends of the density interval. In the following calculation $`a,u,b`$ denote these slightly contracted levels. The strict margin persists by continuity. For the integer supremum this follows also from uniform decay of (2) to zero as $`j\to\infty`$ in a neighborhood with $`q\gt0`$ and $`u\lt b`$.

Let $S$ be the vector of levels, $T$ the noisy channel matrix and $`\Pi`$ projection onto the Walsh space through $`\lfloor n/100\rfloor`$ sites, including the constant. Use $`f=1+(I-\Pi)S`$. As in [`ca47e6b4b` (1)–(3)](j20-value-unbounded-draw.md), condition the prior on $`\|\Pi S-1\|_\infty\le\xi`$ for a fixed positive $`\xi`$ smaller than the slack and $`1/16`$. This ensures legal laws and exact small marginals. With probability tending to one, $`\|\Pi S-1\|_\infty=o(1)`$ and every one-entry change keeps the conditioning event valid, by the rank bound $`d_0\le D^{0.06}`$ and entry bound $`d_0/D`$. The clean probability of a middle level converges in mean to $`pu`$.

We need a lower bound on the **noisy** background independent of the lower density endpoint. In each row of $T$ retain entries at Hamming distance at least two. Their sum tends to $`1-76e^{-75}`$ by the binomial law of the number of changed letters, and each is at most $`(25/n)^2`$. Thus their weighted sum against $S$ concentrates around this same mean within $`1/8`$, simultaneously over all rows, by Hoeffding with failure $`D\exp(-\Omega_b(n^2))`$. A one-entry change costs $`O_b(n^{-2})`$ here. The omitted entries have nonnegative contribution. The projection correction $`T(1-\Pi S)`$ costs at most $`\xi`$ for admissible changes. Hence with probability tending to one the noisy density stays above $`1/2`$ everywhere for every one-entry alternative.

Fix index $i$ and all other levels for which the three choices are admissible and have this floor. Write $`g_a`$ for the noisy density if $`S_i=a`$. The true noisy density at $`S_i=x`$ is

```math
 h_x-(x-a)(T\Pi)_{\cdot i},\qquad
 h_x=g_a+(x-a)T_{\cdot i}.
```

At $`m\le c_0D`$ records and for any fixed error allowance $`\eta\gt0`$, choose $`c_0\gt0`$ small enough. With probability tending to one all three log likelihoods differ by at most $`\eta`$ from the corresponding sums of log $`h_x`$ up to the common uniform reference, simultaneously for all eligible indices. In detail, with $`J=T\Pi`$, each $`J_{Yi}/h_x(Y)`$ is bounded in magnitude by $`2d_0/D`$ and has expectation $`(1+O_b(d_0/D))/D`$ under any of these truths by the unit column sum, $`\sum_y J_{yi}^2\le d_0/D`$ and $`\sum_y|J_{yi}|T_{yi}\le d_0/D`$. Apply Hoeffding to the sums at fixed small deviation and take a union bound over $`3D`$ choices. The log expansion remainder is $`O_b(md_0^2/D^2)=o(1)`$.

After division by the product at $a$, the surrogate likelihood is a product of factors $`1+c_j(x-a)`$ with $`0\le c_j=T_{Y_j i}/g_a(Y_j)\le2e^{-75}=z`$. Each factor is a convex combination of one and $`1+z(x-a)`$, so the product is a nonnegative mixture of their powers. Consequently the posterior mass of the middle point is at most the largest normalized power score in (2), times $`e^{2\eta}`$. This is an upper bound even if the three true likelihoods have different errors.

For each output index the eligibility and three comparisons use only the other levels and the data. On this event the prior probabilities conditional on the other levels are unchanged. As in [`ca47e6b4b` (5)](j20-value-unbounded-draw.md#why-selection-after-the-data-cannot-help), multiply the conditional bound by the probability the algorithm outputs that index given the data and sum. The chance any required comparison fails costs $`o(1)`$ once. With $`\eta`$ sufficiently small this contradicts marginal TV $`1/8`$ on the event of returning a middle-level word, proving (4).

## Width of the undecided strip

First take $`b\le10^{16}`$. Suppose a split has gap above $`1/8+10^{-13}`$ in (1). Then $`p\ge1/(8b)`$ and $`r(p,H(l,q))\le7/8`$, giving $`H(l,q)\le\ln(56b)`$. We have $`\alpha\le6\cdot10^{-17}`$. The log rescaling is concave with endpoint values zero and one, and derivative between $`1/(1+\alpha)`$ and $`1+\alpha`$. Thus $`Q\ge q`$, $`L\ge l`$ and

```math
 L-l\le\alpha\min(l,1-l),\qquad
 H(L,Q)-H(l,q)\le (L-l)\ln\frac{L(1-q)}{q(1-L)}
 \le \alpha(H(l,q)+3).
```

For the middle inequality decrease the second argument to $q$ and use convexity in the first. For the last, the derivative bound implies the log is at most $`\ln(l/q)+\ln((1-q)/(1-l))+2\ln(1+\alpha)`$. Bound the first term times $l$ by $`H(l,q)+1/e`$, the second times $`1-l`$ by $`1/e`$. Since $r$ has derivative at most $`1/4`$ in its second argument, the score increase is less than $`10^{-13}`$.

For larger $b$, the gap never exceeds $`p(u-1)=(1-p)(1-v)\le1-a`$. Hence it suffices to use a subinterval with upper endpoint $`B=10^{16}`$ when $`1-a\gt1/8+10^{-13}`$. Take $`u=B/300`$, $`v=a+1/B`$. Then $`p\le301/B`$, $`pu\ge1-a-1/B`$, $`l\le1/299`$ and $`q\ge B^{-2}`$. Thus $`H(l,q)\le2\ln(B)/299`$ and the same perturbation estimate gives $`H(L,Q)\lt1/2`$. In particular $`r(p,H(L,Q))\le2p`$, which proves (4) for the subinterval. This proves (1).

## Exact interval checks

For $`[0,2]`$, [the rational checker](j20-value-density-threshold.py) covers $`1\le u\le2`$, $`0\le v\le1`$ by 4,717 dyadic squares to depth eight. On a square $`[u,u+h]\times[v-h,v]`$ the gap is at most $`\min(u+h-1,1-v+h)`$. Otherwise bound the clean score above at $`(u,v-h)`$ since $`pu`$ decreases in both arguments. Bound the competing score below using $p$ at $`(u+h,v)`$ and the binary divergence at $`(u,v)`$, each a lower bound. For rational $l$ comparison of $`e^{-H(l,q)}`$ to a rational number reduces to integer powers after raising to its denominator. Subdivide whenever these tests do not certify the bound. The checker verifies the covering and $`R(0,2)\le1/8`$. For $`[0,21/10]`$, $`u=3/2`$, $`v=1/2`$ give $`p=1/2`$, $`l=5/7`$, $`q=5/21`$ and $`e^{-H(l,q)}\gt601/1000`$. The gap exceeds $`1/8+10^{-4}`$.

The [prior comparison](j20-synth-sampling-correction.md) at `0e85f6f15` remains pertinent. [Canonne, Gouleakis and Rubinfeld, Definitions 3.1–3.3](https://arxiv.org/pdf/1504.06544v2#page=11) allow class repair, already achieved by the observed law here. [De, O'Donnell and Servedio, Theorem 1.1](https://theoryofcomputing.org/articles/v016a006/v016a006.pdf#page=2) treat binary flip noise and atom estimation. The scalar game concerns a single distributional output on the four-letter domain. Literature priority and independent review are open.

The proof outside the finite certificates is by hand. Python also verifies 768 finite likelihood product expansions. [Lean](j20-value-density-threshold.lean) checks five scalar steps with standard axioms at trust zero. Run from the repository root.

```sh
python3.13 -B metrics/information-dec20b/j20-value-density-threshold.py
file="$PWD/metrics/information-dec20b/j20-value-density-threshold.lean"
cd ../math
LEAN_PATH="$(printf "%s:" "$PWD"/.lake/packages/*/.lake/build/lib/lean)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
```
