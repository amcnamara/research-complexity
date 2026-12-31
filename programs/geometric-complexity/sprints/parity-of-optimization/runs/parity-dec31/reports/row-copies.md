# How many tied records can share a list of small spaces?

**Structural test on [signed reuse](../../../../../OBLIGATIONS.md).** Under either the parity hypothesis or the weaker apex-wall hypothesis of [cut rank](cut-rank.md#models-and-measurement), a polynomial-size graph needs order $`n^2/\log n`$ different comparisons each carrying a family of tied records spanning order $n$ or more dimensions. This persists after arbitrary changes from one fixed-dimensional common space at each price. With fewer simultaneous comparisons the individual count of lines becomes exponential. There is no estimate here charging these dimensions to distinct physical work. **Size is Open.**

## An estimate over any field

Use $t$ rows, each with $b$ anchors and $m$ further positions, all positive integers. At each further position independently choose one label uniformly among the $b$ anchors and a blank. For a table of choices $f$, let $`W_f`$ consist of vectors whose further coordinates copy the indicated anchor in their row, with blank reading zero. The anchors are unrestricted. Write $`B=b+1`$. For any fixed linear subspace $P$ of dimension $`a\le m`$,

```math
              \mathbb E\dim(P\cap W_f)\le \min(a,tb)(b/B)^{m-a}.                    \qquad (1)
```

Choose $a$ coordinate readings that determine every vector in $P$. In each row reserve $`m-a`$ nonanchor positions outside those readings. Reveal the assignments at all other positions. Among the vectors still possible in $P$, the anchors now determine everything, since they determine the chosen coordinate readings. The dimension is at most $`\min(a,tb)`$.

Reveal the reserved positions in rounds, one per row. Given the previous rounds let $V$ be the remaining space. For any proposed round consider its $B$ simultaneous cyclic shifts of symbols, the same shift in each row. The resulting subspaces of $V$ have zero common intersection. Indeed at each new position a vector surviving every shift must give the same value for the blank and every anchor in that row. The anchors vanish, so the vector vanishes. The sum of codimensions in $V$ is therefore at least $`\dim V`$, by the injection into the product of the quotients. Each shift preserves the distribution. The expected remaining dimension is therefore at most $`b/B`$ times the previous one. Iteration proves (1).

## Price realization and common corrections

Use $`n=t+b+m`$ bits. The first $t$ select a row and the others are payload positions. Use the mixed selector by payload price coordinates for projection. Write $u,v$ for the two weights of a word. The common price has score

```math
       -M u(u-1)+(u-1)v+\lambda u,\qquad M=2n+2 .
```

In the binary parity test take $`\lambda=0`$ and designate the empty word. In the rational apex test take $`\lambda=1`$ and apex price one. In either test the designated winner ties exactly the words with one selector. On this face perturb the score by a small positive multiple of

```math
                  v^2-u-\sum_{i,j}c_{ij}y_i z_j ,
```

where $y,z$ are selector and payload bits. In row $i$ put the anchor and all copies in the same block. For a block extending from previous total size $a'$ to $d'$ assign cost $`a'+d'`$, less $`1/d'`$ in the first block only. Blanks cost $`2(m+b)+2`$. Buying the cheapest $v$ positions incurs excess $`(v-a')(d'-v)`$ over the square before discount, with discount at most one. The perturbation vanishes exactly at the nonempty complete prefixes and is negative for every other payload in that row. Strict losses persist. The anchor equations are triangular. As in [the fixed slice](slice.md#a-family-of-centers-on-the-same-slice), all nonmixed fields can be perturbed in common and remaining mixed fields generically in each tie space. Decreasing mixed fields slightly gives the designated strict winner.

Take a reference cell incident to the center on the winning side. At each physical tied maximum record the mixed difference of the two input slopes there. The [span proof](cut-rank.md#simultaneous-faces) applies verbatim with one selector group. Genericity enforces all copy equalities and blank zeros integrally. The successive prefix differences span $`W_f`$. In the parity case the [reviewed output criterion](../tickets/po-check/review.md) supplies all these changes modulo two. For output-free apex walls the individual simple refinements supply their directions over the rationals. Thus the records lie in and span $`W_f`$ of dimension $`r=tb`$. Only maxima at the single center supply this basis.

Give each of the $g$ maxima up to $K$ linear spaces of dimension at most $d$ in the measuring field. Set $`a=(h+1)d\le m`$ with $`0\le h\lt r`$. Call a record covered if it belongs to one of its spaces plus a common space of dimension at most $h$. The common space may depend on the entire price, reference and table. The probability that **any** such choice or reference covers more than $h$ independent records is at most

```math
          (gK)^{h+1}\min(a,r)\,(b/B)^{m-a}.                                      \qquad (2)
```

Indeed the sum of the corresponding $`h+1`$ listed spaces must intersect $`W_f`$ nontrivially, by eliminating the common corrections in a nonzero combination. Apply (1) and sum over choices. This reuses the [common correction argument](shared-face.md#removing-a-common-space-of-changes) but changes the distribution of actual tied faces. In particular the estimate requires no field-size bound.

For **any** simultaneous selection over all assignments and any proposed corrections, if (2) is below one, at least $`r-h`$ distinct gates have residual records not coverable individually by $K$ such spaces. Otherwise list covers for all gates that admit them, leaving fewer than $`r-h`$ gates unlisted. Every basis at every center would have at least $`h+1`$ covered entries. The lists may be fitted after seeing the selected table. The union estimate is for any one fitted collection applied to all assignments.

## Rates and limitation

For fixed $h$ and polynomial $g$, take $`t=\lfloor n/2\rfloor`$, $`b=\lfloor n/(C\log_2 n)\rfloor`$, $`m=n-t-b`$ and $`d=\lfloor m/(2(h+1))\rfloor`$. For any fixed polynomial $K$, taking $C$ sufficiently large in terms of the degrees and $h$ makes (2) less than one. Indeed $`(b/B)^{m-a}\le\exp(-m/(2B))`$. Even a whole polynomial list of spaces of this linear dimension can be insufficient at each of order $`n^2/\log n`$ gates. Taking $`K=1`$ gives the claimed span statement. With $`b=1`$ instead, the same linear $d$ permits $`K=2^{\Omega(n)}`$ for order $n$ gates. A separate fixed quotient of dimension $`d-1`$ per gate is allowed when counting lines since each line lifts to one of the tested spaces.

The [earlier sign family](shared-face.md) already permits common corrections and counts lines. Its rank depends quadratically on the number of blocks, while the shared sign length also limits the dimension of the avoided spaces. Independent copies in each row separate these two requirements. The [signed partition test](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/shallow-image/blocks.md) tests prescribed codimensions in real cut coordinates. Here the contraction uses the blank in every row.

These counts of possible responses do not license adding gate costs at different prices. For a direct failure test, take $`b=1`$ and reserve one additional spare bit penalized by one. On the displayed centers, the square perturbation exposes every pattern of copies. The [local patch control](pivot-cuts.md#rates-and-a-failure-test) can read each membership by a strict threshold. More explicitly the payload single price is $`-1+\epsilon`$ and the mixed price $`1-\epsilon c_{ij}`$. The selector single is $`\lambda-\epsilon`$. In the parity case the selector gives $`-\epsilon`$, and in the apex case subtract the apex from the selector for the same reading. Add $`(2(m+1)-1)\epsilon`$ to the sum of the mixed and payload single prices. This is positive on the unique block, negative at a blank. The earlier masks therefore witness the corresponding contacts throughout a patch at each center in polynomial size. No spare coordinate is read and entire genuine walls are missed. Doubling raw prices in a supplied full witness preserves rational coverage but erases binary changes. A matching control with no quadratic mixed row structure gives no reason to assume these spans.

The first unpaid step is an upper bound on even $`h+1`$ independent compact responses at each center from the cost of the same predecessors serving the rest of the walls. With $`b=1`$, fixed $h$, and the indicated $d$, width $`2^{(1+\log_2(s+2))^c}`$ after polynomial redesign for every size $s$ witness would imply stretched exponential growth. A full witness family with $`\log_2(s+2)=n^{o(1)}`$ would refute this step.

[Lean](RowCopies.lean) checks joint kernel loss, averaging, iteration, anchor zeros and elimination of a common correction. [Exact replay](row_copies.py) checks 39,780 shift trials over two fields, 1,953 binary plane presentations and 7,008 word scores. The price argument, counts applied to circuits and asymptotics are on paper. Priority and independent verification are open.

```sh
r=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/reports
python3 -B "$r/row_copies.py"
node graph/github_math.cjs "$r/row-copies.md"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$r/RowCopies.lean"
)
```
