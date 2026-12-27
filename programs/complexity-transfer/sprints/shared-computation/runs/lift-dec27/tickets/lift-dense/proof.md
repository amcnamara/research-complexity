# Dense affine reductions and the binary rank of high-girth graphs

**Candidate equivalence.** In the [full zero-error model](subspace.md) let $G$ be the simple cubic source with $n$ edges and edge expansion at least $`\rho\gt0`$. Let $H$ be the simple cubic host with $N$ edges and girth $g$. Use arbitrary affine Bob slots, arbitrary binary row selectors, a fixed vertex decoder, full independent inputs, fixed public charges of odd sum, and $`M\ge3`$. Write $`b(H)`$ for the largest matching number minus binary biadjacency rank over bipartite graphs obtained from a subgraph of $H$ by subdividing any subset of its edges once. Then

```math
N/g+b(H)\ \ge\ c_\rho n. \qquad (1)
```

The constant depends only on expansion. This improves [the sampling bound](converse.md) by removing its logarithmic loss. In particular every reduction of size $`o(ng)`$ forces a binary rank deficit $`\Omega_\rho(n)`$ in a graph with at most $`2N`$ edges and girth at least $g$.

Consequently the following two statements are equivalent.

1. For expanding sources as above the physical lower bound $`N=\Omega_\rho(ng)`$ holds uniformly.
2. Every simple subcubic bipartite graph with $m$ edges and girth at least $g$ has matching number minus binary biadjacency rank at most $`O(m/g)`$.

Indeed the second assertion and (1) give the first. If the second fails, take graphs with deficits $`b=\omega(m/g)`$. For any fixed $`M\ge3`$ choose arbitrarily large expanding cubic sources with $`n\ge\max(2^g,b)`$. The [network construction](networks.md) gives $`N=O_M(nm/b)=o(ng)`$ on hosts of at least the stated girth. This includes the case of three addresses. The first assertion even for that one alphabet therefore implies the second. This reduces the unrestricted question to a binary rank estimate. The equivalence alone leaves its truth value open.

## A space of coefficient changes

Restrict Alice to three letters per address and fix all other Bob cells to zero. Use the original selectors on the resulting rows. Throughout the argument $X$ is a nonempty set of permitted rows. The original reduction works on every such row with the full remaining table cube. Let $A$ be the host edges on which the selector is nonconstant on $X$. For $`h\in A`$ take

```math
p_h=[\sigma_h]\ \in\ \mathbb F_2^X/\langle{\bf 1}\rangle .
```

Thus $`p_h\ne0`$. Let $`V\subseteq\mathbb F_2^A`$ be any subspace such that

```math
\sum_{h\in A:\, h\ni w} v_h p_h=0
\quad (v\in V,\ w\in V(H)). \qquad (2)
```

In particular the space can start at zero. Write $`q_h`$ for the functional reading position $h$ on $V$. Equation (2) says that the tensors $`p_h\otimes q_h`$ are conserved. Call the space **marked** if some $`\dim V`$ edges have both lists separately linearly independent. In this case the corresponding readouts form a basis of the dual, and $`\dim V\le b(H)`$ by [network to matrix](networks.md#conserved-products).

Shrinking $X$ projects the row functions and may make more selectors constant. Restrict $V$ to the surviving coordinates of $A$, taking its image there. This preserves (2) since all discarded row functions project to zero. The following two facts permit an adaptive restriction.

**Loss on discarded edges.** Suppose the space is marked at the start of a round. Let $S$ be **all** edges that leave $A$ during that round. Put

```math
V[S]=\{v\in V:\mathrm{supp}(v)\subseteq S\},\qquad d=\dim V[S].
```

The old dimension lost is $d$ by rank-nullity. Restrict the old readouts to $`V[S]`$. They vanish outside $S$. The old marked readouts span on restriction, so those in $S$ contain $d$ independent ones on $`V[S]`$. Their old $p$ vectors remain independent. Use the **old** row space for these factors. We have a conserving network with $d$ independent marks on $S$ alone.

Across rounds these edge sets are disjoint. After omitting zero products each network has minimum degree at least two on its used vertices. In a subcubic graph edge-disjoint such networks are vertex-disjoint. We may take direct sums of the factor spaces from different rounds, retaining joint independence on all the marks. The space marked after the last round can be included as well, since its active edges have never been discarded. Therefore for any sequence of complete rounds

```math
\dim V_{\mathrm{final}}+\sum_i d_i\le b(H). \qquad (3)
```

A large simultaneous drop is charged in full even if it occurs on only one part of the host.

**Restoring a marking.** On a state with (2) but without a full marking, [matroid intersection, Theorem 6.1](https://math.mit.edu/~goemans/18453S17/matroid-intersect-notes.pdf#page=4) gives $`S\subseteq A`$ with

```math
r=\dim\langle p_h:h\in S\rangle
\lt \dim V-\dim\langle q_h:h\in A\setminus S\rangle
=\dim V[S]. \qquad (4)
```

In particular $`r\ge1`$ because $S$ is nonempty and all its selectors are nonconstant. Fix the selectors on $S$ to a pattern realized on at least a $`2^{-r}`$ fraction of $X$, by choosing a largest class. Project to the new active coordinates. This loses at least $`r+1`$ dimensions of the current space for a cost of at most $r$ bits of row density. Repeat when required. Each such step strictly decreases the dimension.

## Keeping enough address choices

Carry a set $F$ of source edges whose addresses have already been fixed. Relative to the product of three choices on every other edge, let the deficiency of $X$ be

```math
D=(n-|F|)\log_2 3-\log_2 |X|\ \ge0.
```

We require at the start and end of a round that the uniform distribution on $X$ satisfy

```math
\Pr[x_I=y]\le (2/5)^{|I|}
\quad(I\subseteq E(G)\setminus F,\ y\in[3]^I).
\qquad (5)
```

Whenever this fails, fix the violating pattern, add $I$ to $F$ and project the space as above. The deficiency decreases by at least $`\lambda |I|`$, with $`\lambda=\log_2(6/5)\gt0`$. Alternate these repairs with (4) until both (5) and the marking property hold. Each step fixes at least one new address or drops the dimension, and projection cannot increase it.

The next fact uses the [earlier path bound](converse.md#retaining-randomness-after-fixing-selector-bits). Write $`D_j`$ for the column of linear slot differences at source cell $j$ restricted to $A$. Under (5), for $`N\lt ng`$, sufficiently large $g$ in terms of $`\rho`$, and $`|F|\lt \rho n/24`$, there is a cell $j$ on some source edge outside $F$ such that

```math
\min_{v\in V}|\mathrm{supp}(D_j+v)|\ \ge\ \alpha_\rho g,\qquad
\alpha_\rho=\varepsilon_\rho/3\gt0 . \qquad (6)
```

To prove this, choose a minimizing correction separately for every cell on an unfixed edge. Each is legal. Fix $`z\in X`$ and add $`(a+\sigma_h(z))v_h`$ to the coefficient of that cell in slot $a$ at each $`h\in A`$. The change in the selected sum at any vertex is zero by (2), evaluated between $x$ and $z$. On the remaining host edges give both slots the value of the fixed selected slot. All original defect identities on $X$ remain unchanged and the constants are retained.

If (6) failed, every unfixed source edge would have fewer than $`\varepsilon_\rho g`$ occurrences in the corrected differences, summing over three letters. Prune after deleting $F$ as in the [subspace argument](subspace.md#counting-physical-edges). Keep the row distribution on $X$ and fix off-subgraph tables to a word with its sole defect inside. This absorbs all their contributions as constants, regardless of off-subgraph addresses. The adjusted charges inside have odd sum, and each remaining vertex has an odd active preimage on every row. These facts use the original affine defect identities and full freedom on the retained tables. Differences on each remaining cell live in a forest. Two rows avoiding the cell give even change there, hence zero. Any two cells can be avoided together by (5), since their match probabilities sum to at most $`4/5`$. We get the common off value at each nontrivial switch. The [two counts at 170abf95f](https://github.com/amcnamara/research-complexity/blob/170abf95fa77b2c3801b32300815177af42f5ed6/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-affine/proof.md#two-counts-for-one-interval) need only (5) in the row estimate, as [checked here](converse.md#retaining-randomness-after-fixing-selector-bits). They give a path of length at least $`a_\rho g^2`$ within fewer than $`\varepsilon_\rho g^2`$ host edges, impossible. This proves (6). Use of corrected slots here is only a test. All rounds retain the original coefficients.

## One round

Start from a marked state satisfying (5) with few enough addresses fixed to invoke (6). Choose such a cell $j$ and fix its source address to a **different** letter of probability at least $`3/10`$, possible by (5). Add this address to $F$. The increase in deficiency is at most one bit, since the extra factor in density is at least $`9/10`$. Shrink $X$ and project $V$ to the new nonconstant selectors. Adjoin the restricted column $`D_j`$ to this projected space. It satisfies (2) since the cell is now unaddressed on every row. More explicitly its selected coefficient sum including fixed terms is zero at every host vertex by the affine defect identity. Passing to functions modulo constants removes all fixed terms.

After adjoining the column restore (5) and the marking property. Write $l$ for the old dimension at the start of the round, $`l'`$ for the dimension at the end and $d$ for the loss of the old space over the **entire** round as in (3). The final space is the projection of the old one plus the span of the new column on the final coordinates. Let $f$ be one if the new column is in this projected old space and zero otherwise. When $`f=1`$ some old vector agrees with $`D_j`$ on all final coordinates. Thus at least $`\alpha_\rho g`$ edges left $A$ during the round by (6). This includes the possibility of losing the new column later in the repairs. Since no discarded edge ever returns, we have

```math
l'=l-d+1-f,\qquad
\sum_i f_i\le N/(\alpha_\rho g).
\qquad (7)
```

The sum of the selector ranks fixed by all uses of (4) in the round is at most $`l+1-l'=d+f`$, since each such fixing loses at least its rank in current dimension. This accounts for repeated repairs and projections during which the old marking itself may no longer exist.

## Summing the charges

Start with the full ternary product, $`F=\varnothing`$, $`V=0`$ and zero deficiency. Stop as soon as $`|F|\ge\rho n/24`$ at a round boundary. Each round adds an address so the procedure terminates. Write $R$ for the number of rounds. Telescoping (7), using (3) and the final marking, gives

```math
R\le b(H)+N/(\alpha_\rho g).
```

The total selector ranks fixed cost at most $`b(H)+N/(\alpha_\rho g)`$. The initial deficiency was zero and the final one is nonnegative, so the number of additional addresses fixed in repairs of (5) is at most $`(R+b(H)+N/(\alpha_\rho g))/\lambda`$. Therefore

```math
\rho n/24
\le |F|
\le (1+2/\lambda)\bigl(b(H)+N/(\alpha_\rho g)\bigr).
```

This gives (1) in the nontrivial case. For bounded girth use $`N\ge n`$ from the odd active preimages. For $`N\ge ng`$ there is nothing further to prove.

## Verification boundary

[Loss.lean](Loss.lean) checks two steps. In `recover` index the old marked edges by $I$, use the old space as ambient vector space and $`V[S]`$ as the subspace $W$. The result extracts the required number of old marked edges inside the lost set, preserving independence on both lists after restricting the readouts. In `failed` use the host edges as coordinates, the old space extended by zeros elsewhere and $`r=\lceil\alpha_\rho g\rceil`$. This checks the support charge when a new column dies on projection. The axioms reported for both are `propext`, `Classical.choice` and `Quot.sound`. Conservation, graph conversion, matroid intersection, the path lemma and the round argument including the entropy and dimension sums remain hand arguments. The [earlier elimination verification](converse.md#formal-coverage) is independent of this sharper proof.

```sh
set -eo pipefail
work="$PWD/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-dense"
export PATH="$HOME/.elan/bin:$PATH"
cd ../math
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean --version
lean -t 0 -DwarningAsError=true -j 2 --root="$work" "$work/Loss.lean"
```
