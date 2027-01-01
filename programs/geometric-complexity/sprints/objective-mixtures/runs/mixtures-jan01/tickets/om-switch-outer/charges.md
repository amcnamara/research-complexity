# A shorter depth from the third hit

SWITCH · [pin](../../../../../../OBLIGATIONS.md) · conditional author proof. Use [the fixed comparison geometry](trace.md#1-what-the-outer-geometry-must-supply) at `d1ce277fa2acc517dd8cf9d358d5faa4d649c3df` with precisely the same V4 premise on the supplied zero-function comparisons and the same [direct model with known winner](menu.md#model-and-first-adverse-tests). The earlier [independent review](../om-check-trace/review.md) at `41e5c6223` confirms the transfer under its stated hypotheses with the original depth. Here only the proof of **acceptance** changes. No new information about the exposing mixture is added to the lift.

**Claim.** For $k=3r$, $`1\le s\le k-2`$ take

```math
                   h=\lceil 7k/s\rceil .
```

The same polyhedra [with this depth in (7)](trace.md#4-nested-word-families) give one $`Z\subseteq Q\subseteq H`$ of cost $`k^{O(s+h)}`$ and one finite $`\gamma\ge1`$ with $`\gamma q-a_x\in\gamma H`$ for every $`q\in Q`$ and every word. Taking $`s=\lceil\sqrt{k}\rceil`$ gives

```math
             B(n)\le \mathrm{xc}(Q)+2g
                    \le \exp\big(O(\sqrt r\log(r+2))\big).             \qquad (1)
```

This matches the [interval and weight-coordinate charge](families.md) up to constants in the exponent **within that description**. The charge there applies to the construction here because its successful intervals still use the full list in (5). It gives no floor on a different lift.

## Extra mass pays for splitting an intersection

Fix a successful exposure and one prefix. Use any single representing law with weights $`w_A`$ for the whole proof on this prefix. For a mandatory set $U$ and a disjoint optional set $D$, write $`j_A=|A\cap U|`$ and $`m_A=|A\cap D|`$. Define

```math
 \begin{aligned}
  \mathcal M&=\{A:j_A=0,\ m_A\gt s\},\\[0pt]
  T&=\sum_{A\in\mathcal M} w_A m_A,\qquad
  G=\sum_{A:j_A\ge3} w_A .
 \end{aligned}
```

A failed [ordinary leaf (4)–(5)](trace.md#2-a-certificate-for-one-family-of-words) implies

```math
                               T\gt sG .                              \qquad (2)
```

Indeed use the admissible multiple of the actual row, absorbing that common scalar at the end. For every mask missing $U$ partition its optional intersection into $`\lceil m_A/s\rceil`$ disjoint nonempty blocks of size at most $s$, using zero blocks for the empty trace. Give each block the full weight $`w_A`$, summing on coincidences. Every optional label of this mask still receives its weight once. Every pair receives it at most once. As in the earlier proof, masks meeting $U$ have nonpositive singleton demand and nonnegative pair budget. Total mass used is at most

```math
                \sum_{A:j_A=0}w_A+T/s .
```

The available mass $`F_U`$ is at least $`\sum_{A:j_A=0}w_A+G`$ since $`g_0(j)=1-j+\binom j2`$ is at least one again at every $`j\ge3`$. This proves (2), including the strictness.

## A path of failed children

Suppose the root rejects at depth $h$. At each node work on its **final** optional set $D$, after the $k$ passes of that node. Its ordinary leaf rejects. By stability every $`i\in D`$ gives a rejected child if depth remains. Such a child adds $i$ to $U$ and its own final optional set is contained in $`D\setminus\{i\}`$. At depth zero use the input optional set. Thus we can take $h$ steps with (2) holding at all $h+1$ nodes. Along the path $T$ cannot increase and $G$ cannot decrease.

Maintain permanent nonnegative charges $`c_A`$, initially zero. A charge is assigned at the first hit of its mask or never. Call it outstanding when $`1\le j_A\le2`$. The load of a remaining label is the sum of the outstanding charges on masks containing it. Choose the next child as follows.

1. If some remaining label has load at least one, make such a label mandatory. Assign no new charges.
2. Otherwise let $`L_i=\sum_{A\in\mathcal M:i\in A}w_A`$. Make a label of largest $`L_i`$ mandatory. At this step $`L_i\ge T/k\gt0`$ by summing over labels. Assign $`c_A=w_A/L_i`$ to the masks in $`\mathcal M`$ containing this label. They were unhit. This assigns total charge one.

These choices only witness a contradiction among already included children. No mask weights, new decisions or charge coordinates appear in the description.

## Two counts on the same path

Write $P$ for the sum of charges whose masks finish with one or two hits, $R$ for those finishing with at least three. There are $P+R$ steps of the second kind. Every step of the first kind uses at least one unit of outstanding charge in further hits. A charge in $P$ can contribute to at most one such step after assignment, and one in $R$ to at most two. Therefore

```math
                         h\le 2P+3R.                                 \qquad (3)
```

**Charges still outstanding.** At each step count the outstanding charges before the hit together with any new charges. The load so counted is at most two per current label. This follows inductively since the only additions are of total one when every current load is below one. After the step some charges cease to be outstanding and some labels leave. Count each label once when it leaves, including the selected label and all labels deleted before the child's final set. Count survivors at the last node. A charge in $P$ belongs to a mask with at least $s+1$ current labels at assignment. Each of those labels leaves then or later, or survives. Each counts this charge since the mask never reaches three hits. Thus

```math
                             (s+1)P\le 2k .                           \qquad (4)
```

**Charges on masks with three hits.** Let $`T_*,G_*`$ denote the last values. Every assignment was divided by $`L_i\ge T_*/k\gt0`$. Each mask is charged at most once, and every mask counted in $R$ contributes its weight to $`G_*`$. Thus

```math
                          R\le kG_*/T_*\lt k/s .                      \qquad (5)
```

Equations (3)–(5) imply $`h\lt4k/(s+1)+3k/s\lt7k/s`$, a contradiction. The count in (4) permits arbitrarily rapid deletions after one or two hits and (5) permits arbitrary positive weight ratios. No support bound is needed.

## Scope of the transfer

At each successful exposure every live prefix therefore passes. The same leaf bits, alternatives, child systems and conjunctions suffice, with the same cost recurrence $`T_j\le k^2T_{j-1}+k^{O(s)}`$ for the number of inequalities. The [soundness and dilation proof](trace.md#5-one-lift-and-all-its-costs) applies without any depth assumption. Hence the fixed outer slacks still pay all words, all actual mixtures, ties, losing deficits and all extra points using the same scale. Open winners are retained simultaneously. The [one-way limitation](menu.md#model-and-first-adverse-tests) is unchanged. Polynomial total cost remains open. A smaller description must escape at least one of the explicit interval charges to obtain polynomial cost by this route.

## Checks

[Exact arithmetic](charges.py) used all 39,366 disjoint mandatory and optional set pairs with two caps at $r=3$ under one 84-mask law. In 4,737 cases $`T\le sG`$ with an oversized missed intersection. A separate boundary example has $T=6$, $s=2$, $G=3$. The path checks include 525 fixed or seeded cases through $r=100$, using direct laws, deletions including whole blocks, both kinds of step, and highly unequal as well as equal weights. They checked (3)–(5) at every surviving prefix of the stricter numerical condition (2). The longest had 29 steps. A failed inequality $`T\le sG`$ is **not** evidence that the geometric leaf rejects.

[Charges.lean](Charges.lean) checks the excess block bound, strict scalar mass test, load increment, double counts for (3)–(4), comparison with final mass in (5) and resulting length bound. All seven trust-zero reports used only `propext`, `Classical.choice` and `Quot.sound` or a subset. The path choice, evolution of outstanding charges, interpretation of the incidence hypotheses, split budget and transfer are hand arguments. [The earlier formal checks](cover.md) include stability, sign propagation and the previous count induction. This stronger depth has no independent verdict here. The [literature and evidence limits](trace.md#6-what-has-been-checked) continue to apply.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer
python3 -B "$d/charges.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Charges.lean")
```
