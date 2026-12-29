# Simultaneous compensation for the reviewed affine ranks

**Extension of the decision obstruction.** One can include the actual reviewed rank, raw weight, and any fixed finite number of alternative bounded groupings **together**. The groupings need not refine one another and may be chosen by the circuit. Even joint signed answers confined to narrow bands of these ranks do not remove the need for extra signals in the following sense.

## A class of permitted observations

Keep [the experiment](order.md#exact-cost-of-using-the-two-counts), [the three lower inputs](spread.md#how-many-control-settings-must-one-hit-serve), the fixed graph including every request and match, the prescribed singleton charge and both full closures. Write $W$ for raw weight. For each of $d$ partitions of the vertices into groups of at most $B$ vertices, use [the affine rank](https://github.com/amcnamara/research-complexity/blob/eeb35dde75116c6810c5b5b0054146a5b5e6c319/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-window/proof.md#model-and-consequence). List the patterns on crossing incidences extending inside each group, using its actual enabled tuples. Take the affine dimension of the list over the binary field, zero for an empty list, and sum over groups. Denote the resulting scores by

```math
                         S=(W,R_1,\ldots,R_d).
```

Take arbitrary fixed $d,B$ before letting $P$ grow. Partitions can depend on the order and the implementation, including different arrangements at each order. Replace the [condition on weight alone](bypasses.md#hypotheses-and-consequence) by

```math
 \begin{gathered}
 x,y\text{ of opposite required residual signs in either order},\\[0pt]
     S(y)\ge S(x)+\lambda\mathbf 1
               \quad\Longrightarrow\quad D(x)\le D(y).
 \end{gathered} \qquad (1)
```

All coordinates are compared. The rest of the model, including one-sided filters, shared physical gates and the definition of the extra marked wires, is unchanged. For every $`1\le\lambda\le\ell`$,

```math
 \boxed{\quad \lambda\,2^k+\ell\sum_j (r_j+1)2^{u_j}=\Omega(P).\quad} \qquad (2)
```

Here $k$ is the total number of NOTs. The $`r_j`$ marked signals of group $j$ may depend on the $`u_j`$ NOTs of an ancestor-closed set, with all input and output taps of that set also permitted. The groups of signals are unrelated to the vertex groups. Use the [interleaved formulation](bypasses.md#interleaved-gates-and-actual-variations) for the path condition. The joint variation form there holds as well on the new grid. Only fixed parameters, including the gate degree, affect constants.

In particular all positive thresholds of the different ranks, every score-pair bit for a selected interval of width at most $`\lambda`$ in **any one** of them, and any positive recombination of those bits obey (1). The inside of each gated interval may use any positive circuit, however strongly it depends on raw permissions. The comparisons need not be chosen from a predetermined catalogue of starts. One may use different orders for different intervals. The hypothesis concerns the **outputs** entering the decoder through this allowance. Ungated internal wires need separate justification. A full-rank binary selector with freely accessible signed branch flags is not a list of positive cuts.

The [reviewed width-seven and width-eight answers](https://github.com/amcnamara/research-complexity/blob/1f42985a23d9f3b842688c7f2759ab1c7040c197/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-windows/review.md) at their actual ranks are covered by gating each positive simulation between its two rank guards. Empty group lists cause no difficulty. Conjoin nonemptiness **inside** each simulation. Above the band force the gated signal to one regardless. Even buying all $O(P)$ separate simulations this way costs $`O(P^7)`$ at width seven and $`O(P^8)`$ at width eight. The latter estimate alone supplies no literal-cap slack. In particular the estimate covers all starts at width seven and any sublinear number of separate starts at width eight within the cap. The lower assertion grants all such gated answers even without any restriction on their joint synthesis price. It does not need a literal-cap upper bound for each possible input library.

## The increments that have to be matched

Each rank is increasing. Turning on one port changes each rank by at most $4B$. For any nonzero star port $a$ at a vertex, consider the vector increment $v$ of $S$ on enabling that port. It depends only on the union $`H_a`$ of the vertex groups containing that vertex, including the vertex itself. Each $`H_a`$ has bounded size. Each vertex belongs to boundedly many such sets, counting all ports. This holds even for partitions with no graph locality. In particular each $`H_a`$ meets only boundedly many other such sets.

For each possible

```math
                  v\in\{1\}\times\{0,\ldots,4B\}^d
```

record the nonzero star ports $a$ where it occurs on **some** assignment to $`H_a`$ with every all-zero star present. The port itself starts off. No consistency between assignments for different ports is required. Call $v$ common if there are at least $`\epsilon P`$ such ports, for a sufficiently small fixed $`\epsilon\gt 0`$ specified below. Otherwise call it rare. Write $`\mathcal C`$ for the common vectors.

Every coordinate of $`V_*=\sum_{v\in\mathcal C}v`$ is positive. Indeed each partition has linearly many crossing incidences. Each group is proper by bounded size and has a crossing edge by connectivity. At a crossing incidence, start with zero stars alone and add just the tuple whose only one is on that edge. The corresponding boundary dimension rises by one, since both patterns extend with internal edges zero. Distinct incidences give distinct physical ports. Some vector at those ports is common, by the fixed bound on the number of vector types and a sufficiently small $`\epsilon`$. The weight coordinate increases on every addition. With no partitions the weight assertion follows directly.

## Keep rare increments out of the hard tasks

The following details ensure that the local types used to compensate a failure are available in the exterior. The original graph need never be changed.

1. Use [the induced packing](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#graph-and-lifting-premises) on the fixed skeleton of order $`n=\Theta(P)`$, with expansion $`\sigma`$, degree bound $`\Delta`$, packing fraction $`\rho`$. Mark a skeleton owner if **any** of its physical tuple vertices has a port recorded for a rare vector. Mark all such owners before choosing internal links. There are at most $`(4B+1)^d\epsilon P`$ of them. For $`T=\lceil C\ell\rceil`$ the packing gives at least $`\rho n/T`$ disjoint sets of size $T$ with the prescribed induced expansion. For a sufficiently small fixed $`\eta\gt 0`$ take $`\epsilon`$ small enough that fewer than $`\eta\rho n/2`$ owners are marked. At least half the sets have at most $`\eta T`$ marked owners.
2. In each of these sets delete the marked owners and prune to an induced set of size at least $T/2$ and expansion at least $`\sigma/4`$. Indeed iteratively remove any nonempty shore of size at most half the remainder with smaller relative boundary than $`\sigma/4`$. If the union of pruned shores first reaches $T/4$, it has size at most $5T/8$. Its original boundary is at most $`\Delta\eta T+5\sigma T/32\lt \sigma T/4`$ for small $`\eta`$, a contradiction. The retained size and expansion follow, taking also $`\eta\lt 1/4`$. The [cycle rounding](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#split-the-degree-once) gives a linear middle boundary in $T$. Increase the fixed $C$ for all comparison costs in [the simultaneous failure argument](bypasses.md#hard-data-and-a-compensating-prefix). All possible permission sites after suppressing unused links are on retained owners. This is why the marking included **all** ports at their tuple vertices.
3. Use the [three large pieces, small tasks and branched stem](https://github.com/amcnamara/research-complexity/blob/316488dc01033a6cb3dc5b011f2754de21bc34ff/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-weak-guards/law.md#install-three-large-pieces-alongside-the-sweep). The earlier selection needs only disjoint expanding small pieces of sizes between fixed multiples of $T$, numbering $`\Omega(n/T)`$. For clarity, reserve three disjoint expanding sets of a sufficiently small fixed linear size by the packing premise. Choose a much smaller fixed positive total fraction of the pruned small pieces. Delete their owners from the reserved sets and prune as above. The resulting large pieces are still linear. The [short core traversal](https://github.com/amcnamara/research-complexity/blob/570dc500ef509dfb9874f879449eeaba8e9ff428/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-003129-core.md#a-common-path-to-many-unit-trees) then keeps $`\Theta(P/\ell)`$ distinct small marks. Use the two extra left marks, right branch and linear stem of the cited placement. The active vertex fraction can be made as small a fixed constant as needed **after** $`\epsilon`$ is chosen. First choose the large fraction, then the small fraction, then the core traversal and stem fractions. Losing fixed factors in the number of small tasks does not affect its order.
4. Except at the forcing source all lists contain the all-zero star. Indeed the socket and tree constraints are homogeneous, units are fed by equality from the core, and the junction uses homogeneous parity. Only the source pins one. Drop from the sweep any small task with a permission neighborhood $`H_a`$ containing that vertex, fixing those tasks to top. There are at most constantly many by the neighborhood bound. Thus all unpinned small permission changes are at nonzero ports with common increment vector at every intermediate word. This also holds for a deletion, using the reversed addition.

The hard family is chosen after the bounded groupings on the already fixed host. The small task law still follows from the unchanged three lower hypotheses. In particular the pruning does not import a new lifting assertion for a variable alphabet.

## Independent padding directions

For each $`v\in\mathcal C`$ choose $`N=\lfloor\delta P\rfloor`$ realizing sites with all the $`H_a`$ disjoint across **all** choices and avoiding every active vertex. To see this, let $`C_*`$ bound both the number of sites whose sets contain any vertex and the number of sites lost on selecting one set, counting the site itself. Use fewer than $`\epsilon P/(4C_*)`$ active vertices. Take $`\delta`$ so small that $`C_*|\mathcal C|\delta\lt \epsilon/4`$. Greedy choices always leave a site of the requested type. The estimates use the number of distinct possible ports, regardless of how many assignments realize a type at one port.

At each site fix one realizing assignment with the all-zero stars, retaining the switch of that port alone. Fill the rest of the exterior with just all-zero stars. Use a separate prefix of length $N$ per type. The changes contributed by these prefixes are **exactly additive** and independent of every active permission since each switch has its entire neighborhood to itself. Arbitrary such padding preserves the required signs and $Z$ by [the core argument](https://github.com/amcnamara/research-complexity/blob/570dc500ef509dfb9874f879449eeaba8e9ff428/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-003129-core.md#what-each-permission-word-means). In particular, unused incidences at the active boundaries are pinned to zero on that side. Inconsistency of the active constraints is unchanged by filling exterior stars. No free input about a padding choice goes to the circuit.

Fix one-sided filters as in [the weight proof](bypasses.md#hard-data-and-a-compensating-prefix) and keep the carrier $Q$ at its base coherent row. Use the **diagonal** of these prefixes, all lengths equal to $i$, as the increasing line. The simultaneous failure lemma and exceptional-center count apply unchanged to this line. Let $`b_*`$ bound the number of permissions in any one small task, $`b=b_*+\lambda`$. At each good center the argument gives a failing substitute holding all comparison values at the left diagonal endpoint $i-b$.

Changing the successful row to that failure on the fresh task changes the vector of scores, at any prefix choices, by

```math
            \sum_{v\in\mathcal C} c_v v,\qquad
                      \sum_{v\in\mathcal C}|c_v|\le b_* .
```

Indeed change the differing permissions one at a time and record the signed increment. All types are common by the pruning and the zero-star condition. No neighborhood of a prefix switch contains any changed vertex, so the same increments in sum work for all prefix choices. For this negative use prefix lengths

```math
                          i_v=i+\lambda-c_v .
```

All lie between $i-b$ and $i+b$. Consequently the same lower and upper comparison vectors sandwich the negative. But the vector of scores now rises **exactly** by $`\lambda V_*`$ from the positive at $i$. The next positive with diagonal index $`j\ge i+2\lambda`$ exceeds this negative by $`(j-i-\lambda)V_*`$. Both rises are at least $`\lambda`$ in every coordinate. The proof of [the interleaved inequality](bypasses.md#interleaved-gates-and-actual-variations) therefore goes through, including the empirical version on these successful lines. This proves (2).

### Example with one grouping

A crossing unit star supplies increment $(1,1)$ in weight and affine rank. A different unused group with full boundary dimension can supply $(1,0)$ by adding a redundant star. To put that group at full dimension keep the zero stars and each single-crossing incidence star. These give the entire affine dimension with other incidences zero. There are still unused ports. Thus a weight change $a$ and a rank change $b$ can be offset by $b$ copies of the first increment and $a-b$ copies of the second, with signs reversed as needed. For multiple partitions there need not be independent unit changes in the separate ranks. The common-vector proof does not invert a matrix or assume independence of ranks.

## Scaling, matches and scope

At constant lag, even the joint ordered weight and rank information with $`(r+1)2^u=o(P/\ell)`$ extra capacity in a single stage needs $`\ell-O(1)`$ NOTs. This includes both reviewed widths at once. More generally $`\lambda=O(\sqrt\ell)`$ already gives the lower midpoint under that same side bound. When $`\lambda=o(\ell)`$ a decision at the rival upper endpoint must have $`\sum_j(r_j+1)2^{u_j}=\Omega(P/\ell)`$. These conclusions apply at every fixed polynomial degree and along every subsequence. Even discarding the lag term by marking only the final answer gives the original scale from (2). No new unconditional bound for unrestricted $`K_8`$ follows.

The two terms are matched separately on this installation with $`C_L`$ at its successful coherent weight, the positive carrier witness, all successful small tasks and fixed one ports of the installation, allowing arbitrary extra exterior ports. The entire negative closure is still rejected. The [weight clipping construction](bypasses.md#what-the-matching-decisions-have-to-do) works verbatim for the pruned small tasks, since only their $`O(\ell)`$ arity and polynomial ordinary price matter. Its lagged signals obey (1) and use two side bits at $u=0$, giving $`\ell-\log_2\lambda+O(1)`$ NOTs at $`O(P^{7/2})`$ gates. Alternatively take its internal clipping width $`\lfloor c\ell\rfloor`$, classify the clipped bank as **side** information, and use the earlier coarse-group selector on its unary cuts, still exporting the two separate left-control bits. For any $u$ through the ceiling log of this bin count, the number of exports is $`O(1+P/(2^u\ell))`$. The remaining selector and one extra NOT for the left control give a total $`\ell-L+O(1)`$. If regional answers are included, refine the bins at their boundaries as before. These matches ignore the extra affine ranks and use a different raw comparison. The matching bypass does not depend on the masks being irreducible.

The restriction in (1) is a restriction on a **common order**. It does not say that all positive tests of arbitrary chosen ranks are covered. For example unbounded group sizes, unboundedly many independently chosen partitions and raw wires escaping the stated cut require additional arguments. A proof using the lower bound on the full problem needs a reason why an unrestricted economical decision would have such a cut with a small second term.

## Which other scores pass the same test?

The proof uses four properties of the **vector** of scores.

* Its first coordinate is $W$. It is increasing and changes by a bounded integer vector on enabling one nonzero port.
* At such a port the change is determined by a bounded set of vertices. Each vertex belongs to boundedly many such sets over the whole vector, counting sites. Include the site vertex in its set.
* At linearly many sites per coordinate, some assignment retaining all zero stars realizes a positive increment in that coordinate.
* The constants are uniform before the limit and before the target saving.

Thus (2) also covers any fixed finite collection of scores with these properties in the same joint order. An example is the sum of bounded nonnegative integer votes of monotone local tests of bounded arity with bounded participation per vertex, provided each score has the stated linear supply of nonzero increments. In particular a fixed number of large raw subset counts on nonzero tuple ports can coexist with the affine ranks. Arbitrary overlaps of the counted subsets are allowed. One does not have to create a separate padding axis for every membership pattern. Only common **changes** are needed. If a score is localized at a few vertices or tests only all-zero ports, that last supply condition can fail. The proof grants no uniform shift then.

[SPREAD's earlier single-rank height theorem](https://github.com/amcnamara/research-complexity/blob/934dd225d1e0fa548b0d57d28b1e67cc22f5c192/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-grid-order/height.md#how-a-short-positive-chain-limits-the-number-of-missing-ranks) obtains the stronger estimate $`7F\ge D+1-O(H\ell)`$ for the original width-seven grid with polynomial comparison cost at positive chain height $H$, where $D$ counts crossing incidences. This already gives the order of the obstruction for one such scalar with small height. The simultaneous-vector construction here only claims linearly many available ranks in the constant-lag case. Its different conclusions concern multiple orders at once, all signed decoders satisfying the interleaved cut condition, and raw bypasses measured by their own actual NOT ancestors. As in that earlier comparison, the variation estimate can become inconclusive at height of order $`P/\ell`$.
