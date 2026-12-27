# Two thresholds and the information in an order

[Prospective comparison](prediction.md) · [Parent converse](https://github.com/amcnamara/research-complexity/blob/c4dae6ffcc205ee7d218e7b04d5483c1ee72317e/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-overlap/converse.md)

## Contract and notation

A tree on $n$ triples $`(a,b,c)`$ uses at most $T$ adaptive physical bit reads on every path. Each is independently correct with probability $3/4$. Only public coins and a single report $B$ of at most $`\lfloor3n(1-H_2(1/3)+\eta)\rfloor`$ bits including control reach the reader. Coins and local work are free. Each word and each question about one coordinate of $`(a,a\oplus b,b\oplus c)`$ fixed before randomness must have error at most $1/3$. Let

```math
L=\log_3(1/\eta),\qquad \rho=T/(3nL),\qquad
d_h=\lfloor L-\sqrt L\rfloor,\qquad d_l=\lfloor\alpha L\rfloor,\qquad 0\lt\alpha\lt1.
```

All small terms vanish as $`n\to\infty`$ first and $`\eta\downarrow0`$ second. We may work along subsequences. The results concern any one code, including arbitrary interleaving and private scheduling. We bound its maximum by testing the uniform input. Entropies and divergences below are in bits unless explicitly in nats.

Preselect algorithmic tapes $W$ including reader randomness for all hypothetical questions, independent of the input and observation noise. Invert the hypothetical answers determined by $`B,W`$ to obtain the physical reconstruction. Let $`(u,v,w)`$ be the three physical errors in a uniform group and set $`s=(u\oplus w,v)`$. Call a group relevant if $`s\in\{10,01\}`$ and let $V$ denote this event. At $10$ the parent disjoint family uses $a,c$, and at $01$ it uses $b,c$. Call the used member of the pair the required bit. At $00$ the family uses all three singletons, and at $11$ it uses $c$ and the joint block $`\{a,b\}`$.

At depth $d$, write $`A^d`$ for the vector recording in each group which of $a,b$ first reaches an absolute vote gap of $d$, declaring $a$ if neither does. This is a first hit on the **actual path**. The depth labels are read from that same path and compared with the same final reconstruction. Let $`F_d`$ mean that the uniform group is relevant and its recorded bit is the other bit. For $`j\in\{0,1\}`$, define

```math
p_j=P(V,w=j),\quad r_{j,d}=P(F_d\mid V,w=j),\quad q_d=P(F_d).
```

## What one depth supplies

Use the [parent equations (2)–(5)](../sb-overlap/converse.md#the-two-orders-of-exposure). Under the backward law, draw $`B,W`$ with their actual marginal, generate independent answer errors of probability $1/3$, then invert to get the true word. Thus the reference probabilities are

| $s$ | $`w=0`$ | $`w=1`$ |
|---|---|---|
| $00$ | $8/27$ | $1/27$ |
| Each of $`10,01,11`$ | $2/27$ | $4/27$ |

The divergence of the actual law on word and tapes and report from this reference is at most $`3n\eta+1`$ bits. The conditional entropy of the report costs at most its cap plus one, the input entropy is $3n$, and the mean error cross entropy is at most $`3nH_2(1/3)`$. The bound even includes the observation experiment if the reference simulates it while ignoring the separately supplied report. The noise kernels cancel in the likelihood ratio. Subadditivity and Pinsker therefore give $`p_0=4/27+o(1)`$ and $`p_1=8/27+o(1)`$.

Crucially the [parent calculation just before (11)](../sb-overlap/converse.md#the-two-one-flip-neighbors) gives an **equality** before discarding the negative term. For any deterministic depth $`d_l\le d\le d_h`$,

```math
3p_0r_{0,d}-\tfrac34 p_1r_{1,d}=1/9+o(1).
```

To recall why, an analyst pre-generates each pilot through depth $d$ and exposes both truths when a group first hits. Under the actual law before this reveal and without the report, the two one-flip neighbors of the pilot majorities are equally likely. Given the report the reference posterior multiplies the pilot probabilities by the table weights and normalizes. The excess of the exceptional weight over an ordinary weight divided by the ordinary weight is $3$ or $-3/4$. Comparing the neighbor chosen by the recorded order to fixed $01$ gives the displayed identity. The uniform error bound from (8)–(11) there is

```math
O\!\left(\delta_d+\sqrt{\gamma/(\delta_d(1-\delta_d))}\right),\qquad
\delta_d=(1+3^d)^{-1},\qquad \gamma=(\eta+1/(3n))\ln 2 .
```

It tends to zero throughout our range since $`\eta 3^{d_h}\le3^{-\sqrt L}`$. The analyst can expose different portions of the same streams for different depths. None of these additional replies is given to the observer. In particular

```math
r_{0,d}=\tfrac14+\tfrac12r_{1,d}+o(1),\qquad
q_d=\tfrac1{27}+\tfrac{10}{27}r_{1,d}+o(1).
\qquad (1)
```

## A cost for switching

Write $`F_h=F_{d_h}`$, $`F_l=F_{d_l}`$ and likewise for other subscripts. Let $U$ be the event that the uniform group is relevant, the high label is correct and **some** label at an integer depth from $`d_l`$ through $`d_h`$ is wrong. Then

```math
\rho\ \ge\ \frac{128}{81}+\frac{20}{81}r_{1,h}+\frac{2\alpha}{3}P(U)-o(1).
\qquad (2)
```

To see this, let $`\ell_j`$ be the terminal absolute log odds of each physical position, in nats. The expected sum on the disjoint family is at least $`(7/3-o(1))L\ln3`$ by the parent (4)–(5). On $`F_h`$ charge the additional bit outside that family at $`d_h\ln3`$. On $U$, disjoint from $`F_h`$, charge the same outside position at $`d_l\ln3`$. Indeed whenever a wrong label comes from a real hit, that outside position has reached at least the lower threshold.

A default label on a relevant group at **any** of these depths implies that the required singleton failed to hit the high threshold. By the parent (5) this event has probability at most $`C\gamma3^{d_h}=o(1)`$ for an absolute constant $C$. To cover recrossings use the [parent (13)](../sb-overlap/converse.md#charging-the-extra-reads) for the two bits at just the two endpoints. For each bit the expected positive shortfall below $`d\ln3`$ on paths hitting $d$ is at most $`1+\delta_d d\ln3`$. Thus the charge loses only $`o(L)`$ in expectation, with no union bound over intermediate depths. The drift estimate (15) there yields

```math
\rho\ge \tfrac23(7/3+q_h+\alpha P(U))-o(1).
```

Now apply (1). In particular for any deterministic $`d_l\le d\le d_h`$ the probability of a switch on a relevant group is

```math
P(F_d\mathbin{\triangle}F_h)
=2P(F_d\setminus F_h)+q_h-q_d
\le \frac3\alpha\left(\rho-\frac{128}{81}\right)+o(1).
\qquad (3)
```

Here $`P(F_d\setminus F_h)\le P(U)`$ and $`q_h-q_d\le (10/27)r_{1,h}+o(1)`$. At the local floor, an order reversal between any two specified positive fractional depths therefore has vanishing probability on these groups. On high-correct relevant groups (2) even controls the existence of a wrong intermediate label. We make no assertion of simultaneous constancy on high-wrong groups.

## Why sending the order cannot buy the saving

Give an analyst $G$ consisting of $`W,B`$, the true third bits, the set of relevant groups and both true pair bits in every irrelevant group. This even discloses which relevant groups have each value of $w$. Let $M$ count the relevant groups, and let $D$ be their vector of required bits, in group order. Under the backward law, conditional on $G$, the vector $D$ is uniform on the $`2^M`$ possibilities. This follows from the equal rows for $10$ and $01$ for each value of $w$ and the product across groups. By the chain rule and the report divergence bound,

```math
H(D\mid G)\ge\mathbb E M-3n\eta-1 .
```

Let $`A^d_V`$ be the labels restricted to these same groups. Given the labels, the errors of these labels determine $D$. Conditional subadditivity, then concavity separately over all relevant positions with each $w$, give

```math
H(D\mid G,A^d_V)\le n\sum_{j=0}^1p_j H_2(r_{j,d}).
```

Indeed there are $`np_j`$ such positions in expectation, with $`np_jr_{j,d}`$ expected errors. Subtraction gives an information requirement even for an order that is never sent.

```math
\frac{H(A^d_V\mid G)}n\ \ge\space
\frac{I(A^d_V;D\mid G)}n
\ \ge\ \sum_{j=0}^1 p_j(1-H_2(r_{j,d}))-3\eta-1/n .
\qquad (4)
```

Suppose $`\rho\le46/27-\epsilon+o(1)`$ for fixed $`0\lt\epsilon\le10/81`$. By (1)–(2), the high-depth hidden information per group is at least

```math
\frac4{27}\left[1-H_2\!\left(\frac12-\frac{81\epsilon}{40}\right)\right]
+\frac8{27}\left[1-H_2\!\left(\frac12-\frac{81\epsilon}{20}\right)\right]-o(1).
\qquad (5)
```

In particular an order determined by the report, all random tapes excluding observation noise, and all third inputs cannot improve on $46/27$. Even a list of size $`2^{o(n)}`$ given $G$ suffices to rule out the improvement if it contains the relevant order with probability tending to one. Condition on list success, charging at most one bit and at most $n$ bits on failure. Labels recoverable with a vanishing mean fraction of mistakes also have conditional entropy $`o(n)`$ by coding the differences. Any helper chosen to specify the order and delivered to the decoder must be included in the original report cap. The fixed-order [two-list construction](../sb-groups/construction.md) attains $46/27$. For a predetermined first position the default on a group with no hit may differ from the plan, but this affects only a vanishing fraction of relevant groups.

At $`\rho=128/81+o(1)`$, (2)–(3) force $`r_{1,d}=o(1)`$ and $`r_{0,d}=1/4+o(1)`$ throughout the indicated range of deterministic depths. By (4) each such order must carry at least

```math
\frac8{27}+\frac4{27}(1-H_2(1/4))-o(1)
```

bits per group about the orientation even conditional on $G$. This is about $0.324$ bits. It would be incorrect to charge this entropy as a mandatory extra message in the unrestricted model. The observer may base its choices on replies unavailable to the decoder.
