# Pairing almost the whole cube, even for adaptive tests

**Claim.** Use exactly the locality-two print and address cube in [the menu bound](menu.md). There are $`B=\Theta(N)`$ independent, singly printed bits. Let $`d\ge 1`$ and $`a\gt 0`$ be fixed. There is a constant $`c_{d,a}\gt 0`$ with the following property for all sufficiently large widths. A binary query tree asks at most

```math
r\le c_{d,a}N/(\log_2 N)^{d-1}
```

questions on any path. Each question is a circuit of AND, OR and NOT gates of depth at most $d$ with at most $`N^a`$ gates on the entire print, with the same gate conventions as before. The choice of question can depend arbitrarily on earlier *replies*, the length and fixed advice. Then **disjoint single-bit flips pair at least a fraction**

```math
1-2^{-\Omega_{d,a}(N/(\log_2 N)^{d-1})}
```

**of all cube points** with an opposite-colour point having exactly the same transcript. In fact the covered points split into subcubes of dimension $`\Omega_{d,a}(N/(\log_2 N)^{d-1})`$ on each of which the transcript is constant. This includes static menus as a special case. It is stronger than counting all uncut edges, which can share vertices.

No bound on the number of different circuits across branches is needed beyond the number of nodes of the binary tree. There can be exponentially many. No input access is free outside those queries. A transcript decoder may be a completely arbitrary table. If the uncovered fraction is at most $`\epsilon`$, every decoder has error at least $`(1-\epsilon)/2`$ on uniform cube points, since it misses at least one endpoint of each pair. The distributions of transcripts for uniform red versus uniform blue points are within $`\epsilon`$ in total variation. Indeed the paired parts coincide, and the two colours have equal mass both overall and in the pairs. These bounds on distributions and error persist for random choices of the tree and decoder independent of the input, even revealing those coins. Fix the coins, apply the deterministic result and average. The pairing itself may depend on those coins.

## One stage of the restriction argument

Write a restriction by leaving each variable free with probability $p$ and otherwise setting it to an independent fair bit. A decision tree asks individual variable values. Given an ordered list of $M$ DNFs of term width at most $`k\ge 1`$, with optional output complements, we build a *common* decision tree. At every leaf each function separately has a decision tree of depth strictly less than a positive integer $L$. In particular $L=1$ makes every output constant.

Here is the probability bound needed. Let $H$ be the depth of the common tree built after the random restriction. For every integer $`t\ge 1`$ and $`128kp\le 1/2`$,

```math
\begin{aligned}
\Pr[H\ge t]&\le 2(128kp)^t &&\text{if } M\le 2^L,\\[0pt]
\Pr[H\ge t]&\le 2^{M+1}(128kp)^t &&\text{for all } M.
\end{aligned}
```

The first bound handles internal gates. The second pays once for the number of outputs, allowing us to take $L=1$ in the last stage. We give the counting proof to specify that payment.

### Building the common tree

Order each formula's terms and the literals in each term once, dropping contradictory terms and duplicate literals. Ignore output complements when choosing queries. A canonical tree for one DNF takes the first term that has no fixed false literal. If none exists, return zero. If this term is satisfied, return one. Otherwise query **all** of its still-free variables, in literal order, before repeating. Call these queries a group. Even a branch falsifying the first literal completes the group.

Under the current partial assignment, take the first function whose **minimum** decision tree depth is at least $L$. If there is none, stop. A path of its canonical tree has length at least $L$. Choose one deterministically, stopping just after the first whole group to reach $L$ queries in total. This gives a block of between $L$ and $L+k-1$ distinct variables. In the common tree query that same block on *every* branch, regardless of its actual answers. Recurse on each resulting assignment with the actual answers. This terminates because each block fixes fresh variables.

The path used to select the block can differ from the actual branch. The indices of the chosen functions along each branch are nondecreasing, with repeats permitted. Every earlier function had minimum decision depth below $L$, and any tree witnessing that bound can be pruned after more variables are fixed. This argument only requires existence of a shallow tree. It incurs no algorithmic cost in the test model.

### Recording and recovering a long branch

When $`H\ge t`$, choose a complete branch of length $`T\ge t`$ deterministically. In the starting restriction mark all $T$ queried stars by setting each to satisfy its literal in the group where it was selected. These are distinct variables. Record for each variable its position in the original term, a group-end bit, a block-end bit, the canonical path bit, and the actual answer bit. This has at most $`(16k)^T`$ possibilities. Also record one function index per block.

To reconstruct the starting restriction, scan in order. At each group take the **first fully satisfied term** of the indicated DNF in the current marked restriction. At the original selection all earlier terms already had a false literal among the originally fixed variables, earlier blocks' actual answers or the current block's earlier canonical answers. All these assignments are present at this point of recovery. The selected term had every remaining variable queried in this group, so all its literals are now satisfied. The recorded positions thus recover the correct variable names. Replace just these marked values by their canonical answers. At the end of the block overwrite *all* variables of that block with their actual answers. After the last block undo all recovered queries to stars. This proves injectivity, including when future groups touch earlier variables as fixed literals.

For fixed recorded boundaries let $q$ be the number of blocks, so $`qL\le T`$. In the first regime the number of index lists is at most $`M^q\le 2^T`$. In the second, for zero-based block numbers $j$ and nondecreasing zero-based indices $`i_j`$, encode the list by the subset of positions $`j+i_j`$ in $M+q$ bits. These positions increase strictly, so scanning them in order recovers the list. This costs at most $`2^{M+q}\le 2^{M+T}`$ possibilities even for $L=1$.

For any fixed record of length $T$, the original restriction has probability mass $`(2p/(1-p))^T\le (4p)^T`$ times that of its marked version. By injectivity the marked versions for that record have total mass at most one. Summing first over records gives $`(128kp)^T`$ in the first regime and $`2^M(128kp)^T`$ in the second. The geometric sum over $`T\ge t`$ proves both estimates. The term count does not enter either bound.

## From gates to a full transcript

Pad early stops with constant queries. Start with a single fixed list of $`r\ge 1`$ questions on a hypothetical path. Substitute the wiring projection. Write $`s=\lfloor N^a\rfloor`$ and use

```math
L=\lceil\log_2(2+2r(s+1))\rceil,\qquad\space
\gamma=2^{-(d+11)},\qquad\space
p_*=\gamma^d/L^{d-1},\qquad\space
\mu=Bp_*,\qquad\space
t=\lfloor\mu/(4d)\rfloor .
```

Assume $`t\ge 4`$ and $`r\le t`$. Restrict globally in $d$ successive independent stages, each acting on the currently free coordinates, with first survival probability $`\gamma`$ and all later probabilities $`\gamma/L`$. The final live set has independent inclusion probability $`p_*`$. Conditional on that set the other bits are independent fair bits.

Number gate levels from the inputs by maximum AND and OR depth. Treat negations as signs on wires. For stages $`j=1,\ldots,d-1`$ simplify all gates at level $j$ together. There are at most $rs$ of them. At any leaf of the previous common tree, their children are literals, constants or functions with decision depth below $L$. An OR of these functions has a DNF containing a term for each accepting path of each child. For an AND, use the complement and rejecting paths. Signs exchange accepting and rejecting. In stage one width $k=1$ suffices. Later $k=L$ suffices. Successful use of the first regime gives a further common tree of depth below $t$ and individual trees of depth below $L$ on each new leaf. All previous individual bounds persist under further fixing. Empty levels require no queries.

At stage $d$ take just the $r$ outputs. Gates of level $d$ have the same DNF representation up to complement. Earlier outputs already have short trees or are literals or constants, so the same width bound works. Apply the second regime with threshold one. This includes $d=1$, for which the sole stage uses width one. Success gives a single tree on this list of depth below $dt$ whose leaves determine the **whole** list of answers.

To bound failures, condition on successful previous stages and their entire restrictions. There are at most $`2^{(j-1)t}`$ previous leaves at stage $j$. At a leaf hold its path answers fixed and use the fresh restriction on variables outside that path. It has the required independent distribution there. If the fresh restriction also fixes a path variable, prune incompatible leaves and omit redundant queries. A union bound over all old leaves works without any independence across leaves.

In every stage $`128kp=128\gamma=2^{-(d+4)}`$. The chance of failure for one list is at most

```math
\sum_{j=1}^d 2^{(j-1)t}\,2^{r+1}\,2^{-(d+4)t}\space
\ \le\ 4\cdot 2^{r-5t}.
```

For the adaptive tree, each of its at most $`2^r`$ hypothetical transcripts determines a fixed list *before* any restriction. Use the same restriction stages on all lists. Also the final number of live bits is binomial with mean $`\mu`$, so the lower-tail bound at $`\mu/2`$ is at most $`\exp(-\mu/8)`$. The total failure probability is therefore at most

```math
\epsilon=4\cdot 2^{2r-5t}+\exp(-\mu/8).
```

### Joining the lists without adding their depths

Take any successful restriction. For each hypothetical transcript keep only those leaves of its list's tree where the answer vector equals that transcript. These subcubes partition the restricted cube. Indeed, a point retained for a transcript must actually follow it by induction on the replies. Conversely every point belongs to the unique retained leaf for its real transcript. Different list trees can ask different variables. There is no need to build a common tree for the union of all the lists.

Each retained leaf has at least $`\mu/2-dt\ge\mu/4`$ free bits. Pair within the leaf along the first such coordinate. To obtain a single matching on the **original** cube, call a final restriction good if it admits this partition with the stated free dimension. Any successful history suffices. The probability of failing this intrinsic condition is at most $`\epsilon`$. By averaging, fix a live set $J$ for which at most an $`\epsilon`$ fraction of the assignments outside $J$ fail. For that $J$ the restrictions are disjoint parallel subcubes of equal size and cover the cube. Take the union of the matchings on all good ones. Each paired edge flips just one printed bit and hence the colour.

For $`r\le N`$ we have $`L=O_a(\log N)`$, so $`\mu=\Omega_{d,a}(N/(\log_2 N)^{d-1})`$. A sufficiently small fixed constant in the statement ensures $`r\le t`$ and eventually $`t\ge 4`$, giving the claimed fraction and dimension. With zero queries the whole cube is already one part. This proof is independent of the average sensitivity estimate in [the shorter argument](menu.md). The block tests there defeat even existence of one such pair on this image at the same order, using no adaptation.

## Scope of the checks

[Switch.lean](Switch.lean) verifies the short index code, transcript consistency, the combination of local pairings into an involution, and the finite error bound with an arbitrary uncovered set. For the combination, take the type of inputs to be one successful restricted cube. For each guess, flipping within each retained leaf supplies the required local involution on points with matching replies. The edge predicate can demand both one changed bit and opposite labels. The existence and sizes of the leaves are mathematical premises to this step. See [comparison and checks](comparison.md) for the switching precedents, coverage limits and replay.
