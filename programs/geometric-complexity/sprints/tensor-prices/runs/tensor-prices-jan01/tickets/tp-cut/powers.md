# How much can one table gain by repeated use?

CUT · [transfer](../../../../../../OBLIGATIONS.md) · author result for the numerical price. Continue [the charged placements](square.md) at `106f2317c4d09192dcb186216eaa5a22cbbb921b` and [the single dilation](split.md) at `0d8e5a813602a56e64a9d27bfb52c914530d75b8`.

**The distinction.** Suppose a test can multiply entries of the same matrix arbitrarily many times and prove its price bound only on *identical* input copies. Its optimal exponential gain against width $h$ is exactly a worst-law logarithmic loss for approximating the matrix from below by one matrix of width $h$. The loss vanishes precisely at exact feasibility. Thus an unrestricted upper-bound proof in this model can hide the original rank problem. In contrast a single cheap body can make the gain per copy arbitrarily small, uniformly in the number of copies.

## The rate

Use a nonzero finite nonnegative matrix $S$, with $E$ the set of positive entries and $m$ its cardinality. Fix an integer $`h\ge1`$. Write

```math
 \begin{aligned}
 {\cal Z}_h&=\{Z:0\le Z\le S,\ \mathrm{rank}_+(Z)\le h\},\\[0pt]
 \ell_h(P)&=\min_{Z\in{\cal Z}_h}\sum_{e:P_e\gt0}P_e\log_2(S_e/Z_e),\qquad
 L_h(S)=\sup_{P\text{ on }E}\ell_h(P).
 \end{aligned}                                                       \qquad (9)
```

A missing entry costs infinity at positive probability. No convex hull is taken. Compactness follows by taking convergent subsequences of the $h$ summands, each bounded by $S$, with zero terms allowed. The rank-one minor constraints are closed. The loss is lower semicontinuous for fixed $P$.

Let $`\Phi`$ run over nonzero placements whose entries are homogeneous polynomials of degree $`j\ge1`$ with nonnegative real coefficients in all matrix entries. Coefficients may be chosen after seeing $S$ and remain fixed on every comparison matrix. Every monomial uses the same source repeatedly. Allow arbitrary finite alphabets and the [common-law numerical price](../../../../TRANSFER.md#2-a-price-that-allows-different-cuts). In fact four sites with the two incompatible cuts of [the square](square.md#a-sharp-comparison-with-incompatible-cuts) at equal weights suffice. Put

```math
 R_j(S,h)=\sup_{\Phi,w}
  \frac{F_w(\Phi(S))}
       {\sup_{Z\ge0,\ \mathrm{rank}_+(Z)\le h}F_w(\Phi(Z))}.
```

The denominator tests **all** such matrices, with no domination or support condition. It is positive by testing the all-ones matrix and finite for each finite output shape by singleton covers. This is the sharp possible amplification relative to a valid upper bound at width $h$. There is no assertion that computing the denominator is easy.

For every $j$ and every probability law $P$ of denominator $j$ on $E$,

```math
 \max\{1,\,2^{j\ell_h(P)}/m\}\le R_j(S,h)\le 2^{jL_h(S)},\qquad
 \lim_{j\to\infty}\frac{\log_2 R_j(S,h)}j=L_h(S).                     \qquad (10)
```

The supremum may be infinite. A constant-shape all-ones tensor times the $j$-th power of the entry sum gives the lower bound one.

**Upper bound by one law on input entries.** Ignore tests with zero numerator. Use optimal duals $`z_C`$ for $`X=\Phi(S)`$ in [formula (1)](square.md#a-dual-that-survives-overpayment). For each $`Z\in{\cal Z}_h`$, positivity gives $`\Phi(Z)\le X`$. The same duals remain feasible by restriction. Consequently there is a single polynomial

```math
 f(Z)=\sum_u\Phi(Z)_u\prod_C z_{C,u}^{w_C}
 \quad\text{with}\quad f(S)=F_w(X),\qquad f(Z)\le F_w(\Phi(Z))
 \quad (Z\in{\cal Z}_h).
```

Sample a monomial with probability proportional to its contribution at $S$, ignoring vanishing terms. Let $P$ be the law of a uniformly selected one of its $j$ input occurrences, counting repetition. For finite $`L_h(S)`$ take $Z$ minimizing (9) at this $P$. Every occurrence of positive sampling probability has $`Z_e\gt0`$. Jensen gives

```math
 \frac{f(Z)}{f(S)}
  =\mathbb E\prod_{\text{occurrences }e} \frac{Z_e}{S_e}
  \ge 2^{-j\ell_h(P)} .
```

Terms vanishing at $S$ also vanish at $Z$. This argument uses one comparison matrix across *all* monomials and cuts. No separate choice at each gate is permitted.

## Proof of attainability in the rate

Use an array with alphabet size $N$ at every site, value $`D\ge1`$ on the $N$ equal-label tuples and one elsewhere. If $`D\le N-1`$ its numerical price is exactly $D$ for every cut law. The all-ones atom gives the upper bound. For each cut, the equal-label values $`v_i`$ of any dominated atom satisfy $`v_i v_l\le1`$ for distinct labels by the two crossed tuples. If their maximum $s$ exceeds one then

```math
 \sum_i v_i\le s+(N-1)/s\le N,
```

since $`(s-1)(s-(N-1))\le0`$. Otherwise the sum is already at most $N$. The uniform equal-label law gives the lower bound by Jensen, simultaneously over the cuts.

Given a law with integer counts $`jP_e`$, take polynomials

```math
 f(Z)=\prod_{e:P_e\gt0}(Z_e/S_e)^{jP_e},\qquad
 g_H(Z)=\sum_{e\in E}(Z_e/S_e)^j+H\sum_{e\notin E} Z_e^j,\qquad H\gt0.
```

Here $`f(S)=1`$, $`g_H(S)=m`$ and $`0\le f\le g_H`$. For $`A\gt0`$ set every entry of the output to $`g_H(Z)`$ and **add** $`A f(Z)`$ on the equal-label tuples. Take integer $`N\ge A+2`$. Up to common positive scaling, which preserves all losses, the price on nonzero input is exactly $`1+A f(Z)/g_H(Z)`$. This gives an honest upper price on all matrices, including those with nonzeros outside $E$.

Let $`b_H`$ be the supremum of $`f/g_H`$ on nonzero inputs of width at most $h$. Then

```math
 \lim_{H\to\infty} b_H\le \max_{Z\in{\cal Z}_h} f(Z)=2^{-j\ell_h(P)} .
```

To verify the limit, $`b_H`$ is nonincreasing. If the limit is positive, choose near maximizers with ratios bounded away from zero and normalize $`\max_{e\in E}Z_e/S_e=1`$ by homogeneity. Now $`f\le1`$, $`g_H\ge1`$, and the denominator is bounded above. Thus all entries outside $E$ tend to zero. A subsequential limit belongs to $`{\cal Z}_h`$ by closedness on bounded boxes, and the limiting ratio is at most its $f$ value. A zero limit needs no argument. Therefore $`R_j\ge(1+A/m)/(1+A b_H)`$. First let $H$ grow and then $A$ grow. This proves the stated lower bound, including the infinite case.

If no member of $`{\cal Z}_h`$ is positive throughout $E$, every full-support law has infinite loss, so $`R_j`$ is infinite for all $`j\ge m`$. Otherwise $`L_h(S)`$ is finite by that one member. For an arbitrary fixed law $P$, round $`jP_e`$ down and assign the remaining counts within its support. The empirical law dominates $`(1-o(1))P`$ coordinatewise as $j$ grows, with $S,P$ fixed. All losses are nonnegative, so its minimum is at least $`(1-o(1))\ell_h(P)`$. Apply the finite lower bound and then take the supremum over $P$. This proves (10) without assuming continuity in the law.

## Sharp calibration by the width itself

In fact $`L_h(S)=0`$ if and only if $`\mathrm{rank}_+(S)\le h`$. Sufficiency uses $Z=S$. Conversely even a zero minimum for the uniform law forces its minimizing $Z$ to equal $S$ at every positive entry, hence everywhere. One can also keep a linear price charge instead of a hard threshold. Define for each nonzero homogeneous placement

```math
 K(\Phi,w)=\sup_{Z\ge0,\ Z\ne0}
     \frac{F_w(\Phi(Z))}{\mathrm{rank}_+(Z)}.
```

This is the least uniform multiplier for charging the price once against the shared width. Without any restriction on degree,

```math
 \sup_{j,\Phi,w}\frac{F_w(\Phi(S))}{K(\Phi,w)}
       =\mathrm{rank}_+(S).                                         \qquad (11)
```

The upper bound is immediate. Let $`b=\mathrm{rank}_+(S)\gt1`$ and take $h=b-1$. Use (9) with the uniform law, so $`\ell_h(P)\gt0`$. For each $A$ arbitrarily large, take a sufficiently large multiple $j$ of $m$ and then finite $H$ so the preceding $`b_H\le A^{-2}`$. This uses the positivity of the loss and the limit bound on $`b_H`$.

Use four sites with labels modulo $b$. Put the same baseline $`g_H`$ everywhere and add $`A f`$ where the **sum of the four labels is zero modulo** $b$. At every cut, group tuples on one side by their sum and on the other by its negative. The resulting matrix is constant off the diagonal with a common higher diagonal. Each original flattening is obtained by repeating rows and columns. Thus all cuts have price at most $b$ by the row decomposition, even where the diagonal is very large. On nonzero inputs of width below $b$ the price is at most $`1+1/A`$ by the baseline atom. Therefore $`K\le1+1/A`$.

At $S$ the ratio of the higher to the lower entry is $`D=1+A/m`$. Take one uniform law on the zero-sum tuples, which projects to the uniform diagonal on every cut because both sides are nonempty. For a dominated atom with baseline scaled to one, take the maximum on each of the $b$ diagonal blocks. Two different maxima have product at most one by exchange. Thus their sum is at most $`D+b-1`$ since at most one exceeds one. Jensen gives $`F_w(\Phi(S))\ge bD/(D+b-1)`$. Send $A$ to infinity. For $b=1$ a scalar multiple of the all-ones tensor suffices.

Equation (11) is a *boundary on what can be ruled out*. It offers no independent way to certify $K$. The example needs the very gap against smaller widths that one wants to prove. The transfer uses neither the value of an unknown factor nor a freely split column. All coefficients, the alphabet, and every polynomial are fixed when testing the multiplier. There is no claim of efficient construction or of a cheap network realizing the price.

## A sharp small example inside the model

Let $S$ have diagonal one and off-diagonal $`0\lt d\lt1`$ in dimension two. Up to common scale these are actual entries with a point body. Use two masks differing by one exchange and the two mode $01$ words selecting the respective missing labels. The pure table is the identity. Mix in proportions $1,d$ and then $d,1$. This gives the claimed entries after scaling by $1+d$.

At $h=1$, the uniform diagonal law forces $`L_1(S)\ge\log_2(1/d)`$ by the product identity. The constant matrix with entries $d$ gives the reverse inequality. Here for every even $j$,

```math
 R_j(S,1)=d^{-j}.
```

Indeed in the equal-label construction above take
```math
 f(Z)=(Z_{11} Z_{22})^{j/2},\qquad
 g(Z)=(Z_{12}/d)^j+(Z_{21}/d)^j.
```
At $S$ these are one and two. On width one $`2 f\le d^j g`$ by AM–GM. If $g=0$ there, the output is zero. Otherwise the price is at most $`1+A d^j/2`$. At $S$ it is $`1+A/2`$ for sufficiently large alphabet. Let $A$ grow and use (10). In contrast $`R_1(S,1)=c(S)=2/(1+d^2)`$ by [linear transport and its sharp example](square.md). Already at degree two the gain over the square of the linear bound is unbounded as $d$ decreases. This is a separation of *calibration rules* for identical and independently variable arguments. It does not contradict submultiplicativity of the tensor price.

## Return to the dilation

Fix the finite optimizer-cell table $S$ for [the body in (7)](split.md#a-ceiling-with-no-independence-assumption-on-repeated-inputs), including every paired column. Its one polynomial-width $Y$ in the box gives

```math
 L_h(S)\le -\log_2(1-\delta)
```

for the $h$ there. This applies to every finite row restriction including new actual mixtures. The schedule is important. For each fixed size the designer can drive the rate to zero in the infimum over dilations at the *same width cap*, using the published ESCAPE construction. For each one fixed body, exact width above $h$ would imply strictly positive rate on the finite table. No uniform positive lower bound on that rate can work at this cap. Unlike a numerical rate, positivity alone is equivalent to the original exact obstruction by (9). Proving it uniformly over bodies remains open. The [size warning for sign refinement](../tp-escape/checks.md) at `a73528f97e0cdb57b5c9bc0c425fd4501ba05166` also leaves room for improvements above counting order. There is no class implication from the comparison alone.

## Verification and prior work

[Amplify.lean](Amplify.lean) checks the diagonal mass estimate, the weighted exponential inequality and its occurrence-sum form in natural units. Trust-zero output for each uses only `propext`, `Classical.choice` and `Quot.sound`. [amplify.py](amplify.py) checks 186 feasible half-integral diagonal lists up to alphabet seven, 20,736 power comparisons at width one, and the two-row example with masks of size three. Compactness, the dual construction, limit, cyclic tensor and reduction to the real table are hand arguments. No independent review of (9)–(11) is claimed.

```sh
d=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-cut
python3 -B "$d/amplify.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Amplify.lean")
```

The underapproximation constraint is established terminology. Compare [Gillis and Glineur, §2.1](https://arxiv.org/pdf/0902.1060v2#page=4) and [Gillis, thesis, chapter 6](https://perso.uclouvain.be/francois.glineur/files/theses/Gillis-PhD-thesis-2011.pdf#page=154), which explicitly treats a sum of absolute log ratios for a positive rank-one approximation. Compare also [Pelleriti and Pokutta, 21 December 2026, §6.1](https://borowiecki.dev/pdf/2612.35578#page=24) on failure of multiplicative approximation to track exact nonnegative rank in another family. These are comparisons, not premises. Equation (10) concerns the supremum over one input law, a single nonconvex rank constraint and the sharp price amplification over all positive homogeneous placements. It is distinct from taking the ordinary Kronecker power of $S$. In addition to [the earlier search](square.md#checks-and-source-comparison), I searched the programs and public index for approximate nonnegative rank and underapproximation, including a semantic search. At the same offline snapshots arXiv 0902.1060 and DOI 10.1016/j.patcog.2009.11.013 each led to fourteen S2AG citing records and no S2AG reference rows. Public texts supplement the incomplete coverage. Priority remains open.
