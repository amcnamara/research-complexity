# Dense, unpredictable flags can be indispensable

**Density · adverse test for selecting a subcollection.** In the [padding example](padding.md) one may delete the extra flags. Here is a valid one-sided map in which each of $`M=2^{\lfloor3w/2\rfloor}`$ dense flags is indispensable **at every seed**. More precisely, any decoder using only a subcollection that omits $d$ of them and rejects every collision must reject at least

```math
\frac{d}{3m^2}\qquad (27)
```

of uniform distinct inputs at this seed, for all sufficiently large $w$. This holds even with a new decoder and even if it can sacrifice some originally successful inputs. Thus every subcollection preserving conditional false rejection at most $`m^{-3}`$ must retain all $M$ flags. They defeat the hypotheses on support, prediction and activation tails in (11), (13) and (23)–(24).

The map has $`(1+o(1))m^2`$ different nonaffine output functions up to complement. It **does** have short rejection tests per pair. The example rules out a universal simplification by deleting outputs for those three arguments. It gives no power saving in width and leaves a redesign of the map unrestricted.

## Assign one pair per dense flag

Let $`m=2^w`$, $`b=2w`$, $`Q=m^2`$, $`r=b-1`$, $`N=bm`$ and $`P=\binom m2`$. Choose any $M$ different pairs for the special flags, indexed by $i$. On every other pair, called ordinary, use the two projection flags of [the free decoder](upper.md). Choose distinct directions within each ordinary pair and draw independently across pairs.

Use the [padding dimensions](padding.md) $`a=\lfloor3w/2\rfloor-2\lceil\log_2 w\rceil`$ but strengthen the distance. Choose $M$ blocks $`T_i`$ of $a$ rows each so that every nonempty sum of rows from at most $`m/64`$ blocks involves **more than** $`15m/16`$ word positions. For independent uniform rows, a union bound on any failure gives

```math
\sum_{j=1}^{m/64}\binom Mj2^{aj}2^{m+15N/16-N}
\le(m/64)2^{3wm/64+m-N/16}=o(1).
```

Fix these rows. Write $`v_i=T_i x+z_i`$ with independent uniform $a$-bit biases, where $x$ is the full list. Write $`d_i`$ for the word difference on the special pair. For each such pair, independently choose a uniform nonzero direction $`h_i`$ and then a uniform two-dimensional binary subspace $`K_i`$ avoiding $`h_i`$. Choose a linear form $`\ell_i`$ with $`\ell_i(h_i)=1`$. All random choices are independent of the input. Output the following bits for that pair.

```math
\begin{aligned}
F_i&=\mathbf1[d_i\in\{0,h_i\}],&
c_i&=\mathbf1[v_i=0],\\[0pt]
B_i&=c_i\,\ell_i(d_i),&
D_{i,t}&=\mathbf1[d_i\in K_i]\,v_{i,t}\qquad (1\le t\le a).
\end{aligned}
```

Each bit uses at most $r$ affine observations. The counts for these four types are $`b-1`$, $a$, $`a+1`$ and $`b-2+1`$. In particular the $a$ different gates using $`K_i`$ may share that comparison. Count one primary hit per ordinary pair with some flag set, and one per special pair with $`F_i`$ or some $`D_{i,t}`$ set. The free decoder rejects for any of the following reasons.

- An ordinary pair has both flags set.
- For some special pair, $`F_i=1`$ and either some $`D_{i,t}=1`$ or $`c_i=1`$ with $`B_i=0`$.
- At least $`6w`$ primary pairs or at least $`t_0=\lfloor w^3/8\rfloor`$ dense flags $`c_i`$ are set.

When $`d_i=0`$, either $`v_i\ne0`$ and some $`D_{i,t}=1`$, or $`c_i=1`$ and $`B_i=0`$. Every collision is rejected. On $`d_i=h_i`$ all the $`D_{i,t}`$ vanish and $`B_i=c_i`$, so a distinct input can fail only at the count cutoffs.

For each fixed distinct input, dominate the primary count by the sum of the ordinary hit indicators and the indicators $`\mathbf1[d_i\in K_i\cup\{h_i\}]`$. This removes dependence on the dense biases. The resulting indicators are independent across pairs. Each has probability at most $`6/Q`$, since on the special pairs the probability is at most $`1/(Q-1)+3/(Q-2)`$ by symmetry among the nonzero vectors other than $`h_i`$. The sum has mean at most three. The dense count is binomial of mean $`M2^{-a}\in[w^2,4w^2)`$. By the subset bounds of [the padding test](padding.md) the probability that either cutoff is reached is at most

```math
\left(\frac{3e}{6w}\right)^{6w}
+\left(\frac{4e w^2}{t_0}\right)^{t_0}
\le m^{-3}
```

eventually. The seedwise number of correctly accepted strings is at most

```math
\left((P+1)2^{a+2}\right)^{6w}
\left(2(M+1)\right)^{t_0}\le2^{w^4}.
```

Indeed list the primary hit positions and their flags, and separately the positions with $`c_i=1`$ and their $`B_i`$ bits. All omitted entries are determined. Total output length is $`2(P-M)+M(a+3)`$, and ordinary flags alone contribute $`2(P-M)`$ distinct nonaffine functions at every seed. This accounts for the width exponent without charging repeated gates. The dense linear computations could be costly in ordinary gates. No efficient exact decision implementation is asserted.

## A set of successful lists needing each flag

Fix the seed and a special pair $i$. Under uniform independent words condition on $`d_i=h_i`$, an event of probability $`1/Q`$. Every other pair difference is uniform under this conditioning, even on pairs sharing an endpoint. Each $`T_j`$ also retains full rank by the distance property.

Call a list in this conditional experiment good for $i$ when all the following hold.

1. It is distinct and has $`c_i=0`$.
2. No other special pair has difference in $`K_j\cup\{h_j\}`$.
3. No ordinary hit and no special pair with $`c_j=1`$ touches an endpoint of $i$.
4. Both counts are below cutoff.

The probability of another repetition is at most $`P/Q\lt1/2`$. The other failures have total probability $`o(1)`$. Indeed $`c_i`$ has probability $`2^{-a}`$, the second condition costs at most $`5M/Q`$, and the third costs at most $`2m(3/Q+2^{-a})`$. The conditional expected primary count is at most $`1+5P/Q`$, and the conditional expected dense count is below $`4w^2`$, so Markov handles both cutoffs. This calculation is over inputs at **fixed seed**, without any independence assumption on the hit counts. Thus the good set has unconditional uniform mass at least $`1/(3Q)`$ and at least that fraction among distinct inputs. Its lists are accepted. These sets for different special pairs are disjoint by the second condition.

## Keep all outputs except one while creating a collision

Take any good list for $i$. We construct a colliding list with the same output except that $`c_i`$ is now one. Keep fixed all endpoints of ordinary hits and all endpoints of pairs with $`c_j=1`$. There are $`O(w^3)`$ such positions, none on pair $i$. Choose $`m/8`$ other positions away from $i$ as free fillers. Freeze the remaining words except the two endpoints of $i$.

Set those two endpoints to a common fresh word, avoiding primary hits on each pair from either endpoint to a frozen word. This excludes at most $`10m`$ labels, since an ordinary pair forbids three differences and a special pair forbids at most five. The intended equality on pair $i$ is allowed. Now use the fillers to meet the following conditions.

- Prescribe $`T_j x=z_j`$ for each originally active $`c_j`$ and also for $i$.
- Avoid $`T_j x=z_j`$ for all other blocks.
- Avoid all primary hits on pairs involving a filler. For a special pair it is enough to avoid its entire $`K_j\cup\{h_j\}`$.

To prove feasibility, start with uniform independent filler words. The first prescriptions are consistent. Any collection of at most $`m/64`$ blocks retains full rank on the fillers, even after fixing one or two additional filler words. Otherwise a nonempty sum would have support at most $`7m/8+2\lt15m/16`$ for large $m$. Consequently, conditional on the first prescriptions, every one or two filler words are uniform independent. The inactive block hit events are $L$-wise independent with probability $`p=2^{-a}`$ for $`L=w^3`$, even after fixing these one or two words. Indeed there are fewer than $`t_0+1`$ prescriptions, and $`t_0+1+L\le m/64`$ eventually.

If $n$ inactive blocks remain, the probability of avoiding all their hits differs from $`(1-p)^n`$ by at most

```math
\binom nL p^L\le\left(\frac{4e w^2}L\right)^L
=\exp(-\Omega(w^3\log w)).
```

This follows from the two adjacent inclusion-exclusion bounds of orders $`L-1`$ and $L$. The same bounds apply after fixing any specified one or two filler words. Since $`(1-p)^n\ge e^{-2np}\ge e^{-8w^2}`$, the errors are uniformly small **relative** to the common avoidance probability. The second condition therefore has positive probability, and conditioning on it changes each one-word or two-word probability by a factor $`1+o(1)`$ uniformly.

Now there are at most $`m^2/8`$ pairs involving a filler, each forbidden with probability at most $`5(1+o(1))/Q`$. The union bound is strictly below one. All three conditions can be met.

The original ordinary hits are unchanged, and every other ordinary pair remains silent. Every special pair other than $i$ still has zero primary flags. If its $`c_j`$ is one, its endpoints were frozen so $`B_j`$ is unchanged. Otherwise $`B_j=0`$ automatically. On $i$, the old and new lists both have $`F_i=1`$, $`B_i=0`$ and every $`D_{i,t}=0`$. Only $`c_i`$ changed. This proves the claimed witness for every good list. It also excludes any other output copying or complementing $`c_i`$. Summing the disjoint good sets proves (27).

## Scope of the obstruction

For an averaged conditional error at most $`m^{-3}`$ over seeds, even choosing the subcollection separately per seed gives $`\mathbb E d\le3/m`$, by (27). Thus all the special flags must remain at almost every seed. Each is nonaffine since its uniform expectation is $`2^{-a}`$. The [support argument for dense blocks](obstruction.md) applies to any $`h+1\le m/64`$ of them, defeating the mean square support premise for $`h=m^{o(1)}`$.

The [prefix prediction bound](padding.md) also applies. Its independence calculation needs only $`k(h+1)\le m/64`$, which holds for $`k=2\lfloor w/4\rfloor`$ and $`h\le m/(32r)`$ for large $w$. Any guesses for an output containing every $`c_i`$ give guesses for those flags. On every prefix leaf, whatever center is used, among the remaining independent-in-pairs flags the expected distance to the center is at least $`\nu\ge w^2/2`$ and its variance is at most $`\nu`$, using the notation of (15). Hence the chance of distance below $`w^2/4`$ is at most $`4/\nu`$. Average over leaves and condition on distinctness, losing at most a factor two. This defeats (23) and even (24), since for any $`k\to\infty`$ with $`k=o(w)`$ the term $`\binom{\lfloor w^2/4\rfloor}{k}\theta^k`$ alone exceeds $`\exp(\Omega(k))`$ for fixed positive $`\theta`$.

The obstruction is to selecting a fixed subset of output coordinates at each seed. It does not cover new functions of the coordinates, an additional sketch revealed to a new decoder, or choices depending on the input. In particular the displayed decoder still has a short test for each collision. The construction belongs only to the free-decoder model.
