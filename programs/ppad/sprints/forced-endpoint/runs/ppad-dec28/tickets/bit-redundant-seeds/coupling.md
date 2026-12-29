# Which transcripts can be coupled?

[Exchange proof](exchange.md) · [Width calculation](width.md) · [Finite checks](check_exchange.py)

## Exact replay for one preselected test

Fix the outside filling and two prescriptions of the changed fields. For a **fixed** adaptive algorithm or named test use the same decision tree on both fillings. Stop immediately before it queries a $w$-th distinct position of any one changed field, where $w=k/16$. At each earlier history the replies to new changed positions are fair on both sides. The reply at a previously read bit is already fixed. Each stopped or terminal path thus has the same probability under the two uniform fillings. Sample this path once and then complete the two words from their conditional laws. This is an exact coupling of the adaptive prefix. Whole target proposals and decoding are permitted in this argument provided all their probes are included.

There is a different quantifier when we see the filling first and then choose one accepting name among all possibilities. Such a selection need not be an adaptive algorithm of the same cost.

## Coupling after selection and the union bound it needs

Take finite equal-size fibres $X,Y$ with uniform laws. Fix a selector assigning to each $x$ a partial assignment $T_x$ of width at most $s$ that $x$ satisfies. For an ordered pair $x,y$ allow replay if $y$ satisfies $T_x$. The minimum possible failure probability in a coupling of the uniforms is

```math
\max_{A\subseteq X}\left(\frac{|A|}{|X|}-\frac{|N(A)|}{|Y|}\right),
\qquad
N(A)=\{y\in Y:\exists x\in A,\ y\text{ satisfies }T_x\}.
```

Indeed, at least the indicated deficit of mass must go outside the allowed pairs. Conversely take a maximum matching. From the unmatched left vertices follow alternating paths, starting along unmatched edges. No unmatched right vertex is reached, and the matched neighbours of the reached left set are reached. Thus the reached left set has precisely the unmatched count more vertices than its neighbourhood. Arbitrarily complete the matching to a bijection. The same proof works when assignments are specified on only part of $X$, by making all pairs allowed on the rest.

Taking the worst selector gives precisely the supremum of $`\Pr_X[F]-\Pr_Y[F]`$ over DNFs of width $s$ $F$. For a given $A$ use the union of its selected terms. Conversely for any $F$, choose at every covered point in $X$ one satisfied term and let $A$ be those points. This equivalence needs no bound on the number of names. The [existence events](exchange.md#transport-across-at-most-six-rows) use the estimate for unions of short transcripts, without having to compute a matching.

## Failure of exact coupling on the specified fields

Take a nonzero row combination $`\lambda D`$ of **minimum** weight, with support $W$ of size $m$. For prescribed field value $v$, the projection of the uniform filling onto $W$ is uniform on the parity class of $`\lambda v`$. In fact the annihilator of the projected kernel is the space of row combinations supported on $W$, restricted to $W$. A second nonzero vector there would have a smaller nonempty support, which is impossible. Each projected value in the affine image has the same number of preimages.

This pair of opposite parity classes occurs in a real deletion. Choose the active red vertices with fixed first two bits $10$. In the last field choose $r,u$ differing at just one index of the support of $`\lambda`$ and otherwise identical. Set the control edge $`r\to u`$ by using a long cycle starting at zero with $r,u$ consecutive, with at least one more active red vertex after $u$. In the deletion the last field of the forward proposal at $r$ changes from that of $u$ to that of $r$. These have opposite $`\lambda`$-values. Ignore the other changed field.

Partition $W$ into $j$ nonempty blocks of sizes at most $`\lceil m/j\rceil`$, with $`2\le j\le m`$. Fix one vector of block parities compatible with the deletion. On every control filling name a block whose parity differs, for example the first, and test this difference by reading just that block. Each named test individually has matching frequencies on both sides. Yet every coupling loses the selected transcript on at least a $`2^{1-j}`$ fraction of pairs, because this is the deletion mass on which every block agrees. For $j=2$ the loss is at least one half. Even with one-bit tests ($j=m$) exact coupling is impossible. This is a counterexample for unrestricted transcript selection. It does not construct target proposals or refute linear cost.

## A direct linear-scale test on controls

Use the same active set and the $n$ red spares with first two bits $11$. Each column $i$ with $`De_i\ne0`$ gives a change in the last field. There are $c\ge k/4$ such columns by rank. For each spare $v$ let $u$ be $v$ with that change applied. Add $`v\to u`$ by toggling the $i$-th last-field address bit of the forward pointer at $v$ and of the backward pointer at $u$. These are two address positions, with all their printed copies changed together. Each of the $nc$ choices is a bijection from the control fibre to its red completion fibre. Each individual address position participates in at most one choice, since $v$ is determined by $i,u$.

On a control call the outcome defective if setup or source fails, or the valid target does not have just one correctly reporting red endpoint. For any such outcome an accepting witness of defect costs at most $B=p+4q+e$. Use a setup or source failure test, a wrong report, or the test of a nonzero source. The last exists if there are multiple answers, by the equality of total indegree and outdegree. Take any one of these witnesses before choosing the spare and column. Its entire run persists for at least $nc-B$ choices. Each such replay forces failure on the promised red completion. Thus at **every fixed control filling**,

```math
\Pr_{\rm seed}[\text{defective}]\left(1-\frac{B}{nc}\right)\le\frac13.
```

This deduction assumes the capped extension described in [the model](exchange.md#printed-model-and-witness). It imports no success premise on controls. The choice of column is free when adding a fresh edge. The endpoints of an existing edge already specify the field difference in a deletion, so the same incidence count is unavailable there.

## Shared exceptional seeds

On all the printed red deletions, one of $M\ge3$ equiprobable seeds can output the reset graph of [the concentration example](../bit-bad-seeds/stress.md#the-same-seed-can-spoil-every-missing-row) at `bc7001e4d538ad971160ce8515ce900324c2311b`. On that seed set the last target bit forward to one and backward to zero and copy the others. On the remaining seeds output one edge $`00\to10`$ and other ports self. Every source is valid. The failed seed at target width $k$ has $`2^k-1`$ nonzero endpoints and is the same for all missing rows and all fillings. This is an example on a red subpromise only. It illustrates why the exchange counts failure events even on cases with exponentially many names and uses neither independent failures nor an expected multiplicity bound.
