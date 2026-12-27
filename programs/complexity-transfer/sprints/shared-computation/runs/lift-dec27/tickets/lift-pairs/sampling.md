# Two-sided sampling with erasures and two recovery costs

This strengthens the supervisor's [two-sided extension at hour two](https://github.com/amcnamara/research-complexity/blob/2bcec6518a970bcfea5bb1be709df8788046ab58/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/reports/2026-12-27-052445-hour-two.md) of [the one-sided domain count](https://github.com/amcnamara/research-complexity/blob/151d41e3f1d019c5b9806af7c352762ab8c7d56a/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-sparse/transfer.md). The short masks below use bounded clause arity. The erasure guarantee is simultaneous over the two samples. The smaller of the two routing costs matters when the target is just the original sample.

Fix $`n\ge1`$, $`m\ge2`$ and $`M=2^m`$. Put $`r=\lfloor m/2\rfloor`$. Use $`X=[m]^n`$ and $Y$ the columns consisting of $n$ tables each with exactly $r$ ones. Write $`D(A,B)`$ for the cost on a full product of subsets and $`D_{\rm bal}=D(X,Y)`$. The search is for any false input clause. Use [the binary rectangle conventions](recovery.md), with no additional promise for these costs. All logs are binary.

## Uniform assertion

For $`1\le h\le n`$ set

```math
u_h=h(2m+\lceil\log(n+1)\rceil)+5,\qquad
S_h=\lfloor M/(128u_h)\rfloor .
```

Draw independent lists of length $M$ on the two sides from their uniform product laws. Except with probability at most

```math
\binom M2\left(\frac1{|X|}+\frac1{|Y|}\right)+
2n\,2^{M/128}\exp(-M/32), \qquad (1)
```

both lists are sets $A,B$ of distinct inputs and the following holds. For **every** unsatisfiable Boolean CNF of arity at most $h$, simultaneously for all $h$, take **any** $`A'\subseteq A`$, $`B'\subseteq B`$ of at least $`7M/8`$ elements each. If $`D=D(A',B')\le S_h`$, then

```math
\begin{aligned}
D(A,B)&\le Q_s D+Q_s(Q_s-1),\qquad Q_s=16(m+1)+1,\\[0pt]
D_{\rm bal}&\le Q_f D+Q_f(Q_f-1),\qquad Q_f=16(nm+1)+1 .
\end{aligned} \qquad (2)
```

Each upper bound is at most the corresponding $`Q^2D`$ for $`D\ge1`$. At $`m=\lceil(\log n)^3\rceil`$ the failure bound tends to zero because $`|X|=m^n`$ and $`|Y|=\binom mr^n\ge 2^n`$. The samples can be fixed before choosing the formula, graph or erasures.

## The two extension passes

Clip every rectangle to $`A'\times B'`$, with full root. Work from children to parents, leaving all column sides unchanged in the first pass.

* At a sink retain all rows of $X$ for which the answer works on its frozen columns. This is a box of allowed addresses, with restrictions on at most $h$ coordinates. With no frozen column every row works. A tautology on a nonempty frozen side allows no row, expressible by an empty mask.
* At a fork take every row whose available children between them cover the frozen column set of the fork. Its predicate depends only on the two enlarged child membership bits. Its truth table is determined by the three frozen sides.

Each enlarged row side contains its old side, by induction. Every local cover and sink condition holds on the enlarged rectangles. Intersect all row sides with the new root side $`E\subseteq X`$. This preserves every original row membership and preserves correctness.

Now freeze the resulting row sides, and extend columns into $Y$ by the same order. At a sink, for each literal fix the required falsifying value on all addresses attained there by the frozen rows. Use two flags per table cell, permitting simultaneous incompatible requirements. An empty row set imposes no conditions. Internal predicates again use just the two child bits. Intersect all column sides with the new root $`F\subseteq Y`$. The graph now works on $`E\times F`$, of the original size, with $`A'\subseteq E`$ and $`B'\subseteq F`$. Nothing is stored per incoming history.

For a graph of size at most $`S_h`$, remove disconnected nodes, put children first and root last, padding the beginning to $`S_h`$ slots if necessary. Each sink mask has at most $`((n+1)2^{2m})^h`$ codes using a dummy index for unused slots. Each fork has at most $`16 S_h^2`$ codes. Thus on either side separately there are at most $`2^{u_h S_h}`$ possible root predicates. This counts arbitrary frozen sides through the masks and truth tables, including the second pass after the data-dependent first pass. Clause names never enter the count. If $`S_h=0`$ the implication is vacuous.

A fixed predicate of density at most $`3/4`$ has probability at most $`\exp(-M/32)`$ of containing at least $`7M/8`$ sample entries by Hoeffding. Apply the union bound over the codes, both sides and the arities. Add the chance of repetitions. This proves (1) and gives $`|E|\gt3|X|/4`$, $`|F|\gt3|Y|/4`$ whenever the assertion is invoked.

## Routing back to a target product

For each of $Q$ independent copies use independent uniform permutations of the $m$ addresses in each coordinate. Send $`x_i`$ to $`\pi_i(x_i)`$ and move each table bit at $a$ to $`\pi_i(a)`$. Every decoded word is preserved. A fixed row maps uniformly into $X$ and a fixed balanced column uniformly into $Y$. Joint uniformity of a pair is unnecessary and in general false.

For a single target row, the chance that at most half the copies send it into $E$ is at most $`\exp(-Q/8)`$ by Hoeffding. The analogous failure probability for a column and $F$ obeys the same bound. Apply the union bound to the **target inputs**. For $`A\times B`$ there are $`2M`$ inputs in this sum, and for $`X\times Y`$ at most $`2^{nm+1}`$. With the respective odd $Q$ in (2) both bounds are below one. Fix passing permutations.

For each copy its row bit is one for membership in the pulled-back $E$. Its column bit is one for **nonmembership** in the pulled-back $F$. The majority of these bits is one on all target rows and zero on all target columns. Implement majority by insertion sorting with at most $`Q(Q-1)/2`$ comparators using an OR and an AND each. Associate to a wire the product of its one rows with its zero columns. At OR a one row can choose a one input and the column has both inputs zero. At AND a zero column can choose a zero input and the row has both inputs one. Thus each gate has a valid binary cover. Each input wire's rectangle is precisely the root of one inverse-image copy of the extended graph. Use that copy there, preserving every label and edge. Delete unused vertices if needed. This gives both prices in (2).

In particular, one does not join arbitrary two-sided rectangles by simply taking the union of the row sides and the union of the column sides. The majority construction verifies the cross pairs at every gate.

## Why balanced columns suffice

Write $`D_j`$ for the unrestricted full Index product with $j$ addresses. Restricting the balanced product to the first $r$ Alice addresses and filling each unrestricted $r$-bit Bob table to weight $r$ with new positions gives

```math
D_r\le D_{\rm bal}\le D_m .
```

There are at least $r$ spare positions, including for odd $m$. The maps are separate and all original decoded bits and legal occurrences are unchanged. In particular $`D_2\le D_{\rm bal}`$ once $`m\ge4`$. The ordinary full product and the balanced one need not have equal cost by this argument. For $m=2$ this padding alone reaches only one unrestricted address.
