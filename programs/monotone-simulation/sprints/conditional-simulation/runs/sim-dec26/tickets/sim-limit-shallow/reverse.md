# Realizing steep matching guards in a pointwise law

The [tribes](tribes.md) and [alternation](alternation.md) controls analyze guard distributions. A further test is whether such behaviour is compatible with an actual law's pointwise margin. It is, under the corresponding positive band premise. Two extra matching positions suffice. This adapts [partner thresholds](../sim-limit-guards/sliding.md#proof-by-counting-partners) at `f2f7757e934c7be460b6883a14b0e3aac6ca46a2`.

Let $`N=\binom V2`$, $`k=\lceil V/2\rceil`$ and let $F$ denote native HC. Suppose at this length every interval of at most $`1\le D\le N`$ consecutive weights admits an exact positive answer of one polynomial size bound, under the [binary cost rules](pool.md#statement). At $D=1$ ordinary polynomial size suffices. Indeed a complemented input on weight $j$ is the positive test for at least $j$ ones among the other inputs. Compute both polarities of every gate by De Morgan duality after this substitution. The premise for growing $D$ is open.

## Two extra matching positions

Reserve ordered disjoint edges $e,f$ and use a monotone matching formula $T$ on $mt$ other slots disjoint from them. Its root is an OR of $m$ blocks of $t$ leaves, with AND at each block root. Use the guard

```math
g=x_e\land(x_f\lor T) .
```

Use the balanced schedules of [the depth-two test](tribes.md#what-the-raw-correction-pays-in-the-third-row) or [the deeper test](alternation.md#parameters-and-balance) with $`V=6mt`$. The two extra edges fit for large lengths. For an all-length family one can use the largest schedule index fitting $`6mt\le V`$, which tends to infinity. The estimates for the original embedding below only require the displayed subsequence.

Distribute $`x_e`$ over the OR, adjoining it at each block root and including the extra product $`x_e x_f`$. Thus the depth remains $d$, including $d=2$, and binary size is $`O(mt+m)`$. Both one-sided certificate complexities grow. At an input with $`x_e=1`$, $`x_f=0`$ and all other matching slots high, a true certificate must force a complete successful block. At least one leaf in every child of its AND root must be certified. At the input with only $e$ high, a false certificate must include a zero in each of the $m$ blocks. The disjoint matching positions turn both bounds into growing vertex widths as well. These are worst-case certificates on each side. There are also short certificates at other inputs.

## A law with precisely this negative part

Make a row for every edge $e$. Its columns list all $`L=\binom{V-2}2`$ disjoint partners $f$ once each. In each entry use an independent uniform ordered matching for the remaining $mt$ slots, sampled before the input. Put

```math
z^j_e=\left[\sum_{f\text{ in row }e}g_{e,f}\ge j\right],
\qquad 1\le j\le L,\qquad R=\binom{k-2}2 .
```

Every $`z^j`$ is a subgraph of the input. For $`j\le R`$ it retains every present $k$-clique. Indeed each of its edges $e$ already has $R$ partners $f$ inside that clique, regardless of the remaining matchings. Thus $`F(z^j)=F(x)`$ there.

Take the $NL$ bare negative votes $`1-g_{e,f}`$. For $`j\gt R`$ append the $N$ positive bits of $`z^j`$. For $`j\le R`$ append $N+D$ positive votes evaluated on $`z^j`$. At index $`0\le i\lt N+D`$ use an exact answer on $`[i-D+1,i]\cap[0,N]`$ clipped to zero below and one above by positive thresholds. There are exactly $`|z^j|+D F(x)`$ ones in this list. Since $`\sum_j|z^j|=\sum_{e,f}g_{e,f}`$, the complete vote has

```math
NL+RD F(x)\quad\text{ones among}\quad 2NL+RD\quad\text{entries}.
```

Sample a table, then a uniform entry. This gives full-cube signed advantage $`RD/(2NL+RD)=\Theta(D/N)`$ since $`R/L\to1/4`$. The mass of negative draws is at least a third. Conditional on such a draw all $mt+2$ slots have the uniform ordered matching law. The chosen draws pay for all used gates. Even evaluating all rows for one $j$ uses only $`O(NL(mt+m)+NL^2)`$ binary gates, plus one positive band circuit and clipping. A negative draw uses only its guard and a single NOT. There is no shared random input to a final circuit.

## What persists in the old embedding?

Take $`V=3v=6mt`$, $`n=\binom v2`$ and $`|w-n/2|\le v`$. Write $p$ for the actual full density, $`p_*=7/18`$ and $`Q(p)`$ for the product probability of a block. Under independent colours a slot in $T$ that is relevant there stays relevant for $g$ exactly when the first marker can be one and the second can be zero. This contributes a factor $`(4/9)(2/3)`$. The relative estimates for fixed numbers of blocks in [equation (1)](tribes.md#what-is-left-on-the-residual-cube) and [equation (14)](alternation.md#residual-dependence) still hold with two additional positions. Thus the expected contribution from the slots of $T$ is asymptotic to that factor times its former mean. The markers themselves contribute at most two.

The increment from adding a particular missing data edge includes its contribution when it lands inside $T$ and the two markers have values one and zero. By the same fixed-block argument this portion is

```math
\big(p_*(1-p_*)e^{-\ln 2}+o(1)\big)\frac{mQ'(p_*)}{N}
=\Theta\left(\frac{(\log V)^{d-1}}{N}\right).
```

All other contributions are nonnegative. For the upper bound count the successful distributed products in place of their OR, adding the positive excess over one as in [equation (4)](tribes.md#an-exact-positive-correction). Each product has its own uniform marginal matching even though $e$ is shared. Compensate separately for collisions in independent samples of $t+1$ and two edges. With $`\rho_j=(V)_{2j}/(2N)^j`$ the corrected mean conditional on a negative draw is precisely

```math
\frac{mpQ(p)}{\rho_{t+1}}+\frac{p^2}{\rho_2}.
```

Both denominators tend to one. Its step is of the same order by (13) or the depth-two derivative. Binary cost and range remain polynomial. Hence the earlier sharp charge up to constants persists in a conditional pointwise law, with ordinary polynomial HC size sufficient as a premise when $D=1$. At logarithmic $D$ it obstructs growing widths for the original additive oscillation estimate even though the positive bands used in this reverse implication already exist by hypothesis.

This tests the representation as supplied. Reweighting or deleting a sublaw, using margins more precisely, choosing another restriction and arbitrary positive redesign are outside this obstruction.

[reverse.py](reverse.py) tests 1,942,560 guard entries, 6,780 witness edges and 2,400 vote counts at orders 12 through 16. It uses prescribed vertex sets and labels for the algebra. [The previous finite balance lemma](../sim-limit-guards/Sliding.lean) handles the summation once the inclusions and counts are given. The new construction, asymptotics and gate accounting are hand arguments.
