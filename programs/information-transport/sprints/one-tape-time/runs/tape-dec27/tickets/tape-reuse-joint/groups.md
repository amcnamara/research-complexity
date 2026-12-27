# Dropping a small number of shuffled comparisons

**Converse at the same scale.** For every fixed $`\delta\gt2`$ there are uniform deterministic acceptance tests in the [joint model](joint.md) with all of the following properties.

* Each contains the corresponding full equality test. The first test is unchanged.
* For sufficiently large powers $`m=2^d`$, the intersection has size at most $`2^{m+\delta m/d}`$.
* Starting from blank, the delayed-selector decider takes $`O(1+N^{2-\alpha})`$ total steps for some fixed $`\alpha\gt0`$ on every input of actual length $`N`$, including malformed words.

Thus slack of order $`m/d`$ in the logarithm is the right order for a general intersection criterion. The range $`1\le\delta\le2`$ remains open here.

## Group by the value at a moving minimum

Choose a fixed rational $`0\lt\rho\lt1/4`$ with $`2/(1-2\rho)\lt\delta`$. Use

```math
w=\lfloor(1-2\rho)d\rfloor,\quad r=\lfloor\rho d\rfloor,\quad
k=4\lceil\log d\rceil,\quad p=w+r,\quad h=w-k+1 .
```

Work at large enough $`d`$ that $`1\le k\le w`$ and $`p\lt d`$. At the finitely many smaller lengths use the original tests.

Write each index in $`d`$ bits, most significant first. In its first $`w`$ bits find the leftmost least substring of length $`k`$ under a fixed order specified below. Read the $`k+r`$ bits starting **there** as the group key $`G(i)`$. This depends only on the first $`p`$ bits. It is constant on ordinary chunks of $`B=2^{d-p}`$ consecutive indices. A given key occurs at most

```math
U=h\,m/2^{k+r}
```

times by a union bound over possible starting positions. We care about equality of keys. Their numeric distance is irrelevant.

Rotation from $`i`$ to $`\pi(i)`$ moves the window by one. If the same physical substring wins the two successive windows, both keys coincide. Consider uniform $`i`$ and a uniformly ordered set of the $`2^k`$ possible strings. The two windows together contain $`h+1`$ candidate positions. Any two length-$`k`$ strings at distinct positions agree with probability $`2^{-k}`$, including overlaps. At separation $`a\lt k`$ equality forces period $`a`$ on $`k+a`$ bits, leaving $`a`$ free. Charge one failure on every repeated-string window pair. When all strings are distinct, the winner on the union is uniform among the positions. Only the two endpoints can prevent a common winner. The expected fraction charged is at most

```math
\frac{2}{h+1}+\binom{h+1}{2}2^{-k}
=\left(\frac{2}{1-2\rho}+o(1)\right)\frac1d . \qquad (5)
```

This is the distinct-substring case of [Golan and Shur, v2, Lemmas 1–2](https://arxiv.org/pdf/2410.16968v2#page=3) on minimizers. The repeat bound deliberately overcharges.

**Computing one order.** Give strings ranks from least upward, breaking all choice ties by ordinary lexicographic order. A repeated case is always charged. A distinct case containing a ranked string is decided by its first ranked string. Every remaining case has conditional expected charge $`2/(h+1)`$. Try every possible next string and fix one minimizing the sum of the conditional expectations. Their average is the current sum, so the final charge satisfies (5). This calculation can enumerate all $`2^{w+1}`$ possible combined windows afresh per trial. The denominator $`h+1`$ is common, the rank table has polynomial size in $`d`$, and the window, totals, comparisons and loops use polynomially many cells and steps per case on one tape. Construction time is $`2^{w+1}\mathrm{poly}(d)`$ including trials. No random choice or advice is needed. This rule defines the language uniformly.

## The two tests

Keep the identity test intact. Require $`z_i=y_{\pi(i)}`$ only for $`i`$ outside

```math
J=\{i:G(i)\ne G(\pi(i))\}.
```

The intersection has exactly $`2^{m+|J|}`$ elements because precisely the $`z`$ positions in $`J`$ are unconstrained once $`y`$ is chosen. By (5), $`|J|\le\delta m/d`$ eventually. In the other direction $`|J|\ge(1-U/m)m/d`$. Indeed a random low-bit replacement after rotation never changes a key, since $`p\lt d`$. In the [independent endpoint walk](joint.md#many-coordinates-must-split), the expected number of key changes is $`d|J|/m`$ and the endpoints differ with probability at least $`1-U/m`$.

## Paying for the layout

Make a row of the $`2^p`$ chunks in order of key, then original chunk number. Each chunk has $`B`$ cells with fixed tracks for $`x,z,y`$ and flags. Equal-key chunks occupy an interval of length at most $`U`$. A half chunk of source indices maps in order to either the even or the odd positions of a single target chunk. This follows from $`B`$ even, the two halves of the address space ending on chunk boundaries and the expression for $`\pi`$. In particular each half chunk is wholly omitted or wholly retained.

Use the following implementation, adapting the [earlier tape layout](../tape-reuse-bit/layout.md) at `8823a59b578298269f006289ad6f15560eaf31de`.

1. Count and check the header, including the power test, and compute the ranks. Mark the row by moving a counter along the tape, allowing $`\mathrm{poly}(d)`$ work per cell. For any original chunk, find its position by counting smaller pairs of key and number over all chunks in scratch space. Once computed, mark a requested interval or cell by a row traversal, moving a separate counter track with local sweeps. A constant number of such operations costs $`O(m\,\mathrm{poly}(d))`$.
2. Place the interleaved data, then $`y`$, a whole chunk at a time, pausing the input for positioning. Accumulate the result of the identity test when placing $`y`$. Save two flags for the two test results. There is one placement per chunk per stream.
3. For each source half chunk, compute the target chunk and skip the comparisons if the keys differ. Otherwise mark both ranges, with traversal flags on separate tracks even if they overlap. For each comparison carry one bit between the two marked cells, return, and advance the two flags by one and two cells respectively. Stop at the marked ends. The row order of the chunks tells which way to traverse, and within the same chunk a scan of that chunk also suffices. Each comparison costs $`O(U)`$ after range preparation. Charge the full row again when changing ranges.
4. Read or retain the actual selector, require the marker immediately afterward and output its test result. Reject truncation, bad headers and extra bits, draining as needed.

The total on a full input is bounded by

```math
O\left(2^{w+1}\mathrm{poly}(d)+m\,2^p\mathrm{poly}(d)+mU\right)
=O\left(m^{2-\rho}\mathrm{poly}(d)\right).
```

Counting a malformed header with a moving counter costs $`O(1+N\log(2+N))`$. After a valid header $`N\ge m`$, also on truncated inputs. One may take $`\alpha=\rho/2`$. The same construction that limits crossing groups now allows all expensive comparisons between groups to be dropped.

## Finite checks

Run `python3 -B groups.py`. The program tests 65,792 data and omission-set cases at $`m=2,4`$. Six scaled layouts with independently varied parameters through $`d=18`$ check the conditional expectation score, occurrence and change bounds, partner ranges, physical spans and alignment of retained comparisons. The [raw address test](tables.md) uses those same layouts. These finite checks use indexed arrays. The uniform implementation and cost are the argument above.
