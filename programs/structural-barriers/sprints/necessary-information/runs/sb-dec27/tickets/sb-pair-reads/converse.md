# What the common report forces

Let $`0\lt\eta\le 1/20`$, $`L=\log_3(1/\eta)`$, $`\gamma=\eta\ln 2`$ and $`q=\lfloor m(1-H_2(1/3)+\eta)\rfloor`$, where binary entropy is in bits. Other entropies and divergences below are in nats. One adaptive read is a singleton or a parity of two distinct positions with an independent probability $3/4$ of being correct. Let $T$ be the maximum number of reads over paths. Local work and independent coins are free.

## The disjoint test

First allow only the first singleton and the parity in each fixed pair. Write $`a=x_1`$ and $`b=x_1\oplus x_2`$. The legal measurements are now singletons of $`(a,b)`$ and the late questions are $`a,a\oplus b`$. The bijection preserves pointwise error, noise, report, adaptivity and the worst path in both directions. Thus the [paired basis result](https://github.com/amcnamara/research-complexity/blob/e8f125d1d0c22786460b53284892b51e3cc63e44/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-basis/return.md) gives $`(14/9)L+O(1)`$ reads per bit. Its upper bound first estimates all parities and chooses a parity reconstruction. A parity mismatch guarantees one wrong answer for either orientation. Only the matching fraction near $5/9$ needs singleton tests, and the reader can use the same two concatenated indices without seeing that set.

Allowing the second singleton adds a third measurement to a two-dimensional block. The basis argument stops here. We will bound this larger disjoint model separately and allow arbitrary crossing edges in the main converse.

## Two uses of one error vector

Test a uniform word $X$. Sample all tapes $W$ independently of it, including reader coins coupled across possible indices with their correct marginals. Keep the read noise separate. Let $Z$ include the tapes and the complete terminal read transcript. One fixed binary report $`B=B(Z)`$ of at most $q$ bits including control gives a whole answer vector $`Y=Y(B,W)`$ by evaluating the reader at every index. The reader actually gets only the report, public coins and one late index. Write $`E=X\oplus Y`$ and $`d=|E|`$. Pointwise error at most $1/3$ before coins implies $`\mathbb E d\le m/3`$. Neither $Y$ nor any estimate available to the observer must be entirely correct.

At each leaf $z$ let $`P_z`$ be the true posterior of $X$. Tilt this posterior toward the answer vector by defining

```math
Q_z(x)=P_z(x)\frac{2^{-d(x,Y)}}{A_z}, \qquad A_z=\mathbb E_{P_z}2^{-d(X,Y)} .
```

Here $`d(x,y)`$ denotes Hamming distance. For fixed tapes sum over the at most $`2^q`$ possible centers, dropping the event selecting each. A uniform word contributes $`(3/4)^m`$ per center. Thus $`\mathbb E A_Z\le 2^q(3/4)^m`$. Jensen and the loss bound give

```math
\mathbb E D(P_Z\Vert Q_Z) =\mathbb E\ln A_Z+(\ln 2)\mathbb E d \le q\ln2+m\ln(3/4)+(m/3)\ln2 \le m\gamma . \qquad (1)
```

Also, for $`\nu=\mathrm{Bernoulli}(1/3)`$, the cross entropy of $E$ against $`\nu^{\otimes m}`$ is at most $`mH_2(1/3)\ln 2`$ and $`H(E)\ge H(X\mid B,W)\ge(m-q)\ln2`$. Consequently

```math
D(P_E\Vert\nu^{\otimes m})\le m\gamma . \qquad (2)
```

The first inequality charges uncertainty at the actual adaptive leaves. The second controls averages of local error events. We never posit independent errors for the real report.

## Evidence from an adaptive path

For a nonempty set $F$ of positions, flip them simultaneously. Let $`V_F`$ sum $+1$ for each correct and $-1$ for each incorrect reply whose noiseless value changes. The path likelihood ratio of the truth to the flipped word is $`3^{V_F}`$. Indeed all queries and the stopping rule on this path are fixed by the tapes and prefixes. Only the factors for the observed replies differ. The uniform prior therefore gives these odds also when the only two possibilities left are the word and its flip.

In particular conditional on $Z$ and this unordered pair of possibilities, write $`v=|V_F|`$. The less likely possibility has probability $`1/(1+3^v)`$. The conditional mean of $`V_F`$ is $`v-2v/(1+3^v)\ge v-1`$ since $v$ is a nonnegative integer and $`3^v\ge 1+2v`$. This controls the difference between signed and absolute scores without a bound on the individual stopping times beyond the path cap.

Whenever the two possibilities differ in loss by an integer $`h\ge1`$, let $p$ be the posterior mass of the worse one. The divergence from the conditional posterior to its tilt equals

```math
\ln(1-cp)-p\ln(1-c) \ \ge\ \frac18 p(1-p) \ \ge\ \frac1{32}3^{-v}, \qquad c=1-2^{-h}. \qquad (3)
```

The first difference after subtracting the quadratic vanishes at both endpoints and has second derivative $`-c^2/(1-cp)^2+1/4\le0`$. For the last inequality use $`p(1-p)=3^{-v}/(1+3^{-v})^2`$. Equal losses give zero divergence.

## A lower bound valid across blocks

Put an undirected edge at each distinct pair queried on the path. Let $`d_i`$ be the degree of position $i$ and $`V_i=V_{\{i\}}`$. Given a leaf and the truths outside an independent set $S$ of this graph, both conditional laws on $S$ are products. Each likelihood factor involves at most one remaining position and the tilt also factors. A single flip always changes the loss by one. The chain rule for divergence, discarding the nonnegative divergence of the complement and applying (3) on each remaining position, gives

```math
32D(P_z\Vert Q_z)\ \ge \mathbb E_{P_z}\sum_{i\in S}3^{-|V_i|}.
```

This holds separately for each $z$. Draw an independent random order there and retain every vertex preceding all its neighbors. These vertices form an independent set with inclusion probabilities $`1/(1+d_i)`$. The choice uses no further information about the truth. Averaging and using (1) gives

```math
\frac1m\mathbb E\sum_i\frac{3^{-|V_i|}}{1+d_i}\le32\gamma . \qquad (4)
```

Apply Jensen first to the exponential of $`-|V_i|\ln3-\ln(1+d_i)`$ over a uniform position and the experiment, then to the logarithm. Write $`\bar d=m^{-1}\mathbb E\sum_i d_i\le 2T/m`$. This gives a lower bound of $`L-\log_3(32\ln 2)-\log_3(1+\bar d)`$ on the average absolute score.

Let $N$ and $P$ count the singleton and pair reads respectively. One fresh reply has expected correctness sign $1/2$ conditional on the word and past. Sum up to the hard cap with zero after stopping. The signed scores count singleton replies once and pair replies twice. With the signed correction above,

```math
\frac Tm\ \ge\ \frac{\mathbb E(P+N/2)}m=\frac1m\mathbb E\sum_i V_i\ \ge\ L-\log_3(1+\bar d)-C,\qquad C=1+\log_3(32\ln2). \qquad (5)
```

If $`T/m\lt L`$ we may use $`\bar d\le2L`$, so the universal lower bound is $`L-\log_3(1+2L)-C`$. In particular attaining leading coefficient one requires $`\mathbb E N=o(mL)`$ on uniform inputs. With singletons alone (5) gives the [old coefficient two](https://github.com/amcnamara/research-complexity/blob/cd100aae043fd13d7907224606e8ec32d3579684/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-slack/proof.md).

## What stays expensive in fixed blocks

Restrict comparisons to a fixed partition into $`n=m/b`$ blocks of size $b$, allowing every singleton. The partition can also be set by independent public coins, by conditioning (2) on those coins and averaging. In that case the entropy argument above bounds the mean conditional divergence by the same budget. Adaptive interleaving of blocks is unrestricted.

Given $Z$ and all relative bits within the blocks (each bit XOR the first of its block), each block has just a common orientation left. The likelihood and tilt both factor across these orientations. For a block $F$ its orientation flip affects only singleton queries there. It changes the loss unless exactly half of its answers are wrong. This event of a tie is determined by the relative bits and $Y$. Under the product law of (2) its probability is

```math
\beta_b=\begin{cases}0 & b\text{ odd},\\[0pt]
\binom{b}{b/2}(2/9)^{b/2} & b\text{ even}.\end{cases}
```

By the chain rule or subadditivity, the sum of the block marginal divergences in (2) is at most $`m\gamma`$. Pinsker and averaging give a mean nontie probability $`a\ge1-\beta_b-\sqrt{b\gamma/2}`$. Applying (3) to the orientations after discarding divergence on the relative bits gives

```math
\frac1n\mathbb E\sum_F {\bf1}_{\mathrm{nontie}(F)}3^{-|V_F|}\le32b\gamma .
```

For small enough slack $`a\gt0`$. Jensen conditional on a uniform block being a nontie, and the signed correction on all blocks, yield

```math
\frac{\mathbb E N}{2n}=\frac1n\mathbb E\sum_F V_F\ge a\log_3\!\left(\frac{a}{32b\gamma}\right)-1\ge (1-\beta_b)L-O_b(1).
```

Add this singleton charge divided by $b$ to (5), where $`1+\bar d\le b`$. For fixed $b$ the resulting lower bound on $`T/m`$ is $`(1+(1-\beta_b)/b)L-O_b(1)`$. In particular even with both singletons available within each fixed pair the coefficient is at least $`1+(5/9)/2=23/18`$. This separates disjoint comparisons from the [crossing construction](construction.md). For odd $b$ that construction also matches the restricted lower bound to first order.
