# A prefix gain at every large horizon

CLOCK · [Decision](../../../../../../OBLIGATIONS.md) · [Tail calculation](Tail.lean) · [Finite tests](tail.py)

**Claim.** Under the exact CLOCK image and the [critical per-table promise, equation (14)](https://github.com/amcnamara/research-complexity/blob/d3071c7f6fefe476c6b5a1b960767eb9b6caca3c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-deficit/critical.md#one-hypothesis-and-one-estimator), one deterministic unary polynomial batch achieves

```math
 z_h=O\left(2^{-(\log_2 h)^\alpha/32}\right)
 \quad\text{at every sufficiently large integer }h .
 \qquad (1)
```

This is conditional on the critical guarantee. It uses the address construction, without needing its optimality. I also give a transfer from fractions on a smaller range of deadlines for use in the converse. The arguments are candidates for review.

## Conventions

Take fixed rational $`2/3\lt\alpha\lt1`$. Write $`L(t)=(\log_2 t)^\alpha`$ for $`t\ge1`$. The [published layout](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language) and its [review under the compiler premise](https://github.com/amcnamara/research-complexity/blob/3d7716e17bb40eb0935bfe503e2a9d3b9e0b287c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-layout/review.md) specify the following image, assumed here. For the fixed complete sentence let $B(n)$ test existence at size $n$ of one simple undirected graph of maximum degree three with exactly half its singleton markings successful. Set $B(0)=0$. For fixed positive integers $c,d$ put

```math
 S(i)=2c(2i+4+(i+2)^d)^2,\qquad
 p=2d,\qquad \rho=1/(2p).
```

Only sizes $S(i)$ for $`i\ge1`$ can succeed. For the canonical binary numeral $1y$ of $i$, success there is exactly CLOCK acceptance of $`y=P(e)P(w)1^a`$, where $`P(v)=1^{|v|}0v`$. Invalid encodings reject. The literal table $e$ has length $k$, the binary word $w$ length $r$ and the nonnegative exponent $a$ gives deadline $`H=2^a`$. All one-sided heads start at zero. The first tape carries the input, all others start blank. Count each word once for existence of a jointly legal accepting path through $H$, including time zero and the last tick. A left exit fails even on that tick. Denote this count by $`A_e(r,a)`$ and its fraction by $`p_e(r,a)=2^{-r}A_e(r,a)`$.

A batch receives only $`1^X`$ and writes binary integers $`\widehat C_X(t)`$ for every $`0\le t\lt X`$ in total time polynomial in $X$. Following [the shell normalization](https://github.com/amcnamara/research-complexity/blob/fe49b77c93c24cb32c90f7ce7ee544ca8d4f69b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-shell/forward.md#objects-and-quantifiers), define

```math
 C(t)=\sum_{n=1}^t B(n),\quad
 E(h)=2^{-h}\sum_{t=0}^{2^h-1}|\widehat C_{2^h}(t)-C(t)|,\quad
 z_h=\sqrt h\,2^{-\rho h}E(h).
 \qquad (2)
```

Write $`\mathcal P_b`$ for the existence of one such procedure with $`z_h=O(2^{-bL(h)})`$ for every sufficiently large $h$. The guarantee averages positions within one horizon. It has no exceptional horizons. Cross-horizon agreement is unnecessary. All algorithmic statements use one deterministic machine with common constants and onset for the entire stated range. No advice, random samples, graphs or free calls are supplied.

## A joint budget for source bits and precision

Set $`\lambda=-\log_2 x`$ where $`x^3(1+x)=(1-x)^2`$ and $`0\lt x\lt1`$. Fix rational $`\eta\gt0`$ with $`\lambda\eta\lt1`$. The premise is a gap procedure on $`(1^l,V)`$ with total time $`2^{O(l+1)}`$. In every sufficiently large shell $`2^j\le l\lt2^{j+1}`$ for **each valid table** of at most $`\eta j`$ bits, allow $`O(2^{\lambda\eta j-j^\alpha})`$ wrong promised replies. The required reply is zero for a fraction at most $1/3$ and one for a fraction at least $2/3$, at deadline $`2^{\lfloor(1+\eta)\log_2(l+1)\rfloor}`$. In between, either bit is allowed.

Use the [individual copies and sample populations](https://github.com/amcnamara/research-complexity/blob/d3071c7f6fefe476c6b5a1b960767eb9b6caca3c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-deficit/critical.md#buying-repetitions-without-an-exact-real-constant) with **precision depending on the literal source length**. For $`N\le r\lt2N`$ with $N$ dyadic set $R=r+1$, $`j=\log_2(4N)`$. Write

```math
 n_j=\lfloor j^\alpha\rfloor,\quad T_j=\lfloor15n_j/16\rfloor,\quad
 U_j=\lfloor31n_j/32\rfloor .
```

On $`(1^r,1^a,e)`$ we obtain a dyadic fraction estimate, in total time $`2^{O(R)}`$, satisfying simultaneously for large $r$

```math
 k\le T_j,\qquad 2^a\le R^{1+\eta/2}
 \quad\Longrightarrow\quad
 |\widehat p-p_e(r,a)|\le 2^{k-T_j}.
 \qquad (3)
```

Here is the adjustment to the fixed quarter budgets in the earlier equation (15). Compute $`t_j=\lambda\eta j+O(1)`$ rounded safely down as in [the previous bisection](https://github.com/amcnamara/research-complexity/blob/d3071c7f6fefe476c6b5a1b960767eb9b6caca3c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-deficit/critical.md#buying-repetitions-without-an-exact-real-constant). An upper bracket for $x$ of width $`j^{-2}`$ and comparisons by integer powers suffice. Take

```math
 s=t_j-U_j,\qquad Q=2^s,\qquad g=T_j-k+2,\qquad
 q=2^g,\qquad M=2q^2.
 \qquad (4)
```

Use $`r_0=r-(r\bmod Q)`$, the $Q$ lengths $`l=4r_0+t`$ for $`0\le t\lt Q`$, and recover $`r=Q\lfloor l/(4Q)\rfloor+(r\bmod Q)`$. Eventually $Q$ divides $N$ and these are distinct lengths in the one indicated shell. Each threshold $`1\le i\lt q`$ uses its own **unchanged** table. It stores frames of $k,a,s,g$, the $k$ literal source bits, the $s$ residue bits and the $g$ bits of $i$. The frames use binary numerals with a one-bit zero. The address length is at most

```math
 s+k+g+O(\log j)
 \le \lambda\eta j-j^\alpha/32+O(\log j).
```

By [the polynomial loader, equation (11)](https://github.com/amcnamara/research-complexity/blob/d3071c7f6fefe476c6b5a1b960767eb9b6caca3c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-deficit/bank.md#full-charge) its full literal test costs the address length divided by $`\lambda`$, plus $`O((j\log j)^{2/3})=o(j^\alpha)`$. This includes the fixed continuation, initial symbol test and all passive triples on the auxiliary bank. The table fits $`\eta j`$. The promised error count divided by $Q$ is $`O(2^{-j^\alpha/32})`$. The slack on both sides is uniform in $k$.

For specificity accept on prefix `10` and reject on `11`. On first bit zero use the known-symbol loader and ignore both prefix bits in the sample. The [two-bit split](https://github.com/amcnamara/research-complexity/blob/242f9edc38ab63f11f1f432c670230e6501ef736/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-payload/shell.md#keeping-the-promises-when-only-half-the-words-load) suffices since different labels need not be distinguished for this implication. Take the next $r$ bits as a mask and the following $r+M-1$ as a sequence. Exclusive-or the mask with each of its $M$ consecutive windows of length $r$. The [pair argument](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/bit.md#from-a-seed-population-to-forced-replies) gives uniform pairwise independent words, even with overlap. Indeed prescribed words at offsets $`u\lt v`$ determine the next $r$ sequence bits after the first $v$ and determine the entire mask. Count repeated words by index. The sample success fraction has variance at most $1/(4M)$, so a deviation at least $1/q$ has probability at most $1/8$. Require at least $2iq$ successful indices. On the active half the event has fraction at most $1/8$ for $`p_e\le(i-1)/q`$ and at least $7/8$ for $`p_e\ge(i+1)/q`$. Overall the respective bounds are $5/16$ and $11/16$.

The test selects $2iq$ indices with legal histories. For each selected word it replays [one whole sequence of joint rows across every tape projection](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/table.md#one-shared-row-sequence), including the last boundary check. This is an existential event, with no history supplied to the deterministic estimator. The unused bank can remain parked on blanks. Since $Q=o(N)$ and $`M=2^{O(j^\alpha)}=R^{o(1)}`$, the $2r+M+1$ required bits fit. The [sequential sweep charge](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/table.md#charging-the-sweeps) gives

```math
 j^{O(1)}+(M+1)(R+H)j^{O(1)}=o(R^{1+\eta})
```

ticks on every branch. Thus the test works at the actual varying deadlines. A strict majority is correct for each forced threshold without any multiplication of its error allowance by the number of thresholds. Divide the last threshold voting one, or zero if none, by $q$. Its distance to the truth is at most $2/q$ even with arbitrary intervening votes. Listing, writing, using and reading the $`Q(q-1)=2^{O(j)}`$ calls of length below $8N$ cost $`2^{O(R)}`$ in total. Use bounded scans following $`1^r`$ and defaults off range or on explicit failed size tests. Floors of rational powers use integer comparisons. No asymptotic onset needs to be computed.


## Charging every literal spelling

The [pointwise power-rate comparison](https://github.com/amcnamara/research-complexity/blob/ddd15b13c4e46fdd42beb96066d3bc0491b0c94a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-rate/rates.md#from-uniform-mixed-totals-to-the-batch) uses a uniform mixed error followed by interpolation. Here we keep the factor $`2^{-k}`$ in the population of the complete bin until the final summation. In combination with (3) this gives the coefficient in (1).

Write $`n(k)`$ for the number of **ordered valid literal strings** of length $k$. Duplicate instructions, different spellings and invalid paths in otherwise valid descriptions must all be allowed in this price. Put $z=64/125$ and $`D=2z=128/125`$. Then

```math
 D^{30}\gt2,\qquad
 \sum_{k\ge0} (k+1)n(k)z^k\lt\infty .
 \qquad (5)
```

Indeed for variable $v$ near $z$ one unrestricted triple has mass $`F(v)=v^3(1+v+v^2)/(1-v)^2`$ by the unary read, write and move fields. At $v=z$ we have $`F(z)\lt1`$ and $`z^3/(1-z)^2\lt1`$. Count each row-count bit with its row. The two unary state fields and $d'$ triples on that row have total weight, with this bit, $`v^3F(v)^{d'}/(1-v)^2\lt1`$ still at some fixed $`v\gt z`$. Dropping index constraints only increases the count. Sum the three other unary header integers, the row-count terminator and a geometric series over ordered rows. The resulting sum of $`n(k)v^k`$ is finite. Boundedness of $`(k+1)(z/v)^k`$ proves (5). This is a strict interior use of [the raw weight formula](https://github.com/amcnamara/research-complexity/blob/d3071c7f6fefe476c6b5a1b960767eb9b6caca3c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-deficit/objects.md#raw-spellings). The semantic predicate ceiling is inapplicable to a sum of all the bins.

At band $`\ell=2k+2r+a+2`$ write

```math
 T_e(\ell)=\sum_{2k+2r+a+2=\ell} A_e(r,a),\qquad
 W(\ell)=2^{\ell/2}/\sqrt\ell .
```

Use the [charged short-history part](https://github.com/amcnamara/research-complexity/blob/aaf0162b402d2512ded54f3cad21c1728e96e53d/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-scale/mass.md#a-polynomial-size-bound-on-all-short-histories) exactly on $`(k+1)H\le\ell`$. The row count is at most $k$, so padded histories including a stop have at most $`2^\ell`$ possibilities per word in this region. The joint checks and the word population together cost $`2^{O(\ell+1)}`$ per bin and count a word once. Use rounded estimates clipped to $`[0,2^r]`$ on the rest. A missing estimate can be replaced by zero. This gives error at most $`2^r`$ for the term, including outside the simultaneous guarantee.

For any nonempty subset of the remaining pairs with fixed $e,\ell$, suppose $m$ is the largest data length there. Its deadline $`H_*`$ is the smallest. The [capacity inequality](https://github.com/amcnamara/research-complexity/blob/ddd15b13c4e46fdd42beb96066d3bc0491b0c94a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-rate/rates.md#the-common-clipping-bound) is

```math
 \frac{\sum 2^r}{W(\ell)}
 \le\frac{2^{m+1}}{W(\ell)}
 =2^{-k}\sqrt{\ell/H_*}
 \le 2^{-k}\sqrt{k+1}.
 \qquad (6)
```

It uses at most one exponent per data length. For a long-deadline subset keep the middle expression. In particular no factor of $`\ell`$ is incurred.

For the analysis set $`T=T_{\lfloor\log_2\ell\rfloor}=(15/16)L(\ell)+O(1)`$. Use the following three bounds.

* For $`k\gt T`$ the full price in (6) suffices.
* For $`k\le T`$ and $`H\gt(\ell/4)^{1+\eta/2}`$ the middle expression costs $`O_\eta(2^{-k}\ell^{-\eta/4})`$. Its sum over strings is $`O_\eta(\ell^{-\eta/4})`$ by (5).
* For $`k\le T`$ and the other deadlines, $`2k+a=O(\log\ell)`$ so $`r\ge\ell/4`$ eventually. Then $`j=\lfloor\log_2 r\rfloor+2\ge\lfloor\log_2\ell\rfloor`$ and (3) applies, with fractional error $`O(2^{k-T})`$ including rounding. Multiply by (6).

Combining the first and third prices, the normalized error per spelling there is at most $`O((k+1)2^{-\max(k,T)})`$. For every $k,T$,

```math
 \frac{D^T}{2^{\max(k,T)}}\le z^{\max(k,T)}\le z^k .
 \qquad (7)
```

Sum (7) using (5). Because $`(15/16)/30=1/32`$, and every fixed inverse power of $`\ell`$ is smaller than the requested gain eventually,

```math
 \sum_e|\widehat T_e(\ell)-T_e(\ell)|
 \le O\left(W(\ell)2^{-L(\ell)/32}\right).
 \qquad (8)
```

Only feasible bins are used, with terms selected by computable length and deadline tests. The cutoffs in this proof of accuracy need not be known to the procedure.

## Placement and the cost of the whole batch

In $`[J,2J)`$, $`J=2^\ell`$, the index prefix $`1P(e)`$ defines a bin $`[A,A+B_0)`$ of width $`B_0=2^{\ell-2k-1}`$. Different frames are disjoint. Place its estimated total as a single jump at $`S(A+B_0)`$. Use bands through $`m_0=\lfloor h/p\rfloor`$ since $`S(i)\ge i^p`$. We justify the [right-edge placement](https://github.com/amcnamara/research-complexity/blob/7a8ec2e40dd724bdea53082bfa275ed605f4f07a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/census.md#from-totals-back-to-a-table) at the required rate.

A data length $r$ forces the first $r$ bits after the table frame to one. Each actual jump of this length travels at most $`C_0 J^{p-1}B_0/2^r`$ positions, using the fixed upper bound on successive polynomial gaps. There are at most $`2^r`$ such jumps. Restricting the arguments to $`0\le t\lt X`$ can only shorten their travel, including if the delayed location falls outside the horizon. The bin widths sum to at most $J$. Thus at $`X=2^h`$ the placement error in the mean is at most

```math
 2^{-h}\sum_{\ell\le m_0}C_0(\ell+1)2^{p\ell}=O(h+1).
```

The error from replacing delayed true totals by estimates is at most the sum of (8) over the bands. The lower half and any finite initial exceptions contribute $`O((m_0+1)2^{m_0/4})`$ by (6) and (5). In the upper half $`L(\ell)=L(h)+O(1)`$ uniformly since $p$ is fixed and $`0\lt\alpha\lt1`$. Sum the geometric growth of $`2^{\ell/2}`$ with $`\sqrt\ell=\Theta(\sqrt h)`$. This yields $`O(2^{\rho h}2^{-L(h)/32}/\sqrt h)`$, absorbing the other two terms. This proves (1) separately for each $h$.

There are $`2^{O(h+1)}`$ possible frames and terms. Even direct validation, listing, the exact short part, reading all outputs of the fraction calls, clipping and arithmetic polynomial in the bit lengths of those outputs fit $`2^{O(h+1)}`$ total time. Dyadics here may be returned as ordinary fixed-point numerals or rounded to denominator $`2^r`$. Accumulate the delayed totals and write **all** $X$ prefixes, with $O(h+1)$ bits each after clipping. Nonpowers of two may receive a zero array. This is one polynomial in unary $X$.

## A second input to the same calculation

For rational $`v\gt0`$ let $`m=\lceil\log_2 R\rceil`$, $`u_v(m)=\lfloor v m^\alpha\rfloor`$. Define $`\mathcal F_v`$ by a single deterministic dyadic estimator on $`(1^r,1^a,e)`$ in total time $`2^{O(R)}`$ with eventual simultaneous error at most $`2^{-u_v(m)}`$ for all

```math
 k\le u_v(m),\qquad 0\le a\le m+u_v(m).
```

Then $`\mathcal F_v\Longrightarrow\mathcal P_{v/30}`$. In the argument above take $`m_*=\lfloor\log_2\ell\rfloor-2`$ for large bands and $`T=u_v(m_*)`$. For $`k\le T`$ take the long-deadline tail to be $`H\gt 2^{m_*+T}`$. Its sum costs $`O(2^{-T/2})`$ by (6) and (5). On all smaller deadlines with $`k\le T`$, $`r\ge\ell/4`$ eventually and $`m\ge m_*`$. The simultaneous error including rounding is $`O(2^{-T})`$, hence also $`O(2^{k-T})`$. Use (7) with $`T=vL(\ell)+O(1)`$ and the same placement. This calculation works for every rational $`0\lt\alpha\lt1`$.

## Scope of the checks

[Tail.lean](Tail.lean) verifies the strict rational constants, (7), its finite weighted sum over arbitrary spellings and the integer budget in (4). [tail.py](tail.py) checks ordered description counts through 64 bits, 81 precision budgets, 11,718 subset charges, 39 equality cutoffs and 7,575 placement cases including 3,030 horizons inside the delay. The limits, table construction and end-to-end resources are hand arguments.
