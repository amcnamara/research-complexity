# The sharp saving with a local list bound

**MERGE · Conditional price and adverse decision test.** In the [preliminary model](matching.md) put $`\ell=\log_2 s`$ and $`H=s\ell`$. Observe the preliminary outputs and an initial segment of the query DAG closed under query predecessors. Let $`Q_0`$ count just its queries with raw pins, and $`a_i`$ those reading block $i$. Thus $`\sum_i a_i=Q_0\le Q=O(L)`$. We can also observe any deterministic function of these signals instead. Call the resulting value the record.

Assume the following uniform guarantee. For every set of at most $`\lceil H\rceil`$ blocks and every fixing of the other blocks, the number of positive inputs per record is at most $`2^{o(H)}`$. The exponent is uniform in these choices. This follows, for example, from any of the following stronger conditions.

* A **global** positive list of that size, as in the [supervisor's three-pin comparison](https://github.com/amcnamara/research-complexity/blob/062e28b934dbd979a349f8a0d1d680cd782620d6/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-100944-lists.md#matching-conditional-price-at-the-square).
* At most $`2^{o(H)}`$ reference words per record covering all the positives of that record within Hamming distance $`o(s)`$. Indeed within $`\lceil H\rceil B`$ positions the log size of each ball is $`o(s)\log_2(1+\lceil H\rceil B)=o(H)`$. The global list of distinct tables may be much larger.
* The observed record determines the input on positives, as it does when a circuit exposes sufficient full projections and their local words.

Let $U$ count positions unseen by ordinary preprocessing. Then
```math
 N-2S\ \le\ U\ \le\ (1+o(1))\frac{B}{H}Q_0+o(Ls). \qquad (15)
```
For [the partial matching](matching.md), observe the XOR outputs and the unmatched code digits, before the flags. Its positive fibers have **two** references of radius $`O(n\log n)`$, each obtained from one representative, the second by complementing the paired positions. For $`\lfloor cL/H\rfloor`$ unmatched whole blocks with fixed $`c>0`$, $`Q_0\le(c+o(1))L`$ and $`N-2S=U=(c+o(1))LB/H`$. Thus (15) is tight including the leading coefficient on $`Q_0`$. The bound also gives the sharp order $`\Theta(Ls)`$ of the possible saving in this restricted model even when the entire query transcript is used as the record. No optimal leading constant in terms of **all** calls is inferred.

## Records of groups with few readers

Write $`U_i`$ for the untouched suffixes in block $i$. Partition the prefixes into regions by fixing all but $`h=\lceil2\ell\rceil`$ bits. There are at most $`L/s^2`$ regions. For any set $T$ of blocks in a single region with
```math
 \sum_{i\in T}(a_i+1)\le H/32
```
we must have
```math
 \sum_{i\in T}|U_i|\lt B/\sqrt{s}. \qquad (16)
```

Indeed otherwise there is a support of this size among the $`2^{h+m}`$ varying labels in the region. Apply the [paid row lookup](patch.md#shared-lookup-on-the-quotient) on these $`h+m`$ bits, **without** a paired copy. Use the same parameters $`a=\lceil\ell\rceil`$, $R$, $u$ and slack convention there, with $`g=h+m-a+1=3\ell+\log_2\ell+O(1)`$ output bits in place of $m$ and $`M=R\lfloor s(u-C)/(gR)\rfloor\sim s/3`$. An affine map of the short labels and an equality test on the long fixed prefix cost $`O(\ell^2+n)`$. The other terms in the lookup bound are unchanged in order. The mean number of available positions in a permuted row is at least $`B/(2^a\sqrt{s})=\Omega(\sqrt{s}\ell)`$. Selecting a single available position per good row yields at least
```math
 2^{(1/6-o(1))H}
```
positive inputs supported there, by the same variance and choice count. The positions marked one can always be chosen inside the actual untouched sets, so no membership check for those sets is needed in the witness.

Every such input has the same preliminary outputs. All recorded answers are determined by the at most $`H/32`$ answers of direct readers in $T$, by induction in topological order. Other blocks are fixed to zero, and $`|T|\le H/32`$. The log count cannot exceed $`H/32+o(H)`$ under the local list hypothesis. This proves (16).

In each region pack the blocks with $`a_i+1\le H/64`$ in any order, closing a group when the next block would exceed $`H/32`$. Every nonfinal group has cost greater than $`H/64`$. Hence the untouched positions in these blocks total at most
```math
 \frac{B}{\sqrt{s}}\left(\frac{64(Q_0+L)}{H}+\frac L{s^2}\right)
 =o(Ls).
```

## Remaining blocks

If $`a_i+1\gt H/64`$ and $`|U_i|\le B/128`$, then $`|U_i|\le B a_i/H`$ eventually. Among these remaining blocks suppose instead $`|U_i|\gt B/128`$, so the single block version of the lookup gives $`2^{(1-o(1))H}`$ positives supported on its untouched positions, using $`g=m-a+1`$ and row mean $`\Omega(s\ell)`$. Equivalently omit the second prefix from [the original two-block construction](https://github.com/amcnamara/research-complexity/blob/584f270cc5aa0108cfe9d90b2cfc9d8d01c32570/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-mixing/lower.md#a-shared-word-on-any-large-set-of-suffixes). Its witness cost cannot increase. Thus $`a_i\ge (1-o(1))H`$ uniformly by the same record argument. Now $`|U_i|\le B\le (1+o(1))Ba_i/H`$. Summing proves (15).

The positive test only needs a zero exterior. In particular a larger saving would force a single full transcript with $`2^{\Omega(H)}`$ positives on at most $`H/32`$ blocks of one small region, or already on one expensive block along a subsequence.

## Why a single decision does not force these lists

There is an exact redesign at the same asymptotic charges in which the **entire** query transcript has large positive lists even after fixing all but one block. Start with the matching circuit leaving $`\lfloor L/H\rfloor`$ whole blocks uncovered, with $R$ now denoting this collection of blocks. The ordinary stage ignores them. Add two queries per block. One reports nonzero content, the other whether this block is nonzero and the table given by this block alone with zero elsewhere belongs to $Y$. Aggregate to test whether the input is zero or has just one nonzero block and that block is in $R$. Use the precomputed decision in that case, with acceptance for the zero table. The count saturated at two, location in $R$ and the OR of the nonzero accepting flags take constant-width states, $`O(L/B+1)`$ combining calls and $`O(n/\log n)`$ depth.

On this branch every direct reader of the original query circuit replaces its raw bits by zero **inside the query**, under one extra shared control bit. Its preliminary signals already equal those of zero. On all other inputs run unchanged. Include all the queries even on the special branch. This is exact and adds $`O(L)`$ queries, $`O(N)`$ pins, no ordinary gates and $`O(n/\log n)`$ depth. For each fixed uncovered block every nonzero positive supported in that block gives the same complete run. The single block count above gives $`2^{(1-o(1))H}`$ such inputs, despite the common zero exterior.

Thus an exact decider need not exhibit the premise of (15), even at this ordinary price, including on the very blocks contributing the saving. This redesign does not refute such a premise for a suitably chosen representative **among** deciders at each achievable price, or prove a gap between the conditional and unconditional optima.

## Checks

[profiles.py](profiles.py) tests 9,840 packings and 131,072 decisions for 32 small catalogues. All 64 prescribed nonzero single-block fibers have one transcript, with up to seven positives in one. I also replayed the [supervisor's parity-list control](https://github.com/amcnamara/research-complexity/blob/062e28b934dbd979a349f8a0d1d680cd782620d6/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-100944-lists.py), which checks a different unrestricted query layout. It matched 1,638,400 decisions, with 3,025 false acceptances for validity alone and 5,852 when dropping validity from reconstruction. The local list implication, constants, synthesis, asymptotic price and redesign are hand calculations.

```sh
python3 -B programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-preprocess/profiles.py
```
