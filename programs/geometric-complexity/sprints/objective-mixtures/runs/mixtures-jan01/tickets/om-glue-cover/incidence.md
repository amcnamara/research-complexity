# One face with simultaneous bounds for all later identifications

GLUE · [slack](../../../../../../OBLIGATIONS.md) · author proof. Use the actual triple laws, all physical representatives, resource convention and one-way transfer in [contacts](contacts.md). Write $`n=\lfloor N/2\rfloor`$ in this note only. Suppose $R$ has a lift with $`a\ge1`$ inequalities and $`H(R)\le h=O(N^2\log N)`$. Define

```math
 \begin{aligned}
 d(m)&=1+\binom m2,\qquad u=\min\{j\ge3:4\binom j3\gt h\},\\[0pt]
 L&=\lceil 2u\ln(4n^3)\rceil,\qquad D=2nL+1,\qquad
 \delta=D/n=O((1+h)^{1/3}\log N)=o(N).
 \end{aligned}
```

Use large enough $N$ throughout. A tight triple is permanently nonmonochromatic on the currently labeled words.

## Statement

There is a labeling by both signs of $`m\ge5n/8`$ bits, a whole exposed face $G$ of $R$ winning at a positive law on its tight triples, and a fixed subset $J$ of at least half those bits. Every tight reading is constant on $G$. We have $`d(m)-D\le\dim G\le d(m)`$.

Identify variables within $J$, allowing sign changes. A group of size $s$ costs $`s-1`$ identifications. Let $`t\ge1`$ be the total and leave every other variable untouched. On $G$ maximize successively **any finite list** of laws that are tight after these identifications, keeping the entire maximizing face each time. Call the final face $Y$. Write $`I(Y)`$ for the inequalities tight on the whole preimage of $Y$ in the original lift and $`v(Y)`$ for its number of projected vertices, meaning vertices of $Y$ in $R$. Then

```math
 \begin{aligned}
 \dim G-\dim Y &\le d(m)-d(m-t)+8t\delta,\\[0pt]
 |I(Y)\setminus I(G)|+\log_2\frac{v(G)}{v(Y)}
              &\le 25ta/n .                                        \qquad (1)
 \end{aligned}
```

The quantifier includes subsequent refinements by laws with arbitrary tight parts, zeros and mixtures of representatives, provided they become tight on the indicated words. Each list is tested from the **same** $G$. When the list ends with a generic positive law on the new tight triples, the dimension loss is also at least $`d(m)-d(m-t)-17t\delta`$.

For three disjoint nonempty sets $`A,B,C\subset J`$ choose a literal per variable. Let $`k=|A|+|B|+|C|`$. On $G$ maximize in any succession laws supported on the old tight triples and patterns using one of the chosen literals from each set, up to simultaneous reversal. At any ending face $X$,

```math
      \dim G-\dim X
          \le 1+|A||B|+|A||C|+|B||C|+75k\delta .                    \qquad (2)
```

In particular **every individual signed pattern** on $J$ has an entire winning face of codimension at most $`4+75\delta=o(N)`$ in $G$, spending at most $`25a/n`$ in the second line of (1). This applies even though no point anywhere on $G$ wins more than $h$ patterns. Indeed an arbitrarily small move from the original tight law realizes each such contact at any of its maximizing points. There are $`4\binom{|J|}3`$ patterns, so these faces must have at least $`4\binom{|J|}3/h`$ different members when $h$ is positive. Equal faces count only once in that last requirement.

## Why the dimension bound survives on every branch

Start with $n$ opposite pairs and assign any spare label to an existing literal. Use the whole face of a generic positive law on the tight triples, as in [the contact criterion](contacts.md#a-criterion-using-the-whole-polytope). At any stage allow signed identifications followed by any list as in (1) and then a generic positive law on the new tight triples. A small positive mixture of the preceding exposing law with the next law exposes exactly the desired subface, by the finitely many strict gaps outside the preceding face. Earlier laws remain tight after identification. Ending with a generic law makes the final exposing law positive on all new tight triples. Choose the last law avoiding ties on vertices with different new tight readings within the preceding face. This gives the stated constancy. Work down to $`m\ge n/4`$ only.

For a resulting face with $m$ bits the space of its point differences embeds in a space of dimension $`d(m)`$. In the notation of [opposite copies](../om-dense-triples/walls.md#2-opposite-copies-and-a-necessary-matrix-equality), the coordinates are the common entry $g$ on opposite pairs and the shifted entry $`E_{ij}+g/2`$ between positive representatives of different bits. Changing one sign negates that shifted entry. Same-sign copies within a bit have entry $`-2g`$ by adding an opposite. These formulas also give all arrays vanishing on the tight triples, with arbitrary independent values of the stated coordinates.

The lower estimate on dimension uses the single-space argument of [DENSE](../om-dense-triples/spaces.md#a-simultaneous-choice) at `3f3376a4f86bde944fa91a25a657cf7ba607685d`. Here is the substitution, so no joint width hypothesis is needed. Take the projection of the face differences on one positive label per bit. If its codimension in the $`\binom m2`$ edge entries is at least $`2mL+1`$, there is a signed identification of those $m$ labels with $u$ bits of both signs for which every such array vanishing on the new tight triples is zero.

For clarity, keep the annihilator equations with zero coefficient sum, losing at most one. Put them in echelon form by last pair $`(i,j)`$, $`i\gt j`$, lexicographically. There are $L$ rows $i$ each with at least $L$ pivots, since otherwise fewer than $`2mL`$ occur. Assign the $m$ labels independent uniform signed basis vectors $`Z_i`$ in $u$ dimensions. A surviving array shifted by half its common opposite entry has the form $`Z_i^\top S Z_j`$ with symmetric $S$ and diagonal fixed by that opposite entry. The retained equations are unchanged by the shift. At row $i$ they read
$`Z_i^\top S (Z_j+\sum_{l\lt j}c_{jl}Z_l)+A_j(S)=0`$, where $`A_j`$ uses earlier labels. The $L$ parenthesized vectors fail to span with probability at most $`u\exp(-L/(2u))`$. At codimension $s$ each next vector increases rank with probability at least $`s/(2u)`$, by subtracting the two sign choices. When they span, the expected rank imposed on a remaining space of forms of dimension $f$ is at least $`f/(2u)`$. Subtracting equations for opposite choices of $`Z_i`$ recovers one row of each form and the rows together determine the form. Set the dimension to zero on any earlier span failure to avoid conditioning on future events. After $L$ selected rows, a union bound for failures and the expected remaining dimension give at most $`(mu+u^2)\exp(-L/(2u))`$. Missing a sign costs at most $`2u\exp(-m/(2u))`$. Their sum is below one for large $N$.

Expose inside the current face by a generic law on those newly tight triples of positive labels. Extend the new assignment consistently to all original labels. All winners now agree on every moving triple on the selected labels. Small further moves toward each signed pattern give $`4\binom u3`$ contacts at one of these winners, since all earlier tests are tight. This contradicts the definition of $u$. Thus the codimension on those labels is at most $`2mL`$ and the deficit $`e(G)=d(m)-\dim G`$ on the full face is between zero and $D$. This works separately at **every** reachable completed face.

## Balancing dimension and actual lift costs

For any fixed lift each face has a full nonempty preimage face. Different projected vertices give different preimage faces, each determined by its tight inequalities. Hence $`v(R)\le2^a`$ even for unbounded fibers and free equations. Consider all reachable completed faces and labelings as above. There are only finitely many such pairs. Maximize

```math
   \frac{e(G)}{D}+\frac{|I(G)|+\log_2(v(R)/v(G))}{a}+\frac{8m}{n}.
```

At the root the expression is at least eight. The first two terms together are at most three, giving $`m\ge5n/8`$. At any later completed face $Y$ on $`m-t`$ bits, put $`b=|I(Y)\setminus I(G)|+\log_2(v(G)/v(Y))`$. Inclusion gives $`b\ge0`$. Maximality gives

```math
        \frac{e(Y)-e(G)}D+\frac ba\le\frac{8t}n .                    \qquad (3)
```

One must allow a **negative** change in deficit. Choose a basis of coordinate functionals on the difference space of $G$ from the scalar and shifted edges above. At most $D$ coordinates are omitted. At least half the bits have omitted-edge degree at most $`4D/m`$, by summing the degrees. Take $J$ of size $`\lceil m/2\rceil`$ among these. A merger inside $J$ changes the labels in a set $S$ of at most $`2t`$ bits, and $`m-t\ge n/4`$.

In the full $`d(m)`$ coordinates the new tight equations have rank $`r=d(m)-d(m-t)`$, by the same parameterization after merging. They use only the scalar and edges meeting $S$. Indeed old bit pairs outside $S$ have completely unrestricted shifted entries after merging. In this coordinate list at most $`p\le1+8tD/m\le17t\delta`$ are omitted from the chosen basis. The space of new equations intersects the span of retained coordinates on this list in dimension at least $`r-p`$. Those forms remain independent on the differences of $G$ and vanish on differences of $Y$. Thus

```math
 r-p\le\dim G-\dim Y=r+e(Y)-e(G).
```

Putting this into (3) gives both bounds in (1) and the completed-face lower estimate. For a list stopping earlier, append a generic completion. Inclusion can only increase each charge and dimension loss, giving the two upper bounds for the earlier face as well. This proof counts the original physical inequalities once along a chain. It never adds overlapping charges across different branches.

## Three different completions of the same face

Write $`W(X)`$ for the annihilator of the differences of $X$ on the difference space of $G$. Its dimension is $`\dim G-\dim X`$. For each completion supported on $S$ let $`E_S`$ be the span of the retained basis coordinates consisting of the scalar, if retained, and edges meeting $S$. The previous argument shows

```math
            \dim W(Y)-\dim(W(Y)\cap E_S)\le25t\delta.
```

This bounds the same difference for $`W(X)\subseteq W(Y)`$ whenever $X$ precedes $Y$, by projection modulo $`E_S`$.

Identify all chosen literals in $A$ with one bit and those in $B$ with its opposite. All laws in (2) become tight by that single grouping. Repeat this as two **alternative** completions for $`A,C`$ and $`B,C`$, using the same earlier $X$ each time. Thus for each of $`S=A\cup B,A\cup C,B\cup C`$ the dimension lost intersecting $`W(X)`$ with $`E_S`$ is at most $`25(|S|-1)\delta`$. Adding the three losses is valid by the same quotient argument. The intersection of the three coordinate spaces uses only the scalar and edges joining two distinct parts, because all were defined in a common independent basis. This proves (2). For a single triangle each of the three costs uses $`t=1`$, giving the sharper single-pattern constant.

For comparison the span of the full coherent triangle list in the unrestricted coordinates has dimension $`|A||B|+|A||C|+|B||C|-k+1`$. The scalar column is a multiple of the sum of any whole bank of cross-edge columns after undoing the fixed signs. Functions depending on two of the three indices span exactly the constant, the three one-index terms and the three two-index terms in the tensor basis obtained from one constant and a complementary basis per index. Counting gives the formula. The upper estimate for a full list therefore loses only order $`k\delta`$ relative to this scale. No full-list rank is assumed for sparse sublists.

## A control separating pairs from larger groups

Take $`N=2m`$ and the signed permutahedron on $`p=\binom m2`$ entries $`u_{ij}`$, the convex hull of arbitrary sign changes of permutations of $`1,\ldots,p`$. Assign within-pair entries zero and physical cross entries $`\sigma_i\sigma_j u_{ij}`$. Its lift costs $`O(p\log p)`$ by [Goemans, Theorem 3](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=4) and the [AKS comparator bound](https://doi.org/10.1007/BF02579338). Use $`-y\le u\le y`$ for an ordinary permutahedron point $y$. This gives exactly the signed body by convexity of the boxes under interpolation. We use only the actual triple laws on these labels. The original paired tight triples tie everywhere.

After grouping the bits with prescribed signs, take a generic positive average of all newly tight triples. Absorb the prescribed signs in the coordinates. A pair internal to one group has its own coefficient, while coefficients across two groups of sizes $`s,t`$ obey one relation, that their sum is zero. More precisely these are all linear identities on the coefficients. The annihilator consists exactly of arrays constant across each such pair of groups and zero within each group, by the opposite-copy calculation with original opposite entry zero. Hence the only forced zero coefficients are the $`1\times1`$ cross blocks. The only forced absolute ties between nonzero coefficients are the $`1\times2`$ cross blocks and their transposes. All other linear comparisons are strict generically, as every nonidentity fails on some tight atom.

In a winning permutation the largest magnitudes are assigned to the largest absolute coefficients, by exchanging two entries. Nonzero signs are prescribed. Each absolute tie of size two contributes one dimension and each zero position one dimension by independent sign changes. Thus for $t$ disjoint pair mergers the entire winning face has dimension

```math
          \binom{m-2t}2+t(m-2t)=\binom{m-t}2-\binom t2 .
```

One pair loses exactly the compulsory dimension. Merging three original bits into one instead gives dimension $`\binom{m-3}2`$, losing $`m-3`$ more than compulsory. When $`3\mid m`$ and $`m\ge9`$, grouping everything in threes gives a unique winner, so $`H(R)\ge4\binom{m/3}3`$ by small positive perturbations. This defeats the inference from correct single-pair dimension to persistence on general groupings. The control concerns dimension and contacts only.

## Evidence and gap

[incidence.py](incidence.py) compares exact integer reading signatures on all tight triples for five through nine bits. It checks the indicated disjoint group sizes with every relative orientation, one triple group with every relative orientation and the full triple grouping when divisible. It also checks the three coordinate intersections and the ranks for all three positive bank sizes fitting these sizes. There were 121 partition tests and 205 bank tests. [Incidence.lean](Incidence.lean) proves quotient monotonicity and the three intersections for finite-dimensional subspaces, the dimension bookkeeping and the signed budget inequalities. Lean 4.19 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. Reproduce as for [contacts](contacts.md#evidence-and-scope) using these two filenames. Reachability, the random restriction, coordinate parameterization, pivot choice, interpretation of the charges and the example are hand arguments. The comparator size estimate is external.

[The earlier space bound](../om-dense-triples/spaces.md) applies separately at individual faces. The new point is a simultaneous **incremental** bound with one face and one set of labels, including all later laws and exact incidences of full preimages. The dimension error for one identification is $`O(\delta)`$ in place of order $`N\delta`$. The [matching calculation](contacts.md#all-contacts-at-the-matching-face) already supplies the cubic obstruction on that particular projection.

The gap is between (1)–(2) and a common point of more than $`O(N^2\log N)`$ of the actual pattern faces. Neither high dimension nor many surviving vertices by itself guarantees such incidence. Charges on different branches may reuse the same indices, and a small lift can have very many projected faces. No conclusion on the unrestricted lower bound follows yet.

For the control, Goemans's primary text (Theorem 3 and the paragraph immediately after) states the exact comparator count and the size consequence. The AKS paper is indexed in Combinatorica 3 (1983), pages 1–19. In the partial snapshots listed in [contacts](contacts.md#evidence-and-scope), the published identifiers `10.1007/s10107-014-0757-1` and `10.1007/BF02579338` returned respectively 35 and 5 S2AG citing records, no S2AG references and 2 and 0 linked Crossref references. No corresponding Goemans preprint identifier was found by the title check. A broader full-text query hit a temporary storage limit. The primary text and targeted metadata checks succeeded. Priority remains open.
