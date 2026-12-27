# When can all rows share one charge correction?

The [host proof](proof.md) uses a fixed cell on each data wire and a separate tree for routing a unit charge. Here is an exact test of that design, including a converse. It handles multiple active copies of a source vertex and **arbitrary Boolean functions added to both entries** of a wire. Even with this freedom there must be a common parity of charges on each component of the unit wires. Checking connectivity of the data paths separately for each row can give a wrong answer.

## Model and test

Let $`F,G`$ be connected finite simple graphs, with $F$ having at least two vertices. Their public charges $`\tau,\sigma`$ each sum to one over $`\mathbb F_2`$. Fix $`q\ge2`$. Alice holds $`x\in[q]^{E(F)}`$ and Bob holds all independent bits $`y_{e,j}`$. Write

```math
P_{x,u}(y)=\tau_u+\sum_{e\ni u}y_{e,x_e}.
```

Fix a decoder $`\pi:V(G)\to V(F)`$ and one label per host edge $f$. The label specifies the **difference** $`L_f`$ of Bob's two entries. It can be a data cell $`y_{e,j}`$, the constant one (unit), or zero (unused). Alice chooses $`a_f(x)`$ using any part of her row. Bob supplies $`B_f(y),B_f(y)+L_f(y)`$ with no restriction on $`B_f`$. We ask for exact, separate maps on the full product such that every defective host vertex $w$ satisfies $`P_{x,\pi(w)}(y)=1`$. There is no communication. This also tests the inner-product embedding using the corresponding unit vector on Alice's side. It makes no necessity claim for arbitrary two-bit inner-product encodings.

For a label take the spanning subgraph of exactly its edges, **including isolated vertices**. Write $`\mathcal C_{e,j}`$ for the components of a data label and $`\mathcal C_\star`$ for the components of the unit label.

**Criterion.** The maps exist if and only if the following binary linear system is consistent. Choose a bit $`A_{x,w}`$ for each row and host vertex, and one bit $`b_C`$ per unit component, common to all rows. For every $x$ impose

```math
\begin{aligned}
\sum_{\pi(w)=u} A_{x,w}&=1 &&(u\in V(F)),\\[0pt]
\sum_{w\in C} A_{x,w}[\pi(w)\in e]&=0 &&(e\in E(F),\ C\in\mathcal C_{e,x_e}),\\[0pt]
\sum_{w\in C} A_{x,w}\tau_{\pi(w)}&=b_C &&(C\in\mathcal C_\star).
\end{aligned} \qquad (1)
```

Brackets test endpoint membership. The row count may be exponential. This is an existence criterion for the maps, with no claim of efficient synthesis in graph size.

**Sufficiency.** Pick a vertex vector $b$ with sum $`b_C`$ on each unit component. The first and third equations force odd total. Fix a public mask $m$ with $`\partial_G m=\sigma+b`$. The needed fact here and below is that a vector is a boundary in a graph exactly when its sum is zero on every component. Each edge contributes twice in its component, and pairing the ones and adding joining paths proves the converse.

For each row $x$, turn on a subset of the edges labelled $`(e,x_e)`$ with boundary $`A_{x,w}[\pi(w)\in e]`$ at $w$. The second equation guarantees this separately for each $e$. Turn on a subset of the unit edges with boundary $`b_w+A_{x,w}\tau_{\pi(w)}`$ by the third equation. All these edge sets have different labels. Turn everything else off. Bob uses $`m_f,m_f+L_f(y)`$. The host defect at $w$ is exactly $`A_{x,w}P_{x,\pi(w)}(y)`$. This supplies the single fixed decoder, and [the same-size pullback](proof.md#every-host-edge-and-every-answer) applies.

In particular, if a solution uses one copy per vertex on each row and a single source charge, (1) just asks for paths between the selected endpoint copies in their cell colors and **one common unit component** for all selected copies of the charge vertex. The trees of the hand proof witness these conditions. The unit anchor can be anywhere in that component. A prescribed odd host charge can be moved to it once, before seeing either input.

## Necessity with nonlinear common entries

First allow any **affine** differences $`L_f`$ including constants and sums of cells. For fixed $w$ abbreviate the source defect at $`\pi(w)`$ by $`P_x`$ and the host defect at $w$ by $`D_x`$. The functions $`D_x`$ may be nonlinear. But $`D_x+D_z`$ is affine for all rows $`x,z`$, since the common $`B_f`$ terms cancel. Validity says $`D_x=0`$ whenever $`P_x=0`$.

**Local claim.** There are bits $`A_x`$ and a function $E$ independent of the row such that

```math
D_x(y)=A_x P_x(y)+E(y)\quad\text{for every }x,y. \qquad (2)
```

For distinct local address tuples the linear parts of the two source parities are independent. Any three **distinct** tuples also give independent linear parts. A sum of three has odd weight modulo two in each incident edge's block, and a pair cancels only for identical tuples. Thus every prescribed bit pattern on two or three distinct forms occurs. There are always at least two distinct forms because $`q\ge2`$ and every source star is nonempty.

When $`P_x\ne P_z`$, the affine function $`D_x+D_z`$ vanishes on the common zero set. It is a unique linear combination of $`P_x,P_z`$. Indeed it is constant on each fiber of this pair by translation from a common zero, and the value at $`(0,0)`$ is zero. Its coefficient on $`P_x`$ is independent of the chosen partner $z$. For two partners $`z,z'`$ choose a table where $`P_x=1`$ and both partners are zero. Such a table exists even when the partners have the same local tuple. Both coefficients equal $`D_x`$ there. Name this common coefficient $`A_x`$. By symmetry the other coefficient is $`A_z`$. Hence $`D_x+A_xP_x`$ agrees with $`D_z+A_zP_z`$. For equal local tuples compare both rows with a third row having a different tuple. This proves (2).

**Global parity.** Whenever the table on one incident edge is nonconstant, some address row makes $`P_x=0`$, so (2) gives $`E(y)=0`$ there. Now fix a row and prescribe any desired word of addressed bits. Complete every table to be nonconstant by choosing an unaddressed bit opposite to the addressed one. All the errors $`E_w`$ vanish simultaneously. Summing host defects gives

```math
\sum_w A_{x,w}P_{x,\pi(w)}(y)=1
```

on every prescribed word, hence on every table at this row. Equivalently $`\sum_w E_w(y)=0`$ for all $y$. For each $u$ there is a word with $u$ the sole source defect, since $`\tau+\mathbf 1_u`$ is even and $F$ is connected. Substitution gives the first equation of (1).

**Normalization for general affine differences.** Set $`R_x(w)=A_{x,w}P_{x,\pi(w)}`$. For any fixed row $z$, the vertex vector

```math
R_z+\sigma+\partial_G(a(z)L)
```

is affine in Bob's cells and has even total. Here $`a(z)L`$ is the edgewise product. Use the same spanning tree at every table to lift this boundary to affine first entries $`B'_f`$. This works at row $z$ by construction and at all other rows by (2), because $`R_x+R_z=D_x+D_z`$. Thus an arbitrary nonlinear term shared by both entries adds no power to **existence** at fixed selectors, affine differences and decoder. The actual defective names on a given pair may change.

**Return to the three types of labels.** With first entries as above,

```math
R_x=\sigma+\partial_G B'+\partial_G(a(x)L).
```

Compare coefficients of the cell $`y_{e,j}`$ against a fixed row $z$ avoiding $j$ on $e$. Its coefficient in $`R_z`$ vanishes, while in $`R_x`$ for $`x_e=j`$ it is the endpoint vector of (1). The difference is the boundary of the selector changes on precisely those wires labelled $`(e,j)`$. This proves the second equation. Comparing constant terms between any two rows leaves a boundary on the unit wires alone, proving the third equation.

In fact a fixed swap on each data wire suffices to replace all common entries by a public mask. On color $`(e,j)`$ swap the selector by $`a_f(z)`$ for one common avoiding row $z$ of that color. The new data boundaries now have the required coefficients on every row, including zero on all avoiding rows. Keep the unit selectors. The vector $`A_{x,w}\tau_{\pi(w)}`$ plus the boundary of enabled unit wires is fixed by the constant-term comparison. Use it as $b$ in the public correction. Swapping Bob's two entries instead implements these same swaps with the original Alice selectors.

## A bridge separates the two tests

Take one source edge with two addresses and charge at its first endpoint. On the path with edges $`u_0v_0,u_1v_1,u_0u_1`$, decode $`u_j`$ to the first endpoint and $`v_j`$ to the second. Charge only $`u_0`$. The first two edges carry the two data colors. On row $j$ the isolated vertices in that color and odd fibers force the active pair $`u_j,v_j`$.

If the joining edge is unused, the unit components are singletons. The required unit parity alternates between $`u_0`$ and $`u_1`$. Both rows have a data path but no common correction exists, even allowing all the nonlinear offsets in the model. Make the joining edge a unit wire and enable it on row one. This solves both rows. Toggling **both** of its entries when both data cells are zero changes the defective host name while preserving the decoded answer. This illustrates the distinction between existence and exact preservation of the original defects.

## Verification and scope

[Offsets.lean](Offsets.lean) proves `CommonOffset.planes` and `CommonOffset.normalize` for arbitrary row types and additive column groups given the stated affine, separation and validity properties. This includes repeated local tuples. Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. The independence check for these particular tuple forms, global parity, linear-system equivalence and comparison below are hand arguments.

[components.py](components.py) fixes the single-edge source and checks both four-vertex trees at two and three addresses. It enumerates **all** labelings, vertex decoders and selector assignments. For each Bob column it intersects the allowed first-entry words across all rows. Independent choices from these intersections are exactly the arbitrary Boolean offsets. It compares feasibility to (1) and, for every successful selector assignment, checks a public mask after the prescribed fixed swaps.

| Host | $q$ | Labeling and decoder pairs | Feasible pairs | Including selectors | Feasible including selectors |
|---|---|---|---|---|---|
| Path | 2 | 1,024 | 38 | 65,536 | 432 |
| Path | 3 | 2,000 | 0 | 1,024,000 | 0 |
| Three-leaf star | 2 | 1,024 | 42 | 65,536 | 480 |
| Three-leaf star | 3 | 2,000 | 6 | 1,024,000 | 48 |

The three-address results have a direct explanation. Every data color needs at least one edge by the odd fibers and the isolated-vertex constraints. This uses all three edges. Without a unit edge the active vertices above the charged endpoint are fixed across rows. Each must be incident to every color. The center of the star works, with the other active endpoint at the requested leaf. A three-edge path has no such center.

The earlier [literal argument](https://github.com/amcnamara/research-complexity/blob/bc2b95e7119189ad007626894671eda163fd2f95/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-literal/proof.md#from-a-row-to-a-path) and [sparse affine argument](https://github.com/amcnamara/research-complexity/blob/170abf95fa77b2c3801b32300815177af42f5ed6/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-affine/walk.md#pruning-and-normalization) use odd active fibers when both slots are affine. The present deduction starts with affine **differences** and possibly nonlinear slots. In particular any size obstruction depending only on the supports of affine differences in that exact model survives arbitrary common terms, since normalization preserves those differences, the decoder and every physical edge. For the cell labels of the host proof, (1) adds the sufficiency direction and isolates the charge constraint. Arbitrary nonlinear differences and output rules using more than the vertex name are outside this converse. The expander lower bound uses only the constructive direction.

I checked the earlier program evidence, semantic paper matches for Tseitin lifting and rectangle DAGs, academic title matches, and the reference and citation records for `arxiv:1901.09349` and `doi:10.48550/arxiv.1901.09349`. The local graph used S2AG CS v2 of 10 November 2026, Crossref to arXiv from July and arXiv metadata through 25 December. A broad abstract scan reached its temporary storage limit. Narrower queries returned the minor paper and citations but no outgoing references at those identifiers. The external theorem and attribution links in [the host proof](proof.md) were checked directly. These comparisons leave priority, independent verification of the extension and later editions open.

From the repository root, with the [same toolchain](checks.md#replay), run

```sh
(
set -eu
d="$PWD/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-host"
python3 -B "$d/components.py"
node graph/github_math.cjs "$d/components.md"
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
cd lean
"$HOME/.elan/bin/lean" --trust=0 -j 2 -DwarningAsError=true --root="$d" "$d/Offsets.lean"
)
```
