# Fix the table and count the reachable address tests

[REDESIGN](../../../../../../OBLIGATIONS.md) · Candidate lower bound · [Exact parent](https://github.com/amcnamara/research-complexity/blob/baafb0a7a88536c643a2e229730a9315e2312640/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-width/width.md)

## Claim

Let $`n\ge1`$, $`h=2^n`$. Each input consists of arbitrary $n$-bit addresses $`x,i`$ and an arbitrary table $`V\in\{0,1\}^h`$. The answer is $`[x=i]V_i`$. The public seed is independent of the input. For every seed, a deterministic layered branching program reads one fresh wire at each step and reads all wires on every input. The layer and transition description are free. Width $W$ bounds the number of states, including control, at any layer for any seed. Wire choice may depend on all information in that state.

If success on each input is at least $`2/3`$, then

```math
W\ge 1+\frac n6-\frac 13\log_2(468n^2).
\qquad (1)
```

Together with the [deterministic scan of width at most](https://github.com/amcnamara/research-complexity/blob/efed0836d760da8d2e23002878329ee6597da2ae/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-adaptive/adaptive.md) $`6n+4`$, this gives optimal width $`\Theta(n)`$ and retained bits $`\log_2 n+O(1)`$.

The lower bound only needs average success $`2/3`$ on the following distribution, fixed before drawing the seed. Choose a uniform diagonal address $`a=x=i`$ and independently choose the whole table uniformly. We allow a seed to lose every unequal comparison and to fail on its own subset of diagonal requests.

## A width bound after fixing the table

Fix a seed and a complete table $V$. Keep both outgoing edges at every address test but only the successor specified by $V$ at every table read. Keep just the reachable nodes, distinguishing layers even for identical state labels. **Use two independent addresses when forming this graph.** Every path prefix is feasible. Starting with no address bits specified, extend the assignment at each address read by its selected reply. The next wire is fresh by the full input contract applied to any completion with this table. Induction gives at most $`D=2n`$ address tests on every path, including paths whose two addresses disagree. A restriction to consistent copies comes later.

Here is the counting fact used on this graph. Allow any finite number of layers and one source, with every edge going to the very next layer. Mark test nodes, each with at most two children. Every unmarked node has at most one child. If the width is at most $W$ and the number of marks on every path is at most $D$, then the total number of reachable marked nodes is at most

```math
K=D L(D,W),\qquad L(D,W)=\sum_{0\le j\lt W}\binom{D}{j}.
\qquad (2)
```

Choose one incoming edge for every reachable node except the source. Following these edges backwards terminates at the source, giving a spanning tree on the same nodes. A node may lose both children. Leaves can occur at different layers. Use this tree **only to count nodes**.

The tree has at most $`L(D,W)`$ leaves. To see this, induct on its height. A chain has one leaf. At the first split the root of that split is marked, and each child subtree has budget at most $`D-1`$. Order the subtrees by their last occupied layer, breaking ties either way. The earlier ending subtree has width at most $`W-1`$. The later ending subtree has at least one node throughout the lifetime of the earlier one, since a path to its last layer passes through every intermediate layer. The subtrees are disjoint. Hence the leaf bound follows from

```math
L(D-1,W-1)+L(D-1,W)=L(D,W)
```

by Pascal's rule. A split needs $`D\ge1`$ and $`W\ge2`$. Every marked node lies on at least one root-to-leaf path, and each such path contains at most $D$ marks. This proves (2). In particular, the number of steps spent on table reads is absent from the bound.

## A single report for all diagonal queries

Go back to the **original reachable graph** with all its merges. Number its at most $K$ address nodes. Bypass every table-only stretch by following the unique successor until the next address test or a terminal answer. Use $`K+2`$ possible destinations, the numbered tests and the two output bits. Send the initial destination and, for each of $K$ slots, the address coordinate and both successor destinations. Pad unused slots arbitrarily. On a diagonal input either address copy gives the same bit, so there are only $n$ possible coordinate labels. The report alphabet has size

```math
M=(K+2)\bigl(n(K+2)^2\bigr)^K.
\qquad (3)
```

The report depends on the table and seed alone. For each request $a$, follow the indicated tests using the bits of $a$. The reported successors include the effect of every time-dependent table operation along that input's path. Repeating this for at most $D$ tests gives exactly the program's output on $`(a,V,a)`$, including any error. The decoder needs no clock and the report need not reconstruct the table order.

## Random access with error

Write $`B(V)`$ for this report at the fixed seed and $`g_m(a)`$ for the prediction from report $m$, completing any invalid code arbitrarily. Let $`Z_m(V)`$ be the sum over the $h$ addresses of $`+1`$ for agreement of $`g_m(a)`$ with $`V_a`$ and $`-1`$ for disagreement. For a fixed $m$ these signs are independent and fair. For $`\lambda\gt0`$, convexity and summation over possible reports give

```math
\exp\bigl(\lambda\mathbb E_V Z_{B(V)}(V)\bigr)
\le\mathbb E_V\sum_m \exp\bigl(\lambda Z_m(V)\bigr)
=M(\cosh\lambda)^h
\le M\exp(h\lambda^2/2).
\qquad (4)
```

The last inequality follows by comparing the power series term by term. Independence is used for each fixed prediction vector before selecting a report. Take natural logs, then average over seeds. Under the common input distribution the average score is at least $`h/3`$. Taking $`\lambda=1/3`$ gives

```math
2^n=h\le18\ln M.
\qquad (5)
```

No fixed seed has to succeed on all requests. The same proof at average success $`1/2+\epsilon`$ yields $`2\epsilon^2 h\le\ln M`$ by taking $`\lambda=2\epsilon`$ for positive $`\epsilon`$.

## Growth

With $`D=2n`$, we have $`1\le K\le2n\,2^{2n}\le2^{3n}`$ and $`K+2\le 2^{4n}`$. Using (3), $`\ln M\le\log_2 M\le 4n+9nK\le13nK`$. Thus

```math
2^n\le468n^2 L(2n,W).
\qquad (6)
```

By the binomial theorem, for $`0\lt z\le1`$,

```math
z^{W-1}L(2n,W)\le (1+z)^{2n}.
```

Take $`z=1/8`$. Since $`(9/8)^4\lt2`$, we have $`L(2n,W)\le2^{3(W-1)+n/2}`$. Substitution in (6) proves (1).

**Scope.** The counting and reporting argument also works if fixing the table and seed permits arbitrary deterministic transitions between tests, including repeated table use, provided they advance one layer at a time and every resulting graph path has the stated test budget. The bound applies to the number of tests on a path even when it exceeds the number of distinct address coordinates. A free jump to an arbitrary later layer would invalidate the simultaneous occupancy step. No inference for unrestricted computation follows.
