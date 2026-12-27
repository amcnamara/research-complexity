# What a small dense reduction would force

**Candidate quantitative converse.** Use the [full model](subspace.md) with arbitrary dense differences. Let $b(H)$ be the maximum of matching number minus binary biadjacency rank over simple bipartite graphs obtained from **subgraphs of the host** $H$ by subdividing any subset of edges once. Include the empty graph. These graphs have maximum degree three, girth at least $g$, and at most $`2N`$ edges. Put $`b=b(H)`$. For a constant depending only on the source expansion,

```math
\frac{N}{g}+b\log_2\left(\frac{4\mathrm e N}{b}\right)\ \ge\ c_\rho n,
\qquad (1)
```

where the term with $b$ is zero at $`b=0`$, and $`\mathrm e`$ is the base of natural logarithms. In particular if $`N=o(ng)`$, some such graph must have deficit $`\Omega_\rho(n/\log(2g))`$. Conversely a family of subcubic bipartite graphs with $m$ edges of girth at least $g$ and deficit $`\omega(m/g)`$ would achieve that saving by [the network construction](networks.md). The two statements leave a logarithmic gap. If the proposed bound $`b=O(N/g)`$ on these graphs holds, (1) yields $`N=\Omega_\rho(ng/\log(2g))`$.

The proof uses only three addresses by restricting Alice to three fixed letters per source edge and setting all other Bob cells to zero. Keep the notation $`\Delta_h`$ for the resulting linear differences. This is a constraint on the representation of the reduction. It uses no assumption on rectangle complexity.

## Separating two kinds of rank on a restriction

Choose a set $F$ of source edges and fix their addresses arbitrarily. Write $X_F$ for the remaining product of rows, and $J$ for the **two unaddressed cells** on each edge of $F$. For $`z\in X_F`$ put

```math
p_h(x)=\sigma_h(x)+\sigma_h(z)\quad(x\in X_F),\qquad
q_h=\Delta_h|_J .
```

The products $`p_h\otimes q_h`$ sum to zero at every host vertex. Indeed on every row in $X_F$ the coefficient of each cell in $J$ is zero in every host defect, by the [active star identity](subspace.md#local-calculation). Subtract the identity on row $z$ to cancel the fixed terms.

By [network to matrix](networks.md#conserved-products), no more than $b$ edges can have their two lists separately independent. Hence [matroid intersection, Theorem 6.1](https://math.mit.edu/~goemans/18453S17/matroid-intersect-notes.pdf#page=4) gives a partition of the host edges into $L,C$ such that

```math
\dim\langle p_h:h\in L\rangle+\dim\langle q_h:h\in C\rangle\le b.
\qquad (2)
```

On a fraction at least $`2^{-b}`$ of $X_F$ all selectors on $L$ are simultaneously fixed. Indeed the selector pattern is determined by values on a basis and the known row $z$. Call a largest such class $X$.

Let $D$ have rows $`\Delta_h`$. Take a full-rank square minor $`D_{B,P}`$ of $`D_{C,J}`$ of its entire rank $s$. Thus $`B\subseteq C`$ and $`P\subseteq J`$ have size $`s\le b`$. Use the residual matrix

```math
D'=D+D_{*,P}(D_{B,P})^{-1}D_{B,*}. \qquad (3)
```

For $`s=0`$ this means $`D'=D`$. Then $`D'_{C,J}=0`$ since the pivot rows span the restricted row space and their coefficients are determined on $P$. The matrix in (3) is specified by $B,P$ alone for the given reduction.

The residual is implemented by a legal substitution on Bob's input. Start with any table vector $Y$ and add $`(D_{B,P})^{-1}D_{B,*}Y`$ in its coordinates $P$ only. This does not affect any queried cell for any row of $X_F$. The old host map on the substituted input has differences (3). Use it on rows of $X$, where every edge of $L$ can be given two identical copies of its fixed selected slot. All original defect identities on the corresponding inputs hold, including the affine constants. We will analyze these restricted rows directly.

## Retaining randomness after fixing selector bits

Start with the uniform distribution on $X$. While some prescribed values on a nonempty set $I$ of remaining coordinates occur with probability greater than $`(2/5)^{|I|}`$, restrict to this event and remove $I$ from the remaining coordinates. Relative to the ternary product on the remaining coordinates, the density increases by a factor greater than $`(6/5)^{|I|}`$. It starts at least $`2^{-b}`$ and cannot exceed one. Thus at most $`b/\log_2(6/5)`$ additional source edges have their addresses fixed. Call their set $T$. In the final uniform distribution on the restricted rows,

```math
\Pr[x_I=u]\le (2/5)^{|I|}
\quad\text{for every } I\subseteq E(G)\setminus(F\cup T)
\text{ and every prescription }u. \qquad (4)
```

In particular any cell on a remaining edge can be avoided, and any two can be avoided simultaneously, since their two match probabilities sum to at most $`4/5`$. No independence of distinct remaining addresses is asserted.

For a matrix $D'$ and a frozen experiment $`(F,J)`$ call a host row **surviving** if its entries in $J$ are all zero. Say a source edge is **heavy** if some cell on it occurs in each of at least $`\varepsilon_\rho g`$ surviving rows, allowing different cells in different rows. All rows indexed by $C$ survive. Here $`\varepsilon_\rho\in(0,1)`$ is the small constant from the [path argument](subspace.md#counting-physical-edges).

For $`N\lt ng`$ and $g$ sufficiently large in terms of expansion, the union of $F,T$ and the heavy edges has size at least $`\rho n/24`$. Indeed otherwise prune the union as in that argument. Keep the row distribution (4) intact, including any varying addresses outside the retained subgraph $U$. Set the off-subgraph Bob tables to a constant word with the sole defect in $U$ and apply the substitution in (3) **after** this extension. All cells changed by the substitution were unaddressed. Thus outside vertices stay satisfied, inside charges after restriction sum to one, and active preimages over each inside vertex still have odd size. The selected bits are affine on the remaining table cube. Any new constants from the fixed tables remain in the slots.

Each surviving source edge of $U$ has fewer than $`\varepsilon_\rho g`$ host occurrences in the new differences. At each cell the host change between any two available rows avoiding the cell is an even subgraph in a forest, hence zero. The common baseline and address matching follow by pairwise avoidance as before. The [two counts at 170abf95f](https://github.com/amcnamara/research-complexity/blob/170abf95fa77b2c3801b32300815177af42f5ed6/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-affine/proof.md#two-counts-for-one-interval) still apply. In the first count a path with more than $`d_L=\lceil50\log_2(2L)\rceil`$ distinct labels is switched with probability at most $`(2/5)^{d_L}\le2^{-d_L}`$ by (4). This suffices for the same bound with $`K=2^{16}`$, since $`K^2 L^6 2^{-d_L}\le 2^{-18}L^{-44}`$. The second count fixes the entire row and uses only the independent walk distribution. All graph, span and endpoint arguments are unchanged. The resulting path has length at least $`a_\rho g^2`$ while belonging to fewer than $`\varepsilon_\rho g^2`$ host edges. This contradiction proves the union bound.

## Sampling frozen addresses before choosing the pivots

Let $`\eta=\rho/100`$, so $`0\lt\eta\le3/100`$. We may assume $`b\le\eta n\log_2(6/5)`$ and $`N\lt ng`$, as the other cases imply (1). Bounded $g$ or bounded $n$ follow from $`N\ge n`$ or, for bounded $n$ and large $g$, the cubic girth bound. Take $`t=\lfloor\eta n\rfloor\ge\eta n/2`$ independent draws. Each draw names one uniformly random source edge, with replacement. On first drawing an edge fix a uniform letter there, independently, and add its two other cells to $J$. Let $F$ be the set of edges drawn.

First fix **any** admissible pivot pair $`B,P`$ from the full matrix, before any draws, with $`|B|=|P|\le b`$ and invertible minor. It need not be usable for the sampled restriction. Evaluate (3) and monitor surviving rows and heavy edges with this fixed matrix. Both sets only shrink. While more than $`2\eta n`$ edges are heavy, the next draw hits an as yet undrawn heavy edge with probability at least $`\eta`$. Conditional on that choice, each of its incident surviving rows is removed with probability at least $`2/3`$. The removals need not be independent. The expected fraction removed is at least $`2/3`$, so with probability at least $`1/2`$ at least one third are removed. Thus a draw removes at least $`\varepsilon_\rho g/3`$ surviving rows with conditional probability at least $`p=\eta/2`$.

Count a success for such a removal, and count every draw after the heavy count falls to at most $`2\eta n`$ as a success too. With conditional success probability at least $p$, the chance of fewer than $`pt/2`$ successes is at most $`\exp(-pt/8)`$. For instance, for the success count $Z$, iterated conditioning gives $`\mathbb E\,2^{-Z}\le (1-p/2)^t`$ and Markov's inequality gives the stated estimate. If $`N\lt \varepsilon_\rho gpt/6`$, having more than $`2\eta n`$ heavy edges at the end requires fewer than $`pt/2`$ successes. Otherwise the removals would exceed $N$. If that assumption on $N$ fails, (1) already holds.

For $`1\le b\le n`$ there are at most

```math
\sum_{s=0}^b {N\choose s}{3n\choose s}
\le \left(\frac{4\mathrm e N}{b}\right)^{2b}
```

pivot pairs, by bounding each binomial sum separately and using $`N\ge n`$. For $`b=0`$ there is just one pair. On every frozen experiment a usable pair from (2) exists, and for that pair more than $`2\eta n`$ edges are heavy, since $`|F|+|T|\le2\eta n`$ and $`4\eta\lt\rho/24`$. The union bound therefore forces

```math
1\le \left(\frac{4\mathrm e N}{b}\right)^{2b}\exp(-pt/8),
```

with the obvious convention at zero. This proves (1). For $`N=o(ng)`$, the logarithmic corollary follows by monotonicity of $`s\log(4\mathrm e N/s)`$ up to $`s=N`$, substituting $`s=\alpha n/\log(2g)`$ with a sufficiently small fixed $`\alpha=\alpha_\rho`$.

The use of $`{N\choose s}`$ for possible pivot **rows** is the loss. The $`{3n\choose s}`$ column choices contribute only $`o(n)`$ bits when $`s=o(n)`$. This proof has no uniform bound of that order on the number of bits needed to specify the row choices when $`N/n`$ grows.

## Formal coverage

[Pivot.lean](Pivot.lean) proves the row elimination in (3) given the combination coefficients and an inverse on the pivot block. It checks the table substitution and the unchanged values at cells outside the inclusion matrix. In `realize` take the inclusion of $P$ for `J` and $`(D_{B,P})^{-1}D_{B,*}`$ for `A`. Subtraction equals addition over the binary field. All three theorems use only `propext`, `Classical.choice` and `Quot.sound` or a subset. The existence of the partition and minor, assignment to graph vertices, density increment, path comparison and probability estimates are hand arguments.

```sh
set -eo pipefail
work="$PWD/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-dense"
export PATH="$HOME/.elan/bin:$PATH"
cd ../math
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean --version
lean -t 0 -DwarningAsError=true -j 2 --root="$work" "$work/Pivot.lean"
```
