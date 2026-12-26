# Revealing a letter while disclosing little through past masks

**VALUE · cr-histories · 26 December 2026 UTC.** Does the information discarded by subadditivity of mask entropy repair the local proof? Use the same two-copy experiment and the [joint charge notation](cutoff.md) at `f9525b6e610c60c8cce07af2e6a65a1bf9b66199`. For any word $Y$ let $`\mathrm{TC}(Y)=\sum_i H(Y_i)-H(Y)`$ denote total correlation. Write $`M_{\lt i}`$ for the sequence of masks preceding position $i$ and set

```math
c_i=I(m_i;M_{\lt i}),\qquad \bar J_i=J_i+c_i,\qquad \bar J_{B,i}=J_{B,i}+c_i .
```

The exact chain rule gives

```math
2\sum_i I_i=\sum_i J_i+\mathrm{TC}(M)=\sum_i\bar J_i .
```

Indeed $`\sum_i J_i`$ is the sum of $`2H(q_i)-H(m_i)`$ minus the conditional entropy of the two words given the whole mask, since both pasts are revealed in the same order. Thus the choice $`c_i`$ distributes **all** the unused mask entropy in that order.

Three conclusions follow for the inequality with right side $`\lambda F_i+(1-\lambda)I_i`$.

1. For either $`\bar J_i/2`$ or $`\bar J_{B,i}/2`$, the sharp uniform coefficient for $`0\le h_i\le.42138`$ remains $`\lambda_*`$. This holds even for $`h_i=0`$ alone in the quadratic closure.
2. Even $`\bar J_{B,i}/2`$ can require incompatible decreasing prices on two identical marginals under the same law in a fixed order.
3. The old $`.505`$ price can fail for the full $`J_i/2`$ at a nearly identified letter, even granting it $`\mathrm{TC}(M)/2`$ from the entire word. The deficit can exceed $`.043`$ nats with a strictly positive marginal score.

## Many weak reports

Given a target triple $X$, generate $N$ visible triples independently with conditionally independent signs $`R_{jk}`$ of means $`bX_k`$, $`0\lt b\lt1`$. The extra log weight is $`\mathrm{atanh}(b)\sum_{j,k} R_{jk} X_k`$ up to a constant because the normalizing factor is independent of the input. Each report occupies its own four-bit block with a fair independent first sign. Use the all-plus orientation pin as in [the comparison](compare.md) at `5f303f30a7699a2175abc8987e1702feee07d843`. This adds ordinary physical pair interactions only.

If all reports are in the past, then with $`p=3\exp(-Nb^2/2)\lt1/2`$,

```math
h=H(X\mid Z)\le H_2(p)+p\ln7 .
```

On each sign a majority error has probability at most $`(1-b^2)^{N/2}`$ by applying the exponential moment bound to the negative of the sum of correctness signs at parameter $`\mathrm{atanh}(b)`$. Use a union bound and condition on error of the vector decoder. One report alone supplies positive information at any full-support input and at most $`3b^2`$ nats, by comparison with a uniform reference.

The difference masks $`D_R`$ of the reports are conditionally independent given the target pair and their sign means are $`b^2`$ times the target mask signs. They depend only on this mask. For one sign of mean $u$, divergence to a fair sign is at most $`u^2`$ by chi-square. Consequently, with $`\delta=3Nb^4`$,

```math
I(m;D_R)\le\delta,\qquad
\mathrm{TC}(m,D_R)\le\delta . \qquad (1)
```

Both follow by bounding divergence to the actual target-mask law times independent uniform report masks. This comparison includes all dependence among the report masks. Additional independent parts of the past make no contribution to predicting $m$.

Take any target marginal $q$ with a visible realization using a future block, for example [the five-letter extremizer](cutoff.md#a-visible-quadratic-extremizer), putting its encoding block **after** the target. Insert the reports before it. With $`b=N^{-1/3}`$ we get $`h\to0`$ and $`c_i\to0`$. Since $`J_i\le2H(q)-H(q*q)`$, every coefficient less than $`R(q)=H(q*q)/(-2q^\top w)`$ fails for all sufficiently large $N$. For the extremizer $`R(q)=\lambda_*`$. Positive approximations suffice for each strict failure. The upper guarantee follows by nonnegativity of $`c_i`$ and the [sharp joint charge](cutoff.md). This construction applies for any positive upper endpoint on $h$.

## Exact identification and small total mask cost

Instead let $`N\ge5`$ be odd. Conditional on $X$, draw the three report columns independently, each uniformly over signs with column sum $`S_k`$ satisfying

```math
(S_k-2X_k)^2=1 .
```

Each sum is either $`X_k`$ or $`3X_k`$. Its sign identifies the target with certainty. The law is a limit of visible quadratic weights penalizing the displayed squares. The normalizer is independent of $X$ by sign reversal. The use of two adjacent counts matters. For a single fixed count of plus signs the parity of that count would be fixed, leaving a parity constraint on the difference masks.

For one column write $P$ for its law at input plus and $`A=(N+1)/2`$. The two plus counts are $`A,A+1`$. Let $`\phi_S`$ be the expectation under $P$ of the product of signs indexed by a subset $S$. For a mask from two independent columns of specified input signs the moment at $S$ has absolute value $`\phi_S^2`$, since the other input law is a global sign reversal. Orthogonality of the sign products gives

```math
\chi^2(\text{column mask}\Vert\text{uniform})=\sum_{S\ne\varnothing}\phi_S^4,\qquad
\sum_S\phi_S^2=P_N=\frac{2^N}{\binom{N}{A}+\binom{N}{A+1}}.
```

The empty term drops only in the first identity. By symmetry all coefficients at a given size coincide. At sizes $`1,N-1`$ they are at most $`3/N`$ in absolute value by conditioning on the count, since the full product is constant there. The full product itself has absolute mean $`2/(N+1)`$ by the ratio of the two layer sizes. At sizes $2$ through $`N-2`$ each squared coefficient is at most $`P_N/\binom{N}{2}`$ by multiplicity. Thus

```math
\sum_{S\ne\varnothing}\phi_S^4
\le \frac{P_N^2}{\binom{N}{2}}+2N(3/N)^4+(2/(N+1))^4=O(1/N)
```

by the central binomial estimate $`P_N=O(\sqrt N)`$. Add over the three columns for relative entropy. The bound (1) holds with $`\delta`$ three times the one-column fourth moment sum. Hence even at $`h=0`$ exactly the chronological credit tends to zero. Insert these columns before the five-letter extremizer and its future encoding to prove necessity of $`\lambda_*`$ in this subcase.

**Small finite check.** At $`N=101`$, [direct integer counts](layers.py) give three times the fourth moment sum below $`.000175`$. For each ordered pair of layer sizes $`u,v`$ in the two column laws and any particular difference mask of weight $j$, the number of compatible column pairs is

```math
\binom{j}{r}\binom{N-j}{u-r},\qquad r=(j+u-v)/2
```

with invalid binomials zero. This follows by counting plus signs of the first column inside the difference set. The script computes both the resulting chi-square and the character sum independently at 49 odd sizes, for equal and opposite inputs.

One can use finite log weight $`-100\sum_k(S_k-2X_k)^2`$. The next square after one is at least nine, so the probability of leaving the stated layers is at most $`\epsilon=3\cdot2^{101}\exp(-800)\lt2^{-696}`$. The good part is uniform within the allowed set. Entropy of the target given the reports is then below $`10^{-10}`$ by decoding the signs of the sums. For two copies the mask law conditional on the target pair changes by at most $`2\epsilon`$ in TV. Its divergence to uniform changes by at most $`H_2(2\epsilon)+2\epsilon\cdot303\ln2\lt10^{-10}`$. Thus $`h\lt10^{-10}`$ and $`\delta\lt.000176`$ both hold with positive finite weights. As with independent reports, the distribution of their masks given a target pair depends only on its mask by simultaneous column flips.

## Incompatible prices with all the chronological credit

Take two independent, identically distributed groups. In each, the target $X$ and a future sign $v$ have law proportional to $`\exp G(x,v)`$ from [the comparison](compare.md#the-common-law). The sign $v$ occupies a triple with two unused fair signs. Give each target one independent weak report at $`b=1/400`$ and the 101 finite-penalty reports above. These are positive quadratic laws.

Use this order. Reveal the weak report of the first group, its target, the 101 finite-penalty reports of the second group, then its target. Place the rest afterward. Denote the common score by $F$ and let $`J_{B,0}`$ be the table charge of a target before any past is observed. Its half is below $`.059473`$, whereas $`F\gt.10475`$, by [the same calculation](compare.py). The report masks add nothing given $m$ to the information about $B$ before seeing the past.

At the first target, (2) of [the joint charge](cutoff.md#retain-the-conditional-table) gives

```math
\bar J_B/2\le I+J_{B,0}/2,\qquad 0\lt I\le3b^2 .
```

Indeed $`c_i\le I(m;Z,Z')`$. Conditional on the local mask and pasts the other report masks still contribute nothing about $B$. At a two-flip mask the distribution of the future sign mask given the pair depends only on its unordered pair and is independent of the pasts given that unordered pair. Therefore its conditional information about $B$ can only decrease on average after conditioning on the pasts. For other masks $B$ is already determined. Thus (1) of [the comparison](compare.md) with chronological credit requires $`\lambda\lt.568`$.

At the second target, $`h\lt.00004`$ and $`\delta\le.000525`$. Now

```math
\bar J_B/2\le\bar J/2\le H(q)-H(q*q)/2+\delta/2\lt.882783+\delta/2 .
```

Here $`I\gt1.91591-.00004`$, so even the full charge requires $`\lambda\gt.570`$. This is the same incompatibility after restoring the mask chain credit. The proof allows prices chosen after seeing the order. It leaves open using the full charge at the first target or changing the order. The two complete groups are exchangeable. For a version using independent reports only, replace the 101 reports by $`4{,}480{,}000`$ independent reports at $`b=1/400`$. The displayed bounds still hold by (1) and the majority estimate, as checked in [mask.py](mask.py).

## Even assigning every bit of mask credit to the last letter

Here the goal is to challenge $`.505`$ at full charge with $`F\gt0`$. Use $a$ from [the one-block calculation](../cr-rate/single.md#an-exact-mixture-and-its-dual) and take $`b=.01`$. Define $`L(x)=1+x_1+x_2+x_3`$. Pick $`q=a-\epsilon s`$ with $s$ the parity vector, using the unique choice satisfying

```math
s^\top\ln q=s^\top\ln\cosh(bL)=\ln\cosh(4b)-4\ln\cosh(2b).
```

The right side is strictly negative because $`1+2u^2\lt(1+u^2)^2`$ at $`u=\sinh(2b)`$. It is above $`-2\cdot10^{-7}`$ by the certificate. The left side starts at zero and decreases with derivative $`-\sum 1/q_j\le-64`$, so $`0\lt\epsilon\lt4\cdot10^{-9}`$. On this segment $`dF/d\epsilon=s^\top\ln q-s^\top w\gt0`$, whence $`F(q)\gt0`$.

Give one past sign $v$ conditional law proportional to $`\exp(bvL(x))`$, with two more unused fair signs in that triple. The resulting joint log weight on $`x,v`$ is quadratic since $`\ln q-\ln\cosh(bL)`$ has zero contrast. Also give the target the 101 finite-penalty reports above, or $`200{,}000`$ independent reports at $`b=.01`$. Put the target **last**. The sign mask of $v$ has conditional bias at most $`16b^2`$ given the two target letters, costing at most $`256b^4`$ divergence to uniform. Conditional on the pair it is independent of the other reports. Consequently

```math
h\lt.0017,\qquad \mathrm{TC}(M)\le\delta+256b^4\lt.00601 .
```

Here the independent reports give $`\delta=.006`$ and the 101 reports give the smaller bound above. The total correlation uses entropy of the **whole** mask. It is bounded by the divergence to the product of the actual target-mask law and independent uniform laws on the past masks. This in turn is bounded by averaging conditional divergences from uniform over the two target letters, by convexity.

At this position (2) in [the joint charge](cutoff.md#retain-the-conditional-table) gives for $`\lambda=.505`$

```math
\lambda F+(1-\lambda)I-\frac{J+\mathrm{TC}(M)}2
\ge \frac{H(q*q)}{2}+\lambda q^\top w-(1-\lambda)h-\frac{\mathrm{TC}(M)}2
\gt.043 .
```

Indeed $`H(m\mid Z,Z')\le2h`$, and the first two terms on the right total more than $`.04748`$ by [the interval check](mask.py). Hence any allocation of the unused mask entropy by nonnegative local credits fails to rescue this price here.

## Scope and verification

All constructions use visible spins and evaluate the chronological proof after the indicated first-sign pins. The unpinned four-bit scores stay negative in the adverse examples. A report block has a relative triple within $`3b/2`$ of uniform in TV for the independent construction, by coupling the signs one at a time conditional on the input. For the 101 reports the marginal at a single row is conditionally a product over columns with coordinate biases at most $`3/101+2^{-696}\lt.03`$. The same argument gives TV at most $`.045`$. Use $`b\le.01`$ for the independent construction, as holds eventually along the sequence. The uniform score is below $`-.14`$ and the potential range is below $`2.1`$, so each report has negative marginal score. Each auxiliary triple with just one used sign has a uniform relative triple. Each main block contributes at most $`\ln 8-1.45`$ to the sum of marginal scores. In the exchangeable example the dependence cost of the second target alone exceeds $`1.91591-.00004`$ nats. In the last-letter example the dependence cost exceeds $`1.7`$ nats since the certificate gives $`H(q)\gt1.91`$. For the exact five-letter extremizer the target and its encoding block already have strictly negative combined score on the physical law, since the entropy of their two physical triples is at most $`\ln5`$ and the fair orientation costs cancel. Adding reports contributes at most the sum of their individual scores.

The examples rule out these repairs of the local proof in the stated order. A different order or an estimate that uses further constraints of a minimal violation remains possible. The strong dependence of the target on the reports is precisely what excludes the small-information premise of [the earlier theorem](../cr-rate/history.md).

Run `python3 -B layers.py` and `python3 -B mask.py` with [cutoff.py](cutoff.py), [compare.py](compare.py) and [the parent arithmetic](../cr-rate/single.py) available. [Reports.lean](Reports.lean) checks the squared-bias rule, the strict sign behind the contrast and the last-letter deficit given the entropy estimates. Lean 4.19.0, mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero, warnings as errors. Printed axioms are `propext`, `Classical.choice` and `Quot.sound`. The chain rule applications, character argument and asymptotics are hand derivations.
