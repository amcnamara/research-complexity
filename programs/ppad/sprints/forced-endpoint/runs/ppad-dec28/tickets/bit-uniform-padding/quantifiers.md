# One error family can target all uniform lists

The [individual list test](width.md#applying-the-bounds) fixes the list first. Is there still an obstruction if the printer is chosen after the bad sets? Yes, even for a single error family with a short uniform description.

Use the same product and measure, $`1\le n\le m/2`$ and $`k=m-n`$. The following three constructions are separate. No errors of an actual separator are posited.

## A common obstruction over every smaller dimension

For all $m$ there are error sets $`E_m`$ of fraction at most $`2^{-\gamma m-m^\epsilon}`$ with this property. For **every fixed deterministic, polynomial-time list printer**, at all sufficiently large $m$ for that printer, for every allowed $n$ and every promised core $X$, all its listed valid products are in $`E_m`$. It may see the whole core. A printer taking just the dimensions is included. The sets are fixed across printers with no common polynomial time exponent. The printer gets no advice or membership oracle.

Fix an ordinary binary description system for deterministic machines, a delimited output format and

```math
L=\lceil\log_2(m+1)\rceil^2,\qquad T=2^L .
```

For each $`m,n,X`$, let $`U(m,n,X)`$ be the union of background prints listed by descriptions shorter than $L$ on these inputs within $T$ steps. Ignore malformed items. Count one bit or more per completed item. Fewer than $`2^L`$ descriptions and at most $T$ items apiece give $`|U|\le2^{2L}`$. No validity of their graphs needs testing. This is the elementary [short-description count](https://homepages.cwi.nl/~paulv/papers/sorting.pdf#page=4) with an additional charge for the list positions.

Take all promised products $`X\otimes b`$ with $`b\in U(m,n,X)`$, over all allowed $n$ and all **syntactic** cores. Here product just means the block printing operation. It is enough that the resulting full print is promised. The union includes every case required in the assertion. Each fixed polynomial-time printer eventually fits the description and time limits since $`N_m=O(m\log m)`$. One that emits the masks or full products instead can be converted to this format by extracting the background rows in polynomial time.

Since $`A_j=W_j^{2j}`$ counts syntactic cores, the cardinality is at most $`m A_{\lfloor m/2\rfloor}2^{2L}`$. By the [denominator count](mass.md), the error fraction is at most

```math
2^{-\gamma m-3m\log_2 m+O(m)} .
```

Use empty sets on a finite initial segment as needed. This is far below the budget. In particular, when the smaller dimension satisfies the [existential bound](width.md#bounds) with fixed fractional slack, almost every loop background works simultaneously at every core, yet every output of each fixed uniform list is eventually hit.

On already promised prints this deletion even has a membership description costing $`2^{O(L)}`$ time. For each split the prefix rows determine the only possible core. Check the syntax and block layout, then compare the other rows with the bounded outputs on this input. A direct simulation with polynomial overhead in the time cutoff suffices. This membership observation concerns a synthetic deletion only. A fixed polynomial cap on the printers would allow $`L=C\lceil\log_2(m+1)\rceil`$ with a sufficiently large constant $C$ and hence polynomial deletion-test time. The simultaneous construction over **all** polynomial exponents does not establish a polynomial deletion test.

## Removing all core dependence at one split

For one chosen $n$ per $m$, let $`U_*`$ be the union of $`U(m,n,X)`$ over all syntactic cores. Form errors by taking every promised product of any such core with any member of $`U_*`$. On the promised product domain with loop backgrounds, membership now depends only on the background. Even a printer seeing the core is still caught. This variant costs at most $`A_n^2 2^{2L}`$ prints. At the largest split,

```math
\frac{A_{\lfloor m/2\rfloor}^2}{F_m^{2m}}
\le \left(\frac{W_{\lfloor m/2\rfloor}}{W_m/2}\right)^{2m}
=\big(1/4+O(1/m)\big)^{2m}
=2^{-4m+O(1)} .
```

Since $`L=o(m)`$, the bound still beats the prescribed budget. The preceding fast membership observation is unnecessary for this variant.

## Simultaneous obstruction above the row threshold

At one split fix a simple promised core $`X_0`$, with constant nonzero successor and zero predecessor. At this core alone take backgrounds matching **any** tuple on the first $s$ rows of a member of $`U(m,n,X_0)`$. Restrict this construction to valid loop backgrounds. On each core the error fibre depends on at most the same $s$ background rows. All valid products listed at $`X_0`$ by every fixed polynomial-time printer are eventually hit. The error fraction is bounded by

```math
2^{-\gamma m-H_m(n,s)+2L+O(\log m)}
```

by the [tuple estimate](width.md#applying-the-bounds), which also holds for a nonpolynomial number of tuples. Hence this succeeds under the budget once $`H_m(n,s)\ge m^\epsilon+2L+C'\log m`$ for sufficiently large $`C'`$. The $`O(\log m)`$ window from the individual test survives for any fixed polynomial cap using the shorter choice of $L$. The displayed $`O(\log^2 m)`$ slack handles all polynomial exponents together. In particular the simultaneous obstruction holds at any fixed positive fractional excess over the leading threshold.

## Canonical pairs on full descriptions

Here is a consequence for the effectiveness of **one choice**. In the exact-exception version of the list result, even one singleton per core can prevent every uniform polynomial-time choice of one clean member, including a choice seeing the full source input. A common list of three still guarantees two clean members per input.

**Interface.** Use [Pudlák, Definition 8 and Lemma 5.5, pp. 26–27](https://arxiv.org/pdf/1601.01487v2#page=26). For a fixed total relation with padded answers the side $b$ consists of $`z=(x,C)`$ for which $`C(w)=b`$ on **every** valid answer $w$ to $x$. The supplied circuit is part of the input. Take as premise the uniform promise-pair map to the forced bit in [the agreement comparison](../bit-source-scope/agreement.md#removing-the-supplied-circuit) and [its width account](../bit-source-scope/width.md) at `6f158618f822b5eee0fe0b7bef6b08cce7cdfdec`. This composition only needs a fixed deterministic polynomial-time map of both sides. It applies in particular to the canonical End-of-Line pair under that premise. For another fixed PPAD relation include the fixed reduction and its all-answers decoder in the premise.

Let $N$ be the entire explicit length of $z$, including all circuit wiring. Choose a fixed nondecreasing integer polynomial $`p(N)`$ bounding the reduced dimension. Reprint locality-two rows at locality three with zero padding. Normalize to

```math
n=p(N)+N+3,\qquad m=n^r,\qquad s=n,\qquad r\in\mathbb N,\quad r\gt1/\epsilon .
```

Append zero-function coordinates to reach $n$, forming a first product. To keep this map injective at length $N$, use the last $N$ added successor rows to record the bits of $z$ by choosing one of two different dummy names on unary zero functions. There are at least three other added coordinates. The predecessor rows there can be nullary zeros. These names preserve all mutual edges with a zero suffix and charge the entire input to the print. Denote the new core by $X(z)$. The extra rows do not require the answer or membership on either side.

**A common mask or a common list.** Apply the outer product at $m$. The price is $`H_m(n,s)=O(n\log n)=o(m^\epsilon)`$. For just small positive certificates the same zero-function mask is clean on every promised core, including both sides of the pair. For the [exceptional term hypothesis](majority.md#a-representation-that-can-be-checked-term-by-term) the *list* is common to all such descriptions of length $N$. Each side input has a strict clean majority. The charged output is $`J N_m`$ bits in addition to the polynomial-time normalization and [printing costs](majority.md#uniform-resources). The dimension bound, exponent and polynomial list budget are fixed uniformly, with no length-dependent advice. No distribution on canonical inputs is assumed. The budget and representations concern the full larger printed domain.

**Adverse test within the normalized image.** Fix one legal relation input $x$ and use ordinary explicit circuit syntax with constant gates. For each binary word $y$ of length $a$ form a circuit whose running value starts at zero and is ANDed successively with constants spelling $y$. Its output is always zero. Use fixed-width gate fields, so all these distinct side-zero descriptions at a given $a$ have the same length $`N_a`$, strictly increasing with $a$. This uses full nonsimplified descriptions. Variable constants can equivalently be equal-size zero and one subcircuits. Injective normalization makes all their cores distinct.

Assign to each such description at most one binary machine description $d$ by parsing $y$ for a prefix $`1^{|d|}0d`$. Every fixed $d$ is thereby assigned some core at every sufficiently large $a$. On this core mark just the one product with the background specified by $d$ within $T$ steps, if present and valid. Supply $z$, $`X(z)`$, $m$ and $n$ as inputs. A selector of a list index can include the fixed list printer to specify its background. This is a finite specification of a single family of error sets. The clock is as in the first construction. Ignore other dimensions and any finite initial exceptions needed for the budget.

There is no conflict between lengths since $`N_a`$, $n$ and $m$ increase together. At each chosen split there is at most one error per core by product injectivity. Each such singleton fixes all $2k$ rows and qualifies as one exceptional term. The total number of errors is at most $`A_n`$, well under the budget since $`n=m^{1/r}=o(m)`$. Every fixed uniform polynomial-time selector of a valid background thus has a bad input at every sufficiently large test length $`N_a`$. This includes any printer of a single length-dependent choice without advice. The [existential count](width.md#bounds) still gives many simultaneously clean backgrounds at each split. The failure is in selecting one uniformly. It applies to this product representation and this error family, with no error oracle. It says nothing about alternate encodings that discard the redundant circuit bits, or about the ability to separate the two canonical sides.
