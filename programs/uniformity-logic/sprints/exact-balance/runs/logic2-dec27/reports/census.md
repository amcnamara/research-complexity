# What a mean prefix estimate must count

Supervisor · [Hour one](2026-12-27-185607-hour-01.md) · [Decision](../../../../../OBLIGATIONS.md) · Candidate, pending review

**At the first scale beyond truncation, the order of the individual data words can be removed.** One total for each description and each encoded length suffices. It sums over deadlines. The procedure producing those totals must be uniform, but the accuracy requirement below is pointwise in the fixed description. This gives a separate test of the gap in [DECIDE's field bounds](../tickets/l2-decide-scale/mass.md). It supplies neither an estimator at that precision nor a lower bound.

## The two resources

Assume the [published CLOCK image](../tickets/l2-clock/proof.md) in the ordinary model. A yes size is the size of one simple subcubic graph on which exactly half the singleton markings pass the same two-name sentence. Take $B(0)=0$. Write

```math
S(j)=2c(2j+4+(j+2)^d)^2,\qquad p=2d,\qquad \rho=1/(2p).
```

Here $c,d$ are fixed positive integers. Only $S(j)$ for $`j\ge1`$ can be yes. Write the canonical numeral of $j$ as $1y$. The answer is the bit for $`y=P(e)P(w)1^a`$ with $`P(v)=1^{|v|}0v`$. The header and rows of $e$ use CLOCK's unary numbers and malformed words reject. A valid word asks about acceptance within $2^a$ joint transitions, including initial acceptance. Fix $`k=|e|`$ and let $`A_e(r,a)`$ count the **words** of length $r$ with answer yes, once each regardless of multiplicity. Define

```math
T_e(\ell)=\sum_{\substack{r,a\ge0\\2k+2r+a+2=\ell}} A_e(r,a).
```

Empty sums are zero. With no advice or free preprocessing the following are equivalent.

1. One deterministic procedure on $1^X$ writes binary integers for all $`0\le N\lt X`$ in total time polynomial in $X$. At every sufficiently large dyadic horizon $`X=2^h`$, the mean absolute error against $`C(N)=\sum_{n=1}^N B(n)`$ is $`o(2^{\rho h}/\sqrt h)`$ as $h$ grows.
2. One deterministic procedure on $`(e,1^\ell)`$ writes a binary integer in time $`2^{O(\ell+k+1)}`$ on every input. For **each fixed valid** $e$ its error against $`T_e(\ell)`$ is $`o(2^{\ell/2}/\sqrt\ell)`$ as $`\ell`$ grows. The time constant is common to all descriptions. No common rate of convergence is required.

The reference order $`O(2^{\rho h}/\sqrt h)`$ is achieved by the short-history cutoff in [DECIDE's comparison](../tickets/l2-decide-scale/mass.md#a-polynomial-size-bound-on-all-short-histories). The strict improvement here can be arbitrarily slow. The [power-saving criterion](../tickets/l2-decide/fields.md) has a stronger hypothesis.

## From the table to one total

Use [DECIDE's two intervals](../tickets/l2-decide/fields.md#two-long-intervals-of-prefix-arguments) without a common answer assumption. Put $`J=2^\ell`$. The indices starting with $1P(e)$ form a bin $`[A,A+D)`$ of width $`D=2^{\ell-2k-1}`$ inside $`[J,2J)`$. Treat an impossible length directly. If $D=2$, the only possible tail is the one-bit encoding of the empty word at deadline one. This small case can be evaluated directly. For $`D\ge4`$ the next bin of the same width fits since a valid description contains a zero. Its table may be invalid.

Neither first quarter can contain a yes. Two zero bits after a table require the empty word and then violate the all-ones suffix. For $`J\le j\lt 2J`$, the gap $`S(j+1)-S(j)`$ lies between $`G=J^{p-1}`$ and $LG$ for $`L=4c(8+4^d)(2+d4^{d-1})`$, by factoring the square and bounding the increment of the inner power. Thus, with $Q=DG/4$,

```math
C(S(A+D)+i)-C(S(A)+i)=T_e(\ell)
\quad (0\le i\lt Q).
```

Choose $`h=p\ell+h_0`$ for a fixed integer offset making $`2^h\gt S(2J)`$. Take the rounded mean of these differences in the output table. All $2Q$ entries are distinct, so the error is bounded by one plus the table's total absolute error divided by $Q$. The ratio $`2^h/Q=2^{h_0+2k+3}`$ is fixed for each $e$. This proves the required little-o estimate. Writing the input, running the batch once, summing even its longest outputs and rounding take uniform single exponential time. For $`\ell\lt 2k+2`$ return zero.

## From totals back to a table

There are two independent errors. First make the pointwise accuracy summable over growing descriptions. Then bound the loss from delaying each complete bin to one position.

**Uniform clipping.** Compute the exact contribution $l$ from terms with $`(k+1)2^a\le\ell`$. Each word has at most $2^\ell$ padded row histories to check in this part, by [the row bound](../tickets/l2-decide-scale/mass.md). All work here fits $`2^{O(\ell+1)}`$ for a feasible bin. Let $w$ be the sum of $2^r$ over the remaining terms. Restrict the estimate to $`[l,l+w]`$. This can only reduce the error and bounds it by $w$. The sum of $`2^{-a/2}`$ above the cutoff is geometric, so for $`\ell\ge1`$,

```math
 w\le C_1\,2^{\ell/2-k}\sqrt{(k+1)/\ell}.
```

For completeness, the number $n_k$ of valid descriptions obeys $`n_k2^{-k}\le C_2(100/101)^k`$. At $z=101/200$ the unary integer field has weight $`u=z/(1-z)`$ and a move has weight $`v=z+z^2+z^3`$. Ignoring range constraints, each row on $t$ tapes has weight $`u^2(u^2v)^t\le u^4v\lt1`$. The four header fields fix the tape and row counts, so $`\sum_k n_k z^k\le u^4`$. This is where the actual table syntax matters.

Normalize the total absolute error of the clipped bins of length $`\ell`$ by $`2^{\ell/2}/\sqrt\ell`$. The part with $`k\ge K`$ is bounded uniformly by a constant times $`\sum_{k\ge K}(100/101)^k\sqrt{k+1}`$. For each fixed $K$ the finite remaining sum tends to zero. Hence the whole normalized error tends to zero. No choice of $K$ enters the machine.

**Location error.** For each bin put its clipped total at the single position $S(A+D)$. First imagine moving the true total there. In a row of data length $r$ the first $r$ tail bits are ones. Each such index is within $`D/2^r`$ of the right edge. Delaying one event changes the cumulative function on at most $`LGD/2^r`$ arguments, even when the horizon cuts through the bin. There are at most $2^r$ events in the row. With at most $`\ell+1`$ rows the total absolute loss is at most $`(\ell+1)LGD`$ per bin. The valid bins in one length band are disjoint by prefix framing, so their widths sum to at most $J$. Over $`\ell\le b=\lfloor h/p\rfloor`$, division by $2^h$ gives total mean location error $O(h+1)$. No larger band can contribute because $`S(j)\ge j^p`$.

Replacing those delayed true totals by their clipped estimates adds at most the sum of the absolute bin errors to the mean. This is $`o(2^{b/2}/\sqrt b)`$. Indeed $`\sum_{\ell=1}^b 2^{\ell/2}/\sqrt{\ell}=O(2^{b/2}/\sqrt b)`$ by splitting at $b/2$, and any fixed initial segment is negligible. Both errors therefore fit statement 1. Enumerate all feasible descriptions and bands, discard invalid ones, accumulate the delayed events below $X$ and write every prefix. This takes $`2^{O(h+1)}`$ total time, including the scalar calls and arithmetic. On other horizons a zero table suffices.

**Limit.** Individual deadlines can still be mixed in $`T_e(\ell)`$. Pointwise precision is not a convergence rate for varying descriptions. This equivalence does not convert a little-o gain to a fixed power gain. The same order loss occurs in a purely arithmetic description of the image. No graph lower bound is inferred.

## Separate consequence of a stronger premise

[The joint truth list](../tickets/l2-synth-density/density.md) is a different, conditional premise. Suppose a deterministic E-time procedure on $m$ lists a constant number of bit vectors covering all words through $m$ for the linearly complete $U$, with at least one vector simultaneously correct. Under the proposed density theorem, a **power saving** on a positive lower density of dyadic exponents would suffice.

Extend [SYNTH's bounded-ambiguity argument](../tickets/l2-synth-density/uniform.md) from finding one path to returning the exact number of accepting paths and their whole ordered list. The underlying technique is the parallel census of [Glaßer and Hemaspaandra, Theorem 2.6](https://arxiv.org/pdf/cs/0007025v1#page=3). No priority claim is made.

Fix a machine with $`M=2^{C(m+1)}`$ bounding branch time, canonical path bit length and number of accepting paths on every $m$-bit input. Use fixed-width choice indices and unique padding through $M$ bits, enlarging $C$ if needed. For $`1\le i\le j\le M`$ and $`1\le b\le M`$ ask whether **some** strictly increasing list of $j$ accepting paths has bit $b$ of path $i$ set. One NE predicate handles all these queries with explicit input and binary indices of total length $O(m+1)$. Checking all paths in one tuple costs at most a fixed polynomial in $M$. Reduce the queries to $U$ within one common linear bound.

Read all $j$ rows from each candidate for each $j$. Verify the reconstructed ordered tuple deterministically, including legal acceptance, padding and strict increase. Return the largest verified $j$ and its tuple, or zero and the empty tuple if none pass. Every verified list is a subset. At the true positive count the increasing list is unique, so the correct joint vector recovers every bit of it. At smaller counts the existential bits can mix different tuples. For paths `01` and `10` the one-row bit answers yield `11`, which is absent. Verification is essential. The zero case needs no positive query. All calls, at most a constant times $M^3$ bit readings, sequential scans and verification fit deterministic time $`2^{O(m+1)}`$.

No bound on accepting paths follows from the graph premise alone. Even relabelling a rigid graph can already give factorially many numbered witnesses at a size supplied in binary. The argument does not select the right table for arbitrary NE.

## Verification boundary

[Census.lean](Census.lean) uses Std for the difference error, clipping, discrete interval area and maximum of verified counts. [census.py](census.py) tests 1,170 bin patterns, 6,864 field events, 4,680 endpoint differences and 5,440 proposed rows over all 16 truth sets on two-bit paths. The bin tests mix actual headers and short abstract fields. The limits, syntax, cost arguments, class implications and compiler premise remain hand arguments. These tests check arithmetic and finite fixtures only.
