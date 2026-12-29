# A smaller common affine rank at linear mass

**Counterexample.** Write $S$ for the number of first-link switches and $`K=\lceil\log_2 n\rceil`$. A single signed list with first-link failure sources, absolute mass $`O(S)`$, at most $K$ joint settings and $`O(\log_2 K)`$ ordinary bits per term suffices at rank

```math
r=\Theta\!\left(\frac{S}{K(\log_2 K)^2}\right)
=o\!\left(\frac{S}{K\log_2 K}\right).
\qquad (9)
```

Here ordinary bits are original lifted input bits. In particular we use no free tests on decoded raw sites.

## Input and selection

Use the [joint model](../bit-joint-helpers/products.md#model) at `8add699f30d268900e5fb960ce4c8911220ca79c`. Each term must include a complete lifted forbidden pattern. It may add original literals, affine reading literals and literals on one deterministic register with both polarities allowed. Require the weighted sum to equal one on **all** assignments of the original bits at consistent helper evaluation. Pay the absolute coefficients of all printed terms, also those inactive on a given setting. All affine readings have one common span.

Use [the generator](https://github.com/amcnamara/research-complexity/blob/ab31d097a0f201e4a3538f630ba4c8fdc12df86e/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary-sparse-cost/cost.py#L8-L57) at `ab31d097a0f201e4a3538f630ba4c8fdc12df86e`. Let

```math
m=\lceil\log_2(8n)\rceil,\quad M=2^m,\quad R=512(2m-1),\qquad S=RM/2.
```

The first link starts with $`2n+1`$ ones padded by zeros. After $R$ rows of two-input, two-output switches, compare the final word with consecutive pairs of the $`2n`$ activity bits, padded by zeros. Every nonconstant raw bit is the XOR of its own two original bits. All later links can be arbitrary. At every step $u$, a switch or one comparison, write $`e_u`$ for its integer input count minus output count, with the target as output. For each lifted local valuation $p$ of nonzero change the complete pattern has indicator $`C_{u,p}`$, so $`e_u=\sum_p e_u(p)C_{u,p}`$.

Take $`\ell,b`$ as in [equation (1)](intervals.md#coding-intervals). Reuse the [batch layout](../bit-affine-budget/batches.md#group-consecutive-levels-of-switches) at `445f5772c4eb338687d2c400dfc0ed4645c09be7`. In each copy split the two sweeps of label directions $`0,\ldots,m-1`$ and $`m-2,\ldots,0`$ separately into slabs of $`\ell`$ directions with a possibly shorter last slab. Within each slab vary $`\ell`$ bits including all its directions and fix the other bits in all ways. Each batch has $b$ positions and contains both ports of each of its switches on each side. Put the comparisons in consecutive aligned batches of $b$ positions, keeping target pairs together. This gives

```math
G=\left(512\left(\left\lceil\frac{m}{\ell}\right\rceil+
\left\lceil\frac{m-1}{\ell}\right\rceil\right)+1\right)M/b
=\Theta(S/(b\ell)).
\qquad (10)
```

At each batch $B$ let $`D_B=\sum_{u\in B}e_u`$. Internal wires cancel even on inputs with arbitrary local failures, giving the difference of the weights of two boundary words of length $b$. This gives $`|D_B|\le b`$. The total of the changes is $`2n+1-2\sum_i a_i`$ for raw activities $`a_i`$. The total is odd.

In a balanced binary tree on the batches, the parity of every subtree total is affine on the original bits. Expose just the left-child parity at each internal node. Descend from the root, left for one and right for zero. Each visited node has odd change. Let $`P_B`$ be the conjunction of readings on the path to $B$. Exactly one $`P_B`$ holds and its batch has odd $`D_B`$, so $`1\le|D_B|\lt b`$ there. The affine rank is exactly $`G-1`$. As in [the incidence argument (6)](../bit-joint-cell/rank.md#parities-and-offers) at `e5e55cc0101bef0e6e8853ed905ece324a549f91`, the wires join the steps in a connected graph by the first complete sweep. Contracting steps to batches preserves connectivity. The incidence map on the free wires realizes every even parity difference by paths. Hence the batch parities realize every odd vector. The fixed root and left readings reconstruct that vector and there are $`G-1`$ readings. Equations (1) and (10) give (9).

## Print a fixed list

Compute the [code in (3) and (4)](intervals.md#coding-intervals) for the signed change at the reached batch. The one exposed register holds a sign, a band prefix and the low index bits $v$ within that band. Write $`L_{j,\sigma}`$ for the literals selecting band $j$ and sign $`\sigma`$. It leaves precisely the index bits free. Within a band use the zero tests $`Z_U(v)`$ and the coefficients $`c_{j,a,U}`$ from [equation (6)](intervals.md#share-each-coefficient-over-all-intervals-in-the-band).

For every batch make the following ordinary expansion of its boundary difference.

```math
D_B=\sum_{h\in I_B}\epsilon_h A_h,\qquad
\epsilon_h\in\{-1,1\},\quad |I_B|\le4b .
\qquad (11)
```

For an entering bit the sign is positive, for a leaving bit negative. A constant zero contributes nothing, a constant one the empty conjunction. A variable bit with lift $`(x,y)`$ contributes the two disjoint conjunctions $`(1-x)y`$ and $`x(1-y)`$. Repeated targets are separate summands on the same two bits. Thus each $`A_h`$ tests at most two ordinary bits.

Print the following for each batch $B$, step $`u\in B`$, forbidden pattern $p$, sign $`\sigma`$, band $j$, $`1\le a\le s_j`$, index mask $U$, and **ordered** tuple $`(h_1,\ldots,h_{a-1})\in I_B^{a-1}`$.

```math
\begin{aligned}
&(-1)^{a+1}\sigma^a e_u(p)c_{j,a,U}
\prod_{i=1}^{a-1}\epsilon_{h_i}\\[0pt]
&\qquad {}\cdot C_{u,p}\,P_B\,L_{j,\sigma}\,Z_U(v)
\prod_{i=1}^{a-1}A_{h_i}.
\end{aligned}
\qquad (12)
```

For $`a=1`$ there is one empty tuple. Remove contradictions and duplicate literals within a conjunction. In particular overlap with the forbidden pattern uses the original bits of that very pattern. This never increases the charge computed below. Keep the complete forbidden pattern as the source. Other ordinary literals need no separate source. The register and path tests take the same consistent readings in every row.

For an arbitrary lifted assignment, only the reached batch, sign and band can contribute. The sum over the source patterns and steps gives one factor $`D_B`$, including changes of two and both signs. The tuple sum gives $`D_B^{a-1}`$ by distributivity, allowing repetitions. The masks supply $`E_a(v)`$. Hence the full sum is

```math
\sum_{a=1}^{s_j}(-1)^{a+1}E_a(v)(\sigma D_B)^a
=H_v(|D_B|)=1 .
\qquad (13)
```

The last equality holds since the magnitude is one of the points (4). This is a pointwise identity. There is no independence assumption, distributional approximation or random choice.

## Pay for the entire list

There are at most 256 lifted failure patterns per switch with absolute change at most two, and 16 per comparison with absolute change at most one. Use (11) and [the full band prices (7)–(8)](intervals.md#the-mass-calculation). Before collecting equal terms the absolute coefficient sum is bounded by

```math
2\left(\sum_{u,p}|e_u(p)|\right)\sum_{j=0}^J Q_j
\le4(512S+16M).
\qquad (14)
```

Here the leading two pays for both signs. The $Q_j$ already sum over **all** masks, degrees and ordered boundary tuples. This charges terms jointly even when an index mask is empty and appears at every setting in a band.

Put $`s_*=\max_j s_j\le\ell/8`$. There are $`R_j`$ masks in band $j$, one per subset of its low bits. Thus a bound on the number of terms is

```math
(256S+16M)K s_* (4b)^{s_*-1}
=S\,2^{O((\log_2 K)^2)} .
\qquad (15)
```

Each uses at most $`8+2(s_*-1)`$ ordinary bits plus $`\lceil\log_2 G\rceil+k`$ other literals. The coefficient denominator divides $`b!`$ and the extra local coefficient costs at most one additional magnitude bit. Counting $`O(\log n)`$ bits per indexed literal and $`O(b\log_2 b)`$ bits per rational, the printed length is $`S\,2^{O((\log_2 K)^2)}=S^{1+o(1)}`$ bits. Generation uses polynomial time in $n$ by the finite coefficient calculation and these loops. The list price in (14) is real absolute mass. The number of terms and the bit length are separate costs.

## Physical definitions

Decode all batch boundaries by binary XOR gates, counting even repeated occurrences. Also compute the affine boundary parities by XOR. Weight a word by balanced pairwise additions of counts. At level $h$ the $`b/2^h`$ additions of $`O(h)`$ bits use $`O(h)`$ binary gates each by ripple carry. Compare and subtract the two counts. This gives $`O(b)`$ gates at depth $`O(\ell^2)`$ per batch, including the sign and full magnitude with any fixed sign at zero. XOR the child parities and multiplex the two internal signed counts on the left parity at each tree node. This adds $`O(\ell G)`$ gates and depth $`O(\log G)`$.

Encode just the root count. For a band with positive lower endpoint its index $v$ is obtained by subtracting the lower endpoint and shifting right by $`\log_2(2s_j)`$ bits, since the magnitude is odd. For the core use the magnitude shifted right one. Comparisons with the fixed endpoints, routing the appropriate low bits and setting the fixed prefixes use $`O((J+1)\ell)`$ additional binary gates and at most $`O((J+1)\ell)`$ depth, even sequentially. Define arbitrary defaults for out-of-range counts. The root is always odd on consistent inputs.

Only the $`G-1`$ affine readings and the final $k$ bits enter (12). In particular the uncompressed signed count is internal to the definition circuit. All definitions together, including the registers at intermediate nodes, take

```math
O(bG)=O(S/\log_2 K)
\text{ binary gates and input incidences},\qquad
O(\ell^2+\log G)=O(\log n)\text{ depth}.
\qquad (16)
```

The printed occurrences in (15) are additional. This construction concerns consistent substitution only. It makes no assertion about identities on wrong gate rows.
