# Hiding whole local pieces before testing shared interfaces

Use [the same fixed comparison, notation and raw disagreement](bypass.md). Here is a larger class on the negative side. In particular it allows **arbitrary correlations** of the incoming bits of the auxiliary network. No promise to recognize the class is imposed.

## A condition on just one sign

Fix $`1\le r\le3`$. In a raw word $x$ we may ignore any edge on which **both** endpoints have bit zero in every enabled star. We may also keep such an edge. Choose a set $W$ of retained vertices. Partition the remaining vertices into pieces such that

* each piece $J$ is contained in some region $`B_J`$ of the reviewed list,
* there are no remaining edges between different pieces, and
* in the graph on $W$ of remaining edges, **make a clique** of the neighbors $`N_J\subseteq W`$ of each piece. The resulting graph must have treewidth at most $r$.

Call this class $`\mathcal C_r`$. Allow empty $W$ and pieces with no neighbors. The conditions are existential and survive deletion of arbitrary ports. No bound on the number of pieces beyond the host order is required. There is no constraint on treewidth or alphabet relationships **inside** a covered piece. Only the argument about a given input ignores edges. The physical graph stays fixed.

**Claim.** One circuit $`B_*`$ accepts every word of $U$ and rejects every word of $`V\cap\mathcal C_r`$. It works for all the above choices simultaneously without seeing them. It also satisfies $`B_*\le B`$ for [the improved test](bypass.md#two-positive-computations), using the same $r$. One may compute $A$ with it. The joint cost is

```math
 k'_0=\ell-L+O(1)\ \text{NOTs},\qquad
 O(P^{7/2}+P^{2r+1})\ \text{total}. \qquad (3)
```

Here $`P=16v`$, $`\ell=\log_2 P`$, $`L=\log_2\ell`$. Use the same fixed constants in the host and neighborhood list for all sufficiently large orders. This is a **restricted** upper endpoint at degree eight. The covered negative set may include words of the true residual $Z$. No family of positive witnesses needs to be specified.

## Condition every local test at once

For each region $`B_0`$ consider all sets $S$ of at most $`r+1`$ vertices from the region and its immediate neighbors. Include the empty set. For every star assignment $a$ to $S$, ask for a solution on $`B_0`$ in the affine hulls of $`D(x)`$, with free boundaries subject to the following conditions.

* At vertices in $`S\cap B_0`$ use exactly $a$.
* On edges entering $`B_0`$ from $`S\setminus B_0`$ use the bits of $a$ there.

Take all other boundary bits free as usual. This is a monotone predicate on $`O(\ell)`$ feature ports. The extra equations have hardwired constants. The same cubic-size local signed implementation suffices since these are just specified coordinates of the star or edge variables. An empty list fails. Compute the tests including the empty condition by [the same common rank](bypass.md#joint-physical-price). There are at most $`P^{5/4}O((1+\ell)^{r+1})`$ conditions including all assignments, hence eventually at most $`P^{3/2}`$ up to a constant, since the degree is four and each star has sixteen possibilities. No flag is recomputed. This includes the entire previous $B$ through the empty conditions.

After the rank computation use positive gates only. For each set of up to $`r+1`$ physical vertices and assignment to it, tabulate local validity. Require enabled raw stars, agreement on all internal edges and **all** the conditional answers with domain contained in that set, read at the appropriate restrictions. Preaggregate the answers by exact domain and assignment once. Each table entry then consults a constant number of preaggregated bits. The tabulation takes $`O(P^{r+1}+P^{3/2})`$ binary gates. Run [the presence iteration](bypass.md#two-positive-computations) again, using this validity predicate including on full extensions of size $`r+1`$. Output presence of the empty assignment at termination. This is $`B_*`$. The cost of this second iteration fits (3). There is no second signed phase.

## Why the test works

A coherent row survives the first iteration giving $D$. On every conditional test at its restrictions use the row itself. Thus all its projections survive the second iteration, proving acceptance. A failed empty condition prevents the empty entry from the start. This proves $`B_*\le B`$.

Suppose the empty entry survives for $`x\in\mathcal C_r`$. Fill bags of a decomposition of width $r$ on $W$ starting from the empty entry as in [the consistency proof](bypass.md#what-a-surviving-entry-certifies-locally). When $W$ is empty there is nothing to fill. The resulting assignment respects the tested conditions in every filled bag, even those with $`r+1`$ vertices. Each $`N_J`$ is contained in one bag. Indeed the subtrees of bags of its members meet pairwise and thus have a common node, by taking the deepest of their roots in a rooted tree. In particular $`|N_J|\le r+1`$. Each of these vertices belongs to $`B_J`$ or is adjacent to it. Consequently the assigned stars on the **entire interface** pass the conditional test on $`B_J`$. For an empty interface use the empty condition.

Restrict that test's solution to $J$. It agrees with the assignment on every remaining crossing edge. This statement holds even if $`B_J`$ includes many vertices from other pieces or from $W$, since only its solution inside $J$ is used. Every ignored crossing incidence is zero throughout its raw hull on either side. Thus these solutions and the assignment on $W$ glue to a global solution in the raw affine hulls, as $`D(x)\subseteq x`$. Common tables covering the input impose affine parity conditions on every hull. Summing them on the global solution counts every table entry twice against an odd charge. Hence $`x\notin V`$, proving the claim.

## Consequences for the two decisions

Take $W$ to consist of the auxiliary vertices in [the bypass construction](bypass.md#which-inputs-disappear-from-the-disagreement). Hide each direct piece including its anchor. Its interface is at most one vertex. Hide all unused vertices as singletons, ignoring edges pinned zero on both ends. The condition holds whether incoming statuses are independent, correlated or affine with a nonzero offset. For the [optional marker](residual.md#one-raw-repair-inside-the-original-disagreement) keep it and its unused neighbors as a disjoint tree in $W$.

Thus one may also take arbitrary non-affine port deletions, arbitrary placements, lengths and contacts satisfying the condition and the **full positive side**. In particular the closure family of independent bypasses in the companion proof, including the long paths with both signs in $Z$, is decided by this same circuit. For the positive wire $A$, the extra correlated cases remain outside that proof.

On the original full decision use the smaller disagreement $`Z_*=\{A=0,\ B_*=1\}\subseteq Z'\subseteq Z`$. No negative of $`\mathcal C_r`$ survives there. The [same merge price](bypass.md#joint-physical-price) holds for $`A\lor(B_*\land G)`$ with a raw $G$ required only on $`Z_*`$. The new consistency computation is fed once from the final flags and the raw inputs. The additive circuit is still $`O(P^7)`$ at $`r=3`$. This reduces the outstanding promise without assuming a cheap $G$.

A lower argument using just correctness and exact minimization **for these restricted obligations**, even jointly for every layout, cannot beat $`\ell-L+O(1)`$ at $`P^8`$. The same ceiling holds on adding every positive, including all exterior supersets. A lower bound for the actual problem must use negatives outside this coverage or additional consequences of optimality on the actual problem. [The descending count](residual.md) makes this precise even after reselecting faces at a physical minimum.

## Local checks

[Interface.lean](Interface.lean) on Lean 4.19 at trust zero proves gluing given retained and local section witnesses, cancellation of the two copies of each internal edge in the one-bit slope test, and the final Boolean splice. Each axiom report lists only propositional extensionality, classical choice and quotient soundness. The existence of the sections via tree decompositions, rank implementation, geometry and accounting are hand proofs.

[interfaces.py](interfaces.py) checks 30 placements and parity choices on the four-regular complete graph of order five with singleton test regions. On all 15 inconsistent cases ordinary consistency through three retained entries and one extension survives, as do the singleton probes conditioned on up to three neighbors. Conditioning on the whole four-vertex interface rejects all 15, accepting all 15 consistent cases. On a triangle of auxiliary variables with two incoming edges the program enumerates all linear local domains. Of the 2,560 incoming-bit tests, 1,226 are locked, 1,226 separately free and 108 correlated. It also checks 32 local marker projections. These are small instances of the rules and include no large-order hardness test. No independent review is claimed.
