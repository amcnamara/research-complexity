# A report with a hidden set of possible padding positions

**Candidate lemma for the [chain obligation](../../../../../../OBLIGATIONS.md).** A reader gets a subset of $`[n]`$ and one of at most $`2^q`$ reports. The report can depend arbitrarily on the set $D$ of possible padding positions. The reader's subset will contain one distinguished point outside $D$ and independent fair padding within $D$. We bound the number of outside points where the report can substantially change the mean answer. The estimate is uniform over all decoder designs.

## A bound for finite choices

For at most $`2^s`$ choices, each giving a sum of $N$ independent terms in $`[-c,c]`$, the expectation of the largest **centered** sum is at most

```math
c\sqrt{2Ns\ln 2}.
\qquad (1)
```

Different choices may use the same randomness. For one term, the second derivative of the log moment generating function is a variance under exponential tilting and is at most $`c^2`$. Integrating twice, the log moment generating function of the centered sum at $`h\gt0`$ is at most $`Nh^2c^2/2`$. Sum the exponential moments over choices and apply Jensen to get $`s(\ln 2)/h+Nhc^2/2`$. Minimize in $h$, or take the limit at a zero parameter.

## The outside effects

Fix an arbitrary nonempty family $`\mathcal L`$ of at most $`2^q`$ functions $`d:2^{[n]}\to\{-1,1\}`$. First let $D$ include each point independently with probability $1/2$. For a fixed $D$ let $T$ be a uniform subset of $D$. Put

```math
\begin{aligned}
b_d(D)&=\mathbb E_T d(T),\\[0pt]
\delta_{d,i}(D)&=\mathbb E_T\big[d(T\cup\{i\})-d(T\setminus\{i\})\big],\\[0pt]
L(D)&=\max_{d\in\mathcal L}\sum_{i\notin D}\delta_{d,i}(D)^2 .
\end{aligned}
```

Then

```math
\mathbb E_D L(D)\le 4+16\sqrt{2nq\ln 2}.
\qquad (2)
```

**Inside.** For $`i\in D`$ the effect is twice the correlation of $`d(T)`$ with the sign $`2[i\in T]-1`$. These signs are orthonormal. Thus $`\sum_{i\in D}\delta_{d,i}(D)^2\le4`$ for every fixed $D,d$. This holds even if $d$ is selected after seeing $D$.

**Switching sides.** Write $`\varepsilon_i=1-2[i\in D]`$. With $`d_*=d_*(D)`$ maximizing the outside sum, the inside bound gives

```math
L(D)\le4+\sum_i\varepsilon_i\delta_{d_*,i}(D)^2 .
\qquad (3)
```

Draw independent fair subsets $B,C$ of the **whole** universe, independently of $D$. Write $`\partial_i d(W)=d(W\cup\{i\})-d(W\setminus\{i\})`$ and

```math
F_{d,i}=\partial_i d(D\cap B)\,\partial_i d(D\cap C).
```

For fixed $D,d$ this product has expectation $`\delta_{d,i}(D)^2`$. It is unchanged by either inclusion bit of $i$ in $B,C$. Hence with $`R=B\cup C`$,

```math
\sum_i\varepsilon_i\delta_{d_*,i}(D)^2
=4\,\mathbb E_{B,C}\sum_{i\notin R}\varepsilon_i F_{d_*,i}.
\qquad (4)
```

The factor four pays for requiring both samples to omit the point. The maximizing choice in (3) was made **before** these samples.

Now increase the right side by putting the maximum over $d$ inside the expectation. Condition on $`B,C,D\cap R`$. For each fixed $d$ the coefficients $`F_{d,i}`$ are determined and bounded by four. Outside $R$ the signs $`\varepsilon_i`$ are still independent fair signs. By (1) with $`c=4`$ and at most $n$ terms, the expected maximum of the sums is at most $`4\sqrt{2nq\ln2}`$. Equations (3) and (4) prove (2). In particular we never treat the signs as independent of an already selected report.

## A random row

Take integers $`a\ge1`$ and

```math
m=2^a,\qquad t=am,\qquad n=4tm,\qquad q\le t/256.
```

Condition $D$ on $`|D|\le3n/4`$ and take a uniform ordered sample $`J_1,\ldots,J_m`$ without replacement from the complement. Let $`V_1,\ldots,V_m`$ be independent fair signs independent of the sample and $D$. Then, uniformly over the decoder family,

```math
\mathbb E\max_{d\in\mathcal L}\frac1m\sum_{j=1}^m
 V_j\,\mathbb E_T d(T\cup\{J_j\})
\le \frac3{32}+o(1)\qquad (a\to\infty).
\qquad (5)
```

In fact conditioning on the size event increases the bound in (2) by at most a factor of three by Markov on $`|D|`$. Thus

```math
\Pr[L(D)\gt n m^{-1/4}]
\le \frac{12+48\sqrt{2nq\ln2}}{n m^{-1/4}}=O(m^{-1/4}).
```

At any other $D$, for each $d$ the fraction of outside points where $`|\delta_{d,i}(D)|\gt1/32`$ is at most $`4096m^{-1/4}`$. For any prescribed $r$ row positions, the chance that all $r$ are exceptional for this same $d$ is at most this fraction to power $r$, by sampling without replacement. For $`a\ge5`$ and sufficiently large, the probability that **some** report has at least $`m/32`$ exceptional positions is at most

```math
2^{q+m}(4096m^{-1/4})^{m/32}
\le 2^{m(11/8-a/256)}=o(1).
\qquad (6)
```

This union bound precedes any choice based on the table. Except on the two events just bounded, for every report the average absolute effect on the row is at most $`1/32+2/32`$. The padding average at each outside point is $`b_d(D)+\delta_{d,i}(D)`$. The contribution of the common term is bounded in absolute value, even after maximization, by $`|\sum_j V_j|/m`$, of expectation at most $`1/\sqrt m`$. On the exceptional events correlation is at most one. This proves (5).
