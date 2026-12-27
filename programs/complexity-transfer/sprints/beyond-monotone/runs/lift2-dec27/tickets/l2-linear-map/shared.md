# Costs under arbitrary sharing

**HOST · compare · candidate.** Keep exactly [the two families at the assigned pin](https://github.com/amcnamara/research-complexity/blob/8c1c85e43fc00a8fef599ad47e9433627105573d/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-family-cost/result.md). Write $`G\to H`$ for a preprocessing map from a source of order $v$ to a target of that same order. Its outputs must send every positive to a positive and every negative to a negative. All gates of the added map are physical binary AND and OR with free sharing, constants, depth and wires. Put

```math
P=16v,\qquad n=\lfloor v/(10A)\rfloor,\qquad \Delta=n-1=T(W_v)-T(S_v).
```

Here $T$ counts triangles and $`A=(4(d+1)+2)q^3`$ retains the original $`d=2^{36}`$ and $`q=2^{32784}`$. Work past all construction thresholds with $`n\ge2`$.

* An arbitrary such circuit needs at least $`\lceil\Delta/3\rceil`$ gates from $S$ to $W$ and $`\lceil\Delta/7\rceil`$ in reverse. This part is a counting argument independent of the enumeration.
* Even giving away all gate outputs that are functions of at most two source rows, at least $`\lceil\Delta/45248\rceil`$ **other** physical gates are required. In the direction from $S$ to $W$ the denominator improves to 19392. This part uses the strengthened finite test below.
* A separate obstruction tolerates common observations of whole rows. Even after fixing one coherent transcript on a set of $r$ source vertices, the resulting ports cannot all be functions of at most two further rows unless $`\Delta\le192304r`$.

These lower bounds are linear for fixed data. They leave existence at linear size open.

## Count raw inputs that never reach a target port by wire

All source ports are essential. For any one of them use a coherent point containing it and then erase its row. The latter is a negative since constant tables can meet all other vertex demands. Let $a$ count source bits that are not output by wire and feed just one gate input. Let $b$ count those not output by wire that feed at least two gate inputs. Count occurrences at gate pins with multiplicity, even when the inputs coincide.

Each of the $a$ bits must enter a gate whose other input comes from a gate. Simplify gates fed constants first, which cannot increase size. Suppose the only occurrence of a missing bit $x$ were together with a different raw bit $y$.

* For AND, take a coherent point with $`x=1,y=0`$. Such an extension exists. Distinct labels in one row cannot coexist, and a different row has at most one shared edge and at least three private bits. Erase the row of $x$. The gate stays zero and all other raw bits are unchanged.
* For OR, erase the row of $x$ from a coherent point containing it, then enable $y$. This preserves or increases the OR and every raw bit other than $x$. If $y$ is elsewhere the empty row gives a negative. If $y$ is in the same row it replaces the tuple by a different one disagreeing with a neighbour. A mask supported on that edge with suitable offsets gives a covering Bob word.

In either case the target image of the negative contains the target image of the positive by monotonicity downstream. This contradicts disjointness of the two closures. If $`s_j`$ gates have $j$ raw pins, then

```math
a\le s_1,\qquad a+2b\le s_1+2s_2,\qquad
a+b\le s_1+s_2\le t,
```

where $t$ is total gate count. No gate serving multiple outputs was replicated in this count.

Mark one direct output per raw label reaching the target by wire. At most $`a+b`$ target rows have an unmarked position. By the [fully marked row argument](https://github.com/amcnamara/research-complexity/blob/8c1c85e43fc00a8fef599ad47e9433627105573d/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-family-cost/rigidity.md#embed-the-fully-marked-rows) the other rows induce a subgraph embedding into $G$. Denote the spoiled row count by $h$. On these specific hosts each triangle uses one requester and two consecutive positions on a core cycle. Each vertex is in at most three triangles and each edge in at most two. This follows from [the fixed tie rule](https://github.com/amcnamara/research-complexity/blob/8c1c85e43fc00a8fef599ad47e9433627105573d/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-family-cost/rigidity.md#fix-the-common-order-to-give-a-gap) and the runs of at most four requests per vertex. Thus

```math
T(H)-T(G)\le 3h,\qquad T(G)-T(H)\le 7h .
```

For the second inequality first remove the $h$ unused source vertices at cost at most $`3h`$. At most $`2h`$ edges between the remaining source vertices are missing from the embedding. Indeed the embedded graph already has at least $`2v-4h`$ edges, and the induced graph on its image has at most $`2(v-h)`$. Charge at most two additional triangles to each missing edge. Now $`h\le t`$ proves the two stated prices. The previous common lower bound was $`\Delta/24`$.

## Stability of the two-row count

Use the probability space, tests, selection mass $p$, and normalized useful rejections $L$ from [the two-row proof](two.md). For a two-row port use the deficit

```math
d_p=\frac{33}{50}p+\frac{17}{800}-L\ge0 .
```

Assign this deficit separately to each physical output position, including repeated masses. Call it strong if its pattern set is a fiber and $`1/16-p\lt1/512`$. Such a selected port identifies a fixed source label with no false positives and misses that label on less than $`1/512`$ of the entire probability space. It can only block eligible flips at that label's vertex.

For every other port the following bound holds.

```math
L\le100d_p,\qquad\text{equivalently}\qquad 808 L\le528p+17 . \qquad (3)
```

For a fiber this follows from $`L=p`$ and $`512p\le31`$. Otherwise repeat the clipping proof with retained set $`S=\{z\in R:101c_R(z)\gt66T\}`$. Here $T$ is again the local eligible test count per vertex in the two-row calculation. For nonfiber $S$, [robust.py](robust.py) reruns [pairs.cpp](pairs.cpp) with the new threshold and checks

```math
101\sum_{z\in S} c_S(z)-66|S|T\le34T\,m/16.
```

The two exact parameter edits implement this by computing the gap from $`35Tm/16`$ and requiring at least $`Tm/16`$ slack except for fibers. The exhaustive translated run without type pruning visited 792,788 shared and 47,520,492 disjoint sets. Only the two fibers through zero in each case have smaller slack. The shared-edge pair consisting of zero and the change of the common bit attains the nonfiber bound.

If the retained set is a fiber but $R$ is larger, choose any one extra pattern. Fix an eligible detecting mask on the first row as in the equality proof, taking the first row to be the one fixed by the fiber. At the other row there are at least seven compatible masks with a private bit. Each of those masks agrees with the extra pattern in parity for half of the fiber. Thus the sum of the $`c_R`$ over that fiber drops by at least $`7|S|/2`$ from $`T|S|`$. Since $`T\le176`$, the same displayed bound holds with $`c_R`$ here. In both cases dropping nonpositive excesses and using pattern masses at most $`1/m`$ gives $`101L-66p\le34/16`$, proving (3).

### Allow arbitrary larger scopes

Call the remaining output ports exceptional. Let $U$ be the union of their source scopes, of size $u$. These scopes may be completely unrestricted. When charging rejected tests, charge each test to just **one** selected rejecting port. The exceptional ports can together account for at most $u$ units of normalized demand, since a flip outside $U$ preserves all their positive inputs. This bound counts a common computation once even if copied to many target ports.

The ordinary ports have total selection mass at most $v$ and number at most $`16v`$. Their $L$ sum is at least $`v-u`$. Their deficits therefore sum to at most $u$, and by (3) the ordinary ports that are not strong can account for at most $`100u`$ more units. Every source label absent among strong ports needs $`1/16`$ unit from these two classes. Its point probability is $`1/16`$, and the tests for distinct missing labels are disjoint as events indexed by the point and the flipped vertex. At most $`1616u`$ source labels are missing.

Mark one strong port per represented label. At most $`h=1616u`$ rows can fail to be fully marked. The embedding still works. Within a fully marked row two marked label events cannot intersect. A positive intersection has probability at least $`1/256`$, while the two selection errors sum to strictly less than $`1/256`$, and two different ports cannot both be selected. The sixteen disjoint events thus partition the probability space. Across two adjacent fully marked rows the same error bound rules out any positive intersection on an incompatible pair. The 128 compatible pairs must again saturate $`1/128`$, giving the [Hall embedding](two.md#sum-over-the-physical-ports).

For a circuit let $k$ count **physical gates** whose functions depend on more than two source rows. Take as exceptional just the output ports of that kind. Every input to such a gate from outside this class contributes at most two rows. Tracing through the $k$ gates in topological order bounds $`u\le4k`$, with arbitrary fan-out allowed and repeated source rows counted in a union. One can use semantic dependence on the full Boolean cube, since monotone gates with at most two essential rows supply functions of those rows alone. Using the common bound $`\Delta\le7h`$ gives $`\Delta\le45248k`$. In particular the lower bound still applies with unlimited and uncharged two-row producers.

## Conditioning on a common set of rows

Suppose a coherent fixing of $r$ specified source rows leaves every output a function of at most two other rows, on **all** words with that fixing. This includes an adaptive common observation of at most $r$ rows followed by two-row functions chosen from the transcript. Condition uniform $x$ on those fixed tuples. Do not count demand at vertices within distance two of the fixed set. There are at most $`u=17r`$ excluded vertices, counting $`1+4+12`$ per fixed vertex. All remaining labels and pairs have the original probabilities.

For a demanded flip keep the mask uniform and restrict each fixed row of the negative test word back down to its prescribed singleton. This preserves negativity and the transcript, because the flipped vertex is elsewhere. If both read vertices have no fixed incident bits, the ordinary calculation is unchanged, charging only demanded flips. One can keep the original upper bound $L$ on rejections even if it overcounts. If neither read row is demanded use $`L=0`$. There is just one additional case to check.

Let a port read a demanded row and a row incident to a fixed edge. These two rows are nonadjacent by distance, with independent masks. Count only the first row's flips. If the first tuple is fixed on the selected patterns, take $`L=p`$ and apply the strong or weak fiber rule using the first label alone. With exactly two possible first tuples we have $`p\le1/8`$. At each center at least four of the eleven eligible masks distinguish the other tuple. Indeed the kernel of a nonzero difference has at most seven nonzero elements. At least half the other row's masks preserve the alternative's parity. So $`L\le9p/11`$, enough for (3). With three or more first tuples there are two independent differences at every center, with at most three common nonzero annihilators. At least eight masks distinguish some alternative, and one can use that alternative for at least half of the independent other masks. Here $`L\le7p/11`$, also sufficient.

The deficit sum is at most $u$ due to the omitted demand. Mark only strong labels at demanded vertices. At most $`16u`$ labels are excluded outright and at most $`1600u`$ demanded labels can be absent by the weak-port bound. Hence again $`h\le1616u`$. The same embedding applies to the demanded labels with their unchanged pair law. This proves $`\Delta\le192304r`$. A slice consisting only of positive examples would be insufficient, since the restricted negative tests must use the same two-row functions.

## Verification scope

[Slack.lean](Slack.lean) checks the ratio arithmetic, loss on a proper fiber extension, exceptional-label and gate counts, conditioning cost and the larger directional triangle price under explicit hypotheses. [robust.py](robust.py) checks the local OR and AND witnesses on $`K_5`$ and the octahedron in 30,880 ordered cases in addition to replaying the finite estimate. Graph structure, monotonicity, the weighted interpretation of the enumeration and the reduction to few spoiled rows are hand arguments.
