# Checking the direct correlation face and the converse

**Confirmed for the statement assigned to check-transfer.** In the mixed hull, $`n(n-3)`$ visible third products suffice at the stated rounded size. One bounded integer direction and one selector work simultaneously for every secondary score. Even with arbitrary real affine maps and arbitrary fibers, the stated finite inequality holds. For polynomially many labels it requires at least $`n-O(\log^2 n)`$ visible thirds.

I checked `face-transfer` at `ba12fc3c5e637c344a42e707c530ef53d5877021`. All 16 files matched the default pin. The relevant arguments are the [links and inverse](https://github.com/amcnamara/research-complexity/blob/ba12fc3c5e637c344a42e707c530ef53d5877021/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-transfer/paths.md#L14-L28), [cost and ties](https://github.com/amcnamara/research-complexity/blob/ba12fc3c5e637c344a42e707c530ef53d5877021/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-transfer/paths.md#L51-L55), [matching comparison](https://github.com/amcnamara/research-complexity/blob/ba12fc3c5e637c344a42e707c530ef53d5877021/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-transfer/boundary.md#L16-L50) and [column families](https://github.com/amcnamara/research-complexity/blob/ba12fc3c5e637c344a42e707c530ef53d5877021/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-transfer/count.md#L1-L40). The verdict concerns these two exact projection statements only.

**Independence.** Before this assignment I had reviewed the opening boundary, host, price and depth questions. I knew the signed matching and equality constructions. During the depth review I saw the parent file list, path headings, the end of the counting note, `Buckets.lean` and discussion of the mixed projection. This included the shattering strategy. I froze that exposure and the adverse tests before inspecting the pin for this review. I tested branching trees, a different normal, surplus products and ties. For the converse I removed the alternative singleton edges, then tested whether one choice of column matching still works across all scores.

## A face with every displayed coordinate determined

A generator has $m$ bits, a partial matching on $`s=9m/2`$ rows, and one freely repeatable exit label per uncovered row. The $`3m`$ port rows are distinct. In addition to bits, pair indicators and exit flags, $`P_T`$ displays the own-bit times own-exit products at the first two ports and at the third exactly for labels in $T$. Write $`C_n`$ for the hull of binary singles and their unordered distinct pair products.

Take $`n\ge4`$, $`k=n-3`$, $`r=nk`$ and $`m=4\lceil r/4\rceil`$. Choose any $r$ labels in $T$ and give each target index a group of $k$ labels. On each group take a tree of maximum degree three, for instance the binary heap in label order. Give each tree edge its own port at each endpoint and link those two rows. This leaves

```math
3k-2(k-1)=n-1
```

ports per group. Pair the remaining ports across groups, one link per unordered group pair. This also works at $n=4$ with one label and no tree edge per group.

Allow only the linked pair and each endpoint's own exit on linked rows. On each other row allow just one predetermined exit. Bind both endpoints of tree links and just one endpoint, the source, of each cross link. Denote the bound ports by $B$ and the unused labels by $I$. At port $v$ of label $`i(v)`$, let $`y_v`$ be the own-exit flag and $`z_v`$ its displayed product. Maximize

```math
u=-\sum_{\text{forbidden choices }c} p_c
  -\sum_{v\in B}(x_{i(v)}+y_v-2z_v)
  -\sum_{i\in I}x_i .
```

Here $`p_c`$ is one pair or exit indicator. Count a forbidden pair once. The middle summands are disagreement indicators. A bit occurs in at most three of them, a bound exit is allowed, and the pins are disjoint from the bound labels. The coefficients lie in $`[-3,2]`$. The pinned normal instead rewards allowed pairs twice and allowed exits once. Its deficit from $s$ counts each forbidden pair twice and has precisely the same zeros.

At zero loss, both flags on each link equal one minus its pair indicator. Tree links force a common bit $`b_i`$ throughout group $i$. On a cross link from group $i$ to group $j$ the source fixes both flags to $`b_i`$. The unbound endpoint displays $`b_i b_j`$, including when just the reader bit is one. Conversely every target word determines all bits, all flags and all pairs in this way and attains zero. There are no other choices.

Select one copy per group and the unbound product on each cross link. Each displayed coordinate on these generators is a constant, a selected single, its complement or a selected pair product. In particular unused third products have pinned bit zero even if their flag is one. These formulas define an affine inverse. Both compositions agree with the identities on generators and hence on both hulls. Thus every maximizing point and every tie correspond. On the full hull one can implement the secondary test $w$ with $`(1+\lVert w\rVert_1)u+\pi^\top w`$ for selector $`\pi`$. The primary loss on any excluded generator is at least one and the secondary range is at most $`\lVert w\rVert_1`$. Only the primary normal has the uniform magnitude bound.

The port array can be processed in label order. The dense normal has $`3m+\binom{s}{2}+sm+|T|=O(n^4)`$ entries of bounded bit length. The selector has $`n+\binom{n}{2}`$ indices of $`O(\log m)`$ bits. Printing and the inverse construction are polynomial even for arbitrary port permutations.

## Why arbitrary fibers still cost third products

Allow any positive multiple $m$ of four and put $`t=|T|`$, $`h=m-t`$. Suppose a face $F$ maps affinely onto $`C_n`$. For each target support $`X\subseteq[n]`$ choose one generator in $F$ mapping to that vertex. Such a generator exists by extremality in a finite hull. Make the choice before seeing any test row. Partition the columns by the values $`\sigma`$ of their $T$ bits. Work in one nonempty family on the entire slice $`P_\sigma`$ fixing those bits. All products involving fixed bits reduce to linear terms. The $h$ free bits each have two products.

For every $`A\subseteq[n]`$ use the target score on singles and pairs

```math
q_A(d)=\sum_{i\in A}d_i-2\sum_{\{i,j\}\subseteq A}d_{ij},
\qquad 1-q_A(d(X))=(|A\cap X|-1)^2 .
```

Extend its affine pullback from $F$ to the ambient space. Subtract a large positive multiple of the exposing deficit of $F$ to obtain $`w_A`$. Off $F$ each generator has positive deficit, so a finite multiplier makes the value strictly below one on every such generator. On $F$ nothing changes. This includes $F$ equal to the whole hull. The residual $`\rho_A=1-\max_{P_\sigma}w_A`$ is nonnegative. A strict row for the family can have positive residual, and the empty row always does. The multiplier and the residual are allowed to depend on the row.

### A fixed matching for each column

In one layer put in the $s$ rows, a private dummy per row and a shared dummy per free bit. Keep all row pairs. Give each exit a labeled edge to its private dummy with one change. Redirect the two designated own exits of each free bit to its shared dummy. Add a joint edge between these two port rows decoded as both exits. This edge and the original row pair remain distinct.

A matching covering the real rows now encodes precisely one row configuration and conversely. A single designated exit must use the shared dummy. Both cannot use it, so two designated exits must use the joint edge. The disjoint port rows make these choices simultaneous. Copy the entire layer at weight zero and add a zero edge between each dummy and its twin. Copying the chosen matching and joining unused twins gives one fixed perfect extension $`M_X`$. Every perfect matching restricts to a legal first layer, even if its second layer differs. The number of labeled edges is

```math
e=2\left(\binom{s}{2}+sm+h\right)+s+h
\le E=2\left(\binom{s}{2}+sm+3m\right)+s+m .
```

For one free bit write $`g(u,v)=c+au+bv`$ for its signed gain with the two flags $`u,v`$ fixed, and $`f_{uv}=\max(0,g(u,v))`$. Include $`f_{00}`$ in the constant. Keep raw pair and ordinary exit weights. Add $`f_{10}-f_{00}`$ or $`f_{01}-f_{00}`$ to the respective singleton exit. The joint edge gets the sum of both raw exit weights plus $`f_{11}-f_{00}`$. Thus the matching score with constants gives the optimum over free bits at the encoded rows. The exact loss of an actual bit $x$ is $`f_{uv}-xg(u,v)`$, also at ties.

The pin retains private alternatives with adjustment $`\min(0,\delta)`$ for $`\delta=f_{11}-f_{10}-f_{01}+f_{00}`$. A singleton cannot gain. Separate edges for two flags pay at least one such adjustment, which is at most $`\delta`$. The canonical choices therefore remain optimal in every fiber in the pin as well. For $`g=u-v`$ an unadjusted private alternative would allow overpayment by one on two exits.

### From real scores to rectangles

By [Edmonds, Theorem P](https://www.math.u-szeged.hu/~hajnal/courses/MSc_Optimalizalas/Edmonds.pdf#page=2), the degree-one face has edge nonnegativity and odd cuts of capacity at least one. Parallel labels cause no extra inequalities. Sum parallel coordinates and split each selected edge in a convex decomposition in the prescribed proportions. The perfect matching linear program is nonempty and bounded. Strong duality gives nonnegative multipliers $`\lambda_{A,l}`$ and $`\mu_{A,C}`$ on edge and odd cut inequalities, respectively. Degree equations have zero deficit. Writing $C$ for the set of crossing labels, we obtain on each chosen column

```math
\begin{aligned}
(|A\cap X|-1)^2
={}&\rho_A+\sum_{l\in M_X}\lambda_{A,l}
+\sum_C\mu_{A,C}(|C\cap M_X|-1)\\[0pt]
&+\sum_{i=1}^{h}\left(\max(0,g_{A,i}(u_i,v_i))-x_i g_{A,i}(u_i,v_i)\right).
\end{aligned}
```

Here $`(u_i,v_i,x_i)`$ depends on $X$ alone. The two middle terms are the loss of the chosen perfect matching from its maximum. Coalesce equal crossing sets and extend cut prices by zero. Every priced cut meets a perfect matching, so truncated natural subtraction gives the same deficit. This is the numerical premise used in [Slacks.lean](Slacks.lean).

Each term is nonnegative. Cover positive entries as follows.

| Index | Row condition | Column condition |
| --- | --- | --- |
| One constant | Positive residual | Any column |
| One edge label | Positive edge price | Matching contains the edge |
| Two distinct labels, unordered | Some positive-price cut contains both | Matching contains both |
| Free bit and one of eight triples | Positive bit loss at that triple | Specified triple occurs |

For a cut the slack is positive exactly when at least two matching edges cross. The cut can vary with the row, and the column predicate stays fixed. This is the two-edge test in [Yannakakis, after Corollary 4](https://www.tcs.tifr.res.in/~prahladh/teaching/2011-12/comm/papers/Yannakakis1991.pdf#page=19). Thus the family has a cover of its entire positive support with

```math
1+e+\binom e2+8h \le K=1+E+\binom E2+8m
```

rectangles. Empty families require no rectangles.

### Restrict before counting

If a family shatters a set $S$ of size $j$, take rows contained in $S$ and one representative per trace on $S$. This gives all pairs of subsets of $S$ with positive entries exactly away from singleton intersection. Of these, $`3^j`$ pairs are disjoint. Each valid rectangle contains at most $`2^j`$ disjoint pairs by the [proof of Kaibel and Weltge, Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3). Hence $`3^j\le K2^j`$. [Sauer, Theorem 1](https://www.sciencedirect.com/science/article/pii/0097316572900192) bounds each family's size by the binomial sum through the largest admissible $j$. Summing over at most $`2^t`$ families gives

```math
2^n\le 2^t\sum_{\substack{0\le j\le n\\3^j\le K2^j}}\binom nj .
```

Since $`K=O(m^4)`$, polynomial $m$ makes the largest admissible $j$ at most $`O(\log n)`$. Encode a subset by listing its elements in order and padding with zeros to this length. The sum is at most $`(n+1)^j`$ for that $j$, proving $`t\ge n-O(\log^2 n)`$. Restricting inside each family is essential to this deduction. A single count on the whole support would only give $`3^n\le 2^t K2^n`$.

## What was checked

I replayed the pinned `paths.py`, `controls.py`, `Ports.lean` and `Buckets.lean`. The path code checks counts through 100, recovers the inverse from inputs of weights zero through two and checks all 1,022 inputs through nine. It uses the first $r$ active labels. The signed comparison checks 300 scores on 43 row configurations and four bit assignments. The pinned Lean proofs cover local integer comparisons, the linked Boolean identity and counting from a cover hypothesis.

* [trees.py](trees.py) checks both normals, the selector and every inverse coordinate on 2,224 words in 12 layouts for $`4\le n\le9`$, with shuffled rows and every possible number of surplus third products. It counts all zero-loss permitted choices at $`n=4,5`$ by fixing bits and multiplying the link counts. At $n=4$ it also scores all 1,024 permitted records directly. The test $`2d_{12}-d_1-d_2`$ retains 1,112 maximizers over all layouts. Forbidden choices are excluded by the signed penalty proof.
* [audit.py](audit.py) tests the two-row component with four exit labels, 17 canonical lifts, 103 perfect matchings and all 256 odd cuts up to complements. The exact gap and both directions of the support test pass for 324 scores, 234 with ties. As a separate control, minimize crossings of a three-against-three cut in the complete six-vertex graph. Every edge occurs in an optimum. All six matchings crossing three times escape single-edge tests and are caught by pairs. The script also checks the original integer bound at $n=4096$ and $m=16764928$. The largest admissible $j$ is 179 and the required count is 3041.
* [Certificates.lean](Certificates.lean) proves the four predicates separate into rectangles, counts the exact budget and converts the pinned counting lemma to the displayed binomial sum. [Slacks.lean](Slacks.lean) derives the predicate and the finite inequality (`fromPrices`) from coverage and the real squared-slack identity with nonnegative multipliers. It allows arbitrary signed gains on the four flag patterns. The construction of the face, the matching encoding, existence of dual prices and asymptotics remain human proofs. For all new declarations reported by `#print axioms` the list is `propext`, `Classical.choice` and `Quot.sound`.

Run from the repository root with Lean 4.19.0 and the sibling math workspace at mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. [verify.sh](verify.sh) builds the pinned counting module in a temporary directory with trust zero and warnings fatal.

```sh
d=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-transfer
python3 -B "$d/trees.py"
python3 -B "$d/audit.py"
sh "$d/verify.sh"
```

## Attribution and remaining decision

[Aboulker et al., Observation 5](https://arxiv.org/pdf/1806.00541v2#page=3) use contraction by equality faces for graph correlations. [Fiorini et al., Lemma 8](https://arxiv.org/pdf/1111.0837#page=11) project correlation from a quadratic-size stable-set construction. The mixed model additionally requires a legal row link, one bound endpoint for a read, a bounded normal and an inverse for all row choices. The known matching and rectangle arguments cited above require the fixed column encoding to apply here. [CSLib's correlation formalization](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Communication/Nondeterministic/ExtendedFormulation/Correlation.html) covers the full correlation lower bound. [Sergeev, Theorem 1](https://arxiv.org/pdf/2607.27014v1#page=3) gives an upper bound for the partial unique-disjointness matrix. Our deduction uses the restriction inside each fixed-bit family.

I checked the shared semantic index, [clause copies](../../../../../../../../branches/walsh-zero-face-lifts.md), [face projections](../../../../../../../../branches/single-witness-tangent.md) and the [program control](../../../../../../CONTROL.md). The offline title and citation search covered correlation faces, matching polytopes and unique disjointness in both directions under preprint and journal identifiers where available. Coverage included the November 10, 2026 CS graph (abstracts from 2018 and citing works from 2020), arXiv release 316 with dated updates and July 2026 Crossref-to-arXiv links. Several journal lookups, including Yannakakis and the graph-minor paper, lacked resolved citation records. I checked primary texts separately. Coverage of earlier papers, later versions and corrections is incomplete. Priority remains open.

The `third` obligation still has a gap between nearly linear necessity and quadratic sufficiency. The direct tree count spends two incidences per internal link. A useful next test is whether one affine projection with nonunique fibers can share incidences across target pairs and beat that count. This review gives no size bound for arbitrary pairs of cancelling lifts and covers no approximation, geometric realization or later parent additions.
