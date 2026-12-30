# A true minimum need not have a minimum diagonal mask list

**PAYMENT · [Slack](../../../../../../OBLIGATIONS.md) · Author control.** This tests the [one-parity sufficient condition](masks.md) at `d260543454b116f929afda70eeb3f32659321733` against an exactly known minimum in the same family. The counterexample to necessity has **fixed block size two**. The alternative sufficient condition below also applies when the block size grows.

Use $`p=m`$, $`d=m^2`$, $`k\mid m`$. Take any ordinary $b$-inequality lift of the active $`M_k`$ or the guarded $`K_k`$ restricted by $`H=0`$. Fix preimages of the one-selector atoms. Suppose a sublist of $n$ slacks gives all the diagonal mask rows by nonnegative combinations on these atoms. Let $`R=(m/k)\lfloor k/2\rfloor`$. For $`k\ge2`$,

```math
 (n-2pd)+(b-4pd)\ge pR^2/512.                                           \qquad (1)
```

The claim is symmetric in the two parities, by flipping the entire right bank. At $`k=2`$ the table count $`16p(m/2)^2=4pd`$ equals the [ordinary rectangle lower bound](../mf-payment/cells.md#2-exact-rectangle-count-after-projection) at `daeb33e9c9659cc222ef1cebf4632d3bac7391f1`. The guard adds $`O(d)`$. Hence **every** lift within $`o(pd)`$ of either minimum has

```math
 n\ge (2+1/2048)pd-o(pd).
```

Yet the table lift attains $`c_1(M_2)=\mathrm{xc}(M_2)=4pd`$. Indeed use the ordinary bit-cell payments summed onto each pattern. For a fixed label, in one block table let $h$ count mixed coordinates with nonzero unit slope on a pattern. That pattern costs $`\sqrt h/4\le h/4`$ since its atom support has probability $`1/16`$. Across patterns each of the four entries contributes to $h$ on four patterns, so the total per table is at most four. The center splits each mismatch equally over $m$ positions. A common box $`\|\theta\|_\infty\lt1/(2m)`$ keeps the multipliers nonnegative and the identities hold by table summation. Thus the full guarded excess is $`O(d)`$ by scaling and adding the guard. This example precludes inferring the list hypothesis from ordinary optimality, isolated diagonal rank and even stability alone.

## 1. A switched four-cycle test

Inside each block pair off consecutive bit positions, discarding a last odd position. This gives $R$ disjoint pairs on each bank. For any opposite choice of pairs write the four signs as $`a,b',c,d'`$, in left then right order. Use the binary reading

```math
 f=\frac12+\frac{a(c+d')+b'(c-d')}{4}.
```

Exactly one parenthesized expression is nonzero and it is $`\pm2`$. Thus $f$ takes values zero and one. Conditional on either sign pair alone the values are equally likely for fair independent bits on the other side. The target pattern $`w=(-1,1,1,-1)`$ gives one. Use a second mode

```math
 g=f-1+\mathrm{dist}(\cdot,w),
```

where the distance counts sign mismatches. It is nonnegative on all patterns and vanishes at $w$. The difference is affine in the singles. For a mask on labels use $f$ at ones and $g$ at zeros. The resulting sum of label readings is visible because all mixed coefficients coincide. Its validity follows by evaluation inside an actual table at every label. It attains zero by taking one label and a local pattern with zero in the chosen mode. These are ordinary valid inequalities of the active body. They do not change the prescribed payment tests.

Mark entries with mode $f$ at the atom label and pattern $w$ there. In units of $`2^p 4^m`$, total marked mass is $`pR^2/32`$. Each mark is covered by some slot in a nonnegative dual certificate. Such a slot gives a positive rectangle since any positive multiplier forces every positive atom entry of the slot into the support of that row.

**A rectangle covers at most two units of marks.** For a represented label $j$ let $`E_j`$ contain those opposite choices of pairs on which $`f=1`$ at every supported atom there. If $`h=|E_j|`$, at least $`s=\lceil\sqrt h\rceil`$ different pairs of positions occur as endpoints on one side of this bipartite edge set. For each of these distinct endpoints choose one incident edge. Condition on the full opposite bank. The $s$ events of having value one are independent and fair by the conditional observation above. Hence the atom support fraction at $j$ is at most $`2^{-s}`$.

Order the represented labels by increasing $`|E_j|`$, starting at zero. For an edge with a mark let $i$ be the first position whose set contains it and let $h$ be the set size there. Every mask used with that edge must be zero at the $i$ preceding labels. There are $t$ represented labels with the target pattern somewhere on that edge. All their bits must be one since $g$ vanishes there. At each of these labels $j$ the edge belongs to $`E_j`$ because a mask using it must select $f$ there on the entire support. Thus these labels are distinct from the preceding $i$. Only those $t$ labels can contribute marks. The normalized count on this edge is at most

```math
 2^{-i-t}t\,2^{-\lceil\sqrt h\rceil}.
```

At most $h$ edges have first position $i$. Use $`t2^{-t}\le1/2`$ and $`h2^{-\lceil\sqrt h\rceil}\le2`$, the latter from $`s^2\le2^{s+1}`$ by inspection through three and then induction. Summing $`2^{-i}`$ gives the stated bound. Therefore at least $`pR^2/64`$ distinct slots cover marks.

The cycle reading is a four-cycle inequality in sign coordinates, compare [Gupte et al., v3, (8)](https://arxiv.org/pdf/1702.04813v3#page=4). The ordering follows the [block rectangle argument](../mf-payment/blocks.md#3-one-positive-rectangle-covers-few-marks) at `b208774fd70b0256e169c37a3b123368d24e4d56`. Here the alternating pattern and the two mode choices are used to test near equality in **another** set of rows.

## 2. Every marked slot loses capacity on either parity alone

Choose the claimed representations of the diagonal rows and arbitrary dual representations of the other parity. Normalize by $`D_0=2^p4^m/8`$. As in [the mask capacity calculation](masks.md#2-most-of-the-chosen-rows-have-controlled-norm), each slot has joint contribution at most one. Indeed a supported atom forces a single parity at each position. Write $`P_i,O_i`$ for the two normalized contributions. Each family demands $`2pd`$.

Fix a slot covering a cycle mark at some label $j$. Consider **one** parity at a time, using just the rows of that parity with positive coefficient. If nonempty, let $u,v$ be the numbers of positions on the two sides and $l$ the number of labels of positive atom support. The normalized capacity is at most $`(2u/2^u)(2v/2^v)(2l/2^l)`$. If any count exceeds two it is at most $`3/4`$. Otherwise consider the $`u\times v`$ possible edges.

* If some position pair is absent, at least a quarter of capacity is lost by the row count.
* If all occur, the forced bits at $j$ are constant within each side since every crossing has the same parity. The alternating marked pattern then has at most one forced bit in each of its two pairs. At least one bit per side of the cycle is free in this forced subcube. With the other bits fixed, varying those two bits gives a nonzero mixed coefficient in $f$, so at least one of the four assignments gives zero. The entire slot support at this label must have $`f=1`$ since a cycle row covers its mark. At least a quarter of this label's column capacity is lost, or at least $`1/(4l)\ge1/8`$ of total capacity.

Thus both $`P_i,O_i\le7/8`$ on every marked slot. For the given sublist $I$ of size $n$ supporting all diagonal representations,

```math
 \begin{aligned}
 \sum_{i\in I}(1-P_i)&=n-2pd,\\[0pt]
 \sum_{i\notin I}(1-O_i)&=b-n-2pd+\sum_{i\in I}O_i\le b-4pd.
 \end{aligned}
```

Each marked slot is charged at least $`1/8`$ on its side of the split. This proves (1).

## 3. A different sufficient condition that survives this control

For arbitrary growing $k$, the conclusion of [Masks, (1)](masks.md#1-the-comparison) with the same order of error holds if **both** parities together use a common $`(4+\epsilon)pd`$ slots on all active vertices. The diagonal sublist need not have size close to $`2pd`$.

Indeed sum the two contributions as in Section 2. Total demand is $`4pdD_0`$ and per-label demand is $`4dD_0`$. The same forced bit argument works using the union of position pairs, since at most one parity per pair is possible for a contributing slot. The exception count, the mean estimate and the bound on the number of occupied labels are unchanged. The per-label good count is now at most $`10d`$. In the random marking step use only the diagonal rows for the exceptional charge. Each possible contributing diagonal position still forces all represented label bits. All subsequent estimates are unchanged except the copy cost of $`10d|J|`$ in place of $`5d|J|`$. Opposite rows still need no change of mask or norm control. This proves the stated variant and also applies to two parities at the same near-minimum on the guarded body.

For $`k=2`$ every near-minimum meets this last condition. For $`k\to\infty`$, $`b-4pd`$ already grows faster than $pd$ by the [earlier block bound](../mf-payment/blocks.md), so (1) no longer forces the diagonal list to be expensive. Neither sublist condition has been established for a true minimum in that regime.

## Checks

[Cycles.lean](Cycles.lean) verifies the binary score, target and conditional sum, the free-pair implication, the square bound and the final deficit arithmetic. The first three used no axioms, and the rest used only `propext`, `Classical.choice` and `Quot.sound` across the file at trust zero in Lean 4.19. [cycles.py](cycles.py) tests 7,427 closed positive rectangles for the switched rows and 6,602 marked one-parity rectangles over the sizes in the script. The largest ratio in the latter tests attains $`7/8`$. The explicit table uses 14 of 16 inequalities per pair of blocks for each parity. The ordering, capacity loss, assembly and asymptotic conclusions are hand arguments.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-excess
python3 -B "$d"/cycles.py
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Cycles.lean")
node graph/github_math.cjs "$d"/cycles.md
```
