# Width with a bound on table intervals along each path

[REDESIGN](../../../../../../OBLIGATIONS.md) · Candidate hand proof · [Read-once model](https://github.com/amcnamara/research-complexity/blob/2c3f0fc7d6bd03983a743dbe6257d005a9b5ea38/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-random-width/proof.md)

Let $`n\ge2`$, $`h=2^n`$ and $`D=2n`$. For all pairs of $n$-bit addresses $`x,i`$ and every $h$-bit table $V$ indexed from zero, return $`[x=i]V_i`$. Given a seed, layer and state, read one wire and move to the next layer according to the reply. Every path reads every wire exactly once. Count a table interval whenever a nonempty run of consecutive table reads begins, irrespective of which cells it visits. Cap this count separately on every path at

```math
K=\left\lceil n/\log_2 n\right\rceil .
```

Descriptions and the layer are free. Width includes all retained control and is the maximum across layers and seeds. Write $`W_{\mathrm{pub}}`$ for the minimum with success at least $`2/3`$ per input fixed before independent public coins, and $`W_{\mathrm{ex}}`$ for the minimum with exact deterministic outputs. Then

```math
(1/e-o(1))nK\ \le\ W_{\mathrm{pub}}\ \le\ W_{\mathrm{ex}}\ \le\ 16nK.
\qquad (1)
```

Both widths have order $`n^2/\log_2 n`$. Counting bits gives $`2\log_2 n-\log_2\log_2 n+O(1)`$ including rounding. No matching leading constant is asserted.

## Exact deterministic scan

Partition the positions, most significant first, into $K$ consecutive groups of positive sizes differing by at most one. This is possible since $`1\le K\le n`$. For a group of $c$ bits following $a$ earlier bits, put

```math
R=2^c,\qquad B=2^{n-a-c},\qquad
R\le 2^{\lceil n/K\rceil}\le 2n.
```

The construction scans the table in increasing order. At group entry exactly $a$ pairs of address bits have been read, together with the first $p$ table cells. Here $p$ is the start of the parent block selected by the preceding digits of $i$, a multiple of $`RB`$. Carry an agreement bit $f$ for all completed pairs.

Read this group's $c$ pairs consecutively, reading the bit of $i$ first in each pair and then its mate in $x$. Accumulate the digit $j$ of $i$ and update $f$ by conjunction with each comparison. A mismatch has no effect on the schedule. When this group is complete, enter a waiting state storing $`(j,f)`$ with its group label.

At a waiting gate let $t$ be the layer, equal to completed reads. The next table position is $`z=t-2(a+c)`$. While

```math
z\bmod (RB)\ne jB
\qquad (2)
```

read and discard $`V_z`$ and retain the waiting state. The initial position is $p$ and the first matching position is $`p+jB\lt p+RB\le h`$. So exactly $`jB`$ table cells are discarded. When (2) ceases to hold, the gate does the following in the very same layer.

* At a nonfinal group, read the **first bit** of $i$ of the following group and enter its pending comparison state. This implements group entry without a separate transition. Since $`p+jB`$ is a multiple of $B$, the next parent size, the invariant is preserved.
* At the final group $`B=1`$ and $`p+jB=i`$. Read $`V_i`$, save $`f\land V_i`$ and finish reading the table in order with position $`t-2n`$ thereafter. Output the saved bit, including when this was the last cell.

The invariant starts with $`a=p=0`$ and $`f=1`$. A nonfinal group contributes one interval if $`j\gt0`$ and none otherwise. The final skip, target and suffix form **one** nonempty interval, so all paths have at most $K$ intervals. All $`h+D`$ steps are single fresh reads. This includes every unequal pair of addresses.

Before a pair at offset $`0\le d\lt c`$, a ready state records $d$, the $d$-bit partial digit and $f$. Pending states instead hold the extended $`(d+1)`$-bit digit, whose low bit is the pending comparison. For each group, allowing even unused ready states costs at most

```math
2\sum_{d=0}^{c-1}2^d
+2\sum_{d=0}^{c-1}2^{d+1}+2R=8R-6
\qquad (3)
```

labels including all waits. Use disjoint labels over groups and two more for the answer. This pays for simultaneous waits at **all** earlier groups, giving the upper bound in (1). For example, with $`n=16`$ there are four radix-sixteen groups and a budget of 490 labels by (3). The all-ones index uses all four intervals.

## A counting lemma for variable address blocks

Consider a finite layered graph of width $w$ from a single source. Edges advance exactly one layer. Mark some vertices as tests. Unmarked vertices have at most one successor. Suppose each path has at most $D$ marked vertices, in at most $b$ maximal nonempty consecutive blocks of marks. Count all distinct reachable marked vertices, including those on paths that terminate early. Their number is at most

```math
D C(b,w),\qquad C(b,w)=\binom{w+b}{b}-1.
\qquad (4)
```

Choose one incoming edge of every reachable vertex except the source. The resulting spanning tree has the same vertices and width. Every path in it is a prefix of a graph path, hence respects both bounds. Use induction on $b$. With no blocks there are no marks. Otherwise discard the common unmarked prefix. If there is a first test, root the tree there. Count the first $D$ layers starting with that test crudely by $`Dw`$.

Cut the remaining tree at depth $D$, where the root has depth zero. Consider any cut vertex and a path from it containing a mark. From the root to the first such mark inclusive there are at least $`D+1`$ vertices. Some vertex strictly between the two marks must be unmarked, since there are at most $D$ marks on a path. Thus the cut suffix has at most $`b-1`$ marked blocks, even when the cut passes through the middle of a block. Suffixes without marks satisfy this too. This is why the cut can be at one common time despite different block lengths.

Order the subtrees rooted at the cut by **decreasing** last occupied layer, breaking ties arbitrarily. For the $j$-th subtree, each of the $`j-1`$ preceding subtrees occupies at least one vertex at every layer it uses. Their roots are simultaneous, their vertices disjoint, and paths to their last vertices cannot jump. Its width is at most $`w-j+1`$. There are at most $w$ roots. Induction, extending the sum by nonnegative terms, bounds the total by

```math
Dw+D\sum_{v=1}^w C(b-1,v)
=D\left(\binom{w+b}{b}-1\right)
\qquad (5)
```

using the sum of a column of Pascal's triangle. This includes the case of an empty cut. Charging width $w$ independently to every subtree would discard the simultaneous occupancy constraint.

## Restriction and replay

Fix a seed and a table. Keep the specified outgoing edge at each table read and both possibilities at each address read. Mark the latter. Every graph path from the source is realizable by some address pair. Indeed, an assignment realizing its prefix can be extended at the next fresh address wire by either bit. Repeatedly apply the full-domain freshness guarantee to completions, keeping the table fixed. This step requires the two addresses to be **independent choices**. Diagonal inputs will be used for decoding only.

Each path has exactly $D$ tests in at most $`b=K+1`$ address blocks. By (4), and also by the trivial binary tree bound of $`2^D`$ leaves after taking a spanning tree, the number of test vertices is at most $`L=DA`$, where

```math
A=\min\left\{2^D,\binom{W+b}{b}\right\}.
```

Return to the full restricted graph. Number the tests, allowing up to $L$ slots. Give the initial destination and, for each test, a coordinate and two reply destinations. A destination is the next test reached by following the unique table transitions, or one of two final answers. Pad unused entries. On $`x=i`$ only the coordinate matters, since both copies give the same bit. The number of possible reports is at most

```math
M=(L+2)\bigl(n(L+2)^2\bigr)^L.
\qquad (6)
```

Each report describes the answers for all common addresses on the given table and seed. Induction over the actual tests proves replay with at most $D$ steps. Edges omitted from the counting tree are restored here. No assumption on the union of scan starts has entered the argument.

## Public coins and growth

Use a uniform common address and an independent uniform table, both independent of the seed. The [parent report estimate](https://github.com/amcnamara/research-complexity/blob/2c3f0fc7d6bd03983a743dbe6257d005a9b5ea38/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-random-width/proof.md#random-access-with-error) gives $`h\le18\ln M`$. To see this directly, score each report by agreements minus disagreements with the table over all $h$ predictions, completing invalid reports arbitrarily. For a fixed report with score $Z$, independent fair table bits give $`\mathbb E\exp(Z/3)=(\cosh(1/3))^h\le\exp(h/18)`$. Summing over reports and using Jensen gives $`\mathbb E Z_*/3\le\ln M+h/18`$ for the selected report at each seed. Average over seeds. Success gives $`\mathbb E Z_*\ge h/3`$, proving the estimate. Average success on just this distribution suffices.

Since $`1\le L\le 2n\,2^{2n}\le2^{3n}`$, we have $`L+2\le2^{4n}`$ and $`\ln M\le\log_2 M\le4n+9nL\le13nL`$. Thus

```math
2^n\le468n^2\binom{W+b}{b}
\le468n^2\left(\frac{e(W+b)}b\right)^b.
\qquad (7)
```

The last inequality follows by retaining the term of degree $b$ in $`(1+b/(W+b))^{W+b}\le e^b`$. Equivalently,

```math
W\ge b\left(\frac{2^{n/b}}{e(468n^2)^{1/b}}-1\right).
\qquad (8)
```

Here $`b=n/\log_2 n+O(1)`$, so $`n/b=\log_2 n+O((\log n)^2/n)=\log_2 n+o(1)`$ and $`(468n^2)^{1/b}=1+o(1)`$. This proves (1). The extra factor of order $K$ over a count based only on $`W^K`$ comes from the progressively smaller widths in (5).
