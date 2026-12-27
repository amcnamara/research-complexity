# What it costs to vary the start of a table scan

**Supervisor deduction for hour two · `redesign` · candidate.** The [fixed-order argument](https://github.com/amcnamara/research-complexity/blob/7d84eb8f976947716068f00724563be178cca5e0/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-permutation/permutation.md#one-report-for-all-diagonal-queries) tabulates intervals. The [adaptive scan](https://github.com/amcnamara/research-complexity/blob/3f971151ae29a793f2d7c3c2f56d48c42c8ebb23/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-adaptive/adaptive.md) can start its final interval at a different layer for each query. Counting the union of possible starting layers gives a tradeoff even when the program also chooses which table cell to read next.

## Statement

Let $`h=2^n`$ and $`N=h+2n`$. On unrestricted $n$-bit addresses $x,i$ and an $h$-bit table $V$, answer $`[x=i]V_i`$. Fix each input before public coins and require success at least $`2/3`$ on each. The seed, layer and current state specify one wire, its bit determines the next state, and every path reads all $N$ wires once. Layer, computation and descriptions are free. Count peak retained bits $s$ including control.

For a fixed seed take the union, over **all inputs**, of the layers where a maximal nonempty interval of table reads begins. Count layer zero if applicable. Write $L$ for the size of this union. Several states or wire names at the same layer count just once. For an integer $`K\ge1`$ impose $`\mathbb E L\le K`$. For every fixed $`0\lt\epsilon\lt1`$, uniformly for $`1\le K\le 2^{(1-\epsilon)n}`$, the optimum is

```math
s_*(n,K)=n-\log_2 K-\log_2 n+O_\epsilon(1).
```

The upper bound even meets the cap for each seed. A bound on intervals along each input path alone is much weaker. Every path has at most $`2n+1`$ intervals, yet the unrestricted adaptive scan uses only $`O(\log n)`$ bits.

## Lower bound with adaptive exits

Use the uniform table and an independent uniform index with $`x=i`$. Put $`u=\max(s,1)`$ to allow a final answer state and $`W=2^u`$. For each seed the set of possible start layers is public, by exhaustive enumeration if necessary. Given $V$, for **each** of these layers and each entering state, run through table tests until the first address test or termination. Record the exit layer and resulting state. An unreachable entry or an entry already requesting an address may have a default record. If a seeded program has unspecified transitions, complete them arbitrarily off its valid paths.

These records require at most

```math
L W \big(u+\lceil\log_2(N+1)\rceil\big)
```

bits. A decoder knowing the index runs both addresses itself, consulting exactly one record at the beginning of each table interval. Because the exit layer is supplied, the next address query can depend on the table. Induction gives the original answer. Reachability for a particular input need never be tested by the decoder.

Conditional on the public seed, the record length is fixed and the table has $h$ independent fair bits. Given seed and report, the sum of the conditional entropies of the bits is at most $`hH_2(1/3)`$ after averaging. Indeed each bit has a predictor with error at most $`1/3`$ over the uniform table and seed, so its binary error indicator has at most this entropy. Subadditivity bounds the joint conditional entropy. Hence

```math
(1-H_2(1/3))2^n
\le 2^u\big(u+\lceil\log_2(N+1)\rceil\big)\mathbb E L.
```

When $`s\le n`$ the factor in parentheses is $`O(n)`$. Greater costs already suffice for the claimed lower bound. This part holds for every $K$. It uses neither input-independent intervals nor a permutation chosen in advance. It does use one common table for all the diagonal questions.

## Upper bound by selecting a subtable

Write $`r=\max(0,\lfloor\log_2(K/3)\rfloor)`$, $`d=n-r`$ and $`B=2^d`$. Then $`d\ge\epsilon n`$. Use a leading comparison of $r$ pairs of address bits, one ordinary scan on the chosen subtable and a final sweep of any remaining table cells. The first phase uses the [adaptive comparison](https://github.com/amcnamara/research-complexity/blob/3f971151ae29a793f2d7c3c2f56d48c42c8ebb23/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-adaptive/adaptive.md#why-the-scan-hits-the-selected-entry) up to depth $r$.

1. For bit $k$ from one through $r$, read $`i_k`$. If it is zero compare $`x_k`$ immediately. Otherwise discard the next $`2^{n-k}`$ unused table bits in increasing order and then compare. Keep the agreement flag, depth and pending bit only. In a pending state at layer $t$, numbering reads from zero, the next table position is $`j=t-(2k-1)`$. Compare when $`j\bmod 2^{n-k+1}=i_k2^{n-k}`$. This works because the incoming position is a multiple of $`2^{n-k+1}`$. There are $`O(r+1)`$ labels. For leading index value $v$, this phase ends at layer $`2r+vB`$, with table positions below $`vB`$ consumed. No prefix value is stored.
2. Read the remaining $d$ bits of $x$, then the next $B$ table cells, then the remaining $d$ bits of $i$. This is the single-interval case of the [block construction](https://github.com/amcnamara/research-complexity/blob/7d84eb8f976947716068f00724563be178cca5e0/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-permutation/permutation.md#a-single-order-attaining-the-bound). Set $`\ell=\max(0,\lfloor\log_2 d\rfloor-1)`$. The first $`d-\ell`$ suffix bits of $x$ name a block of $`2^\ell`$ cells. Keep the name until its block begins, replace it by that block, then select the offset using the last $\ell$ bits of $i$. Both the name and block fit in $`d-\ell+O(1)`$ bits. Also XOR a public independent uniform two-bit vector per suffix position for each one seen there, using the same vector for the two addresses. Output the selected bit only on leading agreement and a zero XOR. Equal addresses work exactly. A suffix disagreement passes with probability $`1/4`$. All paths, including mismatches, finish every read.
3. Keep the answer and sweep remaining cells in order. At this point all address bits have been consumed, so the next cell has index $`t-2n`$.

The second phase needs to know its local layer. Its possible start layers are spaced by $B$ and it lasts $`B+2d\le2B`$ reads. At most two of those half-open intervals cover a layer, and if two do, their indices are consecutive. Store just the parity of $v$ on entry, computed from the public entry layer. It and the current layer recover the exact start and local time. The phase flags and leading equality cost a constant. Distinct phases can reuse memory, so width is $`O(r+1+2^d/d)`$. For $`d\ge\epsilon n`$ this costs $`d-\log_2 d+O_\epsilon(1)`$ bits, as required.

At most $`2^r-1`$ internal prefix nodes can start a skipped half. There are at most $`2^r`$ middle scans and $`2^r-1`$ final nonempty sweeps. Thus $`L\le3\cdot2^r-2\le K`$ for $`r\gt0`$, and $L=1$ for $r=0$. These are counts over the full input domain.

## Checks and boundary

Run `python3 -B programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/start_layers.py`. The [control](start_layers.py) checks 3,586 schedules over all 36 prefix lengths for $`1\le n\le8`$, distinct wires, start counts, local time recovery and the selected diagonal cell. It exhausts 57 nonzero suffix differences through length five. The full argument is by hand. Constants may depend on $\epsilon$. The estimates leave open the optimum when the union approaches the full range and under unrestricted adaptive order. The public layer number is indispensable to this implementation. No claim about priority, timed machines or circuits follows.
