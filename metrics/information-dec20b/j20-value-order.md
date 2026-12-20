# Asking the same two questions in reverse order can lower the wire rate

**VALUE · j20-value-order · 20 December 2026 · starting `f0609592d`.** For two binary experiments with strictly positive rows, at the same worst transcript TV tolerance $`49/200`$, the optimal rates satisfy

```math
0\lt R_{\rm fixed}=R_{B\to A}\lt 1/4000
\lt1/800\lt R_{A\to B}. \qquad (1)
```

Both adaptive orders permit any choice of second position based on the first answer. The cheaper order has exactly the price of answering just $B$ over an interval of tolerances, including this one.

## Experiment

Use [the two-word criterion (2)–(4)](j20-value-compose.md) at `f0609592d`. Alice sees two arbitrary binary input words of length $n$. Bob alone has independent side observations given the inputs. Alice sends one fixed-length advance message for both words. Both parties have unlimited shared and private coins. Bob prepares **both** binary answer words before any questions. Read one position per word in the indicated order. The analyst can use only the first answer and independent coins to choose the second position. Fixed tests preselect both positions. The analyst sees no observations. Compare the whole transcript with the same procedure applied to independent ideal answer draws. Use limsup TV at most $e$ after averaging coins and observations, worst over both input words and procedures. Deterministic procedures suffice by convexity. Rates are bits per $n$, with vanishing additive slack.

Use these probabilities of answer one given the indicated bit.

| Input | Experiment $A$ | Experiment $B$ |
|---|---|---|
| 0 | $`3/8`$ | $`1/8`$ |
| 1 | $`5/8`$ | $`5/8`$ |

For (1) the observations on both sides are binary, independently correct with probability $`1/2+\gamma`$, where $`\gamma=1/1024`$. The two protocols being optimized need not be related. [Gutoski v4, Section 3.3](https://arxiv.org/pdf/1008.4636v4#page=13) treats distinguishability for given strategies. A difference in error for one prescribed pair of word laws would leave open whether a new encoder removes the price difference.

**Transpose check.** On the underlying ternary rows in [`f0609592d`](j20-value-compose.md#distinct-positive-experiments) the symmetric center from [`83fcc7d27`](../information-dec20/i20-value-adaptive.md) has adaptive error $`5/9`$ in both directions by enumeration, despite fixed error $`1/2`$. We use the binary rows above instead. Even the independent center with fair $A$ and $`B\sim\mathrm{Bernoulli}(3/8)`$ has different adaptive radii here, $`9/32`$ for $`A\to B`$ and $`1/4`$ for $`B\to A`$.

## Reading the skewed experiment first

For **any** two finite observation channels in the model and

```math
7/32\le e\le 1/4,
```

write $`p=1/8+e`$ and $`q=5/8-e`$. Let $`Q_e`$ be the binary report with probabilities $`p,q`$ of one on the two input bits. Let $`L_B(Q_e)`$ be the rate for simulating the entire independent word of these rows on side $B$ alone, with vanishing worst-input TV. By [the sufficient-seed formula (1)](../information-dec20/i20-coins-conversion.md) at `e42652db9`,

```math
L_B(Q_e)=\max_\pi\min_P I_\pi(X;F\mid Y),
```

where $X,Y$ are the input and observation of $B$, and $P$ draws a binary response map $F$ from $X$, independent of $Y$ given $X$, so that $`F(Y)`$ has the rows $`Q_e`$.

**Claim.** For the displayed interval,

```math
R_{\rm fixed}(e)=R_{B\to A}(e)=L_B(Q_e). \qquad (2)
```

For the lower bound fix any prior on $B$ and one on $A$. By the two-word criterion even fixed tests require the mixed $B$ marginal to meet the row tolerances. Incorporate the shared branch choice into a randomized one-site map channel on $B$, then keep only the map. Its conditional information is at most the mean $B$ cost, hence at most the maximum branch sum. Its probabilities $`u,v`$ of answer one obey

```math
0\le u\le p\le q\le v\le1 .
```

If $`v\gt u`$, apply an output channel sending probability $t$ to $`p+\lambda(t-u)`$ with $`\lambda=(q-p)/(v-u)`$. Its values at zero and one are in the unit interval since $`0\le\lambda\le1`$, $`u\le p`$ and $`q\le v`$. If $`v=u`$, use a constant draw. This postprocessing can be sampled on the entire map before seeing $Y$. It preserves the information bound and gives $`Q_e`$ exactly. Maximizing over the prior proves the lower bound.

For achievability simulate $`Q_e`$ on $B$ and use independent fair bits on $A$. In an ideal transcript let $t$ denote the probability of a particular first answer on $B$. Under $`Q_e`$ it becomes $`t+e`$ or $`t-e`$. Each ideal second probability conditional on that first answer lies in $`[3/8,5/8]`$, even when the second position depends on it. Since $`t\le7/8`$, we have $`e\ge t/4`$, so

```math
(t-e)/2\le 3t/8\le 5t/8\le(t+e)/2.
```

Consequently the two signed differences within this first-answer row have the **same sign**. Summing absolute differences charges exactly the $B$ marginal error $e$ on the transcript. The simulation slack vanishes by contraction. This proves (2).

For $`e=49/200`$ set $`s=1/4-e=1/200`$. Ignoring observations and drawing constant maps with the required probabilities bounds the cost by the maximum row divergence in bits to the common Bernoulli reference of parameter $`3/8`$. Using $`\ln u\le u-1`$ and $`1/\ln 2\lt2`$ gives

```math
R_{B\to A}\le \frac{2s^2}{(3/8)(5/8)}=\frac{2}{9375}\lt1/4000 . \qquad (3)
```

## Reading the symmetric experiment first

Use a uniform hidden bit $W$. In one group put input $W$ at the chosen $A$ position and inputs $W$ and $`1-W`$ at two ordered $B$ positions. Ask for the $A$ answer $a$, then use $a$ as a zero-based index into the two $B$ positions. The selected state is $`a\oplus W`$. Guess $W$ by $`a\oplus b`$, where $b$ is the second answer. The analyst knows the positions only. In the ideal transcript for either class the guess is correct with probability

```math
(5/8)(7/8)+(3/8)(5/8)=25/32 .
```

A correct first answer points to the more reliable zero input of $B$. The advantage over chance is $`9/32`$.

Pack $`N=\lfloor n/2\rfloor`$ disjoint groups with independent fair classes and fill leftovers by constants. Let $`O_i`$ be the two hypothetical answers for the analyst testing group $i$ alone. Under independently coupled class and transcript marginals the guess succeeds with probability exactly one half. For worst protocol error $`e_n`$, Pinsker in bits with coefficient weakened to two and class independence give

```math
2N[9/32-e_n]_+^2\le\sum_i I(W_i;O_i)
\le I(W^N;S,\mathbf Y,M)\le b_n+16n\gamma^2 . \qquad (4)
```

Here $S$ includes all independent tapes, $`\mathbf Y`$ both observation words and $M$ the $`b_n`$-bit message. Each observation row has divergence at most $`8\gamma^2`$ bits to a fair bit by the same bound as (3). Compare with the product fair reference on all sites using conditional independence. This charges the observations even when the two inputs are dependent. Neither word nor any auxiliary was assumed independent of the other in the actual protocol.

For fixed tests a simpler packing uses $n$ independent fair $B$ input bits with constant $A$ inputs. Guess the input by the $B$ answer. The ideal success probability is $`(7/8+5/8)/2=3/4`$. Hence the same argument applies with $`N=n`$ and advantage $`1/4`$. Taking limits gives

```math
\begin{aligned}
R_{\rm fixed}&\ge2s^2-16\gamma^2=1423/40960000\gt0,\\[0pt]
R_{A\to B}&\ge(9/32-e)^2-16\gamma^2=53199/40960000\gt1/800 .
\end{aligned}
```

Together with (2) and (3) this proves (1) after all redesigns. With constant observations the same tests give exact zero-rate tolerances $`1/4`$ and $`9/32`$ by the independent center above. For deterministic targets there is equality for both orders because each ideal path is fixed by the input.

## Verification

[Python](j20-value-order.py) checks 162 older ternary paths, 3,485 rational path and endpoint tests for (2), the two classes and the strict margins. [Lean](j20-value-order.lean) checks the endpoint channel, row sign bound, parity arithmetic and gap implications with project Mathlib at trust zero and warnings as errors. All four declarations use only `propext`, `Classical.choice` and `Quot.sound`. The coding reduction and information inequalities are by hand. The argument uses the previous two-word and whole-report price formulas. No independent verification or priority claim is made here. The exact expensive rate and orders outside the stated interval are not characterized.
