# Crossing can transfer at total variation distance tending to one

SYNTH · [Procedure](event.md) · [Stride cancellation](Strides.lean) · [Checks](shared.py)

## Claim

There is one deterministic CLOCK table on unchanged prefixes with four exceptions and ordinary fractions exactly half on every large block. It satisfies the [expected log trace condition](event.md#question-and-result). For the existing window walk and **every fixed** sample count $`k\ge2`$ and power $`p\ge1`$ the following conclusions hold as the blocks grow.

1. The total variation distance between the sequence of observed ordinary membership patterns and its independent counterpart tends to one.
2. The maximum number of successes among all ordinary lengths has asymptotically the **same law** under the two experiments. In particular every fixed upper crossing transfers.
3. No comparison with $`N^D`$ patterns for fixed $D$, ceiling $`h\lt 1`$ fixed and bounded sum of any fixed positive powers of outside errors is possible on these events. This excludes even the [old ideal extension](https://github.com/amcnamara/research-complexity/blob/b1885c6b0eb4dd1769ac086ed0ee4090ce35f2ab/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-traces/entropy.md#comparison-classes-and-exceptions) irrespective of the ideal trace bound.
4. The [shared error condition](event.md#question-and-result) holds. Under the scalar premise the uniform promised-bit procedure applies.

The obstruction to sequence transfer concerns the specified walk. The table is easy to evaluate. It imposes no hardness condition on general algorithms.

## The actual lengths

Let $`N=2^J`$, $`I_N=[N,2N)\cap\mathbb Z`$ and number word positions from zero. Use $x$ uniform in $`\{0,1\}^{2N}`$ and read only positions below $N$ for the ordinary events. Choose the largest power of two $w$ with

```math
b=4w^2,\qquad P=b^w,\qquad P^2\le N .
```

Then $`w\to\infty`$. Refer to base $b$ digits in positions $`d=0,\ldots,w-1`$ counted from the least significant end. Call an index $`i\lt N`$ visible if at least one such digit is zero. Write $V$ for these indices. Each digit supplies $`N/b`$ indices since $P$ divides $N$. For a specified digit $d$, inserting a zero there in the padded expansion of $`0\le v\lt N/b`$ lists them without repetition. A position may be listed for several digits.

Use $`x_{N-1}`$ as a common bit $C$ and read the previous $`\log_2 w`$ bits as a uniform gate index $`Q\in\{0,\ldots,w-1\}`$. None of these positions is visible. They are within $`1+\log_2 w\lt b`$ of the end, with low digit nonzero and all higher digits among the first $w$ equal to $`b-1`$.

### First half of the lengths

Index by triples $`(g,d,v)`$ with $`0\le g,d\lt w`$ and $`0\le v\lt N/b`$. In a fixed mixed-radix order this is $`w^2 N/b=N/4`$ lengths. Use this order twice, identically. At the corresponding length accept according to

```math
C\ \oplus\ ({\bf1}_{\{Q=g\}} x_i),
\qquad i\text{ obtained from }v\text{ by zero insertion at }d .
\qquad (1)
```

Keep a complete second copy. In the first copy override the first four lengths with [the previous endpoint rules](https://github.com/amcnamara/research-complexity/blob/b1885c6b0eb4dd1769ac086ed0ee4090ce35f2ab/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-traces/separation.md#one-fixed-table). These are empty at $N$, full at $`N+1`$, the fraction $`\lfloor 2^r/3\rfloor/2^r`$ at $`r=N+2`$ and $`\lceil 2^{r+1}/3\rceil/2^r`$ at $`r=N+3`$. All other lengths in this construction are ordinary.

### Second half of the lengths

Let $z$ be the least power of two at least $J$. Use

```math
G=z^6,\qquad \rho=z^{-4},\qquad L=4\log_2 z .
```

Use the first $GL$ bits in disjoint windows of length $L$, disjoint also from the bits for $`C,Q`$ for large $N$. Let $`F_g`$ be the all-zero event on window $g$. The $G$ events are independent and have probability $`\rho`$. They may overlap the visible coordinates in (1). In the last $`N/2`$ lengths cycle through the groups in order and accept according to

```math
C\ \oplus\ {\bf1}_{F_g}.
\qquad (2)
```

All ordinary fractions are half because the modifying bits are independent of $C$. Every second-half group has at least $`\lfloor N/(2G)\rfloor`$ occurrences. Neither of the two kinds of modification needs to be independent of the other.

**Clock.** Use a fixed rejection rule on inputs too short for these formats, including $`r=0`$. Compute the binary length by geometric halving of unary tallies. The exponents, mixed-radix indices, comparisons of powers, residues and insertion of a zero block in a binary index require polynomial work in $J$. In particular check the condition on $w$ via $`2w\log_2 b\le J`$. Convert the few needed indices to unary by doubling, then scan to the requested bits. The four overrides use constants or lexicographic comparison with a prefix of the alternating binary expansion of $`1/3`$ or $`2/3`$. There is an effective linear bound for the complete deterministic computation, including all scans. Apply [paid grouping](https://github.com/amcnamara/research-complexity/blob/1cdac24eab0725851694b3b35a6b4fc1fa217e88/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/one-deadline.md#exact-comparison-of-deadlines) to obtain one fixed table meeting the original inclusive deadline. No observation requires a longer input than its actual prefix.

## Traces and the crossing

Take $m$ independent words. Except with probability at most

```math
\binom m2(1/w+G\rho^2)=\binom m2(1/w+z^{-2}),
\qquad (3)
```

the gate indices are distinct and no window event $`F_g`$ occurs twice. Every ordinary trace then differs in at most one position from the vector of common bits. Hence $`T_m\le 1+m`$ on this event and $`T_m\le 2^m`$ always. Taking the block limsup first gives $`m^{-1}\limsup_N\mathbb E\log T_m\le m^{-1}\log(1+m)`$. This proves the requested trace hypothesis.

For the [shared error bound](event.md#proof-of-the-crossing-estimate) take the common bit event as the only ordinary ideal. An error at a length is contained in the event $`Q=g`$ for its gate or in its window event $`F_g`$. These $`w+G`$ events have sum of squared measures $`1/w+z^{-2}`$. There is no ordinary residual. Thus the conditional result follows with no need to locate a gate or group.

In fact fix any $`k,p`$ as in the claim. The analogue of (3) holds for the walk with an additional $`O_{k,p}((w+G)N^{-p})=o(1)`$, by its two-cell bound applied separately to each gate or window event. Every sample word is marginally uniform, so the probability some sample has all visible bits zero is at most $`k2^{-|V|}=o(1)`$ since $`|V|\ge N/b`$. No independence between walk observations is needed for the last bound.

Let $Z$ be the number of samples with $`C=1`$. On the resulting good event the maximum vote count over ordinary lengths is exactly

```math
\min(k,Z+1).
\qquad (4)
```

Indeed at most one vote can change per length. If any sample has $`C=0`$, choose a visible one in that word and the gate of that sample. The intact copy of (1) gives a length flipping just this zero. If $`Z=k`$, an unused gate exists eventually and changes no vote. [Crossing.lean](Crossing.lean) checks this maximum argument. The two-cell bound for $C$ gives convergence in total variation of $Z$ to $`\mathrm{Bin}(k,1/2)`$. The independent experiment has the same limiting maximum law. This proves the advertised crossing comparison even for a length selected **after** seeing the samples.

## Why the entire sequence fails to transfer

From one ordinary membership pattern, fix any $`d,v`$ in the intact second copy and take the majority across all $w$ gates. At most one value differs from $C$, so this recovers $C$ for $`w\gt 2`$. For every visible $i$, the disjunction of discrepancies with $C$ over its gates recovers $`x_i`$ exactly. Thus the ordinary pattern has at least $`2^{|V|}`$ possibilities. This readout is solely a statistical test of the **observed law**. The uniform decision procedure never constructs these patterns.

For fixed $`k,p`$ the walk chunk count $B$ is the least power of two at least $`4(1+(k-1)p)`$. Set $`M=2N/B`$, $`H=M/B`$. Write $W$ for the exclusive-or difference of the first two observations in chunk coordinates. With actual strides $`0\le h_i\lt H`$ and independent source strings $`Y_i`$ the walk satisfies

```math
W(j,a)=\bigoplus_{i=1}^p Y_i(a+jh_i),\qquad
0\le a\lt M,\quad 0\le j\lt B .
```

Define $`\Delta_h W(j,a)=W(j+1,a)\oplus W(j,a+h)`$. Differences commute wherever the indicated entries exist. Each summand is killed by its own stride difference. Applying the $p$ differences at $`(0,a)`$ gives

```math
\bigoplus_{S\subseteq\{1,\ldots,p\}}
W\left(|S|,a+\sum_{i\notin S} h_i\right)=0 .
\qquad (5)
```

This holds even with equal strides and repeated terms. [Strides.lean](Strides.lean) checks cancellation inductively, and checks that the only dependence on chunk $p$ is through $`W(p,a)`$. For $`0\le a\lt M/2`$ all entries are legal since $`pH\le M/4`$ and $`p+1\le B/2`$. In particular they are in the first $N$ bits.

### Reading the stride checks using only visible positions

For each proposed stride tuple write all $`2^p`$ integer offsets

```math
u_S=|S|M+\sum_{i\notin S} h_i .
```

For all sufficiently large $N$, $`2^p\le w`$. There is a single $`0\le a_0\lt P`$ such that every $`a_0+u_S`$ has a zero low digit. Assign a different digit to each term. Starting from digit zero, choose the assigned digit of $`a_0`$ to cancel the corresponding digit of $`u_S`$ plus the carry from previously fixed lower digits. Higher choices cannot disturb that zero. Set unused digits of $`a_0`$ to zero. This is the binary block construction of [Alon, Bukh and Sudakov, proof of Theorem 2.1](https://arxiv.org/pdf/0711.1604v2#page=6), applied modulo $P$. It works with repeated offsets.

Since $`P\le\sqrt N`$ and $B$ is fixed, $2P$ divides $M$ eventually. Every translation

```math
a=a_0+jP,\qquad 0\le j\lt M/(2P)
```

preserves those digits and stays in the legal range. The visible coordinates therefore check (5) at all these translations.

Accept the sequence in the statistical test if some tuple in $`[0,H)^p`$ satisfies all its checks. The walk passes surely. For two independent uniform words the difference bits are independent fair bits. Given all chunks below $p$, each check constrains a distinct fresh bit $`W(p,a)`$. Thus by a union bound the independent probability of passing is at most

```math
H^p\,2^{-M/(2P)}\le (2N)^p\,2^{-\sqrt N/B}\longrightarrow0 .
\qquad (6)
```

This proves total variation tending to one on the complete pattern sequence. The statistical test uses no bound on computational cost, as appropriate for a total variation lower bound. It supplies no extra test or information to the compiler.

## Excluding all polynomial-pattern upper comparisons

Allow arbitrary upper events $`B_r`$ on the whole word with $`\mu(B_r)\le h\lt 1`$, at most $`N^D`$ joint patterns for fixed $D$, and no trace requirement. For each second-half group choose a length with minimum outside error $`e_g`$ in that group. Write $`B_g^*`$ for its upper event. At a word $x$ let $`M(x)`$ be the set of groups omitting $x$ from $`B_g^*`$. This notation is local to this section. Then $`\mathbb E|M(x)|\ge(1-h)G`$ and there are at most $`N^D`$ possible omitted sets.

Put $`\delta=(1-h)/2`$. With probability at least $`\delta`$ the omitted set has size at least $`\delta G`$, by bounding its size by $G$ and its size on the complementary event by $`\delta G`$. Conditional on $C$, actual hits in (2) are independent across the $G$ groups, each of probability at least $`\rho`$. For any **fixed** omitted set of size at least $`\delta G`$, the probability of no hits on it is at most $`\exp(-\delta G\rho)`$. Take a union bound over all possible omitted sets **before** using the one selected by the word. There is no conditioning on this selected set. Hence

```math
\sum_g e_g
=\mathbb E\big|\{g\in M(x):\text{group } g\text{ hits}\}\big|
\ge \delta-N^D\exp(-\delta z^2)\ge\delta/2
```

eventually, since $`z\ge J=\log_2 N`$. Each representative has at least $`\lfloor N/(2G)\rfloor`$ copies of its actual event. For every fixed integer $`a\ge1`$, convexity yields

```math
\sum_{r\in I_N}\mu(A_r\setminus B_r)^a
\ge\lfloor N/(2G)\rfloor G\left(\frac{\delta}{2G}\right)^a
\longrightarrow\infty .
\qquad (7)
```

One may discard any bounded number of further exceptions by decreasing the multiplicity bound by that number. Rounding the power up proves divergence also for any fixed positive real exponent. Thus even arbitrarily chosen ideals with polynomially many patterns cannot recover the previous sufficient condition on these prefix events. This conclusion is separate from the walk-specific failure in (6).
