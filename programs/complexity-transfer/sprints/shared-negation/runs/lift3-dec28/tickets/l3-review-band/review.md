# Independent check of a single permission band

**Confirmed.** The three finite monotone size comparisons in (1) hold at the stated sufficiently large orders. For (2), one copy of the supplying circuit suffices with at most $k$ NOTs and at most $`S_G(a,w)+P(P+1)+4(K-1)+k+1`$ total gates. This is a transfer of a size bound. A fixed polynomial bound for the supplying problem at growing widths remains open.

**Scope.** I pinned [the original band proof](https://github.com/amcnamara/research-complexity/blob/38dd1c475a467c036bfe4e2268965a4fefaed5c4/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-short-bands/band.md) at the designated revision `38dd1c475a467c036bfe4e2268965a4fefaed5c4`. Its only parent file has SHA-256 `7920db8bad554d505208b57136290d967aca40f5f9ed4b166bbc72ebfef3eaab`. No result record existed there. This verdict excludes the physical core placement in the other direction, subsequence equivalences and subsequent supplements.

I had reviewed the pair, scores, windows, alternating cover, formulas, socket faces and projected budgets. I knew the direct block equations, earlier span and selector methods and related reports. Before disclosure I recorded tests for repeated permissions, unused labels, routing, exact shifts and the last partial interval. The checks below use a separate placement proof, an alternative receiving matrix and a second selector. I also checked the original choices.

Use the [ordered split family](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds) and [one-permission-per-column convention](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-parallel/windows.md#precise-quantifiers). Write $`S_G(a,w)`$ for the minimum binary AND/OR gate count for $`F_G`$ on weights $`a,\ldots,a+w-1`$. Write $`H(n,w)`$ for the worst minimum for binary target span on $n$ independently enabled columns over all matrices, targets and intervals of at most $w$ consecutive weights, and $`H_h`$ for the same maximum restricted to at most $h$ ones in the column matrix. Take positive integer $n$. Other answers are free. Each circuit may depend on all fixed data. Even with unbounded finite dimension, only finitely many predicates on $n$ bits can result.

## Three monotone comparisons

Use the socket graph $G$ of the specified connected expanding owner set, with $J$ sockets, $`q=2^{32784}`$ labels per edge and $`M=\sum_u q^{\deg_G(u)}`$ independently permitted local tuples. Let $`F_G`$ ask for coefficients over the binary field supported on permitted tuples, with matching marginal sums at every label of each edge and total one at the designated socket. All numerical weight intervals below are inclusive and nonempty. All constants in the comparisons can be chosen before the instance, target, interval or circuit. The statements apply at sufficiently large orders for fixed expansion and fixed $`\delta\gt0`$.

The supplied piece has a fixed positive fraction of the skeleton owners. Fix $`J+\delta M\le a\le a+w-1\le M-\delta M`$ with integer $a$ and $w$. Only the two reverse comparisons use these margins.

**Forward.** Use one matrix row for each edge-label pair and one final row. A tuple column has ones on its incident labels and one in the final row just when it is at the designated socket. The last unit is spanned precisely when the defining equations hold. Degree at most three gives at most $4M$ ones. Each permission occurs once, preserving the weight. Taking the given interval in the worst-case definition gives

```math
 S_G(a,w)\le H_{4M}(M,w).
```

**Sparse reverse.** Take any matrix of $n$ columns with at most $h$ ones and target $b$. A zero target or a target outside the full span has a constant answer. Otherwise keep independent original rows spanning the row space, with their original right sides. There are at most $n$ rows, their weight did not increase, and the omitted equations follow because the unrestricted system is consistent. This also deals with arbitrary ambient dimension.

For each column introduce a coefficient $`z_i`$ with a unary constraint allowing zero and allowing one exactly on input $`x_i=1`$. Even a zero column can keep this test. Require each retained row sum of its coefficients to be the indicated target bit. This constraint description is fixed before seeing the word.

Split all occurrences of a variable, including its test, across a tree of equality nodes of degree at most three. A single occurrence has a free endpoint. Likewise split a row into a tree of parity checks, putting its right side at just one node. Summing recovers the row and conversely each internal edge can carry the parity required by the subtree on one side. A tree with $d$ external occurrences needs at most $d$ nodes. Join each occurrence to its check, including each unary test. This gives a simple subcubic graph of size $O(n+h)$ counting edges and vertices. A variable appears at most once in a check and repeated columns are distinct variables. The trees specify a projection, so no gates implementing them are invoked on the input.

[Two placement checks](placement.md) show that the constraint graph fits using $o(J)$ active sockets if $`n+h\le cM/\log_2^2 M`$ for small enough fixed $c$. Indeed $`Jq^2\le M\le Jq^3`$ and the guest size requirement there uses only constant factors. On each active socket allow exactly the legal tuples for the routed affine constraints and zero all unused incidences. At a unary test, both the fixed zero tuple and the one additional tuple have all spare incidences fixed to zero. Only this additional tuple is controlled by the input. Thus there are exactly $n$ variable positions with no repetitions.

**Why unwanted coefficients cannot change the answer.** At every socket, summing the marginal equations over a whole label alphabet equates the total to the neighboring total. Connectivity and the single prescribed total force one everywhere, even if the designated socket lies outside the active region. For any decoded bit on an edge, multiply each marginal by the value of that bit at the label and sum. Both ends give the same extracted bit. Every local affine check holds on the extracted bits, since its constant side is multiplied by the total one. This yields a valid coefficient choice for the original matrix. Conversely a valid choice routes to one permitted tuple per active socket, with all other edges zero. Use the zero tuple elsewhere. This works under **every** addition of permissions outside the active sockets, provided their zero tuples stay open.

**Exact weight.** Write $A$ for the active sockets. Enable all inactive zero tuples and let $B$ count all constantly enabled positions so far. The remaining inactive positions, numbering $D$, can be filled in any fixed order. Eventually

```math
 B+n\le J+|A|q^3\le J+\delta M\le a,\qquad
 B+D\ge M-|A|q^3\ge M-\delta M\ge a.
```

Here the first inequality includes the variable positions among the active ones. For a requested interval starting at $j$ of length at most $w$, enable precisely $a-B-j$ of the spare positions. This is between zero and $D$ even at $j=0$ or $j=n$. The weight becomes $`a+|x|-j`$. All requested weights lie in the supplier interval and the whole-cube feasibility equivalence survives. Substituting just wires and constants into a minimum supplier circuit proves

```math
 H_h(n,w)\le S_G(a,w)\qquad
 \text{if}\quad n+h\le cM/\log_2^2 M .
```

**Dense reverse.** Use the same independent-row reduction. For $`n\ge2`$ group the $n$ coefficient variables into blocks of size at most $`d=\lfloor\log_2 n\rfloor`$. In each block name its nonempty subset sums. Each nonsingleton is constrained to equal its sum with one element removed plus that element, using one ternary parity equation. There are at most $`2^d\le n`$ names per block. Each original row now needs at most one named term per block. Including unary tests, total occurrences are bounded by

```math
 n+3\lceil n/d\rceil 2^d+n\lceil n/d\rceil
 =O(n^2/\log_2(2n)).
```

The equality trees charge every use of a name, so arbitrary sharing in this description introduces no uncounted incidence. The names are fixed by their defining equations, and only the original unary permissions vary. Use constant size when $n=1$. Decrease $c$ once to cover both constructions. This proves

```math
 H(n,w)\le S_G(a,w)\qquad
 \text{if}\quad n^2/\log_2(2n)\le cM/\log_2^2 M .
```

## One receiving circuit

Keep the labelled ordered split receiving graph at order $v$ with the constants, split links, requests, fillers, matching and first-core singleton fixed before circuit selection. Write $P=16v$. Inputs are raw star permissions. Accept every superset of a coherent binary row and reject every subset of a common two-entry binary table column with the required parity. There are no requirements on other words. Computation is deterministic and nonuniform, with zero error on the two closures.

Use one column per physical star at vertex $u$, with a vertex unit at $u$ and one in each incident edge coordinate selected by a one-bit of the star. The target has all vertex entries one and edge entries zero. A row sums to the target. For a covering table with entries $`p_e+s_e j`$ at address $j$, use the functional with edge coefficients $`s_e`$ and vertex coefficients $`\tau_u+\sum_{e\ni u}p_e`$ for charge $`\tau`$. It annihilates each enabled column and evaluates to one on the target by edge cancellation. Each vertex contributes sixteen vertex entries and four times eight edge entries, so $h=3P$ exactly. In particular $n+h=4P$ fits at $`M=\Theta(P\log_2^2 P)`$ with sufficiently large fixed factor, since $`\log_2 M/\log_2 P\to1`$.

The important uniformity is stronger than a separate bound for each interval. The same projection, including all $P$ variable positions, works for this matrix for **every** start. Only the number of enabled spare positions changes.

Let $`1\le w\le P`$, $`R=\lceil(P-v+1)/w\rceil`$, $`k=\lceil\log_2 R\rceil`$ and $`K=2^k`$. Bucket $j$ starts at $`v+jw`$ for $`0\le j\lt R`$. For a word of weight $Z$ between $v$ and $P$, choose $`j=\lfloor(Z-v)/w\rfloor`$. Using $`a-B-(v+jw)`$ spare positions puts the weight in $`[a,a+w-1]`$ even in the last partial bucket. At weights below $v$ select the first bucket and mask the final result by $`[Z\ge v]`$. Such a word cannot contain a coherent row and an arbitrary supplier answer is safe after masking.

Here is my recount on the binary basis.

1. All raw threshold bits cost at most $P(P+1)$ gates. On appending one bit, each positive threshold up through the new length uses the previous gate at the same threshold OR the new bit AND the previous gate one lower. Out-of-range entries use constants.
2. In a padded tree on $K$ buckets keep the root active. Each of $m$ parents at a depth computes its right child by ANDing its flag with the threshold for entering its right half. Thresholds beyond $P$ are zero. OR these right children and invert once. Each left child is its parent AND that complement. An induction on depth leaves exactly the correct flag active. A level costs $`m+(m-1)+1+m=3m`$ including the NOT. All levels together cost $3(K-1)$ with $k$ NOTs.
3. The number of enabled spare positions decreases with $j$. Each spare wire is constant or the OR of an initial segment of the $R$ genuine flags. Compute all prefix ORs using at most $R-1$ gates. Fan-out supplies every repetition. One final AND applies the low-weight mask. For $R=1$ all spare positions are constants and the tree has no internal nodes.

Including one physical copy of the supplier and all complements and shared producers, the resulting bound is

```math
\begin{aligned}
 S_G(a,w)+P(P+1)+3(K-1)+(R-1)+1
 &\le S_G(a,w)+P(P+1)+4(K-1)+k+1 .
\end{aligned}
```

Inputs, constants, wires, depth and fan-out are free. The proof takes $a,w$ satisfying the interior condition on the supplying order, with the same $w$ used at the receiving order.

**Size limit.** A fixed polynomial in $M$ remains bounded by some fixed polynomial in $P$. The literal cap $`P^8`$ requires room for the overhead in the displayed account. For example a bound $`O(M^{8-\epsilon})`$ with fixed $`0\lt\epsilon\lt 8`$ suffices eventually. A bound $`O(M^8)`$ alone leaves a factor of order $`\log_2^{16} P`$ in this estimate. No polynomial upper bound on the supplier for growing $w$ follows from these reductions.

## Checks specific to the pinned proof

**Length of the subdivision.** The [cited elementary routing proof](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-direct/routing.md#mixing) uses length $2t$ walks with $`t=O(\log J)`$ and a uniform holding walk. Its spectral estimate uses degree bound four, valid here. For a half walk conditioned on both terminals the density ratio is a remaining kernel entry divided by the full kernel entry, at most three. For halves of distinct edges owned at different starts, first condition on all terminals and apply the ratio bound twice. The resulting unconditioned starts are independent uniform even if the two original edges share an endpoint. Hence the bound $`9(t+1)^2/J`$ for a forbidden intersection is valid. A terminal occurs in at most seven piece descriptions. Four terminals thus account for all dependent events within the stated $28m$ bound for $m$ pieces, since sharing an edge seed also shares terminals. The local lemma applies at the stated order. Truncating the first half at its first contact with the other half and taking medians inside each owner's tree add no vertices to the union. This last containment justifies $`O(J/\log J)`$ used sockets. A minor estimate with no control on occupied vertices would require another step.

**Receiving matrix.** The source uses one coordinate per edge and address and a charge coordinate. A star contributes its four addressed indicators and its vertex charge in the last coordinate. There are at most $5P$ ones, so the source's choice $`6P\le cM/\log_2^2 M`$ suffices. Summing a coherent row gives the charge unit. Giving this unit value one and the other coordinates the table entries defines a functional vanishing on every enabled column of a negative. Conversely a separating functional gives a covering table. No extra query to the supplier is needed.

**Complement padding.** In the original tree, each level with $m$ parents uses $m$ ANDs to test the right halves, $m-1$ ORs, one NOT and $2m$ ANDs to mask the two children. The binary gate count sums to $`4(K-1)-k`$. Let $`b_i`$ be bit $i$ of the live rank $j$, low bit first. The complements from these same NOTs are already available. Repeat them on disjoint slots to supply

```math
 \sum_{i=0}^{k-1}w2^i(1-b_i)=w(K-1-j)
```

ones, with $`a-B-v-w(K-1)`$ other slots permanently high. The fixed part is eventually nonnegative since $`wK\le2(P-v+1+w)`$, $`P=o(M)`$ and $`B=J+o(M)`$. All slots together use $`a-B-v\le D`$ positions. This counts even the capacity associated with unreachable leaves. Their flags never turn on and the empty sum for $k=0$ works. Thus the pinned construction itself meets (2).

## Evidence and attribution

Run from the repository root.

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-band
python3 -B "$d/verify.py"
python3 -B "$d/control.py"
```

[Marginal.lean](Marginal.lean) checks transfer of a decoded observable, equality of the endpoint totals, the affine constraint calculation and the single-tuple witness. [Selector.lean](Selector.lean) checks one level of a unique live tree, the alternative cost recurrence, available spare positions, prefix thresholds, the weight shift and the binary complement identity. [Verification](verify.py) used Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` with trust zero. The printed axioms were subsets of `propext`, `Classical.choice` and `Quot.sound`. The graph placement, the constraint translation, the interpretation on raw ports and asymptotic estimates are hand arguments.

[Finite controls](control.py) enumerate odd tuple subsets on a four-cycle over a three-letter alphabet. Two unary permissions feed a parity check and one socket takes the zero tuple and any subset of its eight other tuples. All 2,048 cases agreed. Moving one extra tuple from the padding socket to an active socket can flip the answer at fixed weight. The selector controls counted actual binary and unary operations independently for the two implementations over 650 layouts each, with 1,007,610 word checks per implementation. They include one slot, unreachable leaves, weights below the first bucket and partial last buckets. The program replaces the supplied decision by an external wire for the cost test. It checks the supplied weights separately.

The [earlier affine occurrence construction](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-escape/projection.md#from-variable-occurrences-to-a-simple-subcubic-graph), [shared rank search](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-bin-phases/converse.md#exact-producers) and [host intervals](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-residual/span.md) are prior controls. The step checked here is having one fixed active configuration with enough independently adjustable positions **inside the same connected permission graph**. That permits one supplier call across the entire receiving range.

[Kleinberg and Rubinfeld, FOCS 1996, pp. 8–9 of the PDF](https://people.csail.mit.edu/ronitt/papers/path.pdf#page=8) use walks and the local lemma for minor embeddings. [Chuzhoy and Nimavat v2, Theorem 1.1](https://arxiv.org/pdf/1901.09349v2#page=3) is an alternative input for the first placement check only. The dense calculation is a direct count of the classical subset-sum construction described by [Jukna, Theorem 13.18](https://web.vu.lt/mif/s.jukna/boolean/bool-V7.pdf#page=383) and discussed for XOR circuits by [Find et al., page 5](https://arxiv.org/pdf/1304.0513#page=5).

I searched the program and historical indexes lexically and semantically for span intervals, routing and expander minors, checked academic titles and consulted primary statements. I checked both citation directions for `10.1109/SFCS.1996.548467`, `1901.09349` and its arXiv DOI, and `1304.0513` and `10.1016/j.jcss.2016.01.001`. S2AG CS v2 of 10 November 2026 covers citing years from 2020 and returned 17, seven and two citations respectively, with no outgoing references for these records. The Crossref to arXiv snapshot dates to July 2026 and arXiv metadata to 25 December. Historical vectors warned of staleness. Reference coverage and edition links are incomplete. Priority remains open.

**Next decision.** Test whether any growing width admits a common fixed exponent for the total permission predicate on an interior interval. A solution for a smaller set of designated examples would still need to cover the padded words.
