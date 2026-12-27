# Repeated address reads under a cap on table runs

[REDESIGN](../../../../../../OBLIGATIONS.md) · Candidate proof · [Weighted prefixes](Weighted.lean) · [Finite lower bound](Uniform.lean) · [Exact upper bound](Padding.lean)

Let $`n\ge2`$ and put

```math
h=2^n,\qquad D=n^2,\qquad N=h+D,\qquad K=\left\lceil n/\log_2 n\right\rceil .
```

Compute $`[x=i]V_i`$ for all pairs of $n$-bit addresses $`x,i`$ and all $h$-bit tables $V$. On each input and seed, query one wire per layer, every table wire exactly once, and all address wires in exactly $D$ address probes, with repetitions allowed. Permit at most $K$ maximal nonempty runs of table reads, with any cell order. The seed, current layer and state name the next wire. Its reply determines the successor. The description and layer are free. All control and output count in maximum width $W$ over layers and seeds.

Write $`W_{\rm pub}`$ for the minimum with success at least $`2/3`$ per input fixed before independent public coins, and $`W_{\rm ex}`$ for the exact deterministic minimum. Then

```math
(1/e-o(1))\,nK\ \le\ W_{\rm pub}\ \le\ W_{\rm ex}\ \le\ 16nK.
\qquad (1)
```

In particular both optima are $`\Theta(n^2/\log_2 n)`$. For $`n\ge1024`$ the explicit lower bound is $`n(K+1)/7`$. The [read-once optimum](https://github.com/amcnamara/research-complexity/blob/eda226422d428139976991bdf2aaa2f9cef40f40/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-path-intervals/proof.md) has the same order under this cap. The [uncapped reread result](https://github.com/amcnamara/research-complexity/blob/c3d5a28b33a7af5513a99d3e753a6229c2467d1d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-reread/README.md) has order $`n/\log_2 n`$. Rereading alone gives no unbounded saving with the cap imposed.

## Why a single budget fails at a merge

Write $A$ for an address probe and $T$ for a table read. In each example read the high bit of $i$ first, take the indicated prefix, merge at a common layer and state, then read that same bit again at the start of the suffix. The strings include both of these probes.

| $n$ | High bit | Prefix | Suffix |
|---|---|---|---|
| 3 | 0 | $AT$ | $`A^8T^7`$ |
| 3 | 1 | $AA$ | $`A^6TAT^7`$ |
| 5 | 0 | $ATATAA$ | $`A^{21}T^{30}`$ |
| 5 | 1 | $ATTTTA$ | $`A^{22}TAT^{27}`$ |

These are exact full-domain programs with unrestricted width. Every prefix address probe reads the same high bit. Prefix table reads discard distinct cells in the opposite half, starting at $`h/2`$ on zero or at zero on one. Forget everything at the merge. In the suffix read all of $i$ then all of $x$, so its first $`2n`$ gates include the repeated high bit. Use every other $A$ for padding. The repeated bit identifies the discarded cells. Scan their complement in increasing order, saving the answer at the selected cell. All schedule decisions can be implemented from the layer and the retained bits.

For $`n=3`$, each real path makes nine probes and two table runs. At the merge, a prefix minimizing probes alone chooses $AT$. Combining this with the suffix for one gives eight probes and **three** table runs. The reverse splice makes ten probes. For $`n=5`$ the zero prefix followed by the one suffix makes **27 probes and four runs** against the actual limits of 25 and three. The mixed paths are in the union of diagonal runs for any fixed table. They violate consistency of the two high-bit replies. Also, the two real prefixes at the merge have consumed different numbers of table cells. The read-once argument identifying the remaining set from a state and layer fails here.

## One weight for both constraints

Fix a seed and table. Mark the address gates. Keep both replies at marks and the unique prescribed transition at every table gate. Vertices include their layers, and the terminal layer is unmarked. Arbitrary graph walks may be inconsistent. Put

```math
b=K+1,\qquad H=Db.
```

Give an edge from $u$ to $v$ weight

```math
[\,u\text{ marked}\,]+D[\,u\text{ marked and }v\text{ unmarked}\,].
\qquad (2)
```

The weight charges one per probe and $D$ extra when an address block ends. In a real prefix ending **just before a probe**, every earlier block end starts a nonempty table run. There are at most $K$ such ends and at most $`D-1`$ earlier probes. Thus every real probe vertex has a path to it of weight at most $`D-1+DK=H-1`$. This argument only needs the two upper limits on actual diagonal paths. Table freshness and full address coverage are unnecessary for this step. The lower bound counts only table starts strictly after layer zero.

Let $`d(v)`$ be minimum weight from the root to $v$, allowing inconsistent walks. Retain reachable vertices with $`d(v)\lt H`$ and edges satisfying $`d(v)=d(u)+\mathrm{weight}(u,v)`$ between them. Every retained vertex is still reachable. A shortest path to it has shortest prefixes by additivity, all with cost below $H$. In particular **every probe needed by the decoder survives**.

Every path in the retained graph has at most $H$ marks and at most $b$ marked blocks. To see this, stop just before its last mark. The weight so far telescopes to the distance there, strictly below $H$. All earlier marks have been charged one each and all earlier completed blocks have been charged $D$ extra. There can be at most $`H-1`$ earlier marks and at most $`b-1`$ earlier blocks. This includes marks with no surviving outgoing edge. The counting graph may still mix inconsistent replies. Enlarging the depth bound from $D$ to $H$ costs only a polynomial factor while retaining the block limit.

This is the change to the [shortest-prefix proof](https://github.com/amcnamara/research-complexity/blob/c3d5a28b33a7af5513a99d3e753a6229c2467d1d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-reread/lower.md#a-spanning-tree-for-counting). It also permits keeping the final address block, so that the graph need never decide whether the table is exhausted.

## Count the tests, then restore the transitions

The [separated-layer cover](https://github.com/amcnamara/research-complexity/blob/b5181a4c3640bdc0265590c440cef74754e6fe21/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/interval_cover.md#covering-the-marked-layers) now covers all the relevant test times by $`\binom{W+K}{K}`$ windows of $H$ consecutive layers. That argument previously assumed the path budgets on the entire counting graph. Here the hypothesis holds after weighting and pruning. For the report use the accompanying [vertex count](https://github.com/amcnamara/research-complexity/blob/eda226422d428139976991bdf2aaa2f9cef40f40/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-path-intervals/proof.md#a-counting-lemma-for-variable-address-blocks), proved as follows.

Choose one surviving incoming edge for each retained nonroot vertex. The resulting tree has the same vertices. With width $w$ and at most $c$ marked blocks, the number of marks is at most

```math
H\left(\binom{w+c}{c}-1\right).
\qquad (3)
```

Induct on $c$. With zero blocks the claim holds. Strip the common unmarked prefix, possible because unmarked vertices have at most one successor. If a mark remains, take it as root at depth zero and charge the first $H$ layers at most $`Hw`$ marks. Cut at depth $H$. Any path to a mark at or after the cut has already left the first block before or at the cut, as otherwise it has at least $`H+1`$ marks. The cut subtree thus has at most $`c-1`$ remaining blocks, even when the cut bisects a later block.

Order the cut subtrees by decreasing last occupied layer. Every earlier subtree occupies at least one vertex at every layer in the current one. The trees are disjoint and no path can jump. Subtree $j$ therefore has width at most $`w-j+1`$. Applying the induction hypothesis and extending the sum to all widths from one to $w$ gives (3) by

```math
Hw+H\sum_{v=1}^w\left(\binom{v+c-1}{c-1}-1\right)
=H\left(\binom{w+c}{c}-1\right).
```

Use $`L=H\binom{W+b}{b}`$ slots to number the retained marks. **Restore the original transitions** for decoding. A destination is a numbered mark or an output bit. Give the initial destination, then for each slot give the address coordinate and two reply destinations. At the root and after each reply follow the original deterministic table transitions to reach the next probe or output. If a probe lacks a number, put a default output. Pad unused slots. On a diagonal input $`x=i`$ the address coordinate suffices for either copy. The repeated replies are consistent because the decoder has one address.

Induction on the actual history shows that no default is used. Every next probe on that input was proved to have a number, including probes whose actual incoming edge was deleted for counting. Thus every diagonal answer of the seeded program is reproduced within $D$ probes, errors included. The program never skips a layer. Its report decoder may skip deterministic stretches. The number of reports for a fixed seed is at most

```math
M=(L+2)\big(n(L+2)^2\big)^L .
\qquad (4)
```

## Price the report

For one uniform address and an independent uniform table, pointwise success implies average success at least $`2/3`$. The input law is common to all seeds. For each fixed report, score its vector of $h$ diagonal predictions by agreements minus disagreements with the table. Complete invalid reports arbitrarily. For a fixed vector its score $Z$ satisfies $`\mathbb E\exp(Z/3)=(\cosh(1/3))^h\le\exp(h/18)`$ by independence and the exponential series. For the score $`Z_*`$ of the chosen report, Jensen and a sum over all reports give $`\mathbb E Z_*/3\le\ln M+h/18`$ at each seed. Averaging over seeds gives $`\mathbb E Z_*\ge h/3`$, so $`h\le18\ln M`$. No seed is required to be accurate individually.

If $`L\ge h`$, then $`h\le126nL`$ directly. Otherwise $`L+2\le2^{2n}`$ and $`\ln M\le\log_2 M\le 2n+5nL\le7nL`$. Hence

```math
2^n\le126n^3 b\binom{W+b}{b}
\le126n^3 b\left(\frac{e(W+b)}{b}\right)^b .
\qquad (5)
```

The last inequality keeps the degree $b$ term of $`(1+b/(W+b))^{W+b}\le e^b`$. Rearranging,

```math
W\ge b\left(\frac{2^{n/b}}{e(126n^3 b)^{1/b}}-1\right).
\qquad (6)
```

Since $`b=n/\log_2 n+O(1)`$, we have $`n/b=\log_2 n+O((\log n)^2/n)`$ and $`(126n^3 b)^{1/b}=1+o(1)`$. This gives the lower side of (1).

**Explicit constant.** For $`n\ge1024`$ put $`d=\lfloor\log_2 n\rfloor`$. Induction from $`d=10`$ gives $`7(d+1)^2\le2^d`$. From $`2^n\le n^K\le 2^{(d+1)K}`$ we have $`n\le(d+1)K`$, so $`7(d+1)\le K`$. Thus $`126n^5 b\le n^7\le2^b`$. By minimality of $K$, $`n^{K-1}\lt2^n`$. Multiply (5) by $`n^2`$ to get $`n^b\le2^b\binom{W+b}{b}`$. Taking roots gives $`nb\le 2e(W+b)\le6(W+b)`$. Since $`n\ge42`$, this implies $`nb\le7W`$.

## Exact implementation

Prepend $`D-2n`$ ignored probes of the high bit of $i$ to the [balanced scan](https://github.com/amcnamara/research-complexity/blob/eda226422d428139976991bdf2aaa2f9cef40f40/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-path-intervals/Balanced.lean). This is nonnegative even at $`n=2`$. Stay in the initial state and subtract the known prefix length from every subsequent layer number. No counter or extra state is needed.

Split both addresses from most significant to least significant into $K$ groups of sizes differing by at most one. The radix of each group is at most $`2^{\lceil n/K\rceil}\le2n`$. Read each group in pairs, the bit of $i$ and then its mate in $x$, accumulating the current digit $j$ of $i$ and an agreement bit for all comparisons so far. The schedule ignores mismatches. The table order is increasing.

For a group of radix $R$ ending after $a$ pairs, let $`B=2^{n-a}`$. The next table index at group entry is a multiple $p$ of $`RB`$, initially zero. After the pairs, at relative layer $t$, the next index is $`z=t-2a`$. Discard one table cell per layer until $`z\bmod(RB)=jB`$. This first occurs at $`p+jB`$. That index is aligned for the next group. Use the matching gate itself to read the first bit of the next group, dropping the previous digit. In the last group $`B=1`$ and the matching gate reads $`V_i`$. Retain its conjunction with agreement, read the remaining cells and output the retained bit.

Each earlier group contributes at most one nonempty table run. The last skip, target and suffix form a single run. There are exactly $D$ address probes covering both copies, and every table cell occurs exactly once. Per group, the proper prefixes with the agreement bit and either no pending bit or a pending bit cost $`6(R-1)`$ labels. Waiting costs $`2R`$ more. Even allowing disjoint spaces for every group and two output labels gives $`W\le K(16n-6)+2\le16nK`$. This proves the upper side of (1).
