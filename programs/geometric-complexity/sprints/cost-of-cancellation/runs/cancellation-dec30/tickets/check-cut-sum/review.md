# Cut ranks and wiring for one scalar support function

**CHECK of [ordered-residuals](../ordered-residuals/cuts.md), signed obligation.** The full local parent is pinned at `5c656217e2a859aea5b65923c7c8701a2c3900ef`. This review covers the two statements below. Let $`D=n(n+1)/2`$, let $`p(x)`$ consist of the singles and distinct unordered pair products of a binary word, and write $`h_C(w)=\max_x w\cdot p(x)`$. One finite acyclic circuit of real affine gates and binary maxima must satisfy $`\lvert f(w)-h_C(w)\rvert\le B`$ on **all real prices** for a finite circuit-dependent $B$. Count its $G$ physical maxima once each. Depth, reuse, raw input access, biases and signed coefficients are unrestricted.

1. **Rank sum confirmed.** In every topological order and for every ordering of the two slots, $`\sum_{k=0}^{G-1}r_k=\Omega(D^2)`$. This includes arbitrarily many isolated comparisons.
2. **Treewidth product confirmed.** For treewidth $b$ of the undirected wiring on internal scalar affine gates and maxima, with raw inputs and constants deleted, $`G(b+1)=\Omega(D^2)`$. The proof below works on the original wiring and does not require a gate order of low width.

Both constants are absolute. For an explicit choice set $`q=\lfloor n/40\rfloor`$, $`t=4q`$, $`m=16q`$, $`H=96q^2`$ and $`d=t^2-1`$. For all sufficiently large $n$ my proofs give

```math
\sum_{k=0}^{G-1}r_k\ \ge\ Hd,\qquad G(b+1)\ \ge\ Hd/6.                 \qquad (1)
```

**Review conditions.** This was a reused session. I had reviewed the prefix count, triangular conversion, incidence, edge slack and winner count, with exposure to the sprint, rank, ties and cancellation arguments. The public freeze gives the details. Before opening the parent I proposed serial and balanced comparisons with fresh input access as adverse tests. I also recorded a two-bank simplex, a greedy product selection and a separator test. The product selection overlaps the parent's. After reading it I used a local odd difference to eliminate isolated gates and cut the original tree of bags directly.

## A common local test

### Choose the winners after the circuit

Fix any list of polynomially many subspaces of the price dual, each of dimension at most $H$. Both applications use at most $`2D^2+2`$ spaces. I will produce a simplex of winners whose difference space $W$ has dimension $d$ and meets every listed space only at zero. There will be $`t^2`$ winners. The entire circuit, its slot choices and the list can be fixed first.

Use two groups of $t$ selector bits $`y,z`$, two banks of $m$ bits $`\xi,\eta`$, and spare bits $`\zeta`$. This uses $`2t+2m=40q\le n`$ bits before the spares. Project each listed space to the $`m^2`$ cross coordinates $`\xi_a\eta_b`$. Call these projected spaces $K$ and include the zero space. We need binary columns $`u_i,v_j\in\{0,1\}^m`$ for which the $`t^2`$ matrices $`u_i v_j^\top`$ are independent modulo **each** $K$.

Choose the left columns successively. For the current choice $i$ enlarge each $K$ to

```math
 K_i=K+\sum_{a\lt i}\{u_a v^\top:v\in\mathbb R^m\},\qquad
 \dim K_i\le H+tm=160q^2.
```

Write $`B_i(u)=\{v:uv^\top\in K_i\}`$, suppressing dependence on $K$. The span of all $u$ with $`\dim B_i(u)\ge11q`$ has dimension at most $`15q`$. Indeed choose a basis from those vectors. For independent left factors the corresponding spaces of products inside $`K_i`$ sum directly, as is seen by reading each column of a relation. A basis of size $a$ therefore costs at least $`11qa`$ dimensions.

A space of dimension at most $`15q`$ contains at most $`2^{15q}`$ binary words, by projection onto independent coordinates. Thus one of the $`2^{16q}`$ choices avoids all exceptional spans. After choosing the left columns, choose each $`v_j`$ outside

```math
 B_i(u_i)+\mathop{\mathrm{span}}\nolimits\{v_b:b\lt j\}
```

for every $i$ and every $K$. These spaces also have dimension at most $`11q+t=15q`$. Both union counts work for large $q$ since even the second has only polynomially many exclusions. In a nonzero relation modulo $K$, take the last used left index $i$. Its combination of right columns belongs to $`B_i(u_i)`$, impossible by the last used right index. This proves the selection. [Choice.lean](Choice.lean) proves this finite statement under the displayed dimension budgets and the two strict counting inequalities.

With $`U,V`$ the matrices of the chosen columns, score each word by

```math
 2-(\mathbf1^\top y-1)^2-(\mathbf1^\top z-1)^2
 -\|\xi-Uy\|_2^2-\|\eta-Vz\|_2^2-\mathbf1^\top \zeta.                     \qquad (2)
```

The constant cancels and squared bits reduce to singles. The score is a legal price. The winners have exactly one set bit in each selector group, the prescribed data and zero spares. Denote the winning vectors by $`p_{ij}`$. Their projections are the chosen products. Their span thus meets every original space only at zero. Moreover the selector-pair coordinates $`y_i z_j`$ allow arbitrary joint assignment of the $`t^2`$ scores by a perturbation. The differences span the required $`d`$-dimensional space $W$.

### Localize the circuit

Write each maximum as its second input plus the positive part of the gap (first input minus second). Before taking limits, formal collection gives $`s=c+Lw+Nh`$ for the gaps, with $`h_i=[s_i]_+`$ here denoting the individual hinges and $N$ strictly lower triangular. Scaling the entire input to $`\lambda w`$ and dividing the output by $`\lambda\gt0`$ drops the biases as $`\lambda\to\infty`$ by gate induction. The error is at most $`B/\lambda`$. We obtain the exact homogeneous support on the same graph, with the **same** $`L,N`$. Only this graph is used below.

The prices tying these winners and keeping every other word strictly below them contain a nonempty relatively open subset of $`W^\perp`$ by (2). Choose $w$ there avoiding every formal gap hyperplane that does not contain $`W^\perp`$. There are finitely many, including all slot resolutions. This step has no size restriction. Fix the first slot on strictly positive gaps and the second otherwise. Let $E$ be the diagonal matrix of the resulting zero-one hinge choices. The linear gap rows with those choices fixed are

```math
 F=L+NEF=(I-NE)^{-1}L.
```

This substitution gives the true values at $w$. If a gap is tied, its chosen linear form vanishes at $w$. By construction it must vanish on all of $`W^\perp`$, so its row $`F_i`$ lies in $W$. The substitution need not be the gradient on any open ambient cell.

For a perturbation $x$, the right directional derivative of the output at $w$ is $`g(x)=\max_{ij}p_{ij}\cdot x`$. A strict gate keeps its slot locally and a tied hinge takes the positive part of its gap derivative. If $a$ is the vector of gap derivatives and $z$ carries only the tied hinge derivatives, then

```math
 a=Lx+N(Ea+z)=Fx+(I-NE)^{-1}Nz,\qquad
 z_i=\begin{cases}[a_i]_+&\text{at a tie},\\[0pt]0&\text{otherwise}.\end{cases}       \qquad (3)
```

The output derivative is linear in $`x,z`$ by the same substitution. In particular all tied rows together span $W$. A direction killing them gives $`z=0`$ by induction, also at its negative. Thus the maximum and minimum winner scores agree on that direction. This suffices for part 2.

### A stronger span statement for part 1

Call gate $i$ isolated when its row and column in $N$ vanish. They then vanish also in $`(I-NE)^{-1}N`$. After eliminating strict gates in (3), the nonisolated tied gates form a triangular system driven by their own $`F_i x`$. Each isolated tied gate contributes just a multiple of $`[F_i x]_+`$ to the readout.

Suppose $v$ kills the nonisolated tied rows. For every $x$, the triangular system is unchanged by translating $x$ by $v$ or $`-v`$. The remaining linear term and independent hinges have linear odd difference since $`[a]_+-[-a]_+=a`$. Hence the increment in direction $v$ of

```math
 g(x)-g(-x)=\max_{ij}p_{ij}\cdot x+\min_{ij}p_{ij}\cdot x
```

is independent of $x$. For any two distinct winners $`p_a,p_c`$, prescribe score $M$ at $a$, $`-M`$ at $c$, and zero elsewhere. Choose $M$ larger than the spread of the scores at $v$. The increment is then $`(p_a+p_c)\cdot v`$. Given two winners, compare each with the same third one. All winner scores at $v$ must coincide. The common kernel is therefore $`W^\perp`$, which proves

```math
 W=\mathop{\mathrm{span}}\nolimits\{F_i:i\text{ tied and nonisolated}\}.  \qquad (4)
```

The third winner matters. For two scores their maximum plus minimum is always linear. This local test removes any number of isolated gates without constructing another circuit.

### Budget for a group

Suppose the tied rows being counted in a group belong to $`R+C`$, where $R$ is its listed raw space and $C$ the span of the incoming signals evaluated under the fixed slot choices. They lie in $`W\cap(R+C)`$. Projection modulo $R$ is injective there since $`W\cap R=0`$. Its dimension is at most $`\dim C`$. If the counted rows span $W$, then $d$ is at most the sum of the incoming dimensions, plus the dimension of any separately charged rows. No independence of different groups is assumed. [Odd.lean](Odd.lean) verifies the local translation argument and this budget.

## 1. Sum of the ordered ranks

**Dependencies.** This proof uses (2)–(4), the group budget, and triangular collection. It needs neither a wiring hypothesis nor simultaneous choices of neighboring circuit cells.

Let $`r_k=\mathop{\mathrm{rank}}\nolimits_{\mathbb R}N_{\{k+1,\ldots,G\},\{1,\ldots,k\}}`$ and $`A=\sum_{k=0}^{G-1}r_k`$. If $`A\ge D^2`$, (1) follows immediately. Otherwise there are at most $`2A`$ nonisolated indices. A nonzero row forces a positive rank immediately before its gate, and a nonzero column forces one immediately after. The last column is zero.

Partition the order into intervals by cutting at all interior positions in one residue class modulo $H$. Among the $H$ possible shifts take one whose cut ranks sum to at most $`A/H`$. Every interval, including both end pieces, has length at most $H$. For each interval containing a nonisolated index, list the span of the $`L_i`$ for just its nonisolated indices. There are at most $`2A`$ such spaces even if $G$ is arbitrarily large. **Now** choose the simplex and the price for that list.

For an interval beginning at $`k+1`$, the incoming terms in the equation for $F$ are rows of

```math
 N_{I,\{1,\ldots,k\}} E_{\{1,\ldots,k\}} F_{\{1,\ldots,k\}},
```

where $I$ denotes the retained indices of that interval and the middle factor is a principal block. Their rank is at most $`r_k`$. Earlier internal rows stay in the sum of the listed raw space and this incoming span by induction. The omitted columns of isolated gates are zero. At the first interval $`r_0=0`$. Applying the budget to (4) gives $`d\le A/H`$ as required. The proof starts afresh for every order and every orientation.

## 2. Product with treewidth

**Dependencies.** This proof uses (2), (3), the span of **all** tied rows, the group budget and the tree decomposition axioms. It is independent of (4) and of the rank sum. In particular there is no assertion that treewidth bounds the ranks in an arbitrary order.

There must be a maximum since the target is nonlinear. If $`G\gt D^2`$ the product bound follows from $`b\ge0`$. Otherwise take a finite tree decomposition of width $b$ as specified. A genuinely constant source contributes no slope. If a computed constant was also deleted, one can first treat its uses as constants for this part, with no increase in the gate count or the required bags. Keep each internal affine output scalar.

Attach one leaf containing its gate to a bag for each physical maximum, and count just these marked leaves. Root the tree and replace large branching nodes by binary trees of identical bags so that each node has at most two children. Connectedness and edge coverage persist. While the remaining tree has more than $H$ marks, cut off a deepest subtree with more than $`H/2`$ marks. Its children have at most $`H/2`$ each and the root of such a subtree is unmarked. It thus has at most $H$ marks and is a proper subtree. This leaves components of at most $H$ marks using $`e\le 2G/H`$ deleted edges.

For each deleted edge $a$ let $`B_a`$ be its bag intersection and let $`B_*=\bigcup_a B_a`$. Charge one row for each tied maximum in $`B_*`$, at most $`e(b+1)`$ in all. Every other vertex lives in a single component. Every maximum outside $`B_*`$ lies in the component of its marker, so each component contains at most $H$ of them. For a component $T$ put

```math
 \partial T=\bigcup_{a\text{ incident to }T}B_a.
```

Any wire entering a remaining vertex in $T$ from outside the remaining vertices of $T$ has an internal source in $`\partial T`$ or is a free input or constant. Indeed an internal source shares a bag in $T$ with its target. If it also occurs outside $T$, connectedness puts it on the first cut edge along the path out. This includes paths leaving and later returning to the same component.

List one raw space per component **before** choosing the price. In that component set boundary outputs to zero, keep raw inputs, and use the second slot throughout. Take the span of the resulting gap rows at all remaining maxima there. Its dimension is at most $H$ even with arbitrarily many affine gates. The list length is at most $`e+1`$.

Choose the simplex and the price. Give each boundary vertex its scalar output row under the fixed formal choices defining $F$. These slopes span a space of dimension at most $`\lvert\partial T\rvert`$. To restore a gap row, first regard those boundary outputs and the internal hinge outputs as independent symbols. The direct raw coefficient is exactly the row just listed. Substituting the boundary slopes and the earlier internal hinge slopes $`E_{ii}F_i`$ puts each gap row in the raw space plus the boundary span by acyclicity. This argument permits alternating crossings, signed cancellation, large affine fan-in and repeated use of the same output.

The budget and the fact that each cut edge has two sides give

```math
 d\le e(b+1)+\sum_T\lvert\partial T\rvert
   \le 3e(b+1)\le 6G(b+1)/H.
```

This proves (1). Since $`D\sim800q^2`$ and $`Hd\sim1536q^4`$, both bounds have the claimed order.

## Comparison with the pin

I checked the parts of the [gap normalization](../ordered-residuals/residuals.md) and [cut proof](../ordered-residuals/cuts.md) used for the two assigned claims.

* **Part 1.** In the parent's (9), the right flag can also be absent. The cross-data price varies freely in its box with a compensating selector-flag price. A persistent zero gap consequently has its **ambient** cross-data slope in the product space. Only the price variation includes compensation. The rank in (11) follows because going to actual open cells for the endpoints recovers the true gradient differences. Strict slots agree and drop out of the difference after multiplication by the stated triangular factor. Expanding a full minor selects tied labels. The first window admits none, and truncation on the right still counts every selected label in exactly $H$ windows with the parent's parameters. For the size reduction, deleting zero rows **and** zero columns at isolated indices cannot increase the sum on the retained cuts. The two copies for the odd difference contribute at most twice the old sum. The extra penalty can fix a unique minimum without moving any winner, so this odd difference has the same local gradient changes. I find no size assumption left in the static inequality.
* **Part 2.** The parent's separation of formal hinge paths works because intermediate path vertices for a collected coefficient are affine. At the first affine separator vertex, an allowed prefix and suffix can be combined freely by acyclicity. A hinge in the separator can contribute as a source or destination, each supported on a single column or row. Keeping the affine gap and sum vertices with their original maximum preserves the required separator size up to the stated constant. Across several deleted edges the column sets on the far sides cover all external labels of a component, and each direction is used once. The direct bag proof above dispenses with the intermediate matrix width.

The [earlier simultaneous selection](../scalar-records/execution.md) at `4912abeb9d7a7895ca7728534c7d49556113ffff` already allows a list of raw subspaces in polynomial size. That is a close internal antecedent. The proofs here establish the selection lemma directly and need no unreviewed internal theorem or external conjecture. This check gives no verdict on other parent claims, including backward witnesses, controls or lift conversions.

## Adverse tests

[Exact checks](checks.py) use integer scores and rational rank.

* A running maximum of $`G+1`$ independent scores can use just the preceding hinge in its next gap. Its rank sum is $`G-1`$ and the comparison tree has treewidth one. This also models the four affinely independent scores of the two-bit lift up to common translation. The script gets sums $`2,6,14`$ on $`3,7,15`$ running gates and $`2,12,56`$ for the same counts in breadth-first balanced trees. Thus a simplex alone cannot supply (1). The essential extra freedom is to choose its embedding against the raw spaces. On the integer score shifts from $`-2`$ to $2$, all 25 two-score shifts pass the constant-increment test. For three and four scores only the five constant shifts pass in each case.
* An instance of (2) with two selectors per side and four bits per bank has exactly four winners among 4,096 words, with four independent products. This tests the construction at small parameters. A separate 13-maximum circuit for just their four scores reconstructs each score $`Y_i`$ as $`[Y_i+Z_i]_+-[-Y_i-Z_i]_+-Z_i`$ using a fresh coordinate $`Z_i`$. A signed affine sum is added to all four and removed at the end. Two identical independent hinges with opposite readout coefficients mask an additional tie. The test uses two orders and 32 slot patterns per order, including a bag layout with a tied comparison moved onto a separator. The nonisolated tied span has rank three throughout.
* In all 64 layouts the successive ranks are $`(0,1,1,2,2,3,3,3,3,2,1,0,0)`$. The **fixed** face fails raw avoidance for the final comparator group in 16 layouts. Swapping the positive supplier on one path and the negative supplier on another makes both reconstructed scores appear directly in the raw parts. Their difference lies in the span of the three raw comparison gaps. Thus a face that works for one orientation can fail for another. The assigned quantifiers allow a new face for each.

## Prior work and remaining scope

* [Zhang, Saxe and Latham, v3, Theorem 1 and Corollary 2](https://arxiv.org/pdf/2406.12615v3#page=4) ([TMLR, April 2025](https://discovery.ucl.ac.uk/id/eprint/10207725/)) give the linear plus even decomposition for a bias-free network with one hidden layer. This accounts for the isolated sum. Equation (4) also needs the local derivative and a common third extreme. [Hertrich and Loho, v4, Theorem 4.1](https://arxiv.org/pdf/2411.03006v4#page=12) ([journal](https://doi.org/10.1137/25M180130X)) bound virtual extension complexity by four times network complexity. This conversion gives no bound on these internal ranks.
* [Pernet, v2, Definition 1, (1)](https://arxiv.org/pdf/1602.01246v2#page=1) ([ISSAC](https://doi.org/10.1145/2930889.2930915)) bounds these lower blocks by a common quasiseparable order. [Kanté and Rao, v5, Definition 4.1](https://arxiv.org/pdf/0709.1433v5#page=29) ([journal](https://doi.org/10.1007/s00224-012-9399-y)) define the two-direction cut rank used along the parent's tree. The definitions impose no minimum over representations of a function.
* [Oliveira, v1, Theorem 7.3](https://arxiv.org/pdf/1609.09643v1#page=13) ([SODA](https://doi.org/10.1137/1.9781611975031.9)) gives a near-quadratic size bound for element distinctness at constant treewidth and bounded quantum gate arity, with exponential width dependence. [Amarilli et al., v2, Theorem 4.2](https://arxiv.org/pdf/1811.02944v2#page=18) ([journal](https://doi.org/10.1007/s00224-019-09930-2)) compile bounded-treewidth Boolean circuits with singly exponential dependence on the width. Both use different primitive operations and input access from those in this review. In [Korhonen, v2, Theorem 1](https://arxiv.org/pdf/2102.06901v2#page=2) ([ICALP](https://doi.org/10.4230/LIPIcs.ICALP.2021.87)) the treewidth is that of the instance graph for independent set, with a tropical circuit model.

**Coverage, 30 December 2026 UTC.** I searched the programs shard, public semantic index, offline academic graph and current web for simultaneous span tests, odd ReLU parts, quasiseparable matrices, cut ranks, width and circuit lower bounds. I checked primary statements and sampled references and citations under the arXiv and identified publication identifiers. The academic graph reported S2AG CS v2 of 10 November 2026 with CS-only edges and citing years from 2020, Crossref-to-arXiv through July 2026 and arXiv 316 with updates through 29 December. Outgoing coverage for the width papers was sparse. The journal identifier for Hertrich and Loho lacked an S2AG match. The Pernet, Kanté–Rao and SODA papers had pending full-text and citation requests at review. Publication versions may differ from the cited preprints. Priority remains open.

**Next decision.** Retain both inequalities for the signed obligation. Neither excludes a graph with large shared width and $`O(D\log D)`$ gates. A test for a successor is whether low gate count forces a partition with small *actual incoming dimension* simultaneously on the faces needed for the bound. Choosing the partition after the price would require a new argument for avoidance. These verdicts do not extend to error on a finite price set.

## Verification and replay

[Choice.lean](Choice.lean) verifies `MatrixChoice.packing`, including selection on both sides and independence modulo every space. In that theorem $J$ indexes $`16q`$ coordinates, $I$ indexes the forbidden spaces and the thresholds are $`r=11q`$ and $`d=15q`$ (the latter is local to the Lean statement). In particular $`160q^2\le (15q)(11q)`$. [Odd.lean](Odd.lean) proves `CutSum.necessary` for the collapsed derivative representation with joint score access, and `CutSum.budget` given the kernel test, tied-row membership, group containment and avoidance. Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound` across the twelve printed declarations. The specialization of parameters, price construction, generic choice, derivative reduction, identification of the group inputs, partitions, tree decomposition and asymptotics are hand proofs.

Run from the checkout root with the pinned sibling Mathlib build.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/check-cut-sum
python3 -B "$d/checks.py"
for f in Choice Odd; do
  (cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean") || exit 1
done
node graph/github_math.cjs "$d/review.md"
node --test graph/test_markdown_math.cjs
```
