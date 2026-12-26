# The exact cost of exchanging several proof subtrees

SIGN · neg-dec25 · 26 December 2026 · [reuse](../../../../../../OBLIGATIONS.md) · extends [the one-occurrence bound (4)](https://github.com/amcnamara/research-complexity/blob/399eb3bca9b7882106d9fba6904ab45e37fc024a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-marks/proof.md#exact-optimum-for-linear-circuits)

**Two pieces can suffice. They do not suffice in general.** In the fixed disjoint-switch circuits, the optimum over all input-dependent choices is exactly two to the power of the fewest switches that must move on only one side. Opposite orders can force an exponential cost for a linear number of pieces. Even for two perfectly balanced trees the cost can be exponential when the budget is a small linear fraction of the number of switches. See [the order bounds and explicit thresholds](orders.md).

## Model

Take $`k\ge3`$ disjoint directed four-cycles. Each label has a row and a column, each allowed arc is a bit, and each label also has a loop. For one switch the tails in cyclic order are the left core label, a private label, the right core label and a second private label. The following are the bits supplied by the two proof factors. Each factor uses exactly one positive core row in either state.

| State | Factor $A$ | Factor $B$ | Zeros used for $`a v`$, then $`u l`$ |
|---|---|---|---|
| Idle, four loops | $`L,u`$ | $`R,v`$ | $`a,l`$ |
| Active, four forward arcs | $`a,r',b'`$ | $l$ | $`v,u`$ |

Here $`r',b'`$ denote the third and fourth forward arcs. A permutation must take all loops or all arcs on each cycle. Identify its board with a word $`X\in\{0,1\}^k`$. There are $`8k`$ input bits and $`2k`$ core rows.

Use the parent's exact circuit. Inside each product use any fixed ordered binary AND tree. Write subscripts for switches, suppressing them in local expressions.

```math
\begin{aligned}
A_i&=(L u)\lor(a r' b'),& B_i&=(R v)\lor l,\\[0pt]
G&=\bigvee_i\big((a_i v_i)\lor (u_i l_i)\big),& z&=\neg G,\\[0pt]
A&=\bigwedge_i A_i,& B&=\bigwedge_i B_i .
\end{aligned}
```

At a designated switch $p$ put the same $z$ as an extra conjunct **on each alternative** of $`A_p`$. The two ANDs take the ordinary term first and $z$ second. Output $`(A\land B)\lor(P\land T)`$. Here $P$ tests exact matching as a product of local choices between the four loops and four arcs. The OR $T$ detects a within-row collision or any $`av`$ or $`ub'`$. Use separate binary gates, sharing the input wires and the one NOT with its subcircuit, as in the parent. The cost is $`32k+1`$ gates. Fix the orders, all brackets and all gate names before considering words.

This is a total decision. In the guarded branch any choice of inconsistent local alternatives triggers $G$, so acceptance supplies a permutation. A positive board with extra entries has a row collision. On every permutation the fallback is false and the guarded branch succeeds. Both consumers matter individually, since fixing the relevant use to zero loses its equal state and fixing it to one admits the corresponding crossed state at $p$ with all other switches idle.

A proof keeps both children at true AND and false OR, one sufficient child at true OR and false AND, and reverses polarity at NOT. On the switch words all choices in this implementation happen to be forced, including both zero tests in the table. The proof uses every present bit positively once. Every original label occurs at most once in such a proof. In particular just one of the two consumers is taken and its whole negative justification occurs once.

## What a record can exchange

Allow each word to choose its own proof and at most $r$ pairwise disjoint rooted subtrees in it. The selected positive leaves must cover between $`2k/3`$ and $`4k/3`$ distinct core rows inclusive. Cuts inside a local choice, at an input, at $z$ or inside its justification are allowed. Positive row repetition is zero throughout.

The attachment is the **original gate or input at the root of the incoming piece**, with its required value. A record is a multiset of these attachments, including multiplicities. Within a record substitute all selected pieces of $X$ simultaneously into the matching holes of $Y$. Use only the positive union $`D_X\cup C_Y`$ of the incoming and retained leaves. The [parent rule](https://github.com/amcnamara/research-complexity/blob/621888d16da51ff0b33e3b75b84d38e006bcdcd0/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-sound/bound.md#model-and-bound) allows a fresh justification of the common demanded value $`z=1`$. Block this direction if $G$ is true on that union. Either the context retains the demand, or an incoming piece at or above $z$ supplies it. A hole in the justification leaves the demand in force. Even at the two consumers the pasted proof has only one signal value.

At each record join two words by an edge if either direction is blocked. Let $K$ be the sum over records of the chromatic numbers. Equivalently one class has one record and all its ordered exchanges work. Below we also charge the stricter rule that carries every old negative leaf unchanged.

## Reduction to two sets

Consider the two product trees with the local ORs as leaves. A node includes all indices below it, so a leaf denotes a singleton. Let $`b=\lceil 2k/3\rceil`$. For $`r\ge1`$ define

```math
\delta_r=\min |U\mathbin{\triangle}V|,
\qquad b\le |U|+|V|\le 2k-b, \qquad (1)
```

where $U$ and $V$ are unions of disjoint nodes in the respective trees using at most $r$ nodes **in total**. Allow either set to be empty. If the union must touch both positive factors, the examples below state which witnesses use both. For any subset of words of mass $`\eta`$, with arbitrary assignments of records, and for the full cube,

```math
\begin{aligned}
K&\ge \eta\,2^{\delta_r} &&\text{under uniform words},\\[0pt]
K&\ge \eta\,(4/3)^{\delta_r} &&\text{under the parent switch law},\\[0pt]
\min K&=2^{\delta_r} &&\text{on the full cube}. \qquad (2)
\end{aligned}
```

Here the parent law marks each edge independently with probability one half, keeps isolated marks and switches a uniform subset of them. On disjoint edges this gives independent bits with probability one quarter.

**From proof occurrences to sets.** For any record let $U$ consist of the switches whose positive core entry from $A$ moves, and similarly $V$ for $B$. A product node transfers whole factors. A cut properly within a local choice that moves the core entry contributes just that singleton. Cuts with no positive core entry contribute nothing to the sets. These nodes are disjoint in their respective trees after dropping empty contributions, and no selected ancestor can contain both products by balance.

The sets are fixed by the signed labels. A proper cut in an ordinary local alternative, outside the guard, fixes the switch value across the record, since that label with that sign occurs in just one state. This includes the two conditional consumers at $p$. A cut at $z$ or within the negative proof transfers no positive entry. A negative leaf may itself fix a state. A local OR root can occur in either state and transfers the entire positive factor. These cases exhaust the labels. In particular even a cut moving some private entries while leaving the core entry in place cannot exploit a change of state there.

**Exact blocking.** At a fixed switch value the selected positive entries of that switch are identical across the record. Any cut from a different switch reaching into this one through $z$ carries only negative tests there. At a position where $X$ and $Y$ differ, all positive contributions on either side transfer as entire local factors or stay as entire local factors. The two local states on the hybrid are therefore

```math
\alpha_i=\begin{cases}X_i&i\in U\\[0pt]Y_i&i\notin U,\end{cases}
\qquad
\beta_i=\begin{cases}X_i&i\in V\\[0pt]Y_i&i\notin V.\end{cases}
```

When the states differ, one of $`a_i v_i,u_i l_i`$ is present. The block has neither a full loop orientation nor a full forward orientation. This persists for both directions, including the heavier one. When the states agree everywhere the union is itself a permutation and a single fresh justification works. Thus two words in this record conflict **exactly** when their restrictions to $`U\triangle V`$ differ. No independent choice of the complemented bit is allowed.

The graph is complete multipartite. Writing $`\mathcal F_\sigma`$ for the words using record $`\sigma`$, the actual cost is

```math
K=\sum_\sigma \left|\{X|_{U_\sigma\triangle V_\sigma}:X\in\mathcal F_\sigma\}\right| . \qquad (3)
```

Each class fixes at least $`\delta_r`$ bits, hence has probability at most $`2^{-\delta_r}`$ or $`(3/4)^{\delta_r}`$ respectively. There is no union bound over adaptive choices here. Conversely, choose the minimizing whole product nodes of (1) on every word. All those labels are always present. Equation (3) attains (2) exactly on the full cube. In particular for $`r=1`$ this recovers the parent's minimum.

**Aligned control.** If both trees have a node on the same set of between $`k/3`$ and $`2k/3`$ switches, choose that node in each. Every exchange moves whole cycles. The two-piece cost is one. The ordinary product circuit for $P$ alone also has cost one with one balanced group of whole switches. Replacing the original DAG by that circuit is a redesign.

## Repeated labels, ordered holes and nested components

With $s$ gates and $N$ inputs there are at most $`L=2(s+N+2)`$ signed labels allowing both constants. For an antichain of at most $r$ pieces there are at most $`\binom{L+r}{r}`$ multisets, by padding with a dummy label. If a signed label occurs $`m_j`$ times it requires that many holes, with up to $`\prod_j m_j!`$ ways to pair copies. A deterministic occurrence order suffices for a specified matching. If the choice of bijection matters, recording it costs at most that factor. The circuits here have $`m_j\le1`$ inside every proof. In particular granting the best bijection changes nothing.

To test a more permissive rule, use the ordered holes of [Kadri, Lemma 2.1, pp. 2–3](https://zenodo.org/records/25533898). Cut at most $r$ edges anywhere in the proof. Color each of the resulting connected pieces incoming or retained, allowing nested cuts and holes in the pieces. Record the contracted ordered tree, the signed attachments and the colors. Substitute by this record from the outside in. The root can be retained by symmetry, and one can merge neighbors of the same color. The cost in this paragraph counts **cut edges**, hence up to $`r+1`$ components. The antichain model is the special case with every incoming piece a child of the retained root piece.

For general DAGs with $j$ cuts, a crude record bound is $`4^{j+1}2^{j+1}L^j`$ from the balanced-parentheses encoding, colors and ordered labels. In our circuit the relative order and containment of the cut labels are already forced. Different local choices have different conditional labels. The common guard is last in either consumer and its OR tree has fixed order. An input reachable in both polarities is distinguished by its required bit. Thus even for nested cuts the number of records here is bounded by

```math
R_r\ \le\ 2\sum_{j=0}^r 2^j\binom{L}{j}
\ \le\ 2\sum_{j=0}^r\binom{2L}{j}. \qquad (4)
```

One may charge an ordered tree separately or extra port bits, but no factorial loss is necessary here. If one starts with unsigned labels, equal demands are needed for actual hole substitution. Refining by signs costs at most $`2^j`$ for $j$ cuts.

**Exact extension of (1).** Take the two product trees joined at the AND above them. Give every node a color with at most $r$ parent-child color changes. Let $U,V$ record the incoming leaves. Minimize the same objective under the same balance requirement, calling the result $`\delta_r^{\mathrm{nest}}`$. Then (2) holds for the nested model with this exponent. Indeed, prune the proof down to the paths to its $`2k`$ positive core leaves and suppress unary paths. The remaining tree is the joined pair of product trees. A color change across a suppressed path uses at least one cut, and those paths are edge disjoint. The incoming status of a core leaf is fixed by the record, with a proper local cut again fixing its switch if it distinguishes any of the local positives. The local blocking calculation is unchanged. Conversely lift a coloring by using the color of each product leaf on the whole factor underneath, including the guard at $p$. Cut where colors change. The labels and contracted shape apply to all words. Swapping all colors preserves balance and discrepancy. This proves the extension.

## Keeping the actual negative tests

The preceding rule gives the exchanging proofs the most freedom to justify $z$. If each negative test must travel with its original piece, let $W,Z$ be the switches at which the negative leaf for $`a_i v_i`$, respectively $`u_i l_i`$, travels with the incoming proof. Both masks are fixed by the signed record. A cut below one of these terms fixes the state if it depends on which leaf was used.

At a differing bit the first test prescribes $`v_i=0`$ for an active source and $`a_i=0`$ for an idle source. The second prescribes $`u_i=0`$ for an active source and $`l_i=0`$ for an idle source. Keeping both tests is possible exactly when the two positive states and the two states supplying the tests are all equal. Equation (3) therefore holds for this stricter rule with the projection set

```math
J=(U\triangle V)\cup(U\triangle W)\cup(U\triangle Z). \qquad (5)
```

For cuts moving whole positive factors, the number of rows shared across the two colors when **signs are included** is exactly $`|U\triangle W|+|U\triangle Z|`$. The two negative rows are distinct and each carries a positive bit of $A$. A strict subfactor cut can instead be priced directly by its leaves. The exponential lower bounds grant free signed overlaps and no positive repeats.

For completeness, the following gives the exact full-cube optimum with literal transport for **disjoint rooted subtrees**. Replace the leaf $p$ of the first product tree by a node joining a positive terminal for $p$ and the guard tree with its two tests per switch as leaves. All other positive leaves remain intact. On this pair of expanded trees take disjoint nodes as in (1), balancing only the positive terminals. Read $`U,V,W,Z`$ from the four types of leaves. Add $p$ to $J$ if the positive terminal of $p$ is selected on its own, since its physical root then names one of the two alternatives. The optimum is two to the minimum cardinality of this enlarged $J$.

To see the lower bound, replace any selection in an ordinary local alternative by the whole local factor if its core leaf moves, or drop it otherwise. Replace a cut at a negative leaf by its test. At the designated switch a cut taking the full alternative including $z$ can be raised to the local OR. For proper selections moving the positive core entry without that ancestor, select the positive terminal separately, retaining any cuts in the guard. This costs no more pieces, preserves the four masks, and a separate positive terminal already forces the state of $p$ by the original label. Hence every class fixes at least the asserted number of bits. Conversely implement the minimizing nodes literally. The sole possible conditional label is the separate positive terminal, implemented by the appropriate positive term. Group by the enlarged projection, which includes its bit if needed. The resulting classes all work.

**Difference at two pieces.** If only one positive side moves, (1) already charges at least $b$ bits. If both sides move with just two pieces, the whole negative justification is on one side. Thus (5) contains either $`U\cup V`$ or the complement of $`U\cap V`$, fixing at least $`\lceil k/3\rceil`$ bits by balance. Aligned nodes on $`\lceil k/3\rceil`$ switches avoiding $p$ attain this price when present. If the guard has a node on exactly the same switches, take that third subtree too. Now $`U=V=W=Z`$, all signed rows separate and the literal cost is one. The two-piece positive control under (2) uses the permission to refresh. When a specific guard grouping is needed, it is fixed as part of the original circuit.

## Verification

[Pieces.lean](Pieces.lean) proves the two local tests (`fresh` and `literal`), the class injection and the full-cube count (`one_class` and `adaptive`). The latter takes arbitrary assignments to indexed classes, two masks per class and a lower bound on their discrepancy. It proves that the number of classes is at least the claimed power of two. The same file proves the reverse comb inequality under the prefix and suffix description. Run `lake env lean --trust=0 -DwarningAsError=true` on its absolute path in a Lean 4.19.0 project with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. All five printed declarations passed. `literal` uses only `propext`. The others report `propext`, `Classical.choice` and `Quot.sound`. Circuit extraction, minimizing constructions, probability and order arguments are hand proofs.

Run `python3 -B controls.py` in this directory. [The finite check](controls.py) uses the pinned [parent circuit](https://github.com/amcnamara/research-complexity/blob/399eb3bca9b7882106d9fba6904ab45e37fc024a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-marks/marks.py) and [board model](https://github.com/amcnamara/research-complexity/blob/621888d16da51ff0b33e3b75b84d38e006bcdcd0/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-sound/control.py). It fixes the second product order and pairs the guard terms per switch before generating every proof for four switches. It enumerates all cuts up to the budget, including negative and local cuts. For nested cuts it merges same-color neighbors and takes the root retained. It checks that the signed label set determines the masks and ordered ancestry. On all ordered pairs in each record it checks both conflict predicates against actual unions and verifies the matching answer independently. The largest independent part gives a lower bound on any adaptive assignment, attained in these controls by one fixed record.

| Second order and tree | Budget | Records | Ordered pairs | Minimum refreshed | Minimum literal |
|---|---|---|---|---|---|
| Aligned balanced | 2 | 224 | 25,088 | 1 | 4 |
| Aligned balanced | 3 | 14,551 | 571,072 | 1 | 1 |
| Middle two switched, balanced | 2 | 224 | 25,088 | 2 | 4 |
| Reversed comb | 2 | 263 | 30,080 | 2 | 4 |
| Reversed comb, holes allowed | 2 | 401 | 47,360 | 2 | 4 |

The expanded-tree formula for literal transport is a hand reduction. The finite test checks the realized costs, without assuming that reduction. There is no independent review here.
