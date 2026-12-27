# Direct access to a grid with exactly the same number of enabled tuples at every site

**DECISION · formal · candidate.** Both proposed scales hold. Put $`r=Q`$, $`d=r^2`$ and $`u=\min(k,Q)`$. Require exactly $k$ enabled tuples per site, including the boundary, with $`k\to\infty`$ and $`k\le Q^2`$. For fixed band span $L$ and fixed degree coefficient $C$, there is a distribution on NO masks independent of the observer such that

```math
 \frac Fd+\frac B{dQ^2u^2}\le\eta_L
 \quad\Longrightarrow\quad
 \mathbb E_{\mathrm{NO},\,\mathrm{coins}} R\ge Q^{\Omega_L(d)}.
 \qquad (1)
```

Here $`\eta_L\gt0`$ is a sufficiently small constant, $F$ and $B$ are hard budgets for whole tables and individual bits, and $R$ counts the distinct product dimensions defined below. Conversely the deterministic bit decision tree has depth at most $`dQ^2u^2`$. Thus with only direct bit access even the randomized worst-case depth at error $`1/3`$ is $`\Theta(dQ^2u^2)`$, by taking $`R=F=0`$ in (1). This scale saturates at $`dQ^4`$ once $`k\ge Q`$. Reading all $d$ tables also suffices.

## Witness and costs

Use the [dense grid and verifier](https://github.com/amcnamara/research-complexity/blob/e10ceee89ea2b9c6fbcb4f1840b2114fda75cb2f/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-decision/language.md). A table has a bit for each tuple of labels on the incident edges of its vertex in the ordinary square grid. Write $`[n]=\{0,\ldots,n-1\}`$. The witness set $`W(X)`$ consists of all labelings of the edges from $`[Q]`$ selecting enabled tuples everywhere. The decision is $`[W(X)\ne\varnothing]`$. The input length and witness length are respectively

```math
 4Q^2+4(r-2)Q^3+(r-2)^2Q^4,\qquad
 2r(r-1)\lceil\log_2 Q\rceil.
```

Verify label ranges and the selected bits. The exact counts are a promise, also checkable by scanning the input given $k$. No computability assumption on the sequence of promises is needed.

Use the [supervisor's observer](https://github.com/amcnamara/research-complexity/blob/6c1fea4a2c9a7dad0025abbe482fcc7c52885802/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/reports/tiles.md) and [SYNTH's charge for sharing](https://github.com/amcnamara/research-complexity/blob/61003c456aa04cf5a996038b1ef9fbc321d11a80/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-replies/charge.md). Coins are independent of the mask and fixed for the entire run. At each history the tree stops, reads a bit, reads a whole table, or asks for a bit that is an arbitrary function of the witness set at that history. Computation between observations is free. Require almost sure termination, per-mask decision error at most $`1/3`$, and the direct budgets on every legal path. Discard null sets of tapes simultaneously at each size, since the input set is finite.

For each witness question the evaluator must give that bit on **all legal masks reaching the node**. Its reduced multilinear degree over $`\mathbb F_2`$ is at most $`Cd`$. On the **whole cube** the same evaluator must be

```math
 P_j(X)=\bigoplus_\nu\lambda_{j\nu}
       \left(\prod_h g_{\nu h}(X)\right),
 \qquad R=\sum_{\nu}[K_\nu:\mathbb F_2].
 \qquad (2)
```

Each product uses a finite extension $`K_\nu`$ of the binary field and each $`\lambda_{j\nu}`$ is binary-linear. Each arbitrary factor sees only tables in at most $`L+1`$ consecutive rows or at most $`L+1`$ consecutive columns, with overlap and both orientations allowed even inside a product. Take $`C,L\ge1`$ with $L$ integral. The list in (2) is the union of distinct products along the realized path, using zero maps wherever unused. Repeated projections of a common product have a single charge. Arithmetic gate reuse by itself supplies no such list. There is no bound here on general decision circuit size.

## Direct bit depth

Order sites by row, then by column. For the decision tree, restrict the bits read at a site to tuples whose top and left labels, whenever present, belong to the corresponding outgoing supports of enabled rows retained at the adjacent earlier sites. Read all such bits, retaining the enabled rows. By induction every witness in any legal completion follows retained rows at every visited site. Conversely, a consistent selection from the retained rows uses only known ones. Thus each leaf determines the decision even if some bits were never read. The cost model charges no computation for a leaf label.

Each incoming support has size at most $u$ by the count promise. Each outgoing label has $Q$ possibilities. The first, middle and last row contribute respectively factors $Q$, $`uQ`$ and $u$ from the vertical edges, and columns give the same horizontal factors. This counts corners and all four boundaries. Summing the products gives depth at most

```math
 \bigl(Q+(r-2)uQ+u\bigr)^2\le dQ^2u^2 .
 \qquad (3)
```

## A fixed distribution with exact counts

Let $`w=L+2`$, $`P=2w+2`$ and $`p=\lfloor r/P\rfloor^2`$. In each complete period square of side $P$ put a $`w\times w`$ tile starting at local coordinates $`(2,2)`$, with coordinates starting at zero. Its northwest and southeast corners are its start and end. Any start and any end differ in **each** coordinate by at least $`w-1=L+1`$, by their residues modulo $P$. Each tile site has degree four, with at least two edges internal to the tile. Call its other edges legs. Each leg reaches a distinct exterior site, since a site outside a square has at most one neighbor inside it and different tiles have disjoint one-site margins. Every leg avoids the grid boundary.

Put $`q=\lfloor Q/2\rfloor`$, $`v=\min(k,q)`$ and call the labels in $`[q]`$ low, all others high. For sufficiently large $Q$ use the following fixed choice of directions.

* At every tile site choose one outgoing internal edge. Direct a unit square in a cycle and point every remaining site to a neighbor closer to this square.
* At every exterior site except the four grid corners choose an outgoing edge toward the union of tiles along a shortest path in the grid with its four corners removed. This graph is connected.

There are no mutual choices. Give each such site a filler pool consisting of tuples high on the chosen edge and low everywhere else. **No pool tuple can occur in a witness** because the opposite endpoint is a noncorner allowing only low labels on that edge, even in its fillers. The pool size for degree $m$ is $`(Q-q)q^{m-1}`$, at least $`Q^2`$ for $`m\ge3`$ eventually. At a tile site it is

```math
 N=(Q-q)q^3\ge Q^4/81 .
 \qquad (4)
```

At exterior noncorners enable the all-zero tuple, or at a leg's outer endpoint enable all $v$ tuples with leg label in $`[v]`$ and remaining labels zero. Pad each table to exactly $k$ with a fixed selection from its pool. At each grid corner take any fixed $k$ distinct tuples including all-zero. Its two neighbors force both incident labels to zero in any witness. In particular even a full corner table causes no multiplicity.

Choose independent uniform labels on each internal edge from $`[q]`$ and on each leg from $`[v]`$. For a YES mask enable at every tile site its resulting true tuple and an independent uniform $`(k-1)`$-subset of its filler pool. Draw a hidden spare at each such site uniformly among its remaining $`N-k+1`$ pool entries, independently given the fillers. It stays disabled on YES. The exterior forces a unique completion, so YES has just one witness. For NO draw an independent uniform tile $J$ and replace the true tuple at its start by its spare. This keeps all counts exact and destroys every witness. These coupled laws are independent of the tree and its coins.

At a site with $m$ internal edges, call a tuple eligible if its internal labels are low and its leg labels lie in $`[v]`$. A specified eligible tuple is the true tuple with probability

```math
 \frac1{q^m v^{4-m}}\le \frac1H,\qquad
 H=q^2v^2\ge Q^2u^2/81.
 \qquad (5)
```

This marginal estimate uses $`m\ge2`$ and $`q\ge v`$. Adjacent tests can be strongly correlated.

## Conditioning before any successful witness answer

Fix a tape. Run the direct reads on YES data and force every witness answer to be its value on the empty set. Call this the auxiliary path. Extend the tree by stopping on infeasible histories if necessary, truncate at the maximum length on legal inputs for these coins, and enforce both direct caps everywhere. These conventions preserve every legal path. All flags below are for analysis only and never guide the tree.

In each tile designate one internal edge with label $`z_i`$. Express each internal edge label as $`z_i+\delta_e`$ modulo $q$, with zero offset on the designated edge. Conditional on the offsets and legs before any reads, $`z_i`$ is uniform on $`[q]`$ by this bijective change of variables. Let $`A_i`$ consist of the bases giving no true-tuple hit on any bit inspected along the auxiliary path in tile $i$, using these offsets and legs.

Flag a tile if any of the following events occurs.

1. A whole table there was read, a bit hit a true tuple, or $`|A_i|\lt q/2`$.
2. In some table there at least $`\lfloor N/4\rfloor`$ distinct pool entries were inspected, or at least $`(k-1)/2`$ distinct enabled fillers were inspected.
3. A bit inspection there tested a hidden spare.

Let $f$ be the number of unflagged, or free, tiles. Then

```math
 \mathbb E[p-f]\le F+6B/H+11B/N
 \le F+\frac{1377B}{Q^2u^2}.
 \qquad (6)
```

**True-tuple tests.** For one tile condition on the tape, data of all other tiles and all fillers and spares, leaving its edge labels and legs unexposed. Trace the branch that misses every eligible true tuple in this tile until the first whole read there or termination. The other probe responses along this branch are determined. List the $m$ distinct eligible bit tests there in order and put $`h=\min(m,H)`$. By (5) and a union bound, the expected number of such tests on the actual auxiliary path through the first hit or stopping point is at least

```math
 \sum_{j=0}^{h-1}(1-j/H)\ge h/2 .
```

The hit probability before a whole read is at most $`h/H`$, using the trivial bound one for a long list. For the same fixed list, the expected fraction of bases removed, over random offsets and legs, is at most $`h/H`$ too. Indeed that fraction is the conditional hit probability for an independent uniform base. If there is neither hit nor whole read in this tile, the actual list coincides with this one. Thus the probability of a short list of surviving bases together with neither event is at most $`2h/H`$ by Markov's inequality, without conditioning on misses. After averaging, sum over tiles and use the bit budget to get $`6B/H`$. Whole reads flag at most $F$ other tiles.

**Fillers.** Large numbers of distinct pool inspections flag at most $`5B/N`$ tiles for sufficiently large $N$. To bound discoveries of enabled fillers, use different conditioning. Expose the true tuples and the other tables' enabled sets, keeping the given table's fillers random. Leave its spare hidden. Until a whole read in the tile or the stated threshold of pool tests at this table, each fresh pool test has conditional hit probability at most $`2(k-1)/N`$. Indeed, given the history, the remaining enabled positions are a uniform subset of the untested pool of the remaining size. The forced answers contain no extra information. This argument applies also to interleaved tests, since the next address is determined by the tape and history.

Summing these success probabilities over the at most $B$ bit steps, the expected number of enabled discoveries counted before stopping locally is at most $`2B(k-1)/N`$. Every further tile lost to depletion costs at least $`(k-1)/2`$ such discoveries, giving $`4B/N`$ in expectation. Finally, conditional on all YES data and the tape, the auxiliary path is independent of the spares. The expected number of tiles with a spare tested is at most $`B/(N-k+1)\le2B/N`$. This proves (6), including the change at the NO start.

**Surviving labels.** Condition on the tape and auxiliary transcript, all filler sets and spares, the flagged tiles and their edge and leg labels, and the offsets and legs of free tiles. Call these fixed data a fiber. The remaining bases are uniform on

```math
 \mathcal D=\prod_{i\ \mathrm{free}} A_i .
 \qquad (7)
```

Indeed every point of this product preserves every answer inductively along the path. All free true tuples still avoid the probes. The other flags and the lists are unchanged, since the inspected positions, offsets, legs, fillers and spares are the same. Conversely the absence of a true hit requires these exclusions. All points had the same probability before imposing the path and flags. The index $J$ remains independent and uniform.

For example take $`\eta_L=1/(48\cdot1377P^2)`$ in (1). Since $`p\ge d/(4P^2)`$ eventually, (6) gives $`\mathbb E[p-f]\le p/12`$. Given the fiber, the probability that $`f\lt p/2`$ or $J$ is flagged is at most $`2(p-f)/p`$. Hence this bad event costs at most $`1/6`$. If $J$ is free the change from YES to NO affects neither an inspected bit nor an inspected table. The auxiliary path is then the actual NO path, witness questions included.

Use the same tape for the two legal decisions. The acceptance gap is at least $`1/3`$ by per-input correctness. Outside the bad event, different decisions require a first witness answer differing between the YES singleton and the empty set. Before that point the direct answers coincide. On a fiber with $`f\ge p/2`$ let $`\Delta\subseteq\mathcal D`$ be the vectors with such a split along the auxiliary path. We obtain

```math
 \mathbb E\left[\mathbf1_{f\ge p/2}\frac{|\Delta|}{|\mathcal D|}\right]
 \ge 1/6 .
 \qquad (8)
```

Only large fibers are used on the left. They have at least one possible free $J$, so their auxiliary paths are feasible. This argument never conditions the product law (7) on a successful witness reply.

## Legal completions through the first difference

Fix a large fiber. Index rows $b$ and columns $c$ by $`\mathcal D`$. Give each free start its one true tuple for base $`b_i`$ and each free end its one for $`c_i`$, with the original fillers. Freeze everything outside the free tiles. There are $`\ell=f(w^2-2)`$ free nonterminal tables. At each such table in tile $i$, use the distinct candidate tuples indexed by $`A_i`$. Internal edge labels are the candidate base plus the frozen edge offset modulo $q$, and the legs are frozen. These candidates, including all choices at the terminals, were uninspected by definition of $`A_i`$.

Choose the largest $`a=2^t-1`$ with

```math
 a\le\min\{\lfloor k/2\rfloor,\lfloor\sqrt{\log_2 Q}\rfloor\}.
 \qquad (9)
```

Then $`a\to\infty`$ and $`a=o(\log Q)`$. At each nonterminal choose $`a-1`$ uninspected enabled fillers, possible by the depletion bound defining free tiles, and the uninspected disabled spare. These $a$ positions are its reserve. Freeze the other $`k-a`$ enabled fillers on and all other noncandidate positions outside the reserve off. For a subset of $s$ candidates with $`s\le a`$, enable any $`a-s`$ reserve entries. Every such completion is legal. Every direct answer along the path is preserved, even for probes into the filler pool.

A selected internal edge forces equality of the bases used at both endpoints, since adding its offset is injective. Each tile is connected. Thus for $`b\ne c`$ the witness set is empty, and all these legal masks reach every node of the auxiliary path. On $`b=c`$ write $`\alpha_c`$ for the singleton YES witness at $c$. The set is empty or $`\{\alpha_c\}`$, with the latter occurring precisely when all nonterminal sites include their matching candidates. This preserves the entire edge labeling, including the exterior.

For $`c\in\Delta`$ let $`j(c)`$ be the first question that distinguishes this singleton from the empty set. Every legal completion in the **whole column** $c$ reaches that question. Earlier replies agree for the two possible witness sets, and no direct read can change. Write $`x_{v,z}`$ for the candidate bits, $`i(v)`$ for the tile, and $`\epsilon_j`$ for the empty answer. On those completions the evaluator at $`j=j(c)`$ equals

```math
 \epsilon_j+[b=c]\prod_{v\ \mathrm{free\ nonterminal}}x_{v,c_{i(v)}} .
 \qquad (10)
```

The addition is binary. No correctness after this split is required on that diagonal.

## Common settings and shared columns

Apply the [reserve sum (1)–(2)](reserve.md) to the nonterminal tables. The resulting binary polynomial for each matrix entry has reduced degree at most $`D=\lceil Cd\rceil`$, and agrees with (10) throughout the down-set of candidate weights at most $a$ per table on that column. In particular a blank candidate block is now testable even though the physical table always has $k$ entries on a legal test. For any support in the down-set the coefficient is the XOR over all its subsets, so it agrees with (10). This is the only subset inversion needed.

Use the following two linear operations on the resulting polynomials, identically for all entries and questions.

1. Sum over setting to zero any subset of the $`\ell`$ candidate blocks. This kills exactly the monomials missing at least one block, including the constant, because each missing block doubles the count. A surviving monomial has nonempty supports $`S_v`$ and excess $`\sum_v(|S_v|-1)\le D`$.
2. Use [GRID's separate moment rule, (10)–(14)](https://github.com/amcnamara/research-complexity/blob/93677bec8f08e0deaaa79bc999dbbe03e716d33d/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-moments/branching.md) at $`\ell`$ sites with alphabet $Q$, cap $a$ and excess budget $D$. Embed each candidate list in $`[Q]`$ and ignore unused coordinates. The rule retains each all-singleton profile, and annihilates every profile with any $`|S_v|\gt a`$ in this budget. All remaining multipliers are immaterial by the down-set coefficient identity.

For clarity, take $`g=\max\{j\ge1:j^j\le a\}`$. In GRID's proof encode each label by a word of length $g$ on $`\lceil Q^{1/g}\rceil`$ symbols. A prefix with more than $g$ occupied children costs at least $g$ units of excess, since the sum of occupied child counts minus one over all occupied internal prefixes is the number of leaves minus one in each tree. With no such prefix there are at most $`g^g`$ leaves per site. The indicator that there is no violation expands over sets of at most $`\lfloor D/g\rfloor`$ violations. At a prefix, sum the tests that the occupied children lie in $E$ over $`E\subseteq B'`$ and $`|B'|\le g`$. Binary subset cancellation detects at most $g$ occupied children. Complementing detects a violation. Products of monomial tests are intersections of settings. This is why [the finite rule](https://github.com/amcnamara/research-complexity/blob/93677bec8f08e0deaaa79bc999dbbe03e716d33d/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-moments/return.md) gives common evaluations, even when the alphabet is only the grid side. Its setting count $T$ satisfies

```math
 \log_Q T\le \left\lfloor\frac Dg\right\rfloor
 \left(2+\log_Q(2\ell g)+3g\log_Q2\right)=o(p).
 \qquad (11)
```

Here $`\ell\le d=Q^2`$, $`d=O_L(p)`$, $`g\to\infty`$ and $`g=o(\log Q)`$. Counting also blankings and all reserve choices, a uniform upper bound for the number of settings of the original tables is

```math
 U=\max_{p/2\le f\le p}2^{(a+1)\ell} T=Q^{o(p)},
 \qquad \ell=f(w^2-2),
 \qquad (12)
```

where $T$ can be taken to be the upper bound from (11). Each moment setting is first blanked as specified and then completed using its resulting candidate weights modulo $`a+1`$. Some such physical settings can lie outside the exact-count promise. Only the degree and representation on the cube are used there. None of the choices depends on $b$, $c$ or $j$.

For each $`c\in\Delta`$, the transformed matrix at $`j(c)`$ now has column $`e_c`$ at $c$ by (10). At one fixed physical setting of the nonterminals every product in (2) separates into $`U_\nu(b)V_\nu(c)`$, since no band sees both terminal classes. Expand $`U_\nu`$ in a binary basis of $`K_\nu`$. Its coordinate columns span every projected column of this product for every question on the path, since multiplication by a fixed field element and the projection are binary-linear. Summing over products and settings gives one space of dimension at most $`UR`$ containing all the transformed columns. Thus

```math
 |\Delta|\le UR,\qquad
 \frac{|\Delta|}{|\mathcal D|}\le\frac{UR}{(q/2)^{p/2}} .
 \qquad (13)
```

On every large fiber the actual NO cost equals this path cost whenever $J$ is free, of conditional probability at least one half. Combining (8) and (13) gives

```math
 \mathbb E_{\mathrm{NO},\,\mathrm{coins}}R
 \ge\frac{(q/2)^{p/2}}{12U}
 = Q^{p/2-o(p)} .
 \qquad (14)
```

In particular a single fixed NO law works for every observer at this span. The law uses exactly $k$ everywhere and the proof tests only empty or singleton witness sets for semantic correctness.

## What can be charged entirely on legal inputs

There is a useful weaker estimate without any degree bound. Even if the shared product descriptions in (2) are required only at reached legal masks, the same direct budgets and NO law give

```math
 \mathbb E_{\mathrm{NO},\,\mathrm{coins}}R\ge
       (u/9)^{p/2}/24 .
 \qquad (15)
```

In particular this gives $`Q^{\Omega_{\delta,L}(d)}`$ for $`k\ge Q^\delta`$ with fixed $`\delta\gt0`$. The same products must still be available to account for all the questions on a path.

On each large fiber partition $`A_i`$ into $`\lceil |A_i|/h_0\rceil`$ groups of size at most $`h_0=\lfloor k/2\rfloor`$. Choose one group per tile and enable that group of candidates at **every** nonterminal in the tile. Keep the count exact by turning off $`h-1`$ uninspected enabled fillers for a group of size $h$. There are enough by the free-tile condition. Include one more joint setting with no candidates at any nonterminal, replacing each original true tuple by its spare. All these settings are legal and preserve the direct reads. Terminals still index the full matrix.

For each splitting $c$, at $`j(c)`$ take column $c$ with the groups containing its bases and add the column at the extra setting. The same reasoning as in (10) gives $`e_c`$. Every entry used is reached. We need only the column space spanned by all these product evaluations, so the choice of the pair of settings may vary with $c$. Its dimension is at most $R$ times the total number of settings. Consequently

```math
 \frac{|\Delta|}{|\mathcal D|}
 \le 2R\prod_{i\ \mathrm{free}}
       \frac{\lceil |A_i|/h_0\rceil}{|A_i|}
 \le 2R(1/h_0+2/q)^f
 \le 2R(9/u)^f .
```

Now use (8), $`u\to\infty`$ and the same half-probability charge to obtain (15).

For $`k=Q^{o(1)}`$ there is a covering obstruction to improving this particular proof. At a fixed legal setting of the nonterminals in these matrices, one nonterminal per free tile already restricts the possible singleton diagonals to at most $`k^f`$ vectors. All other diagonals have the empty witness set. A family covering a constant fraction of the vectors in (7) must therefore use at least a constant times $`(q/(2k))^f`$ settings. This limits extraction by covering the diagonals with legal settings. It leaves open methods that exploit relations among the settings. The cube hypothesis in (14) pays for evaluations outside this cover.

## Evidence and scope

**Dependencies.** The [supervisor tile proof](https://github.com/amcnamara/research-complexity/blob/6c1fea4a2c9a7dad0025abbe482fcc7c52885802/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/reports/tiles.md) at `6c1fea4a2c9a7dad0025abbe482fcc7c52885802` allows blanks, uses a hidden pair and charges a term $`6B/Q^2`$. The supervisor also proposed the interior tiles with legs, independent internal labels, directed fillers and spare, a reserve sum on sparse weights, and the incoming support test. The [supervisor controls](https://github.com/amcnamara/research-complexity/blob/6c1fea4a2c9a7dad0025abbe482fcc7c52885802/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/reports/tiles.py) replayed here gave 4,608 pair and exclusion cases, 23,328 adaptive instances with multiplicity and three extracted columns in the presence of a corrupted later answer. Those tests cover the earlier pair model.

This calculation adds the exact-count exterior and corners, the hidden-label and depletion charges through (8), the periodic completion and its degree and cost, and their composition through (14). The [first-difference and sharing argument](https://github.com/amcnamara/research-complexity/blob/61003c456aa04cf5a996038b1ef9fbc321d11a80/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-replies/charge.md) is SYNTH's at `61003c456aa04cf5a996038b1ef9fbc321d11a80` following the supervisor's split test. The [moment estimate](https://github.com/amcnamara/research-complexity/blob/93677bec8f08e0deaaa79bc999dbbe03e716d33d/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-moments/branching.md) in (11) is GRID's separate result at `93677bec8f08e0deaaa79bc999dbbe03e716d33d`. We use its finite bound directly. [GRID's separated paths](https://github.com/amcnamara/research-complexity/blob/69dc3e1d7a4e89b7a26b022c3b3c84d6483cbd70/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-sparse/barrier.md) supply the two-coordinate separation idea and [the mixed band model](https://github.com/amcnamara/research-complexity/blob/a8b2d798668c99b77405a6a85a30fea5125059a7/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-bands/gap.md) allows unrestricted ranks inside the factors. [DECISION's earlier direct probe result](https://github.com/amcnamara/research-complexity/blob/e487be95c547717d4bf2e7035b2f2334a406da23/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-probes/README.md) used bounded fields, partitions and whole tables on hard masks of weight two. Equation (1) needs growing counts, linear reduced degree and bounded band span.

**Verification.** From this directory, `python3 -B counts.py` checks 20,736 ordered test prefixes for two adjacent sites sharing one label, with three internal label choices and two choices per leg. It also checks 13,629 possible pool histories of lengths below the local threshold for sizes 12 through 32, and 6,586,414 single-list batch bounds for (15) through alphabet 100. These are finite counts for the inequalities, independent of a decision procedure. [The reserve verification](reserve.md#verification) gives the Lean and finite algebra coverage. The geometry, adaptation, conditioning, first-difference argument, composition with GRID, asymptotic estimates and upper bound are hand proofs. This result has no independent review.

**External comparison.** Following [SYNTH's comparison](https://github.com/amcnamara/research-complexity/blob/61003c456aa04cf5a996038b1ef9fbc321d11a80/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-replies/comparison.md), [Cui et al., v3, Theorem 3.8, pp. 10–11](https://arxiv.org/pdf/1508.04644v3#page=10) ([journal](https://doi.org/10.1063/1.4954231)) route equal indices along disjoint paths for tensor network rank with capacities powers of one integer. The tile argument must keep the same witness labeling across completions after adaptive direct reads. [Forbes, Kumar and Saptharishi, v1, Theorems 1.6–1.7](https://arxiv.org/pdf/1605.04207v1#page=6) ([CCC](https://doi.org/10.4230/LIPIcs.CCC.2016.33)) treat whole-cube functional agreement for specific shallow arithmetic circuits with degree restrictions. Here semantic agreement is local to a reached question, while (2) must extend to the whole cube. [Hegedűs's lemma as stated by Srinivasan, Lemma 1.1](https://arxiv.org/pdf/2202.04982#page=2) ([TheoretiCS](https://doi.org/10.46298/theoretics.23.5)) relates vanishing on two layers separated by a characteristic power under a strict degree bound. Equation (2) of [the reserve argument](reserve.md) uses Lucas parity to price a per-table linear operation at arbitrary total degree. None of these comparisons is a premise of (1).

Search on 27 December 2026 UTC covered program, local and public indices for adaptive witness probes, grid products, Lucas parity and symmetric polynomial operations. Local semantic vectors were stale. Academic graph searches included slice polynomials, Lucas congruences and quantum max-flow, with references and citations sampled for the above papers by arXiv and available DOI identifiers. The CS graph snapshot is 10 November 2026 with citing years from 2020, Crossref to arXiv is July 2026 and arXiv metadata runs through 25 December 2026. The Lucas survey lacked a resolved CS graph identifier, the CCC DOI had no local match and conference and journal records can differ. The linked statements were inspected separately. Priority remains open.

**Next decision.** At $`k=Q^{o(1)}`$ the first missing implication for relaxing (2) is control of the joint columns at the dense evaluations in (12). A distinct test is whether a low-degree cube extension of reached replies and a separate common product description only on the legal slice force such control for some extension. The covering count explains why the legal batching argument alone loses the exponent. No claim here transfers the product cost to unrestricted shared gates.
