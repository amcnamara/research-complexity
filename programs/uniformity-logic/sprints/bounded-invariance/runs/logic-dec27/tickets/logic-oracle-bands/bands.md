# Narrower intervals can require more than a first word

**No.** There is one recursive charged membership oracle $A$ at which every binary $`\mathrm{NE}^A`$ language has deterministic first-word or absence output in linear-exponent time, yet for some $`L\in\mathrm{NE}^A`$ no deterministic machine with $A$ decides in that time whether

```math
 [N,N+\lfloor N/h\rfloor],\qquad h=|\mathrm{bin}(N)|,
```

contains an integer with canonical binary word in $L$. In fact the interval test has no deterministic $`A`$-algorithm in time $`2^{o(h^{3/2})}`$. The [matching upper bound](upper.md) is $`2^{O(h^{3/2})}`$ under the premise at every oracle. It gives linear-exponent time for doubling.

This is a candidate relative separation for the [oracle obligation](https://github.com/amcnamara/research-complexity/blob/87f1db8bf0b914aab37c79a0bba67e709e592126/programs/uniformity-logic/OBLIGATIONS.md). Only canonical positive numerals are used in the interval test. The premise allows **all** words, with leading zeros counted and absence distinct even from the empty word. Use the [common interface](upper.md), charging all setup, query writing, replies, computation and output, without advice. The claim concerns languages only and adds no oracle predicate to ordinary graph syntax.

## A quantitative statement

Use the [parameters](upper.md#the-size-of-an-encoding) for any fixed positive denominator function $f$ computable on unary lengths in deterministic linear-exponent time. In particular, $f(h)=h$ gives the question. At length $h$, the canonical positive inputs occupy $m_h$ cells of width $`b_h=2^{s_h}`$ each, and

```math
 W(h)=m_h(s_h+1),\qquad F(H)=\sum_{h=1}^H W(h),\qquad
 H(H+1)/2\le F(H)\lt 2^H .
```

For this $f$ we construct a recursive $A$ satisfying $`\mathcal P(A)`$ and a binary $`L\in\mathrm{NE}^A`$ with only canonical words and at most one accepting path per word. For each deterministic bit machine with $A$, there are arbitrarily large $h$ with some canonical input of length $h$ on which it fails to give the correct $`B_f(L)`$ answer within

```math
 2^{\lfloor\sqrt{F(h)}/8\rfloor}
```

steps. This is one oracle for all these machines, and $L$ is fixed before choosing the machine. Constants in the exponent are not claimed optimal. For the question, $`F(h)=\Theta(h^3)`$. In particular an arbitrarily large **fixed** linear exponent cannot cover these failure lengths.

## Store all first words

Use the [full-width simulation](https://github.com/amcnamara/research-complexity/blob/87f1db8bf0b914aab37c79a0bba67e709e592126/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-prescribed/oracle.md#a-common-encoding) with the following raw address format. An address starting with zero is eligible precisely when it has the form

```math
 0\,1^h\,0\,x\,y,\qquad h\ge1,\qquad |x|=h,\qquad
 x\text{ starts with one},\qquad 1\le |y|\le 2^{2h}.
```

Let $L$ accept $x$ if some eligible address for $x$ is positive. Guess the length in exactly $2h+1$ bits, reject out of range, then guess and write the indicated symbols and submit. Include writing the header and $x$, range checks, counter maintenance and the reply. This takes $`2^{O(h+1)}`$ time. One positive address determines just one accepting path. The construction below leaves at most one such address per word. The variable length lets one common witness length serve a whole group of input sizes.

Effectively list all pairs of a deterministic oracle transducer and a positive integer $`d_e`$ with indices $`e\ge1`$. For unary $`1^k`$, cap every tape, including the query and readable result tapes, at $`t_e(k)=2^{d_e(k+1)}`$ cells from the origin. Bound the input head by the endmarkers. On overflow, malformed result or repeated configuration without halting use zeros. Otherwise take the first $k+1$ output bits, padding with zeros on the right if needed. Store bit $j$ for $`0\le j\le k`$ at

```math
 1\,1^e0\,1^k0\,1^j0
 \quad\text{padded with zeros to length}\quad
 \lambda(e,k)=2^{(d_e+2^e+2)(k+1)} .
```

The headers fit and parse uniquely. All other addresses, including the empty address, are zero. For any raw assignment through a finite cutoff, fill these summaries in order of increasing address length. Each capped machine can query only through $`t_e(k)\lt\lambda(e,k)`$, with finite configuration space. Repetition is detectable, so this is effective even if arbitrarily slow. Extending the prefix cannot change old summaries.

At the completed oracle, any fixed computation within such a space cap returning $k+1$ bits can be reproduced in deterministic time $`2^{O_e(k+1)}`$. Generate the addresses using counters, write every symbol and read each bit. To obtain $`\mathcal P(A)`$, enumerate all inputs of length $k$ in order and all branches of a fixed clocked $`\mathrm{NE}^A`$ machine on each. Keep the first successful word preceded by zero, or a one followed by $k$ zeros for absence. This deterministic computation uses $`2^{O(k+1)}`$ space including branch counters, simulations and query tapes. One listed pair covers that bound on every length. Decoding the returned bits preserves all leading zeros and the distinct absence flag. Thus the premise holds even for languages whose tests query summaries themselves.

Through a time cap $`p=2^R`$ the number of accessible **individual summary bits** is at most $`R^2`$. Indeed, each pair of index and length obeys $`2^e(k+1)\le R`$. There are at most $`\sum_{e\ge1}\lfloor R/2^e\rfloor\le R`$ such pairs and each has at most $R$ bits. This counts every short and long length reachable with the clock, whether or not the eventual run actually reads it.

## Many answers at once

Let $P$ be the previous frozen cutoff, initially zero. For a new integer $H$ put

```math
 F=F(H),\qquad R=\lfloor\sqrt F/8\rfloor,\qquad p=2^R,\qquad
 u=\min\{i\ge1:2^{2i}\ge2F\}.
```

Choose $H$ large enough that

```math
 P\lt u\le H,\qquad
 2^{u-1}\le F/2,\qquad
 R^2+H+R\lt2F,\qquad
 2F+2H+2\le p .
```

These are effective eventual inequalities. Indeed $u$ tends to infinity, $`2^{u-1}\lt\sqrt{2F}`$, $`2F\lt2^{H+1}`$, $`H\le\sqrt{2F}`$, and $`F\lt64(R+1)^2`$. Thus even the last polynomial in $R$ fits eventually. Raw addresses with $`|y|=2F`$ at all lengths from $u$ through $H$ fit the format and lie strictly above $P$ and through $p$.

Discard lengths below $u$. Their weight is at most $`\sum_{h=1}^{u-1}2^{h-1}\lt 2^{u-1}`$. Of the remaining lengths select the parity with larger total weight, breaking ties in favor of even. Write $S$ for these selected lengths. Then $`\sum_{h\in S}W(h)\ge F/4`$. No two are consecutive.

At each selected $h$, divide $`[2^{h-1},2^h)`$ into its $m_h$ cells and use just cells numbered $0,5,10,\ldots$ from the left. In each used cell choose either **one** accepted word at any offset or none. All other new raw addresses will be negative. Consider as test inputs **all** canonical starts $N$ in these used cells. There are fewer than $`2^H`$ such starts.

The resulting answer vector determines all choices. Fix a start in a used cell.

* Nothing in an earlier cell can be reached. Every later used cell of this length is at distance at least $`4b_h+1`$ from the start. The [radius bound](upper.md#the-size-of-an-encoding) is strictly below $`4b_h`$.
* The interval cannot go beyond length $h+1$ because its upper end is at most $2N$. That next length has no positive word. Indeed it is unselected and longer than $P$. Some eligible payloads might extend beyond $p$. The stage rule below keeps the skipped **input length** empty forever.
* With a selected word $x$ in the cell, the start at its value has answer yes. No larger start there does. Hence the last yes identifies $x$. With no word all answers there are no. No assumption on whether smaller starts reach $x$ is needed.

There are at least $`m_h/5`$ used cells per selected length. Even a one-point cell has two choices. In general $`\log_2(b_h+1)\ge(s_h+1)/2`$, using $s_h=0$ separately. Thus the binary logarithm of the number of possible answer vectors is at least

```math
 \sum_{h\in S}(m_h/5)(s_h+1)/2
   \ge F/40\gt F/64\ge R^2 .
```

Using only a single yes or no per cell would miss the factor contributed by the free offset bits.

## Choosing a row of answers

List all deterministic bit programs, each infinitely often. At the next stage challenge the listed program on the group of inputs just described.

1. Try every assignment to the fresh summary addresses through $p$, holding the old prefix fixed. Use zero on every fresh raw address. Simulate the deterministic program on **all** test starts up to $p$ steps each, resetting the machine but keeping one common assignment. Treat timeout and malformed output as failures. Record the output vector and every direct raw probe, regardless of its sign. There are at most $`2^{R^2}`$ vectors. Inconsistent summary assignments are allowed.
2. Choose a pattern of occupied cells and offsets whose correct vector did not occur. In all trials together the number of raw probes is at most
```math
 2^{R^2}\,2^H p = 2^{R^2+H+R}\lt 2^{2F}.
```
3. For every word required by the pattern, choose one payload of length $2F$ whose address was never probed. There are $`2^{2F}`$ candidates **for each word**, with disjoint sets for different words. Turn on exactly these raw addresses among the new addresses through $p$. Recompute the true summaries in increasing length order, then freeze through $p$.

The recomputed assignment was among the trials. On that trial each actual computation agrees step for step, since no new raw positive was queried, every summary answer agrees and the fixed prefix is unchanged. This induction handles arbitrary adaptive queries and deterministic processing. Indirect dependence of the summaries on the new raw words is allowed. Thus some input of length $`h\in S`$ fails within $p$ steps. Since $`F(h)\le F(H)`$, this also defeats the smaller clock claimed for that input.

Use the least eligible $H$ and a fixed effective order for all finite choices. Only words at selected **input lengths** ever receive positive raw addresses. After the stage the next input length selected is greater than the new cutoff $p$, which exceeds $H+1$. In particular longer payloads for old words, and all payloads for the skipped next length, remain negative if not already set. Later choices cannot affect even one bit through $p$ or alter any tested interval. The frozen cutoffs grow without bound, so computing stages until they cover any given address decides the oracle. No time bound is needed for this recursive construction. Every fixed machine faces infinitely many stages at unbounded lengths. This proves the separation.

## Which clocks always suffice

Let $T$ be a nondecreasing total computable positive integer function. For this fixed $f$ the following are equivalent.

1. For every recursive $A$ with $`\mathcal P(A)`$ and every $`L\in\mathrm{NE}^A`$, a deterministic machine with $A$ decides $`B_f(L)`$ in time $`2^{O(T(h))}`$.
2. $`F(H)=O(T(H)^2)`$.

The [upper bound](upper.md) proves sufficiency even without computability of $A$. If the ratio is unbounded, require also the following inequality in choosing $H$ at stage $j$, starting at $j=1$.

```math
 R=\lfloor\sqrt{F(H)}/8\rfloor\ge j\,T(H).
```

This remains an effective terminating search since all the other inequalities hold eventually. The selected failure has $`h\le H`$ and therefore $`R\ge jT(h)`$. Repetition defeats every constant multiplying $T$ in the exponent. This converse allows the constructed oracle to depend on $f$ and $T$. The basic counterexample for $f(h)=h$ already defeats all linear exponents without this modification.

In particular linear-exponent decision is forced across the stated oracles exactly when $`F(H)=O(H^2)`$. This is a cumulative restriction. For example, take $f(h)=h$ only at powers of two and $f(h)=1$ elsewhere. The extra cost through $H$ is at most a constant times the sum of squares of these powers, which is $`O(H^2)`$. Such rare narrow queries still admit linear-exponent tests. The very same narrow queries at every length give the separation.
