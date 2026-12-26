# When the rest of the word predicts little about any one block

**VALUE · cr-rate · 26 December 2026 UTC.** There exists a constant $`\tau\gt0`$ with the following property. Let $Q$ be quadratic on any number of triples. After any pinning of whole triples to values of positive probability, including the empty pinning, suppose each remaining triple has mutual information at most $`\tau`$ nats with all the other remaining triples together. Then, for the [one-block potential](single.md) at `44cfc2b0fe188912fd4759b6561f4be0f43aead3`,

```math
H(Q)+\sum_i \mathbb E_Q w_{X_i}\le0 . \qquad (1)
```

The proof gives existence without optimizing or specifying $`\tau`$. There is no norm assumption on the cross interactions. This result and the [signed spectral result](spectral.md) at `a235212080d84ad327b9ec69f401b231bdac292e` give distinct sufficient tests. A fixed-error consequence and a separating family are below. The proof identifies a specific obstruction to dropping the predictability condition.

## Two independent words and two pasts

Use nats throughout. Follow the minimum-length and sorted-prefix method of [the noisy parity proof](../../../../../../../../metrics/information-dec20b/j20-depend-parity-interior.md) at `80bd3a254ccd327bf06161baedb8d7ba66ee329a`. Suppose positive laws violate the claim for arbitrarily small $`\tau`$. Along a sequence tending to zero choose a violating length minimal for each bound and one violating law of that length. For any nonempty subset, its marginal has score at least the positive total score, by pinning the subset and applying minimality to the remainder. In particular each site marginal $q$ has $`F(q)=H(q)+q^\top w\gt0`$.

All these marginals must approach the set of three one-site contacts $`a,c,c'`$ uniformly as $`\tau`$ tends to zero. Indeed pinning the entire exterior leaves a quadratic on that triple and the average divergence of these conditional laws from $q$ is at most $`\tau`$. By Pinsker at least one is within TV $`\sqrt{\tau/2}`$. A subsequential limit of marginals must be quadratic in the closure and have nonnegative score, and the [critical point proof](single.md#reducing-the-dual-bound-to-one-variable) exhausts such laws. Thus we may assume $`q_j\ge\gamma=.002`$ throughout. Also $`s^\top\ln q\lt0`$. Otherwise the segment toward $`\exp(w)/\sum_j\exp(w_j)`$ crosses the quadratic locus while $F$ stays positive by concavity and the negative contrast at the other endpoint.

Use the same order on two independent words. Write $`X,X'`$ for the current letters, $`Z,Z'`$ for their entire pasts and $`I=I(X;Z)`$. Let $M$ be the whole XOR mask and $m$ the local mask. The dependence cost per site in the mask decomposition is

```math
J=I((X,X');M,Z,Z'\mid m).
```

Since the entropy of the mask is at most the sum of its local entropies, the chain rule gives $`2\sum I\ge\sum J`$. Given the whole mask and both pasts the groups of agreeing and disagreeing spins in the first word are independent. This follows from cancellation of the quadratic cross terms as in [the unrestricted lower bound](lower.md) at `b65731d94fc7d46ee8712101febb926749d404d2`. Pinning the past respects the split.

Let $B$ report $m$, and at two flips also the unordered pair of current letters. It has 17 possible values. At two flips these are the distinct same-parity pairs, with four possibilities per two-flip mask. By the chain rule

```math
J\ge I(B;M,Z,Z'\mid m)+2I-I(B;Z,Z'). \qquad (2)
```

Indeed, after accounting for $B$, retain just the information of both pasts about the pair conditional on $B$. We need a lower bound on the first term and an upper bound on the last.

### Cost of the binary tables

For each of the three [pairings](lower.md#two-copies-and-the-local-charges) write $`A_0,A_1,A_2,A_3`$ for the products of the two letter probabilities under $q$, in the listed order. Define

```math
R=\sum_j A_j,\quad u=(A_0+A_2)/R,\quad v=(A_0+A_3)/R,\quad
z=(A_2 A_3-A_0 A_1)/R^2\gt0 .
```

At this mask the unordered pair has table with rows $`(A_0,A_2)/R,(A_3,A_1)/R`$. The row and column indicators correspond to the agreeing sign and the product of the two changed signs, up to relabeling or transposition. Let $`I_{\rm tab}`$ denote their mutual information. Conditional on the whole mask and pasts they are independent. Their conditional means $`u',v'`$ have covariance $`-z`$ since the unconditional covariance given this local mask is $`-z`$. Use the binary divergence bound with $`c(u)=\ln((1-u)/u)/(1-2u)`$ and $`c(1/2)=2`$ as in [the lower bound](lower.md). The information paid for the table is at least

```math
c(u)\mathbb E(u'-u)^2+c(v)\mathbb E(v'-v)^2-I_{\rm tab}
\ge 2\sqrt{c(u)c(v)}\,z-I_{\rm tab}.
```

The subtraction accounts for the dependence already present in the table. The mask probability is $2R$. Hence the first term of (2) is at least $`2L(q)`$, where

```math
L(q)=\sum_{\rm pairings} R(2\sqrt{c(u)c(v)}\,z-I_{\rm tab}).
```

At a contact $`p_0`$ write $b$ for its multiplier in [equation (3)](single.md#an-exact-mixture-and-its-dual). The limiting estimate is

```math
\liminf_{q\to p_0,\ F(q)\gt0}\frac{L(q)}{F(q)}
\ge\frac1b\sum_{\rm pairings}2\sqrt{c(u)c(v)}\,\frac{A_0 A_1}{R}\bigg|_{p_0}. \qquad (3)
```

For the denominator put $`g=-s^\top\ln q`$ and let $`q_*=q+\delta s`$ have zero contrast. Then $`g/\delta\to\sum_j 1/(p_0)_j`$. Concavity of $F$ at $`q_*`$ gives $`F(q)\le-\delta s^\top w`$ and $`-s^\top w=b\sum_j 1/(p_0)_j`$. For the numerator $`z=A_0 A_1(\exp g-1)/R^2`$ and $`I_{\rm tab}=O(z^2)`$ by comparison with the independent table of the same marginals, whose entries stay bounded away from zero. This proves (3).

### Information revealed by one past

Let $K$ be the channel taking $X$ to $B$ with its independent partner drawn from $q$. The following strict numerical comparisons at the contacts use [history.py](history.py).

| Contact | Right side of (3) exceeds | Price $`\lambda`$ | KL upper bound $`\eta`$ | Split $`m_0`$ |
|---|---|---|---|---|
| $a$ | .5062 | .505 | .503 | 1.7 |
| $`c,c'`$ | .5992 | .598 | .597 | 2.4 |

Specifically, throughout some neighborhood of each contact,

```math
D(yK\Vert qK)\le\eta D(y\Vert q)\quad\text{for every probability vector }y. \qquad (4)
```

This is contraction at a prescribed input law, see [Polyanskiy and Wu, Section 2.1](https://arxiv.org/pdf/1508.06025#page=6). Here is the certificate method. Write $`p=qK`$, $`V_{ib}=K_{ib}/p_b`$ and $`R_{ij}=q_j\sum_b K_{ib}V_{jb}`$ in this paragraph. Then $R$ is the forward channel followed by the reverse conditional, reversible for $q$.

If (4) fails, maximize the left side minus the right side over $y$, obtaining a value $`d\gt0`$. On the positive support of the maximizer, set $`f_i=y_i/q_i`$, $`g_b=(yK)_b/p_b`$. Differentiation on that face and averaging the stationarity equations with weights $`y_i`$ give

```math
\eta\ln f_i+d=\sum_{b:K_{ib}\gt0} K_{ib}\ln g_b\le\ln(Rf)_i . \qquad (5)
```

The ratios $`g_b`$ in the sum are positive. Let $`m_*=\max f_i\gt1`$.

**Small maximum.** If $`m_*\le m_0`$, concavity implies that wherever $`f_i\gt1`$,

```math
(Rf)_i-1\ge f_i^\eta-1\ge \frac{m_0^\eta-1}{m_0-1}(f_i-1).
```

Summing there with weights $`q_i`$ contradicts the strict bound on the largest TV distance of two rows of $R$ by a number below this secant slope. Indeed by reversibility the left sum is the change in probability of this event under $`(y-q)R`$, at most the row distance times $`\mathrm{TV}(y,q)`$ by splitting the signed measure into positive and negative parts. The row distances are below $`.4160`$ and $`.4730`$ respectively.

**Large maximum.** Fix $i$ attaining $`m_*=m`$. Take any positive tangent coordinates $`t_b`$ on the support of row $i$, put $`h_j=\sum_b K_{ib} V_{jb}/t_b`$ on that support and $`h=\max_{j\ne i}h_j`$. The logarithm tangent gives

```math
\sum_b K_{ib}\ln g_b\le\sum_b K_{ib}\ln t_b-1+h+(h_i-h)q_i m .
```

For each subinterval of $`[m_0,1/q_i]`$ the script verifies that the right side is below $`\eta\ln m`$ at both endpoints, hence everywhere by concavity. This contradicts (5). The numerical iterations in `guess` serve only to propose the tangents, with endpoint inequalities certified using [outward intervals](single.md#certificate-details). There are 22, 31 and 31 terminal intervals summed over the eight maximizing indices at the three respective contacts. Strict inequalities on finitely many closed intervals persist in a neighborhood by continuity, extending the final endpoint slightly if necessary. This proves (4).

### The price of using both pasts

Averaging (4) over $`y=\Pr(X\in\cdot\mid Z)`$ gives $`I(B;Z)\le\eta I`$. The same holds for $`Z'`$. The pasts are independent before observing $B$, so

```math
I(B;Z,Z')=2I(B;Z)+I(Z;Z'\mid B)\le 2\eta I+4\gamma^{-8}I^2 . \qquad (6)
```

For the last term fix $`B=b`$. Write $`\pi_{ij}`$ for the conditional law of the pair of letters, $`f_i,g_j`$ for the conditional laws of the two pasts given the respective letters, and $`f,g`$ for their mixtures under $`\pi`$. The joint history law given $b$ is a mixture of $`f_i\otimes g_j`$. Each positive mixing weight is at least $`\gamma^2`$. For every participating $i$,

```math
D(f_i\Vert f)\le I/\gamma^2,\qquad
\chi^2(f_i\Vert f)\le 2\gamma^{-2}D(f_i\Vert f).
```

Indeed $`I(X;Z\mid B)\le I`$ by the Markov property, and the weight of $`(i,b)`$ is at least $`\gamma^2`$. The second inequality uses $`f_i/f\le\gamma^{-2}`$ on the support and the second derivative of $`t\ln t`$. The other history has the same bounds. The joint relative density minus one against $`f\otimes g`$ is $`\sum_{ij}\pi_{ij}(f_i/f-1)(g_j/g-1)`$. Square by Jensen and integrate. Each product of chi-squares is at most $`4\gamma^{-8}I^2`$, and relative entropy is bounded by chi-square. This proves (6).

At each site choose $`\lambda`$ from the table by its marginal's neighborhood. For all sufficiently small $`\tau`$, (3) gives $`L(q)\ge\lambda F(q)`$, and $`I\le\tau`$ yields $`2\gamma^{-8}I\le\lambda-\eta`$. By (2) and (6),

```math
J/2\ge \lambda F(q)+(1-\lambda)I .
```

Use decreasing order of $`\lambda`$ across sites, chosen before revealing the pasts. Then $`\sum_i\lambda_i(F(q_i)-I_i)\le0`$ by the mask entropy chain. Each nonempty prefix sum of $`F(q_i)-I_i`$ is the marginal score on that prefix and is strictly positive by minimality. Summation by parts contradicts the last inequality since the prices decrease weakly and are positive. This proves (1). The same reasoning applies in the closure, since conditional laws on positive pins are limits of quadratic laws and the two-copy split survives there. One can take the minimal violating length in that class throughout.

**Failure without a small-information assumption.** Take two identical triples, each marginal a contact. This is realizable in the quadratic closure by a strong ferromagnetic matching and the chosen quadratic potential on the first triple. At the second site each past identifies its letter, so $`I(B;Z,Z')/(2I)=H(B)/(2H(q))`$. The script certifies values above $`.6399`$ at $a$ and $`.6467`$ at the other two contacts, exceeding even $`\lambda`$. Thus simply applying the one-history bound twice fails on actual quadratic inputs. The repeated triple has negative total score. It refutes that proof step alone.

## Transfer and a family outside the spectral test

Require (1)'s hypothesis after taking any normalized component power in $`(0,1]`$ and pinning the first signs of all four-spin blocks, using the remaining relative signs as the triples. All full-block prefix pins are then covered. Entropy of the first signs costs at most $`r\ln2`$ and the [power and pin proof](dilution.md#from-a-universal-score-inequality-to-a-strong-converse) gives the sharp rate $C$ with exponential loss of overlap below it by a fixed gap. The usual upper construction is admitted, so the conclusion holds at any fixed whole-word TV tolerance in $`(0,1)`$. Include limits of this class by positive approximation in the converse.

For even $m$, group the blocks in disjoint groups of size $m$, each with interaction

```math
-\frac1{2m}\left(\sum_{i=1}^m u^\top x_i\right)^2
```

on four-spin blocks with any fixed unit vector $u$ supported on the last three coordinates, for example three equal nonzero coordinates. Allow arbitrary local fields and pairs. After powers, orientation pins and any further pins, the interaction on a remaining group takes the form $`-a S^2/(2m)`$ up to local terms, with $`0\le a\le1`$ and $`S=\sum_j u_j^\top X_j`$ on triples, $`\|u_j\|=1`$.

Compare to the product law with the same local terms and field $`-a\mu S/m`$, choosing its mean of $S$ to equal $`\mu`$ by continuity on $`[-\sqrt3 m,\sqrt3 m]`$. Its variance is at most $3m$. The actual law is its normalized tilt by $`\exp(-a(S-\mu)^2/(2m))`$, with normalizer at least $`\exp(-3/2)`$ by Jensen. Put $`S_{-i}=S-u_i^\top X_i`$. The actual second moment of $`S_{-i}-\mu`$ is at most $`6m\exp(3/2)+6`$. Conditional on the exterior the local field coefficient on $`u_i^\top X_i`$ differs from $`-a\mu/m`$ by $`-a(S_{-i}-\mu)/m`$. Keep the local square term in both compared laws. Their divergence is bounded by $`3/2`$ times that coefficient difference squared, by the variance bound three on the second derivative of log partition. Averaging upper bounds mutual information since the marginal minimizes mean divergence. Thus every tested information is $`O(1/m)`$ uniformly, and any sufficiently large **fixed** group size passes.

To see why [the spectral extension](spectral.md#exceptional-directions-and-the-fixed-error-transfer) cannot certify these components, let the number of such groups grow with $m$ fixed. After deleting $`o(r)`$ blocks there are still linearly many untouched groups. Restrict the matrix to rows from the first half of each such group and columns from the second half. Within-block adjustments have no effect. The rectangular restriction has one singular value $`1/2`$ per untouched group. In the proposed spectral decomposition split both positive and negative additions at eigenvalue $`.1`$. The large pieces have total rank $`o(r)`$ by the log determinant and trace conditions. The remaining pieces together with the weak background have operator norm at most $`.202`$, even after rectangular restriction. A nonzero vector in the span of the indicated right singular directions lies in the kernel of the large pieces, a contradiction.

## Replay

Run `python3 -B single.py` and `python3 -B history.py` with [lower.py](lower.py) present. [History.lean](History.lean) checks the signed-measure event bound used for the row oscillation and the centered product identity for conditional histories. Lean 4.19.0 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` at trust zero with warnings as errors reports only `propext`, `Classical.choice` and `Quot.sound`. The entropy proof, limiting argument, example and interpretation of the interval computations are hand derivations. General predictability is unrestricted in the assignment, so (1) in this regime leaves the original question open.
