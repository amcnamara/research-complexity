# Splitting the deficit among independent inputs

We prove [the general bound (2)](statement.md#bound-for-any-number-of-copies). Constants are free, so take $f$ nonconstant. Then $`f(0)=0`$. The supervisor suggested maximizing the new labels supplied by a false input at each step, then using a threshold and a list at a small step. We use the first and last steps differently. In particular the last free block need never attain a bounded increment.

## Intermediate words

Write $`Y(z)`$ if $z$ contains a short left proof and $`Z(z)`$ if its complement contains a short right proof. A short proof means an accepting **set** within the stated budget. Then $Y$ is increasing, $Z$ is decreasing and they are disjoint everywhere. These are mathematical predicates, with no circuit costs presumed.

Let $`S_i(x)`$ be the left bank with $x$ on block $i$ and all other blocks at zero. A prefix fixes some blocks to false inputs. Form $R$ by taking the union of their separate axis words. For each free block put $`B_i(x)=S_i(x)\setminus R`$. If several free blocks vary at once, then

```math
S_i(x_i)\ \subseteq\ R\cup\bigcup_{j\ \mathrm{free}}B_j(x_j)
\ \subseteq\ P(\text{prefix},(x_j)_{j\ \mathrm{free}}).
\qquad (3)
```

Each individual axis input is below the displayed full input. There is no assumption that mixed gates distribute over the union. At least one true free block forces $Y$ at the intermediate word. When all are false the right proof at the full input forces $Z$ there. In particular $`Z(R)`$ holds, by setting all free inputs to zero and using downward closure. With just one varying block and a nonempty prefix, all other zero-axis words lie in $R$. We obtain

```math
f(x)=1\ \Longrightarrow\ Y(R\cup B_i(x)),\qquad
f(w)=0\ \Longrightarrow\ Z(R\cup B_i(w)).
\qquad (4)
```

These also follow by applying (3) just to the varying block. Thus no true outside pattern is contained in a false outside pattern for the same free block. Every true outside pattern is nonempty. This extends the [two-copy interval](https://github.com/amcnamara/research-complexity/blob/c4e391bcf5346eee13e381044f1a531678558a84/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-two-copies/extraction.md#what-the-two-axes-force). Replacing $R$ by the full prefix image with all other inputs zero works too.

## The two ends

For a positive circuit $U$ on $m$ labels and left budget $a$, use the [pruning recurrence (3)–(4)](https://github.com/amcnamara/research-complexity/blob/66995a67ec90014b9763ae37f09b6998597a6203/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-total-code/criterion.md#a-positive-test-through-a-chosen-number-of-layers)

```math
D_0(z)=U(z),\qquad
D_{h+1}(z)=U(z)\land\left[\sum_{i=1}^m D_h(z\setminus\{i\})\ge m-a\right].
```

A short proof persists, since deleting any label outside it keeps it. At weight at most $`a+h`$, acceptance by $`D_h`$ implies a short proof. At weight at most $a$ use the word itself. Otherwise fewer than $`m-a`$ labels are absent and a successful step must include a successful deletion of a present label. Induct on $h$. For a circuit of size at most $c$ use at most

```math
(h+1)(c+2m^2+1)\sum_{i=0}^h\binom{m}{i}
\qquad (5)
```

binary gates. A state specifies the set of deleted labels and the remaining depth. A prefix table for cardinality thresholds costs at most $`2m^2`$ gates, using one AND and one OR per table entry. Repeated deletions require no extra set of labels.

* **First block.** If the maximum weight $`M_1`$ of its false axis words is at most $`a+h`$, run the left pruning of depth $h$ on that axis. True inputs keep their proofs. A false positive would give both short proofs.
* **Last block.** Given a prefix word $R$ leaving one block free, suppose $`|R|\ge a+d-h`$. Run the **dual** of right pruning at depth $h$ on $`R\cup B_i(x)`$. False words are rejected at every depth by persistence. On a true word, $`B_i(x)`$ adds at least one label, so the complement has size at most $`m-|R|-1\le b+h`$. Right acceptance there would give a short proof, contradicting (4). Dualizing exchanges AND with OR and interchanges the constants. No input negation is needed.

The last step is precisely the pruned dual of [SYNTH (9)](https://github.com/amcnamara/research-complexity/blob/dae211a12f12ebfd2d815c4a3d620a48410d9960/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-proof-deficit/fixed.md#from-an-ordinary-separator-to-a-positive-switch) restricted to the labels outside $R$. Every forced zero here is below a high zero, the complement of its short right proof. This is why no ordinary separator on holes is required at this step. One can even use depth $`\max(0,m-b-|R|-p)`$ with $`p=\min_{f(x)=1}|B_i(x)|`$. The argument uses only the actual true words when claiming this improvement.

## Interior steps and the sum

Choose the first block and a false input maximizing its axis weight. Repeat on free blocks, choosing a false input maximizing the number of new labels outside the current union. Ties are arbitrary. One may use a fixed block order for (2), maximizing over the input for that block. Stop after $`r-1`$ choices. Write $`M_j`$ for the union size after $j$ choices. If $`M_1\le a`$ or $`M_{r-1}\ge a+d`$, one of the ends works at depth zero. Otherwise the sum of the following $r$ nonnegative integers is $d$.

```math
M_1-a,\quad
M_j-M_{j-1}\quad(2\le j\le r-1),\quad
a+d-M_{r-1}.
\qquad (6)
```

One is at most $`h=\lfloor d/r\rfloor`$. Use an end if it is that end's cost. For an interior cost at most $h$, take the preceding prefix $R$ and the block $i$ chosen at that step. Every false outside pattern has at most $h$ positions. Output

```math
[|B_i(x)|\ge h+1]\ \lor\space
\bigvee_{T\in\mathcal T}\ \bigwedge_{\lambda\in T} [\lambda\in B_i(x)],
\quad
\mathcal T=\{B_i(y):f(y)=1,\ |B_i(y)|\le h\}.
\qquad (7)
```

This covers all true inputs. At a false input the threshold fails and containment of any listed set contradicts (4). The list has at most $`\sum_{j=0}^h\binom mj`$ distinct terms of length at most $h$. The model permits hardwiring the list and the prefix. There is no charge per raw witness for a repeated term. Pay at most $c$ for the varying axis, $`2m^2`$ for the threshold and at most $`h+1`$ per term including the final disjunction. This and (5) imply (2). At $`d=0`$ one of the ends already works. When $`r=2`$ the interior list of costs is empty.

The same argument works with actual full prefix words and full one-block variations, charging their increments. For the later conversion the **union** choice has the useful feature that each still-free block's maximum increment can only decrease as $R$ grows.

## Relation to earlier bounds

[Cruz, TR26-361, Lemma 1](https://eccc.weizmann.ac.il/report/2026/361/download/#page=2) uses $`2^q`$ independent copies to remove $q$ unary negations from a circuit for their OR. See also [Thompson, Lemma 5, pp. 3–4](https://zenodo.org/records/25165298/files/Negation_Bounds_for_CLIQUE_via_Edge_Packing.pdf#page=3). Here the resource is the gap in short-proof budgets. No circuit for the OR with a specified negation count is given. The fixed-deficit route via [a total majority code](https://github.com/amcnamara/research-complexity/blob/66995a67ec90014b9763ae37f09b6998597a6203/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-total-code/criterion.md) and two copies already gave polynomial cost at fixed $d$. The direct estimate covers growing $d$ with bounded deficit per copy even if both proof budgets grow.

[Axes.lean](Axes.lean) imports the pinned [pruning proofs](https://github.com/amcnamara/research-complexity/blob/66995a67ec90014b9763ae37f09b6998597a6203/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-total-code/Cross.lean) using [the local runner](formal.py). It verifies the union count and interval, both end implications including the saved unit at the last step, the interior criterion and averaging for a list of costs. Applying those lemmas to the chosen blocks, representing the list of terms as gates and the cost estimates are hand arguments.

[The finite replay](axes.py) takes 120 deterministic banks with two to four blocks. It checks global intersection on the short sets and coverage on all 11,136 full inputs, including 3,556 strict upper inclusions in (3). It follows every maximizing tie through 1,726 prefix paths. Of these 731 have both endpoint counts in the strict interior. The checks run each eligible end and every interior construction, including 103 interior steps of positive cost. They do not use a one-NOT source.
