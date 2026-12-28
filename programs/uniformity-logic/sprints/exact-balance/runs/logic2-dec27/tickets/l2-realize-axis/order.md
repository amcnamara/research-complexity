# A horizontal comparison from row numbers

At $`n=2cs^2`$ use the [named induced-ball model](https://github.com/amcnamara/research-complexity/blob/b291d19f5068e2a5bee202b845d6df31a5ffa0d4/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-upper/result.md#exact-hypotheses), adding only a residue $`y\in\mathbb Z/s\mathbb Z`$ at each queried checked cell root. On observed neighbours it is unchanged horizontally, increases by one vertically, and is zero exactly at $Y$. All restrictions and conditional inventory equations refer to the full observations, but the quantities counted are the original **unannotated** ball types. There is no global labelling assumption.

We use the [local accounting and adaptive observation argument](https://github.com/amcnamara/research-complexity/blob/b291d19f5068e2a5bee202b845d6df31a5ffa0d4/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-upper/returns.md#local-accounting-by-names) only through the local moves and transport, before its long-axis argument. In brief, checked cells are identical or disjoint, with membership readable at a slot. Double count their incidences between root and slot using the pair laws. The expected counts of roots $m$, corners $A$, uncovered nonisolates $u$ and missed eligible votes $f$ are integers given by sums over the unannotated types. With the shortened tail and the one isolate,
```math
 n=1+2cm-A+u,\qquad n/2=1+cm-A-f,\qquad A+u+2f=1 .
```
Thus $`f=0`$ and $`A=1,u=0,m=s^2`$. Indeed the alternative $`A=0,u=1`$ contradicts divisibility of $n$ by $`2c`$ with $`c\gt1`$. The same type sums persist after every allowed conditioning. Each positive root observation can be extended to its first eligible tail, which succeeds. This certifies the [letter tests](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md) there, including commuting moves $h,v$, inverse joins and checked roots in all four directions. Tail witnesses are needed only for a local test at a time. The graph extension need only realize the observed balls.

## Finite mass calculations

Fix any retained positive transcript. Sum expectations over the names, on the event the name is a root, restricting to a row when indicated. Write $`[F]_y`$ for such a sum on row $y$. Read paths by conditional queries. Each branch probability is that of its fixed tuple since the answers determine the subsequent requests. Compare experiments on their joint union within the budget. Expanding a move and its inverse one pair of names at a time gives
```math
 [F\circ h]_y=[F]_y,\qquad [F\circ v]_y=[F]_{y+1}.
```
The equalities refer to the separate laws in the sums. They are valid after further conditioning within budget.

* Each row has mass $s$ by vertical transport and the total $`s^2`$. First columns have mass one per row by transport of $X$ and the corner count on row zero. The last columns $`X(hx)`$ also have mass one per row.
* For a tape, the head has mass one per row. This is initialization at row zero. In each time step before the last, each head bit has exactly one legal destination at the next time. Distinct incoming candidates cannot both send a head there, by the common instruction on the local uncut segment and its fixed move. Conversely the head test requires an arrival. Sum these incidences using the inverse moves. This proves the next mass equality without needing a joint sample of any two whole rows.
* A conditionally unit mass class has at most one distinct name in any supported comparison. Condition on one positive occurrence and its unit contribution exhausts the count. To include its representative in a calculation, sum over possible names with its indicator. Deleting this extra reading from a joint sum restores the old sum by the same conditional normalization. This also works for several classes that may coincide. In particular one can **condition** on a positive representative by retaining one actual name. This is an existence argument using finite sums, with no claim of a search procedure.

## A cut and a cyclic residue

Let $`s\ge64`$ and $`L=2\lceil\log_2(6s+1)\rceil`$. For each row fix a vertical segment of $L$ edges including this row at one end, going forward when there is room before the cut, backward otherwise. This is possible since $`2L\le s-1`$. Use increasing height within the segment.

First, a field at the row unchanged along uncut horizontal edges is fixed everywhere on it once its value at the first column is fixed. Here we need this for the tag and for the word of multipliers along the chosen segment. To see it, retain the first-column reading and its word. The event of disagreement at a root is impossible at $X$. It is invariant on uncut steps. On a cut step the target has no disagreement, so the disagreement indicator cannot increase. By horizontal transport it must therefore be unchanged on all supported steps. The following calculation also rules out any separate horizontal part carrying the disagreement.

On a positive disagreement, fix the multiplier word there. The resulting subevent $U$ is horizontally invariant because it avoids both ends of the cut, and the word passes along the column comparison by commutation. For that word let
```math
 P=\prod_{i=0}^{L-1}p_i,\quad Q=\prod_{i=0}^{L-1}q_i,\quad
 w_i=\prod_{a\lt i}q_a\prod_{a\gt i}p_a,\quad H(x)=\sum_i w_i A_i(x).
```
Indices are those of the $L$ steps and $`A_i`$ is the left carry. The [finite-strip calculation](https://github.com/amcnamara/research-complexity/blob/d7745b2c4b805ceb92a77621c98b0bb8ec7f7f42/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-scans/strip.md#the-phase-of-a-strip) multiplies each digit equation by $`w_i`$ and telescopes. At each uncut step,
```math
 H(hx)-H(x)=P D_0(x)-Q D_L(x).
```
Here $P$ is a power of two and $Q$ a power of three. With $`M=\max(P,Q)\ge 2^{L/2}\gt6s`$, define
```math
 (\phi,D)=
 \begin{cases}
 (P^{-1}H\bmod Q,D_0),& M=Q,\\[0pt]
 (-Q^{-1}H\bmod P,D_L),& M=P.
 \end{cases}
```
Consequently $`\phi(hx)=\phi(x)+D(x)\bmod M`$ on uncut steps with $`1\le D\le6`$. This uses the actual carries, with no particular choice of slopes.

Retain one supported occurrence of $U$ and its strip, and let $`F_r`$ count in conditional expectation the $U$ intervals from $`\phi(x)`$ through $`\phi(x)+D(x)-1`$ containing residue $r$ cyclically. The difference $`F_r-F_{r-1}`$ is the mass of intervals starting at $r$ minus that ending just before $r$. It is zero by transport on $U$. Yet the retained interval gives some $`F_r\ge1`$, impossible since $`\sum_r F_r\le6s\lt M`$. This proves the field assertion. In particular a positive observed tag pins its entire row. To use this from an arbitrary observed root, adjoin the first column by its unit mass, and compare the two readings.

## Reading order, including the last endpoint

For a comparison on row $y$, include its first root $z$ by unit mass, with its strip. Give any observed root $x$ there the integer key
```math
 r(x)=(\phi(x)-\phi(z))\bmod M\quad\text{in }\{0,\ldots,M-1\}.
```
Use the common word just proved. Fix also the last root $w$ and its strip, with $`hw=z`$. Write $`T=(r(w)+D(w))\bmod M`$. For the intervals starting at $`r(x)`$ of lengths $`D(x)`$ on this whole row we now have
```math
 F_r-F_{r-1}={\bf1}_{r=0}-{\bf1}_{r=T},\qquad
 \sum_r F_r\le6s\lt M .
```
Only the step from $w$ to $z$ differs from the previous cancellation. These equations hold under any further conditioning with the retained readings.

If $`T=0`$, the constant value is strictly less than one, contradicting the first interval. Otherwise on $`[T,M-1]`$ the common mass is less than one, and on $`[0,T-1]`$ it is less than two. Any actual observed interval in the first region, or two at distinct names meeting in the second, would contradict these inequalities after retaining the offending readings. Thus all intervals are disjoint on joint readings and lie in $`[0,T-1]`$, with no wrap. The first starts at zero and the last ends at $`T-1`$.

This defines a strict total order on any observed set in the row. First and last are the endpoints, and an uncut step is to the immediate successor in the sense that no other observed position can intervene. Keys on subtuples agree when using the same first reading. In a calculation without a retained first name, always include it as a summed representative and project by the unit mass rule. Nothing here asserts the keys form a list of $s$ actual positions.

## The order is preserved in time

In a comparison keep a root $a$ on row $y$, its image $`va`$ and the first and last readings used in both rows. Compare the functions on row $y$
```math
 U(x)={\bf1}_{x\lt a},\qquad V(x)={\bf1}_{vx\lt va},
```
where inequalities are in the respective orders. On an uncut horizontal edge both differences are $`-{\bf1}_{hx=a}`$, by immediacy, commutation and injectivity. At the cut both differences are $`{\bf1}_{a\ne z}`$. In particular they agree at the first column, with $`vz`$ first on the next row. If disagreement had positive support, choose a supported disagreement with minimum key under the retained data. It is away from the first column. Adjoining the horizontal predecessor gives another disagreement of smaller key, impossible. This support argument needs one predecessor test regardless of the size of the key. The same inverse moves preserve equality of positions. Hence any tested finite pattern of order comparisons can be transported between two consecutive rows.

## Accounting for virtual comparisons

We use the following conservative convention. With a fixed external transcript of $a$ names and $p$ explicitly selected roots, summations, comparisons and a one-step transfer of their order cost at most
```math
 a+1000(p+1)(L+1)
```
names for one tape and one pair of rows, including auxiliary representatives. Indeed each selected root has a segment of $`L+1`$ names, as does its vertical image. One may also read its two horizontal neighbours and their images. The first, last and head representatives on the two rows add at most six segments. Even retaining ten more segments for a discrepancy, an extra condition or a missing-word test, and testing one local commuting square or move with twenty extra names at a time, fits the bound. Adjacent segment comparisons test the individual diamonds separately with the segments fixed. Flux sums keep the fixed witnesses and test additional names singly or in pairs. The minimum-key argument retains only its fixed parameters and the two candidate positions. If many comparisons are needed on the same tuple, one putative violation can be checked at a time. The same bounds hold in the presence of fixed auxiliary answers by charging those answers as part of $a$.

In particular a prescribed assertion on a joint tuple with positive mass can be proved by ruling out a positive extension witnessing any one error. The induction over time below uses equalities of numerical sums at fixed conditionings. It does not concatenate the transfers into a walk for all times.
