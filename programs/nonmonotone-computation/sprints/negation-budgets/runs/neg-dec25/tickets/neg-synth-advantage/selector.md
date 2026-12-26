# Internalizing a list while preserving the guard after coin fixing

In the [one-NOT model](calibration.md), a draw has a positive guard $`g_i`$ and a positive continuation $`H_i(x,z)`$ in the data and one formal bit $z$. Its answer is $`y_i(x)=H_i(x,\neg g_i(x))`$. A draw with no NOT can take guard zero. For an internal circuit the **residual guard** is the input of its single NOT as a Boolean function of all data bits after **any** fixing of all coins. This includes coin words on which the output ignores the NOT.

**Conversion.** For an equally weighted list of $J$ draws giving signed advantage $`\gamma\gt0`$, put $`h=\lceil\log_2(512J)\rceil`$. Choose an even pool size $`m\ge8h`$. There is a circuit using just one NOT in total with each residual guard constant or equal to one of the given guards. Its signed advantage is at least

```math
2^{-21}\gamma\min(1,\sqrt m/h). \qquad (14)
```

It uses $`m+O(\log(2J/\gamma))`$ independent fair inputs and linear size in the list gate count plus $`O(m^2+J\log(2J/\gamma))`$. In particular a pool of order $`\log^2(2J)`$ preserves a constant fraction. For external mean size $s$ take a [sample](calibration.md#external-mean-to-exact) of $`J=O((N+1)/\gamma^2)`$ draws retaining half the advantage with total size $O(J(s+1))$. The guard promise must hold on each draw used. No constant-factor loss is needed in the separate [calibration at (1)](calibration.md), where the shape of the guard may change completely.

## A window of positive events

Use a pool of $m$ independent fair bits. Write $w$ for its weight and $M=m/2$. The useful window is

```math
M-l\le w\le M,\qquad
l=\left\lfloor\min(m/(8h),\sqrt m/8)\right\rfloor .
```

Its probability $P$ satisfies $`P\ge\min(1,\sqrt m/h)/40`$. Indeed Chebyshev puts at least $3/4$ of the mass within $`\sqrt m`$ of the center. The largest point mass, at $M$, is thus at least $`1/(4\sqrt m)`$. Moving down at most $l$ positions keeps at least a $`1-4l^2/m\ge15/16`$ fraction of it, by multiplying the ratios $(M-j)/(M+j+1)$ for $`0\le j\lt l`$. There are $l+1$ terms.

Take the smallest $k$ with

```math
a(M)=\binom M k/\binom m k\le1/(512J),\qquad
a(w)=\binom w k/\binom m k .
```

Here $`1\le k\le h`$ by the product formula. The last step in choosing $k$ multiplies the ratio by $`(M-k+1)/(m-k+1)\gt1/4`$. Throughout the window $`a(w)\ge3a(M)/4`$, since a uniform $k$-subset of $M$ positions meets the deleted positions with probability at most $`kl/M\le1/4`$. Write $p$ for the probability of landing in the window with all bits of any **fixed** $k$-subset high. By symmetry

```math
3P/(8192J)\lt p=\mathbb E[{\bf1}_{\rm window}a(w)]\le P/(512J).
```

Initially choose $2J$ independent uniform $k$-subsets of the pool positions. For fixed choices, call an index active if its AND is high. Each index is active in the window with probability $p$. For any two distinct indices, the expected probability of joint activation in the window is

```math
\mathbb E[{\bf1}_{\rm window}a(w)^2]\le p/(512J),
```

by conditioning on the pool word before drawing the two subsets. Hence fix choices with the sum over ordered pairs at most $Jp/128$. Discard indices whose sum against the other indices exceeds $p/2$. At most $J/64$ are discarded. Keep any $J$ and assign them to the list. Each probability $`p_i`$ of sole activation of index $i$ **in the window** now satisfies $`p/2\le p_i\le p`$. This follows by the union bound. The probabilities are used to choose constants nonuniformly.

## One shared switch

Let $`A_i`$ be the AND of the chosen subset and the test $`[w\ge M-l]`$. Let $`D=[w\gt M]\lor[\sum A_i\ge2]`$ and $`\rho=\Pr[D=1]`$. Choose the smallest nonnegative integer $b$ with $`2^{-b}\le pJ\gamma/64`$. Use one common fresh $b$-bit word for positive comparisons $`T_i`$ of probabilities

```math
q_i=2^{-b}\left\lfloor 2^b p/(2p_i)\right\rfloor
```

by accepting an upper interval of words. Use

```math
g=D\lor\bigvee_i(A_i\land g_i),\qquad
W=D\lor\bigvee_i(A_i\land T_i\land H_i(x,\neg g)).
```

Overflow or a collision in the window forces both bits high. Below the window or on no activation inside it both are low. Sole activation in the window leaves $`g_i`$ and the thinned answer. This uses just one inverted wire. Two prefix flags for at least one and at least two implement the collision test in linear size. A counting table for the window, subset ANDs and comparisons cost $`O(m^2+J(h+b))`$ gates. From the bound on $pJ$ we have $`b=O(\log(2J/\gamma))`$.

The probability of $W$ is within $`2^{-b}`$ of

```math
R(x)=\rho+(p/2)\sum_i y_i(x).
```

This uses $`\sum p_i\le1`$ even though the $`T_i`$ are correlated. The center $`R_0=\rho+pJ/4`$ belongs to $[0,1]$ since $`\rho+\sum p_i\le1`$. The ideal probability $R$ is on the correct side of $`R_0`$ by at least $`pJ\gamma/4`$. AND $W$ with a fresh fair bit. OR the result with a positive comparison on another independent $b$-bit word whose probability is $`t=(1/2-R_0/2)/(1-R_0/2)`$ rounded down to the same grid. The ideal map $`R\mapsto t+(1-t)R/2`$ takes $`R_0`$ to $1/2$ with slope at least $1/4$. Rounding both stages changes the probability by at most $`2\cdot2^{-b}`$. Thus the signed advantage is at least

```math
pJ\gamma/8-4\cdot2^{-b}\ge pJ\gamma/16\gt3P\gamma/131072 .
```

This proves (14), with $m+2b+1$ fair inputs and all control logic charged.

## Decision for middle layers

The [universal middle assertion](middle.md) is therefore also equivalent to the following. For some $`a\gt1`$, fixed $`k\ge0`$, and some fixed positive coefficient of $`\log_2 N/N`$, every member of $`V_{a,k}`$ at all large lengths has a polynomial-size internal one-NOT solution using $`O(\log^2 N)`$ fair bits with each residual guard a constant or **a single data bit**. One may replace that last requirement by decision-tree depth at most $`(1-\delta)N`$ for any fixed $`0\lt\delta\lt1`$.

For necessity apply (14) to the [sliding votes](https://github.com/amcnamara/research-complexity/blob/7fec979b68a6567eeaf8709ab3add8646a9ea0b2/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-092058-literals.md#from-bands-to-votes) with any sufficiently large fixed band coefficient, absorbing the constant loss. This works at every fixed requested advantage coefficient with a separate polynomial for each. For sufficiency freeze all coins, then apply [the routed reduction](routing.md). This direction can use any number of fair inputs within the gate model.

This coin cost differs from the logarithmic one in [the mean-guard test](middle.md#from-common-bands-to-one-law). A mean depending only on weight can be implemented using many different weight thresholds as residual guards. The single-bit restriction concerns every individual fixing.
