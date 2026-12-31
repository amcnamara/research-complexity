# A lower bound on overlap after any balanced linear map

This proves (12) for [the forced colors](forced.md). Use the transformed coordinates there throughout. We write $`D=u^2`$, $`d=u(u-1)`$, and use the same graph, prime $q$, integer $h$, masks $`w_{v,c}`$ and special column space $B$. In particular

```math
 n=o(D),\qquad nq=\Theta(D\ell^2),\qquad nh=\Theta(D\ell),\space
 \qquad h\le u,\qquad \dim B=o(D).
```

## Local rank

Choose the 30 matchings independently and uniformly. With positive probability every vertex set of size $`2\le k\le 32u`$ contains at most $`2(k-1)`$ matching edges. For a fixed set, expose the matches of any $`2k-1`$ specified left incidences. The probability all their right endpoints are in the set is at most $`(2k/n)^{2k-1}`$ by sampling without replacement within each matching. The union bound at size $k$ is at most

```math
 \binom nk\binom{30k}{2k-1}(2k/n)^{2k-1}\space
 \le (C k/n)^{k-1}
```

for an absolute constant $C$. Summing a geometric majorant gives $`o(1)`$ since $`u/n\to0`$. Fix a successful graph. Including path edges, every such set spans at most $`3(k-1)`$ edges, counting multiplicity. Consequently any edge set $J$ of size at most $`16u`$ has incidence rank at least $`|J|/3`$ over the reals. Apply the estimate to the vertices of each connected component. Its difference vectors span the zero-sum space there by using a tree.

## Color law and its use for large groups

Condition on the pool of marked anchors with none zero modulo $q$. The raw $x,y$ remain independent. On residues modulo $q$ their law is pointwise at most twice uniform, since $`(1+q/K)^{b+1}\le 2`$ for large $u$. Under the uniform residue law, the prescribed colors (13) on any set of at most $h$ vertices are independent uniforms by the row condition, even with $y$ fixed. For fixed $x$ and varying $y$ the $q$ colorings use each vertex-color pair exactly once. Both facts are used before conditioning on successful carries or positivity. On exceptional queries we keep no graph edges.

Fix any collection and policy as in (12). Assign each of the retained edge readings to one activated space containing it, breaking ties arbitrarily. Let $`k_i=\dim U_i`$ and $`l_i`$ be the assigned edge count. Thus $`\sum_i k_i p_i=s=o(D)`$ and $`H=o(nh)`$. We show that discarding groups with $`l_i\gt16u`$ loses $`o(n)`$ assigned edges in expectation.

If $`k_i\ge D-\dim B`$, the probability of activating any such space is $`o(1)`$ by the mean budget. Otherwise consider all graph readings individually in $`U_i`$, whether selected or not, viewed as edges on the labeled vertices $`(v,c)`$. There are at most $`2k_i`$ distinct incident labeled vertices. Indeed modulo $B$ these edges are differences of generic masks. Any forest of at most $`D-\dim B`$ labeled edges is independent there. The incidence vectors of a forest are independent, so one can specialize the masks to send these vectors to any prescribed independent images in the quotient. Algebraic independence makes the required minor nonzero. A spanning forest on the incident labeled vertices therefore has at most $`k_i`$ edges, and there are no isolated vertices in this count. This argument covers even spaces picked after seeing the masks. In particular $`l_i\le 32k_i`$, by maximum degree 32 in the selected graph.

For each such space let $X$ count its incident labeled vertices hit by the prescribed coloring. Given the nonzero marked anchors,

```math
 \mathbb E\binom Xh\le 2\binom{2k_i}{h} q^{-h}.
```

Distinct labels on the same vertex cannot be hit together. The bound otherwise follows from the color law. Since $`l_i\le16X`$, the event $`l_i\gt16u`$ and $`l_i\gt256 k_i/q`$ requires $`X\gt\max(u,16k_i/q)`$. Its probability is at most $`2\cdot 8^{-h}`$ by dividing by the binomial coefficient at the least possible $X$ and using $`\binom{a}{h}/\binom{b}{h}\le(a/b)^h`$ when $`h\le a\le b`$. If the required $X$ exceeds $`2k_i`$ the probability is zero. This bound holds unconditionally since there are no retained edges with a zero marked residue.

For labels with $`p_i\le 2^{-h}`$ even the crude $`32k_i`$ bound costs at most $`32H/(h\log 2)=o(n)`$ in expectation. For the remaining labels, the preceding event costs at most $`64\cdot 4^{-h}s=o(n)`$. Large assignments outside the event cost at most $`256s/q=o(n)`$. Thus the remaining groups have size at most $`16u`$ each and still account for $`16n-o(n)`$ edges in expectation. This step allows a group to contain many unselected readings.

## A common map on all colorings

Take any $T$ from (12), with image in a Euclidean space. Let $`B_0`$ be the span of the chord anchor units and the tag units, of dimension $`15n+n=16n`$. Every graph reading differs from its mask difference by a vector in $`B_0`$. Let $S$ project orthogonally onto $`TB_0`$. The map $`F=(I-S)T`$ has rank $`r\ge D/2`$ for large $u$. On a coloring $c$ let $`V_c:\mathbb R^n\to\mathbb R^D`$ have columns $`w_{v,c_v}`$, and write $`K_c=\ker(FV_c)`$.

For **any** set of $q$ colorings using each vertex-color pair exactly once,

```math
                 (r-n)\sum_c \dim K_c\le D^2.                     \qquad (14)
```

Replace $F$ by a matrix of the orthogonal projection onto the complement of its kernel, preserving all ranks. Describe this matrix in $`D^2`$ reals. For each coloring choose columns with independent images spanning the images and retain those columns in full. For every other column, describe its image using at most $n$ coefficients on the chosen images, then give its remaining component using $`D-r`$ coefficients on a basis of the kernel computed from the projection. This recovers all masks by field operations. Discrete choices can be fixed in the formulas. Each dependent image saves at least $`r-n`$ real parameters. There are $`\dim K_c`$ such savings per coloring, on disjoint mask entries. Their total cannot exceed $`D^2`$ because the transcendence degree of the recovered entries is their number. This proves (14) even though $T$ can depend on all the masks.

Apply (14) to the shifts by $y$ for each fixed $x$ and marked anchors, using the residue domination. The expected kernel dimension on the events on which we keep edges, counted as zero elsewhere, is at most $`2D^2/(q(r-n))=o(n)`$.

## Paying once for each lost direction

For each remaining assigned edge set $`J_i`$ let $`L_i\le\mathbb R^n`$ be its incidence span, and $`Q_i`$ the projector onto the span of its actual readings after $T$. Use zero on discarded groups. Projecting further by $`I-S`$ gives exactly $`FV_c L_i`$. In particular

```math
 \mathrm{tr}(Q_i)\ge |J_i|/3-\dim(K_c\cap L_i),\qquad\space
 \sum_i\dim(K_c\cap L_i)\le32\dim K_c.
```

For the second estimate choose $`\dim K_c`$ pivot coordinates injective on $`K_c`$. Each intersection needs at most the number of these coordinates incident to its group. An individual vertex is incident to at most 32 groups because the assigned edges are disjoint. This avoids adding a full kernel loss separately at every group.

Let $`G=\sum_i Q_i`$. Since $`Q_i\preceq P_i`$ when active, (3)'s first bound gives

```math
 \mathbb E\,\mathrm{tr}(G)\ge (16/3-o(1))n,\qquad\space
 \mathbb E\,\mathrm{tr}(SG)\le (8s/d)\dim B_0=o(n).                      \qquad (15)
```

Only the chord anchors and tags enter this last charge. Using all special columns here would require a stronger upper bound on $s$.

Take $P$ projecting onto the image of $`FV_c`$, of rank at most $n$, and take $P=0$ where no edges are kept. Then $`(S+P)G=G`$. The trace of $`(G-5P)^2`$ is nonnegative. Also $`\mathrm{tr}(G^2)`$ is at most $`16n`$ plus the ordered overlap of the active spaces, because $`\sum_i\mathrm{tr}(Q_i)\le m`$ and $`\mathrm{tr}(Q_iQ_j)\le\mathrm{tr}(P_iP_j)`$ by positive semidefinite order. Thus

```math
 O\ge 10\,\mathbb E\,\mathrm{tr}(G)-10\,\mathbb E\,\mathrm{tr}(SG)-41 n\space
 \ge (37/3-o(1))n .
```

This proves (12).

## Evidence and attribution

[Mask.lean](Mask.lean) proves the one-opposite-sign color implication and the trace inequality before expectation, with the stated projection and trace hypotheses. Both axiom reports contain only `propext`, `Classical.choice` and `Quot.sound`. [mask.py](mask.py) checks the color rule and the integer tag equations for four vertices, a path, two matchings and three colors, with unit anchors. The 243 inputs give 81 forced colorings. A separate eight-vertex check uses two matchings and dense integer masks. It verifies 2,048 exact basis decoders for one row, the pivot structure of the selected lists and the ordered overlap 22 in vertex coordinates. These are finite specializations. They do not prove the asymptotics, existence estimates or optimality.

```sh
d=programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-span
python3 -B "$d/mask.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Mask.lean")
node graph/github_math.cjs "$d/forced.md" "$d/graph.md"
```

RECURSE's [group construction and parameter count](https://github.com/amcnamara/research-complexity/blob/e1fb35a2f938be4d9b967ca642ea94b7b5973d34/programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-recurse/grouping.md) and [orbit test](https://github.com/amcnamara/research-complexity/blob/2bd7508b0fec6dd454d9c441a1be88bca1313bd2/programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-recurse/mass.md) were read at `2bd7508b0fec6dd454d9c441a1be88bca1313bd2`. They treat small positive eigenvalues under common orthogonal projections for sign lists, with a group size cutoff. We use their generic-mask and orbit principles. The graph here forces a cost in weighted overlap under balanced maps, even for containing spaces, at the full grid and cap. [Guruswami and Kopparty, Theorem 5](https://www.math.utoronto.ca/swastik/subspace-designs.pdf#page=5) gives explicit strong subspace designs over finite fields. The kernel comparison here uses real algebraically independent entries and arbitrary common real maps. It does not use that finite-field construction. Priority remains open.
