# One small circuit cannot see both signs with constant probability

For a single positive test $f$ of price at most $`2^{\eta h}`$ in [the balanced model (1)](patterns.md), let $A$ be its accepted plants and $B$ the permutations on whose complements it outputs zero. Use densities $a,b$ among all plants and all permutations respectively. I claim, uniformly over these tests,

```math
\min(a,b)=o(1). \qquad (9)
```

The direct hardness comparison says only $`a+b\le1+\epsilon_h`$. To get (9) I keep a smaller hard instance free. I will arrange that most of its plants have many extensions into $A$, while a positive fraction of its negative inputs extend into $B$ **using the same outside bijection**. A bounded list of extensions will then give a forbidden positive test.

## Retaining a random part of a product

Here is the probabilistic input. For fixed $`p,\zeta\in(0,1)`$ there are constants $`c,\kappa\gt0`$ depending only on them with the following property. Give each of $d$ independent coordinates four equiprobable letters. Suppose $F$ is an indicator of mean at least $p$. Keep a random subset $S$ of coordinates by independent fair coins. With probability at least $c$ over the **subset**,

```math
\Pr_{X_S}\!\left[\mathbb E[F(X)\mid X_S]\lt\kappa\right]\le\zeta. \qquad (10)
```

This allows exceptional subsets. For example a condition on the first letter alone can rule out most assignments on any subset keeping that letter.

**External input.** Use [Mossel, Gaussian Bounds for Noise Correlation of Functions, v6, Definition 1.12, Theorem 1.14 and Proposition 1.15](https://arxiv.org/pdf/math/0703683v6#page=7) ([GAFA 2010](https://doi.org/10.1007/s00039-010-0047-x)). For independent copies of a fixed pair of finite spaces of maximal correlation $`\rho\lt1`$, two functions into $[0,1]$ with respective means at least $p$ and $`\zeta/2`$ have product expectation at least $`3g/4`$ provided at each coordinate **one** function has influence at most $`\tau`$. Here $g$ is the joint probability for opposite Gaussian tails of masses $p$ and $`\zeta/2`$ at correlation $`\rho`$. It is positive. Take error $`g/4`$ in the cited lower bound. The influence is the expectation of the conditional variance when varying the indicated coordinate. Only existence of $`\tau\gt0`$ is used.

For the pair take a uniform letter and its observation, revealed with probability $1/2$ and otherwise replaced by a special erasure. Each atom in the joint support has probability $1/8$. Conditional expectation onto the observation sends a centered function to its value if revealed and zero otherwise. Thus $`\rho=1/\sqrt2`$.

To apply the theorem, smooth $F$ by independently retaining each input letter with probability $s$ and otherwise resampling it, taking conditional expectation. Call the resulting function $F_s$. In the orthogonal product expansion using constants and centered one-letter functions, degree $j$ gets multiplier $`s^j`$. Observation of the erasure pattern and revealed values multiplies the norm at degree $j$ by $`\rho^j`$ and keeps distinct products orthogonal. Consequently

```math
\sum_i\mathrm{Inf}_i(F_s)\le\sup_{j\ge1}j s^{2j},\qquad
\left\|\mathbb E[F-F_s\mid\text{observation}]\right\|_2
\le\sup_{j\ge1}(1-s^j)\rho^j .
```

The first follows by counting each squared coefficient once per nonconstant position. Both use $`\|F\|_2\le1`$. Choose a fixed $`s\lt1`$ close enough to one to make the second bound at most $`g/4`$, by truncating the geometric tail. Let $D$ contain positions of influence greater than $`\tau`$ in $F_s$. Its size is bounded independently of $d$.

Condition on erasing all of $D$, an event of probability at least a fixed $`c_0\gt0`$. Average $F$ and $F_s$ over those coordinates. Smoothing commutes with this averaging, and averaging deletes coefficients, so the smoothed function on the remaining coordinates has all influences at most $`\tau`$. The same observation norm bound applies on that smaller product. If the indicator that the unsmoothed conditional mean is below $`\kappa=g/4`$ had expectation at least $`\zeta/2`$, its product expectation with the smoothed function would be at least $`3g/4`$. With the unsmoothed function it would still be at least $`g/2`$, impossible by conditioning on the observation. Markov's inequality over subsets now proves (10) with $`c=c_0/2`$. This uses no structural assumption on $F$.

## Returning from independent letters to balanced rectangles

Suppose for a contradiction that $`a,b\ge\theta`$ for fixed $`0\lt\theta\le1/4`$ at arbitrarily large $h$. Set $`\zeta=\theta/64`$. Partition the rows uniformly into one singleton and $h-1$ ordered pairs, and independently do the same for columns. Include each singleton and one endpoint in each pair on each shore. Pair index $i$ uses a uniform four-letter choice of row and column endpoints. These choices generate a uniform plant when also averaging the partitions. Thus with probability at least $`\theta/2`$ over partitions the density of $A$ on this product is at least $`p=\theta/2`$.

Keep indices as in (10). The core consists of the singleton and both endpoints of every kept pair on each side. Denote its row and column sets by $I,J$, each of size $`2l-1`$, $`l=1+|S|`$. Call the partitions and the kept set the context. In at least a fixed fraction $`\delta\gt0`$ of contexts, $`h/3\le l\le 2h/3`$ and at most a fraction $`\zeta`$ of the paired core plants have **paired** outside extension density below $`\kappa`$. This follows from (10) and binomial concentration, since the size failure is $o(1)$ unconditionally.

We need **all balanced choices** in the core and outside it. Here is the conversion, with all probabilistic estimates taken before selecting the good contexts.

1. For an ordinary core plant $x$ of parameter $l$, let $w(x)$ be the density of extensions into $A$ by independent uniform $(h-l)$-sets of the remaining rows and columns. This depends on $I,J$. Conditional on $S,I,J$ and the paired core choices and partitions, the outside pairs are still uniform. Thus the expectation over outside partitions of the paired extension density of $x$ is $w(x)$. For $`\xi=\kappa\zeta\delta/4`$, the unconditional probability of sampling a paired core plant with $`w(x)\lt\xi`$ but paired density at least $`\kappa`$ is at most $`\xi/\kappa`$. Except in at most $`\delta/4`$ of contexts, the fraction of such core choices is at most $`\zeta`$. On the remaining good contexts at most $`2\zeta`$ of paired core choices have $`w(x)\lt\xi`$.
2. Conditional on $S,I,J$, the core partitions were uniform and independent between shores. Apply [the transversal estimate (8)](slices.md#one-from-each-pair) to the event $`w(x)\lt\xi`$. Its paired density differs from its full core density by at most $`\zeta`$ except with probability $o(1)$ in the indicated size range. Thus at most $`3\zeta`$ of **all** core plants have $`w(x)\lt\xi`$ in a positive fraction of contexts.
3. Given $S$, the two sets $I,J$ were independent uniform sets of their sizes. By [the adjoint estimate (7)](slices.md#conditioning-a-bijection) with $`G={\bf1}_B`$, the conditional density of $B$ among permutations sending $I$ onto $J$ is at least $`b-\zeta`$ except with probability $o(1)$. Fix a context satisfying both this and step 2 in the given size range.

The positive probabilities here may be extremely small constants. No choice of the exponent in (1) depends on $`\theta`$. In particular the core size remains a constant fraction bounded below independently of $`\theta`$.

## A shared negative extension

Take a uniform bijection $`\sigma`$ from the outside rows onto the outside columns. Choose a uniform $(h-l)$-set $R$ of outside rows and let $C$ consist of the columns paired to its complement by $`\sigma`$. A core plant extends by adding $R,C$. For every $x$ with $`w(x)\ge\xi`$, [the forward estimate (7)](slices.md#conditioning-a-bijection) shows that except on an $o(1)$ fraction of bijections, the fraction of choices extending $x$ into $A$ is at least $`\xi/2`$. This is a separate estimate for each $x$, with a uniform error since $`2(h-l)\ge 2h/3`$.

With the **same** $`\sigma`$ take $M$ independent such orientations, with $M$ constant large enough that $`(1-\xi/2)^M\le\zeta`$. For each orientation lift the core board as follows.

* Keep the core unchanged. In an outside column of $C$, extend each core row by its row OR. In an outside row of $R$, extend each core column by its column OR. Other cross entries are zero.
* In the outside square use exactly $`R\times C`$.

Evaluate $f$ on each lift and OR the results. On a core plant the lifts are exactly its extensions. The mean acceptance over the menu, bijection and uniform core plant is at least $`1-4\zeta-o(1)`$. On the complement of a core permutation $`\pi`$, **each** lift lies inside the complement of $`\pi\cup\sigma`$. Therefore mean negative acceptance is at most $`1-b+\zeta`$ by step 3 and monotonicity. Some fixed menu and bijection have directed drop at least $`b-5\zeta-o(1)`$. The price is at most $`M(2^{\eta h}+2r^2+1)\le2^{2\eta h}`$ eventually. This contradicts [(1)–(2)](patterns.md#price-and-hardness-throughout-this-ticket) and proves (9).

## Checks and limits

[Projection.lean](Projection.lean) proves the plant identity, preservation of the missing permutation and common rejection under OR. It passed under Lean 4.19.0 with `--trust=0 -DwarningAsError=true` as in [the reproduction instructions](patterns.md#checks), substituting `Projection.lean`. Printed assumptions are contained in `propext` and `Quot.sound`. Run `python3 -B projection.py` here. [The finite check](projection.py) tests 16,280 plant lifts and 15,916 negative lifts through $`h=4`$. Changing the outside bijection restores an originally missing cell already on two outside positions. The probabilistic estimates, cost and use of the two external results are hand proofs. Equation (9) alone supplies no rate on exponentially rare events.
