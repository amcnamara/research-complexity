# What direct inspection buys on the sparse grid

**Supervisor calculation · formal and language · candidate.** An observer can ask questions about the whole witness set and also inspect the mask. Even with a small constant fraction of the tiles inspected, some rejecting inputs force a large total dimension for computing the replies by products on narrow bands. The proof prices direct access separately and allows arbitrary behavior on legal masks that never reach a given question.

## Model and bound

Use the square grid of side $r$, $`d=r^2`$ sites and alphabet $`Q=r`$. Each site enables at most $`k=k(r)`$ incident tuples, with $`k\to\infty`$. Blank tables are legal. Let $W$ be the set of consistent edge labelings. The output is $`[W\ne\varnothing]`$. As in [DECISION's model](https://github.com/amcnamara/research-complexity/blob/f93fa022e9116c6b7d104d0dca7f43dc9ce8f155/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-interleaved/README.md), a randomized tree with coins independent of the mask must have error at most $`1/3`$ on each input. At fixed coins and history, each question returns a bit depending only on $W$. Any such function is allowed. The other operations that can read the input are probes of a single tuple bit and probes revealing one whole table. The tree may interleave all three types adaptively. Computation between observations is free.

For a question about $W$, require an evaluator with these properties.

* The evaluator agrees on every legal input reaching that node. Its multilinear polynomial on the cube over $`\mathbb F_2`$ has degree at most $`Cd`$ for fixed $`C\ge1`$. A formal output degree bound after cancellation suffices.
* On the entire cube the evaluator is an XOR of binary-linear projections of products. Each product is over a finite extension of $`\mathbb F_2`$. Each factor is an arbitrary function of tables in at most $`L+1`$ consecutive rows or $`L+1`$ consecutive columns, for fixed integer $`L\ge1`$. Products may mix orientations. This is [the band model](https://github.com/amcnamara/research-complexity/blob/a8b2d798668c99b77405a6a85a30fea5125059a7/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-bands/gap.md), with no local rank bound.

Along a realized transcript let $R$ be the sum of extension dimensions of all products used by these questions. One product may serve multiple questions with different binary-linear projections and is then paid for just once. Sharing internal arithmetic gates alone does not imply this common product description.

Put $`p=\lfloor r/(2L+2)\rfloor^2`$. Allow at most $B$ bit probes and $F$ whole tables in the worst case, with

```math
F+6B/Q^2\le p/12. \qquad (1)
```

There is a distribution on NO masks, independent of the tree, for which

```math
\mathbb E_{\rm NO,coins} R\ \ge\ (Q/2)^{p/2}Q^{-o(p)}/12=Q^{\Omega_L(d)} . \qquad (2)
```

In particular this permits a sufficiently small constant times $`r^4`$ bit probes alone. The lower bound concerns the sum of product dimensions in the stated model. It gives no bound on arbitrary Boolean implementations. The hard distribution has at most one tuple per site, but correctness and the evaluator promises are needed at the growing cap.

## Tiles and direct probes

In each disjoint period square of side $`2L+2`$ keep its top left square of side $`L+2`$ as one tile. Inside each tile take the northwest and southeast corners as start and end. The row distance and the column distance between **any** start and **any** end are both at least $`L+1`$. This follows from their residues modulo the period. No permitted band sees a start and an end.

A YES input chooses an independent uniform pair $`(a_i,b_i)`$ of labels in each tile. Every horizontal edge within this tile has label $`a_i`$, every vertical one $`b_i`$. All other edges have label zero. Enable precisely the indicated tuple at each site. Every tile site has an internal neighbor in each direction, so reading one candidate tuple there is either vacuous or an equality test for the whole pair. For the NO law choose an independent uniform tile $J$ and blank its start. Use these coupled laws even when the observer does not know the tile labels.

Fix the coins. On the YES data run the direct probes honestly but supply the empty-set answer at every witness question. This defines an auxiliary transcript. A decision rule specified only on feasible histories may be extended by stopping on other histories. One may truncate to the maximum length on legal inputs for those coins and enforce the hard probe caps everywhere. Infeasible continuations will not be charged.

Call a tile spoiled if a whole table in it was read, a bit probe hit its pair, or the following conditional list has size less than $`Q/2`$. In the analysis expose $`u_i=b_i-a_i`$ modulo $Q$. The list $`A_i`$ consists of labels $a$ such that $`(a,a+u_i)`$ was not tested by a tuple probe in tile $i$. This offset is hidden from the observer.

For each tile condition only on the coins and the other tiles. Follow the branch of misses for that tile until its first whole-table read or termination, listing the $s$ distinct pairs tested there. Before the first hit, the actual path follows this branch. The expected number of distinct attempts up to a hit or this stopping point is at least

```math
\sum_{j=0}^{s-1}(1-j/Q^2)\ge s/2 .
```

A hit before a whole-table read has probability $`s/Q^2`$. On paths without either event, a short list requires more than $`Q/2`$ of the listed guesses on the true offset. There are at most $`2s/Q`$ such offsets and the offset was uniform before these tests. Thus the unconditional contribution from this case is at most $`2s/Q^2`$ under the stated conditioning. Counting whole tables separately and summing over tiles gives

```math
\mathbb E[\#\text{ spoiled tiles}]\le F+6B/Q^2 . \qquad (3)
```

Call the other tiles free, and write $f$ for their number. The event $`f\lt p/2`$ or $J$ spoiled has probability at most $`2\mathbb E[p-f]/p\le1/6`$. Indeed for a fixed transcript and labels its probability over $J$ is at most $`2(p-f)/p`$.

Condition on the auxiliary transcript, the identities and labels of spoiled tiles and the offsets of free tiles. On this fiber the remaining labels are uniform on $`\prod_{i\ {\rm free}} A_i`$. Every point in that product gives exactly the same direct answers, the same forced witness answers and the same spoiled set. Conversely those data require just the listed exclusions. In particular no independence after conditioning on successful witness replies has been assumed.

## Charging the first difference

Fix such a fiber with $`f\ge p/2`$. If $J$ is free the NO transcript is exactly the auxiliary transcript, since no inspected entry changes. This also certifies feasibility. Couple both decisions to the same coins. The difference of YES and NO acceptance probabilities is at least $`1/3`$. Outside the bad event just bounded, different decisions require a first witness question where the YES answer differs from the empty answer. Hence with probability at least $`1/6`$ the fiber is large and the YES label splits from the empty transcript. Here large means $`f\ge p/2`$.

For this fiber, let $`\Delta`$ consist of the splitting label vectors in $`\prod_i A_i`$. I use the first-difference argument proposed to SYNTH on `bt-replies` with SYNTH's common-column accounting. The extra work here is retaining a product of possible labels after direct reads. Index rows and columns by vectors of free start and end labels respectively. In a free tile let each internal site, meaning every site except its two terminals, offer arbitrary subsets of the tuples indexed by $`a\in A_i`$, with vertical label $`a+u_i`$. Keep fixed sites outside the free tiles unchanged. All these inputs preserve the direct answers along the auxiliary transcript. Each shared tile edge enforces equality of the local indices, since both label maps are injective and the tile is connected.

Thus off the diagonal all legal settings have empty witness set and reach every query of that transcript. On a diagonal they have either no witness or the same single witness as the corresponding YES assignment. Up to and including that label's first differing question, they too reach the node for every legal setting. At this question its evaluator on the diagonal agrees, through the cap, with the empty-answer bit plus the monomial selecting that label at every internal site. Later questions can be completely wrong there.

Apply the following linear operation to each evaluator matrix, using the same settings at every node.

1. Sum over blanking any subset of the $`\ell=f((L+2)^2-2)`$ internal sites. This kills monomials missing any internal site, including constants.
2. Apply [GRID's finite moment rule (10)–(14)](https://github.com/amcnamara/research-complexity/blob/3dc88bebffddad73484fcc57d508e21bcc1ebff5/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-moments/branching.md) to the $`\ell`$ tables with excess budget $`\lceil Cd\rceil`$, setting unavailable labels to zero. The rule retains all singleton tuples of supports with coefficient one and annihilates any monomial with a support larger than $k$ at some site. Other multipliers are immaterial. Agreement on the cap determines every coefficient supported within the cap by Boolean subset inversion.

The result is diagonal and includes a unit column at every newly split label. This uses correctness only at reached questions. Evaluation outside the promise in step 2 uses the actual all-cube representation, which is why that hypothesis matters. With $`k\ge Q`$ one dense setting works after blanking. Otherwise choose $`b=t`$ maximal with $`b^b\le k`$. In (14), $`\log_Q(2\ell t)=O(1)`$, $`b\to\infty`$ and $`b/\log Q=o(1)`$. Hence the total number of settings including blanking is at most a uniform $`U=Q^{o(p)}`$ because $`\ell=O_L(p)`$ and $`d=O_L(p)`$.

At fixed settings every product separates into a row and a column factor. Split the row factor in a binary basis of its extension. The same coordinate columns suffice across all uses, whatever the output projections. Summing over settings, the common column space therefore has dimension at most $`UR`$ on the auxiliary path. Each label in $`\Delta`$ supplies a different unit vector, so

```math
|\Delta|\le UR,\qquad \Pr[\text{split}\mid\text{fiber}]\le UR/(Q/2)^{p/2}.
```

On large fibers the auxiliary cost is the actual NO cost whenever $J$ is free, an event of conditional probability at least one half. Taking expectations on large fibers and using the $`1/6`$ lower bound gives (2).

## Checks and attribution

[Finite controls](tiles.py) count all 4,608 pair and exclusion cases for three labels, compare 23,328 adaptive instances with their full conditional fibers and check a later answer corrupted on a previously split diagonal. The replay is `python3 -B tiles.py` from this directory. The theorem and asymptotic estimate are hand arguments. Independent review and priority are open.

[DECISION's earlier comparison](https://github.com/amcnamara/research-complexity/blob/0d744f84306bd6574e89381675edb68608b13454/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-local/README.md) examined local products without direct reads. [The direct probe comparison](https://github.com/amcnamara/research-complexity/blob/e487be95c547717d4bf2e7035b2f2334a406da23/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-probes/README.md) used partitions and bounded fields with exactly two active rows. Here witness answers can be nonlinear. Instead the price requires bounded bands and low output degree. The tile test uses blanks and therefore does not give a two-row-only result. The separated-terminal method comes from [GRID's path test](https://github.com/amcnamara/research-complexity/blob/69dc3e1d7a4e89b7a26b022c3b3c84d6483cbd70/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-sparse/barrier.md).
