# Charge of a joint marginal with local choices of mixture

**Charge.** A nonnegative unary product on a cube has charge equal to its maximum. A list of such products representing a table by addition has charge equal to the sum of their maxima. Write $`\kappa`$ for the infimum over exact lists. All upper estimates below are realized by explicit mathematical decompositions. Concatenation adds list charges and multiplication on disjoint scopes multiplies them. For a mean-one table on $a$ bits, point indicators give cost $`2^a`$. Averaging unused bits keeps the mean and leaves nonnegative unary products unary. All probabilities and means below are finite.

## One mixture without selector dependence

Let $f$ be a mean-one table on $b$ bits with $`\max f=2^L`$, written as a mixture of at most $S$ mean-one unary products $`g_\ell`$ of probabilities $`p_\ell`$. Choose a uniform subset $U$ of $a$ positions, independently of the representation, and average the rest to get $`f_U`$. For $`0\lt\lambda\le1`$,

```math
\mathbb E_U\,\kappa(f_U)
\le \exp\!\left(\frac{a^2}{2b\lambda}\right)(S2^L)^\lambda .
\qquad (A)
```

Indeed write the sign factors as $`1+\beta_i z_i`$. Set $`D_\ell=\ln\max g_\ell`$. Then $`\sum_i|\beta_i|\le\sqrt{2bD_\ell}`$ by the bias estimate below. For a fixed label its marginal maximum is the product of $`1+|\beta_i|`$ over the sampled positions. The mean of the products is at most the arithmetic mean of the factors to power $a$ by Maclaurin's inequality. Equivalently, averaging two entries of the list cannot decrease its elementary symmetric sum, since the coefficient of their product is nonnegative. Repeatedly averaging largest and smallest converges to the constant list. We get a bound of

```math
\exp\!\left(a\sqrt{2D_\ell/b}\right)
\le \exp\!\left(a^2/(2b\lambda)+\lambda D_\ell\right).
```

Since $`p_\ell\max g_\ell\le\max f`$, we have $`\sum_\ell p_\ell e^{D_\ell}\le S2^L`$. Concavity of the $\lambda$ power gives (A) by keeping the labels with their weights. The trivial $`2^a`$ bound is also available. Condition on the other factors of a disjoint product only if doing so leaves this sampling law intact. In the application a factor can know bits of the very addresses selecting its locations, so (A) alone is insufficient.

## Two levels of products

Take $N$ data bits and $m$ roles. Each role has $r$ independent fair raw bits, also independent between roles. Each address $`A_e`$ is uniform among the $N$ positions. Fix $`0\lt\theta\le1/16`$. After revealing **any** at most $`2\theta r`$ bits of that role, let $\rho$ bound the probability of each address. Assume $`N\ge2m^2`$. Write $I$ for all addresses distinct. Then $`\Pr(I)\ge1/2`$ and given $I$ the ordered locations are uniform without replacement.

A coarse product $`F=\prod_j F_j`$ has disjoint factor scopes which partition the data and raw bits. Its factors take values in $`[0,1]`$ on their whole scopes. Each factor has at most $`\alpha N`$ data positions. For every setting of its **own** raw bits it is a sum of at most $`R_j`$ nonnegative terms. Each term is a product over a partition of its data into tables on at most $w$ bits each, with $`w\ge1`$. A table can be dense. All fine partitions, weights and tables can depend on the local raw word. No choice can use bits outside the factor. On $I$ substitute the raw words and average unused data to get $`F_*`$ on the selected bits.

Set

```math
B=\sum_j\log_2(R_j+1),\qquad T\ge B,\qquad
\xi=2^{48/\theta}\rho\left(\sqrt{2TN/\ln 2}+2mw\right).
```

Then

```math
\mathbb E[\kappa(F_*)\mid I]
\le 2^{m+B-T}+\sqrt{2}\exp\!\left(\tfrac12(30\alpha/\theta+\xi)m\right).
\qquad (B)
```

The two terms price rare labels and the joint marginals of all other labels. No root type or circuit depth occurs in the lemma.

## A global budget under the correct measure

At each local word, a nonzero term has data mean $p$ and after dividing by $p$ has mean-one density $f$. Normalize each fine table separately by its mean, which gives the same $f$ by disjointness. Put $`L=\log_2\max f`$. Nonnegativity gives $`p2^L\le1`$ and the sum of the means within each factor is at most one. Given **all** raw words sample one label independently per factor, with probabilities equal to these means. Give spare probability to a dummy of mean-one constant density and singleton blocks. This experiment is defined also on collisions and at zero local words. The actual expansion keeps only outcomes with no dummy. Counting all outcomes in a nonnegative cost upper bound is safe.

Write $`L_j`$ for each chosen log maximum and $`D=\sum_j L_j`$. For any raw word vector,

```math
\mathbb E_Y[2^D\mid\text{raw}]=\prod_j\mathbb E_Y[2^{L_j}\mid\text{raw}]\le2^B .
```

If $`D\gt T`$ pay for the exact marginal of the selected term product by point indicators. Its mean is one, so on $I$ the conditional expected contribution is at most $`2^m 2^{B-T}`$. No term has been subtracted or approximated. This single tail avoids paying a separate multiple of $m$ for each factor.

For a mean-one density $f$ on $b$ signs, let $`\beta_x=\mathbb E[f z_x]`$. Write $`Z=\sum_x\mathrm{sgn}(\beta_x) z_x`$ with any fixed orientation for zero bias. For $`s\gt0`$ Jensen under the tilted law gives

```math
\exp\!\left(s\sum_x|\beta_x|\right)
\le\mathbb E[f e^{sZ}]
\le(\max f)(\cosh s)^b\le (\max f)e^{bs^2/2}.
```

Optimization gives $`\sum_x|\beta_x|\le\sqrt{2b\ln\max f}`$, including the constant case by continuity. Let $`b_x=\log_2(1+|\beta_x|)\in[0,1]`$, the log maximum of the one-bit marginal. By Cauchy–Schwarz on disjoint data scopes, for **every** subset $J$ of factors,

```math
\sum_{j\in J}\sum_{x\ \mathrm{in}\ j}b_x
\le\sqrt{(2N/\ln 2)\sum_{j\in J}L_j}.
\qquad (C)
```

Within a chosen term this marginal is also the marginal of its corresponding fine table since all other fine tables have mean one.

## Hits with and without local information

Let $`u_{ej}`$ be the number of raw bits of role $e$ in coarse factor $j$. A hit there is heavy if $`u_{ej}\gt\theta r`$ and light otherwise. Write $H$ for the number of heavy hits. For each role there are at most $`1/\theta`$ possible heavy factors since their bits are disjoint. On the injection law, given the preceding addresses the next heavy probability is at most $`2\alpha/\theta`$. Therefore

```math
\mathbb E[2^{4H}\mid I]\le (1+30\alpha/\theta)^m .
```

For selected labels let $X$ sum $`b_x`$ over light hits. In each chosen fine block count every light hit after the first light hit as a repeat. Write $C$ for their total. A fine table hit by exactly one light role and no others costs $`2^{b_x}`$, and a table with no hits costs one. In any other case with $d$ heavy and $\ell$ light hits, use point indicators. The cost is $`2^{d+\ell}`$, and $`d+\ell\le 2d+2\max(0,\ell-1)`$ in those cases. Thus the low-density contribution to expected charge is at most

```math
\mathbb E[1_{D\le T}\,2^{2H+X+2C}\mid I].
```

These upper bounds use the same raw words for all factors. Products in the original circuit can have unrelated partitions.

## Relax the cutoff before using independence

Independently retain each coarse factor with probability $`\theta/4`$, giving $J$. A role is free if $J$ contains at most $`2\theta r`$ of its raw bits. Recompute $`X_J,C_J`$ using just the light hits in retained factors from free roles, in role order. Conditional on retaining the factor of a light hit, its expected additional exposure is at most $`\theta r/4`$. Markov's inequality implies that the role is free with probability at least $`3/4`$. For each repeated light hit use as its anchor the first such hit in its fine block. Conditional on retaining the common coarse factor, **both** roles are free with probability at least half by the union bound. Every surviving pair gives a distinct repeat in the new list since its later endpoint is distinct. One anchor may serve many pairs.

With raw words and all labels fixed, put $`Z'=X+2C`$ and $`Z'_J=X_J+2C_J`$. We have $`Z'\le(8/\theta)\mathbb E_J Z'_J`$. With $`D_J=\sum_{j\in J}L_j`$, Jensen, $`D_J\le D`$ and nonnegativity give

```math
\begin{aligned}
\mathbb E[1_{D\le T}\,2^{2Z'}\mid I]
&\le\mathbb E[1_{D\le T}\,2^{(16/\theta)Z'_J}\mid I]\\[0pt]
&\le2\mathbb E[1_{D_J\le T}\,2^{(16/\theta)Z'_J}].
\end{aligned}
\qquad (E)
```

The last law permits collisions, counting repeated draws even of the same location. The original event $`D\le T`$ might disclose unretained labels and their raw bits. We **majorize the indicator** by the retained-only one. We never sample conditional on the original cutoff.

Fix $J$ in the last expectation. Reveal just its raw bits, then draw just its labels. All unretained labels sum out. This determines the retained density budget, partitions and bias vectors, as well as the free roles and their light criteria. If $`D_J\gt T`$ the integrand vanishes. Otherwise the remaining raw bits are independent fair bits. In particular free addresses are independent with point probabilities at most $\rho$. Expose them in role order. The increment $V$ of $`Z'_J`$ lies in $`[0,3]`$. Its conditional mean given the history is at most

```math
\rho\left(\sqrt{2TN/\ln 2}+2mw\right).
```

This uses (C) for the bias and the union of at most $m$ earlier hit fine blocks, each of width at most $w$, for the repeat. The chord $`2^{(16/\theta)V}\le1+2^{48/\theta}V`$ gives a conditional moment at most $`1+\xi`$. Iterate over at most $m$ draws to bound (E) by $`2e^{\xi m}`$. Cauchy–Schwarz with the heavy moment proves (B). In particular the repeated-hit events need no mutual independence.

This proof uses the earlier [two-role survival argument](../bt-nested/direct.md#keep-both-ends-of-a-repeat). The global label budget and relaxation in (E) let us apply it to an entire second decomposition at once. There is no selector-dependent list of exceptional factors to expose.
