# Exposure with a hidden balanced partition

**Lower bound confirmed.** In the [pinned argument](https://github.com/amcnamara/research-complexity/blob/d27f426d35af5163930612aee2e0b325535e9bec/metrics/information-dec20b/j20-supervisor-report-check.md#exposure-forced-by-one-partition), a code of logical rows forces information about the physical input. Here a direct bound on the prior probability of success for each transcript gives the same conclusion without selecting a code. All information in this note is in nats.

## Physical experiment

Use the assigned ranges $`d=10q`$, $`1\le q\le n/40960`$, $`0\lt\varepsilon\le 1/20`$, $`3\le T\le n`$. Put $`u=\lfloor n/d\rfloor`$, $`b=qu`$ and $`a=20\varepsilon/(9b)`$. In each of $b$ nine-site blocks use four heavy sites and five light sites. As in the [earlier list proof](https://github.com/amcnamara/research-complexity/blob/d27f426d35af5163930612aee2e0b325535e9bec/metrics/information-dec20b/j20-supervisor-query-check.md#information-in-the-report), take damping $`3/2`$ and mass-efficiency pairs

```math
 (p_H,\eta_H)=(27a/22,1/2),\qquad
 (p_L,\eta_L)=(9a/11,3/4).
```

Each block has mass $9a$ and both products equal $`27a/44`$. Split the remaining $`1-20\varepsilon`$ equally among $`n-9b\ge b`$ fillers of efficiency one half. Since $`b\asymp n`$, all masses meet the cap eventually, including at zero filler mass.

For a duration $t$ let $`h=ta=O(1)`$. The two Bernoulli means lie in $`[ch,\min(Ch,1/2)]`$ and differ by $`O(h^2)`$. To see this directly, put $`z=4(\arcsin\sqrt p)^2=4p+O(p^2)`$. For large $n$ the slow and fast decay rates $`r,R`$ are positive with $`r\asymp p`$, $`R=\gamma-r`$. The solution $`Z(s)=(Re^{-rs}-re^{-Rs})/(R-r)`$ decreases from one and is at least $`e^{-rs}`$, bounded below on this shot for either varying type. Integrating the equation gives

```math
 1-Z(t)=z\int_0^t \frac{1-e^{-\gamma(t-s)}}{\gamma}\,Z(s)\,ds .
```

The kernel integrates to order $t$ for $`t\ge1`$. Replacing $Z$ by one costs $`O(h^2)`$ in this formula. The leading terms in $`\eta(1-Z)/2`$ coincide. This covers singletons at both duration extremes.

## What both counts reveal

Let $S$ be independent uniform physical heavy sets. Fix all independent tapes, including public and decoder coins, and truncate at a finite number of shots, padding after stopping. Let $Y$ denote the resulting transcript. For any fixed physical source and history compare replacing one block by any other admissible pattern. Give away the two filler counts separately as extra observations. Their laws agree. In a pool of $k$ varying sites a single changed bit of mean difference $`\Delta`$ costs at most $`C\Delta^2/(kh)`$ in chi-square divergence when $`k\ge1`$.

Indeed among the other bits at least $`(k-1)/2`$ have one common mean $v$. Keep these and the changed bit together, revealing all other bits. Write $m$ for the retained size, so $`m\ge k/2`$. The reference count law dominates an absolute constant times $`\mathrm{Bin}(m,v)`$ pointwise by comparing the changed bit to a bit of mean $v$ on each outcome. The probability difference at count $l$ divided by this binomial mass is

```math
 \Delta\left(\frac{l}{mv}-\frac{m-l}{m(1-v)}\right).
```

Its binomial mean square is $`\Delta^2/(mv(1-v))`$. Forgetting extra observations only reduces divergence. This argument uses the two types and works also for $`m=1`$.

Telescope at most nine such changes. All intermediate count laws are bounded above by a constant times the final law, by the pointwise comparison on at most nine bits. Cauchy–Schwarz thus bounds the full replacement KL by $`Ch^3/k`$. At most $k$ blocks touch this pool. An empty varying pool costs zero. The two counts are independent conditional on the design and source, so the sum of KL costs over replacements (one new pattern per block) is $`O(h^3)`$ per shot.

For each block, upper bound the information conditional on all other blocks by the mean KL from the true to an independently replaced block, by convexity in the reference law. Their conditional informations sum to at least $`I(S;Y)`$ by block independence and the entropy chain rule. Crucially, all KL chain rules integrate over the **same true histories**, so even adaptive designs obey

```math
 I(S;Y)\le C a^3\,\mathbb E\sum t^3
 \le C a^3 T^2\,\mathbb E\sum t .
```

This holds for each tape. After averaging, the last expectation is at most the worst expected duration $B$.

## Side information and the probability of success

Draw one independent uniform four-subset $`H_j`$ of nine positions per group of $u$ blocks. Independently draw a uniform permutation for **each block** and denote the tuple by $W$. Apply the block permutation to the group's four-subset. Even for fixed logical choices, each physical four-subset has exactly $`4!5!`$ preimages and the permutations are independent, giving exactly the prior used above. Conditioning on $W$ first would generally destroy the product prior.

Make nine logical cells per group, collecting one site per block per position, and $q$ filler cells. Pad all to size $u$ and assign the $`n-10qu`$ surplus fillers one each in a fixed order. The partition is a function of $W$ independent of the protocol and shot randomness given the physical input. For fixed $W$ the maximum union discrepancy between two logical inputs is

```math
 u(p_H-p_L)\sum_{j=1}^q |H_j\setminus H'_j|
 =\frac{10\varepsilon}{11q}\sum_{j=1}^q |H_j\setminus H'_j| .
```

Fix any transcript and $W$. The same joint answers apply to all logical inputs, even if the decoder is given $W$. Two successful inputs have discrepancy at most $`2\varepsilon`$ by the triangle inequality. If there is any successful input, use it as a center. Under a fresh independent logical draw each summand has mean $`20/9`$ and lies in $`[0,4]`$. To succeed the average must be at most $`11/5`$. The margin $`1/45`$ gives a Hoeffding upper bound $`e^{-q/16200}`$. Also couple two uniform draws by choosing the second four-subset uniformly disjoint from the first within each group. Their discrepancy is $`40\varepsilon/11`$, so at most one succeeds. Thus for each transcript the prior mass of successful worlds, averaged over $W$, is at most $`\delta=\min(1/2,e^{-q/16200})`$.

To turn this into physical information, fix the tapes as above and let $`\omega=(H,W)`$. For each transcript $y$ of positive marginal probability $m$, put $`K(s)=\Pr(Y=y\mid S=s)`$. Acquisition blindness makes this the likelihood in every world mapping to $s$. For any $`t\ge0`$,

```math
 t\,\Pr(Y=y,\text{success})
 \le \sum_s\Pr(S=s) K(s)\log(K(s)/m) + m(e^t-1)\delta .
```

Indeed use $`Kz\le K\log(K/m)+m e^z-K`$ with $z$ equal to $t$ on success and zero otherwise, and average over the hidden world. [LateDisclosure.hidden](Hidden.lean) checks this finite implication including aggregation by the physical marginal. It adapts the log tangent in [SignedConversation.charge](https://github.com/amcnamara/research-complexity/blob/e3b7ac883702c802d1da681b3668b858632bc8fa/lean/TwoPosteriorMaximaOnTheSignedConversation.lean).

Sum over transcripts and average over tapes. Count truncation as failure when unfinished. For finite $B$ its probability tends to zero as the horizon grows, and the information upper bound holds uniformly. Consequently

```math
 C a^3 T^2 B\ \ge\ (2/3)t-(e^t-1)\delta .
```

Taking $`t=q/16200`$ gives a linear bound for large $q$. Taking $`t=\ln(4/3)`$ gives a positive uniform bound for the rest. Since $`a\asymp\varepsilon/n`$ this proves $`B=\Omega(n^3d/(T^2\varepsilon^3))`$, even with unlimited storage.

In the pinned table proof the same likelihood property gives $`I(S;Y)=I(W,J;Y)\ge I(J;Y\mid W)`$ for row index $J$. The conditional information is charged to the **unconditional** physical prior. The two disjoint rows cover small $q$ and the same strict margin suffices for the exponential code. No assumption that the decoder can infer every permutation is needed. Revealing the partition between measurement and encoding still allows the transcript proof. If the design can depend on the partition, a single likelihood $K(s)$ is no longer justified. This is the first missing step for a transfer to earlier acquisition.
