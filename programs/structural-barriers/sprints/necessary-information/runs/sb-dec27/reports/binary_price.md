# The cost of identifying a binary test

[Chain obligation](../../../../../OBLIGATIONS.md) · Supervisor alignment · 27 December 2026 · sb-dec27

**Candidate barrier.** For every integer $`b\ge2`$ put $`T=2^{2^b-1}-1`$. At any fixed positive supplier budget $p$, a factored task can require more than $T/48$ report bits at pointwise error $1/3$ even though **every admissible partition into binary tasks** gives a joint auxiliary task requiring just one report bit. This holds after optimizing the original exact decoder. For deterministic exact reports the ratio can equal $T$. For public coins the example has limiting ratio divided by $T$ equal to $`1-H_2(1/3)`$ when the number of rows grows faster than the first budget.

The [test library](https://github.com/amcnamara/research-complexity/blob/a176998921c055660b4904145cffffa205a3b12b/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-four-labels/proof.md) already needs all normalized tests, even in an example with a cheap original chain. The [seven-test lower bound](https://github.com/amcnamara/research-complexity/blob/d93b5f42df1c212eff9d0b6b8539db7fda37e091/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-four-answers/price.md) concerns a particular lift at $b=2$, with large parity blocks. Here the same instance forces the test count and a comparable **communication** loss against arbitrary redesign, with one bit per lifted report.

## What is being compared

The task is Boolean on a finite nonempty domain exactly $`P(x,z)\land Q(y,z)`$. The separate decoders see $`(\alpha(x),y,z)`$ and $`(\beta(x,y),z)`$. A chain has form $`D(B(A(x),y),z)`$ with fixed maximum bit lengths counting control, free descriptions and work. Write $`q_e(F,p)`$ for the minimum report length at supplier budget $p$ and pointwise error at most $e$, with public coins independent of the fixed legal inputs. Exact public coins reduce to determinism by finiteness.

Let $j$ partition the reader questions. Give the observer the extra input $j(z)$, keeping the supplier, reader and outputs unchanged. Equivalently replace $y$ by $(y,i)$ and require $`Q(y,z)\land[i=j(z)]`$. Call the lift $`F_j`$ admissible if it has an exact second code of one bit, with completely free encoder and decoder. We compare $`q_e(F,p)`$ with $`q_e(F_j,p)`$. In general an exact second code of $b$ bits gives an admissible lift with at most $T$ parts by [normalizing columns](https://github.com/amcnamara/research-complexity/blob/d93b5f42df1c212eff9d0b6b8539db7fda37e091/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-four-answers/proof.md). Concatenating its reports costs at most $`Tq_e(F_j,p)`$ using a single supplier message, with no error increase.

## A task enforcing every column

Let $L$ be the $b$-bit labels with base $0$. Index the $T$ nonzero tests $`t:L\to\{0,1\}`$ vanishing at the base by their truth tables. Let $`n\ge1`$ be an integer. Reader questions are pairs $(v,t)$ of a row in $[n]$ and a test.

* An ordinary supplier is a word $x$ of $n$ tests and admits exactly the questions with $`t=x_v`$. An extra supplier $`\ast`$ admits every question.
* A table observer has a row $u$ and an arbitrary vector $`W\in\{0,1\}^T`$. It admits precisely $v=u$. Return $`W_t`$ for ordinary suppliers and zero for $`\ast`$.
* A label observer holds $`\ell\in L`$ and admits every question. Return $`t(\ell)`$ on all legal inputs.

The first decoder needs exactly one bit, the flag for $`\ast`$. Without it even a noisy decoder at error $1/3$ faces two opposite answers with the same observations. The second code sends $`\ell`$ for a label observer, zero on the extra supplier in table mode, and any label giving the required bit on the unique active test otherwise. Its reader applies $t$. At $`\ast`$, the label observers give $`2^b`$ distinct answer vectors, since coordinate tests occur. Thus $b$ exact bits are necessary. Indeed the encoder on those observers at $`\ast`$ must be a bijection onto the minimum-size label alphabet, fixing every decoder column up to this common permutation.

The minimum fractional rectangle weight of $P$ is $w=nT$. Use one rectangle per question. Conversely draw a uniform ordinary word and a uniform row, selecting its admitted test. A rectangle carrying positive mass with $k$ right questions must prescribe tests at $k$ different rows. Its mass is at most $`kT^{-k}/n\le1/(nT)`$. Average the covering inequalities. The extra supplier cannot weaken this bound.

**Every admissible part has one test.** If two different tests $t,u$ shared a part, take the extra supplier and vary the label observer. Both answers would be unary functions of the same bit. Their joint image contains $(0,0)$ and each function is nonconstant, so an image of size at most two would force $t=u$. This argument allows new binary codes and questions in different rows. Conversely any partition refining the test partition is admissible. At $`p\ge1`$ the observer gets the extra-supplier flag and knows the test from the part. Send the answer bit. Zero report bits fail even against two opposite label inputs at the same question. Thus for all such partitions and $`0\le e\lt1/2`$,

```math
q_e(F_j,p)=1.
```

## Paying for a table without the test

A report of $T$ bits always suffices with the flag. Send $W$, the zero vector or the truth vector $`(t(\ell))_t`$ as appropriate. For exactness a largest supplier cell contains at least $`T^n2^{-p}`$ ordinary words. Some row projects onto at least $`T2^{-p/n}`$ tests by the product bound. At that message and row the observer must distinguish all settings of the corresponding table bits. Consequently

```math
T2^{-p/n}\le q_0(F,p)\le T.
```

For $`n\ge pT`$ the left side exceeds $T-1$ by $`e^{-x}\ge1-x`$ and $`\ln2\lt1`$, giving exact equality after rounding.

For error $1/3$, draw independent uniform ordinary word, row and table, with the unique legal question in that row. Fix a tape with success at least $2/3$. For each supplier message $a$, row $u$ and test $t$ let $`C_{a,u}(t)`$ be the probability of correctly reading $`W_t`$ over the uniform table, using this message whether or not it was sent. Let a bar denote uniform test average. As in the seven-test comparison, for fixed $a$ the sum of $`C_{a,u}(x_u)-\bar C_{a,u}`$ over rows has log moment generating function at most $`ns^2/8`$ at $`s\gt0`$. The individual terms are independent, centered and have range length at most one. Each log moment has second derivative equal to a tilted variance at most $1/4$. Bound the exponential of a maximum by the sum over the $`2^p`$ messages and use Jensen. Optimizing $s$ bounds the expected maximum average gain by

```math
\delta=\inf_{s\gt0}\left(\frac{p\ln2}{ns}+\frac{s}{8}\right)
=\sqrt{\frac{p\ln2}{2n}}.
```

This covers the actual selection $A(x)$. Some fixed message and row therefore have average success at least $`2/3-\delta`$ on an independent uniform table and test. For each possible report the reader's answers in this row form a fixed $T$-bit vector. Its number of matches with the table has mean $T/2$. The same maximum calculation over the $`2^q`$ possible vectors yields

```math
\frac16\le\delta+\sqrt{\frac{q\ln2}{2T}}.
```

For $`n\ge128p`$ we have $`\delta\le1/16`$, hence $`q_{1/3}(F,p)\gt T/48`$. This already gives cost of order $w$ for fixed $p$ and $n=128p$ as $b$ grows.

## The limiting fraction

If $`p/n\to0`$ and $`b\to\infty`$, the fixed message and row above give a reconstruction of the uniform table with mean fractional Hamming error at most $`1/3+\delta`$. Given the report the table is determined by the error vector. Subadditivity of entropy and concavity of binary entropy bound that vector's entropy by $`TH_2(1/3+\delta)`$ for large parameters. Thus $`q\ge T(1-H_2(1/3+\delta))`$.

For the converse put $`d=\lfloor T/3\rfloor-1`$, $`V=\sum_{i=0}^d\binom Ti`$. A list of $`\lceil(1+T\ln2)2^T/V\rceil`$ independent uniform vectors misses some vector at radius $d$ with probability at most $`2^T\exp(-(1+T\ln2))\lt1`$. Fix a successful list. Its binary name length is $`T(1-H_2(1/3))+o(T)`$ by the factorial estimate for its largest term. Use a public uniform XOR mask and cyclic shift on the appropriate report vector before choosing the first covering name. The masked and shifted vector is uniform independently of the shift for every fixed input. Undoing the shift and mask spreads expected error evenly over coordinates, hence each fails with probability at most $d/T$. Approximating the shift to total variation below $1/T$ by fair bits retains the required error. Only the name is sent. Thus

```math
\lim \frac{q_{1/3}(F,p)}{T}=1-H_2(1/3).
```

## Control and decision

Replace $`W_t`$ by one fixed coordinate of $W$ on ordinary table inputs. Nothing changes in either separate optimum, the weight, the forced test partitions or the one-bit lifted report. The original observer now sends a mode bit and either the label or one answer bit padded to $b$ bits. The label lower bound gives exact cost between $b$ and $b+1$.

Do not infer a polynomial dependence on the number of labels by optimizing the binary partition and multiplying the auxiliary optimum. For a growing second budget, seek a joint bound in terms of $w,p$ or change the supplier representation. **This is a fixed-budget comparison.** On the hard task a supplier can instead send its whole word and flag in $`1+n\lceil\log_2 T\rceil`$ bits. The observer can then send $b$ bits. Both costs are $o(w)$ as $b$ grows. There is no counterexample here to sublinearity with both budgets free, no independent review and no priority or class claim.

[Finite replay](binary_price.py) tests all 49 ordered test pairs on four labels, all 256 forcing encoders, 16,383 nonempty right sides at two rows, 256 supplier partitions on a three-test restriction and 16,384 one-bit report decoders for seven tests. The best uniform error for that last check is $11/32$. [Lean](BinaryPrice.lean) checks the common-bit implication, label injectivity from separation and two scalar loss bounds. The coding, probability and entropy arguments are hand deductions.
