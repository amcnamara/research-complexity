# Which prices survive a change of optimal multipliers?

**SYNTH · [slack](../../../../../../OBLIGATIONS.md) · structural lower bounds · author argument.** A collection of small total width must share a violating split if the proposed size bound fails. One cannot keep even a single positive price direction common to all choices on one lift. This distinction persists for general physical redistribution when changes of lift are allowed. The cubic decision stays open.

## Common data and the two quantifiers

Fix the [sprint](../../../../SPRINT.md) model. The binary word image $`p(x)`$ lists singles and unordered pair products, $`C=C_n`$ is their convex hull and $`D=n(n+1)/2`$. Work on one hypothetical unbounded sequence with real lifts of $Q$ and $`R=C+Q`$ costing $a,b$ physical inequalities and $`a+b=o(D^{3/2})`$. Equations are free, affine outputs and unbounded fibers allowed. Both bodies are fixed before all prices. Write $`h_X`$ for support.

Put all challenged prices and the three bodies' relative facet normals in one finite set $W$. A panel consists of $`m=4k`$ data labels with $`k=\lceil24\log_2 D\rceil`$, another bit $z$ and the prices $`w_A`$ reading $`-(z-\sum_{i\in A}x_i)^2`$ for nonempty data subsets $A$. They have $`h_C(w_A)=0`$. The columns $`c_B`$ have selector one, data set $B$ of size at most $k$ and zeros elsewhere. Include the separate origin $`c_\star`$ throughout. Let $`\pi`$ be uniform on the panel, zero elsewhere, or any law there assigning **less than** $`1/D`$ to every family shattering no $k$ labels. The uniform law qualifies for large $n$ by [MATRIX, Section 2](../sf-matrix/proof.md).

Call a nonnegative array $U$ on $W$ admissible if its cone contains all support slack columns of the positive body $`h_R(w)-w\cdot(p(x)+q_j)`$ for one generating list of $Q$. This includes the positive part of any joint factorization and every choice of optimal row multipliers in a lift of $R$. In the latter case fix one primal preimage per column shared across all rows. The proofs allow disjoint factor blocks. Given signed vectors $`f_B`$ write

```math
 \sum_B f_B=\pi,\qquad U^\top f_B\ge0,\qquad
 p_B=\sum_w f_B(w)w,\qquad J=\sum_B p_B\cdot c_B .
 \qquad (5)
```

Call $`J\gt 1-1/D`$ a violation. It implies $`h_C(p_B)\gt0`$ for at least one $B$. The price $`p_B`$ can lie outside the panel.

1. **After fixing a list of choices.** Given arrays of total width $L$, one split in (5) supported entirely on the panel exceeds the objective threshold for every array simultaneously if $`L+1\lt D^{3/2}`$. Even a prescribed polytope $`0\in K\subseteq C`$ can be avoided, meaning $`h_K(p_B)=0`$ for every $B$, if $`L+\mathrm{xc}(K)+1\lt D^{3/2}`$.
2. **Before the choice.** On one fixed lift of the same bodies costing $`a+3b`$, for every proposed $p$ with $`h_C(p)\gt0`$ there is a choice of optimal multipliers excluding its entire positive ray from **every** feasible split. The exclusion allows signed mass anywhere in $W$ and any panel law. Even allowing more general redistributions of physical totals, one can exclude every price positive on $K$ by a single redundant change of presentation at combined cost $`2a+b+\mathrm{xc}(K)+2`$.

The second assertion holds for any supplied pair, with no smallness assumption. The first uses smallness. The sequence is hypothetical throughout.

## 1. The same split works for a list of small total width

Restrict all arrays to the chosen panel and concatenate their columns. Append the $t$ columns of an optimal row multiplier array for any lift of $K$ costing $t$ inequalities. These last columns factor the slacks $`-w_A\cdot y`$ for every $`y\in K`$, since zero maximizes each row on $K$. Call the resulting array $G$ of width $`L+t`$. Take a nonempty original list. The arrays need not use the same hidden variables or preimages.

For $`H_B(A)=-w_A\cdot c_B`$, the minimum of $`\pi^\top Gd`$ subject to $`G(z_B-d)=H_B`$ and $`z_B\ge0`$ is feasible. Within any one original block, fix $j$ and choose $d$ and $`z_B`$ to represent the slacks of $`q_j`$ and $`q_j+c_B`$ in $R$ respectively, with zero on other blocks. The origin constraint gives $`Gd\ge0`$. Feasibility and the lower bound give attainment by finite linear programming.

If that value were at most $`1-1/D`$, rows with $`(Gd)_A\le1`$ would have mass at least $`1/D`$. They shatter $k$ labels. Choose one row per nonempty trace on these labels and take all subsets of these labels as selector-one columns. On this submatrix $`Gz_B`$ has disjoint and single-hit levels $`1+(Gd)_A`$ and $`(Gd)_A`$. One more nonnegative product with column value one tops up the levels to two and one and supplies the empty trace row at two. Thus the [grouped bound](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-check/review.md) forces

```math
 L+t+1\ge 2^{k/16}\ge D^{3/2}. \qquad (6)
```

Below this threshold the dual optimum exceeds $`1-1/D`$. As in [MATRIX, Section 3](../sf-matrix/proof.md), the dual is (5) with $G$ in place of $U$. The discrepancy in the sum of the signed vectors lies in the kernel of $`G^\top`$ and can be added to the origin vector. Each $`H_B`$ lies in the range of $G$. Extend these signed vectors by zero off the panel. This proves all the original tests, including those on full price sets. Nonnegative pairing with the appended slacks gives $`-p_B\cdot y\ge0`$ for every $`y\in K`$, as required. Only the **dual** vectors were extended. A primal table proved feasible on the panel need not extend by zero.

For every original block the [support comparison](../sf-matrix/proof.md) gives

```math
 \sum_w \pi(w)h_Q(w)-\sum_B h_Q(p_B)
 \ \ge\ \sum_B h_C(p_B)\ \ge\ J\ \gt\ 1-1/D .                     \qquad (7)
```

Indeed pair each $`f_B`$ with every translated column for that block and then maximize separately over $x,j$. This uses feasibility, so (7) holds even though the split optimizing the concatenation need not optimize any original block. It rules out a reverse redistribution of optimal negative multipliers with those prices in **any** negative lift. Such a redistribution would bound the first difference above by zero. A direct charge for avoiding reversal must use more than the existence of a strict gap.

**Sparsity on the same list.** An optimum can use at most $`\mathrm{rank}(G)`$ active labels. Remove any term with $`G^\top f_B=0`$, adding its vector to an active term, since it annihilates all $`H_B`$. Positive objective ensures an active term. For linearly dependent nonzero images, a dependence has coefficients of both signs by nonnegativity. Multiply the corresponding vectors by factors $`1+\theta\alpha_B`$ from this dependence. Small changes in either direction maintain feasibility after assigning the resulting kernel discrepancy to an active term, without changing the objective contribution of the discrepancy. Hence the objective slope is zero at optimality. Move to an endpoint killing one term, correcting the sum on a surviving term. Iterate. This sparsity is for one list and one law.

## 2. Choice of multipliers on one fixed lift

Keep the negative lift. Take three copies of every inequality of the positive lift **on the same variables**, and fix all primal preimages once. For each $w$ fix optimal inequality multipliers $`u_i(w)`$ of the original lift and keep the original equation multipliers. Let $`m_w=\sum_i u_i(w)`$. For nonzero $w$, $`m_w\gt0`$. Otherwise the objective would be constant on the feasible set by the dual equation. The output $R$ is full dimensional because the images of zero, singletons and pairs affinely span $C$.

Given $`c\in C`$, choose one $`\epsilon\gt0`$ small enough that $`\epsilon |w\cdot c|\le m_w`$ on the finite set $W$. Split each row's multipliers among the three copies in proportion to the required totals

```math
 \epsilon [w\cdot c]_+,\qquad
 \epsilon [-w\cdot c]_+,\qquad
 m_w-\epsilon |w\cdot c|.
```

Use zeros when $`m_w=0`$. Each triple sums to the old multiplier on its physical inequality. The new multipliers are optimal at all prices in $W$, including ties. Add the negative factors separately if using the full matrix. The common primal column choices have not moved.

For any (5) on this array, pairing $`f_B`$ with the first block sum is nonnegative. The sum over $B$ is zero because $`w\cdot c\le0`$ on the support of $`\pi`$. Thus each first pairing vanishes. The second is nonnegative. Subtracting gives $`\epsilon p_B\cdot c\le0`$ for every $B$. Given $p$ with positive support, choose $c$ attaining it. No output price can be a positive multiple of $p$. This argument works for every starting presentation, including an arbitrary replacement. The choice of multipliers can depend on $c$.

This refutes keeping a violating price tuple while changing the optimal multiplier array, even when the signed vectors themselves may change. The conclusion concerns (5). A free redistribution of the physical totals can split copies proportionally after the fact and need not come from (5).

## 3. General allocations on the physical inequalities

For a lift with slack vector $`s(v)`$ and output $`x(v)`$, a physical allocation uses nonnegative $`v_B^*`$ with $`\sum_B v_B^*=\sum_w\pi(w)u(w)`$, where $`u(w)`$ are optimal support multipliers. To carry price $`p_B`$ it must satisfy, for every two feasible lift points $`v_0,v_1`$,

```math
 p_B\cdot(x(v_1)-x(v_0))=v_B^*\cdot(s(v_0)-s(v_1)).              \qquad (8)
```

This necessary condition follows from the multiplier equation on the affine hull. It allows any choice of free equation multipliers. Signed splits using these rows satisfy it by linearity with $`v_B^*=U^\top f_B`$. See [the earlier redistribution test, (14)–(16)](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/selector.md).

**Test the given pair under a redundant disjunction.** The set $`Q+K`$ is already contained in $R$. Use the convex hull of $R$ and this subset for the positive presentation. For clarity, homogenize the supplied $R$ lift by $`1-\lambda`$ and the $Q$ and $K$ lifts by $`\lambda`$, with $`0\le\lambda\le1`$. This multiplies the right sides of inequalities and equations and the constant terms of outputs by the respective weights. Sum the three outputs. Positive weights give scaled copies. At weight zero only recession directions occur and these have zero linear output since the corresponding projected body is bounded. Thus every point projects into $R$, and $`\lambda=0`$ retains all of $R$. The negative presentation is unchanged. This test needs $`2a+b+t+2`$ inequalities in total and preserves all the old vertices, prices and slacks. No information about the size of the input lifts is gained by the disjunction.

Fix a lift of $`0\in K`$ with slacks $s$ in the $K$ block. For every panel price, weight one and any maximizing $q$ in $Q$ together with this zero lift attain the support of $R$. Consequently **every** optimal positive multiplier has zero pairing on the $K$ block with $s$. Indeed the full slack pairing at this maximizer is zero and all terms are nonnegative. The maximizing $q$ can vary with the price. The vector $s$ is fixed. Conservation and nonnegativity give $`v^*_{B,K}\cdot s=0`$ separately for every $B$.

For any $`y\in K`$ choose two weight-one points differing only in that block, from the chosen zero lift to any lift of $y$ with slacks $`s_y`$. Equation (8) yields

```math
 p_B\cdot y=v^*_{B,K}\cdot(s-s_y)=-v^*_{B,K}\cdot s_y\le0 .
 \qquad (9)
```

This proves the exclusion simultaneously for all panels, all laws on them, all optimal multiplier tuples and every redistribution respecting physical totals. It uses optimality at the original supports. A multiplier optimal only after changing the support right sides need not annihilate $s$.

## 4. Substitution on one sequence

For any list of $s$ proposed positive prices, take one maximizing word per price and let $K$ be the convex hull of zero and these words' images. Its convex coefficient description has $`s+1`$ inequalities. Equation (9) excludes all the listed rays at combined cost at most $`2a+b+s+3`$. One positive component per proposed violating tuple suffices. Alternatively take any list of $s$ designated column labels and their images. Every tuple supported on those labels now has $`J\le0`$. This excludes even varying prices on fixed active labels.

Start with one optimal multiplier array on the original positive lift. Section 1 supplies a violation using at most $b$ labels when $`b+1\lt D^{3/2}`$. Protect all those labels. The new presentation costs at most $`2a+2b+3`$. Every allocation on those labels fails, yet Section 1 applied to that very presentation gives a new violation on the same panel and law for all sufficiently large sizes of the sequence. One can even concatenate the old and new positive arrays. Their combined width is at most $`a+3b+3`$. A common violation exists and must use at least one new active label. This pinpoints the failure of carrying sparsity through redesign.

The same arithmetic works starting from the padded pair $`Q+R,2R`$ at costs at most $`a+b,b`$. The three-copy test costs at most $`a+4b`$, and the physical test for $s$ words costs at most $`2a+3b+s+3`$. These are still subcubic when $`s=o(D^{3/2})`$. For an arbitrary replacement substitute its actual counts throughout. Widths add if systems are tested jointly, even on identical price rows. No conclusion uses a growing number of copies of a little-oh bound for free.

**First failed inference.** Small total width gives one violation *after* a finite list is chosen. It cannot supply a violating price tuple or even a subcubic menu of such tuples that works *before* every affordable redesign. Sections 2 and 3 disprove that exchange on any given pair. The existence of a hypothetical subcubic sequence remains open. A lower proof can still select one good presentation or charge moving splits directly. For example, if one can find an inner $K$ of cost $t$ meeting every violation of one array of width $L$ (some $`h_K(p_B)\gt0`$ for each violation), (6) is necessary. A way to force this at $`L+t=o(D^{3/2})`$ would decide the question. Sparsity of one optimizer gives no such guarantee.

## Evidence

The [opening matrix proof](../sf-matrix/proof.md) at `2e0e3bb79a2d9d2a30f2587aa1bfab475074c40a` supplies the size convention, shattering calculation and dual. The [previous grouped review](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-check/review.md) at `b68593cc3391d01059190648b0045c729fdae37e` confirms that implication. The physical comparison uses [the selector calculation](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/selector.md) at `86e6345adaa72ef9607c703d3154ba84b74c1f48`. The exchange of choices here is a separate author argument.

The specialist rank input is [Braun and Pokutta, ECCC TR13-056, revision 5, 23 June 2016, Theorem 4.4](https://eccc.weizmann.ac.il/report/2013/056/revision/5/download/#page=14), EXTERNAL-PUBLISHED, at $`\rho=2`$. The [journal record](https://doi.org/10.1007/s00453-016-0132-0) is separate. The disjunction is the classical [Balas construction](https://doi.org/10.1016/S0166-218X(98)00136-X), with the zero-weight argument included above. [Braun, Fiorini, Pokutta and Steurer, v3, Theorem 1](https://arxiv.org/pdf/1204.0957v3#page=7) treats nested polyhedra. Here the same added rows must control the signed or physical allocations. I checked those connections in the program and cumulative index and compared citation records for the journal identifiers and arXiv `1204.0957` and `1711.00891`. The academic snapshots include S2AG CS of 10 November 2026, July Crossref links, arXiv 316 through 29 December and selected updates. Older outgoing records are sparse and the cumulative graph reported staleness. Priority is open.

[Prices.lean](Prices.lean) checks allocation conservation and (9) from complementary slack data, proportional splitting including zero totals, and the signed price exclusion from the two block sums. Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. Geometry, duality, rank, sparsity and the asymptotic composition are hand arguments.

```sh
t=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-synth
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/Prices.lean")
node graph/github_math.cjs "$t/prices.md"
node --test graph/test_markdown_math.cjs
```
