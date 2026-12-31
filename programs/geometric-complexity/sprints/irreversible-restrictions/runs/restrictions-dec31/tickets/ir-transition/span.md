# Scalar cost after discarding all intermediate answers

Use the [one-wall construction](crossing.md) and its notation. In the full space of scalar functions of child prices let $S$ be spanned by

* all raw linear forms,
* in every tag block, $`A_i,B_i`$ for $`1\le i\le d`$ and $`C_i`$ for $`0\le i\le d`$,
* $`H_D`$ at each internal tag-tree node $D$, the maximum over all words with tag in that subtree.

This is exactly the span of the raw inputs and all wire derivatives in the cone, **including the wall**, for the one projection in (20)–(22). A leaf of the tag tree has answer $`C_d`$. For one block there are no internal nodes.

**Theorem.** Any exact circuit for the single scalar $`h_n`$ with every maximum reading in $S$ uses at least $N-1$ physical binary maxima. Equality is attained by any of the three pruned derivatives. Arbitrary signed combinations, raw bypasses, shared uses, changing the order of computation and dropping all specified internal outputs are allowed. Membership is a functional condition on the resulting graph, after homogenization. In particular one may replace a maximum by the positive part of the slot difference and a free linear addition. This preserves the condition by induction.

The theorem covers the auxiliary graphs of (19) made from the individual derivatives and the paid hinges producing the requested pooled values. A repair using new functions outside $S$ can escape this theorem. We give a separate [quantitative test](escape.md) for that possibility on one block.

## Prices for the proof

Any set of at most six distinct lifted words is affinely independent. In fact a nonzero signed measure on the binary cube annihilating all monomials through degree $k$ has support at least $`2^{k+1}`$. For $k=0$ this follows by summing the masses. Otherwise choose a coordinate splitting the support. Each slice is a nonzero measure annihilating degree at most $k-1$ on the remaining bits, by testing against the coordinate or its complement times those monomials. Induct and take $k=2$.

We will impose one tie, a three-way tie or two disjoint pair ties, with additional strict inequalities. Whenever feasible, these tests admit a point with no further equalities between distinct word scores except the implied ones. Indeed any further forced equality gives a dependence on at most six words. Finitely many proper subspaces cannot cover a relatively open set. The independent score differences at the tests can also be varied independently by small perturbations.

Any two or three words can tie strictly above all others. For two, complement coordinates so the first word is zero. Force the common coordinates and identify the remaining bits by negative squared differences. For three, group the nonconstant coordinates by which word differs from the other two, complementing as needed so that the odd word has a one. Force constants and identifications as before. If three groups occur, enforce sum one on their representatives by a negative square. If only two occur, exclude the double one by the negative product. Each prescription is quadratic on the cube and constants are irrelevant.

In addition, two words differing in just one bit, together with up to two other distinct words, form an exposed simplex. Delete the distinguishing bit temporarily. There are at most three projected words. Expose those by the preceding argument. For each projected word, prescribe a preference for zero, one, or both values of the missing bit, according to the desired list. An affine function of the projected word can interpolate these signed preferences, since any three distinct binary words are affinely independent even before lifting. Multiply it by the missing bit and add an affine offset, interpolated in the same way, so the preferred values have score zero and the others are negative. Scale the first exposing score sufficiently high. This proves the assertion. Small perturbations can impose any ordering or ties inside that simplex while keeping all remaining words lower.

## Independence

A bend at a generic pair tie is read by comparing the two linear gradients on its sides. At a top tie of words in opposite children of a tag node $D$, exactly $`H_D`$ and its ancestors among the displayed functions have a bend. Descending from the root thus forces all internal coefficients of a combination that is linear to vanish.

In one block let $`\alpha_i,\beta_i,\gamma_i`$ be the coefficients at $`A_i,B_i,C_i`$, respectively, with only $`\gamma_0`$ at index zero. For the largest positive index $j$ still present, tie $a$ and $`s_j`$ above all other scores except possibly $b$. With $b$ higher the bend coefficient is $`\alpha_j`$. With $b$ lower it is $`\alpha_j+\gamma_j`$. Both tests exist by the three-word test and perturbation. Exchanging the anchors gives $`\beta_j`$ as well. Descend to index zero and use a top tie of $`a,b`$ to recover $`\gamma_0`$. This proves all claimed independence modulo raw forms, and makes all coefficients below unambiguous.

## What one hinge can do

At a price where every earlier reading is locally affine, the next reading is locally affine plus at most one positive part of an affine form. If there is a bend through the center the gap vanishes there. Two consequences are useful.

1. On two sufficiently small opposite parallel segments with centers symmetric about the test price, the centered second differences are equal. This follows from $`[x]_+-[-x]_+=x`$. Thus a bend on just one half of a wall, with no bend on the opposite segment crossing the same wall, is impossible.
2. There cannot be two transverse full bends. On a two-dimensional slice with independent gap coordinates, the even part of the directional function, using the sum at opposite directions, would be $`c|x|+e|y|`$ with $`ce\ne0`$. A single hinge gives the absolute value of one linear form. The two axes and both diagonals contradict this, even with signed coefficients.

[Wall.lean](Wall.lean) checks both real tests. We apply them only at points with the stated local affinity. All expressions are on the same child price space.

## Progress forced by one output

Read a proposed circuit in any topological order. Track the following quantities over the maxima already computed. Free linear combinations cannot increase them.

* In each block let $l$ be the greatest positive index ever used with nonzero coefficient in that block, initially zero.
* In each block mark whether a reading has yet had $`\sum_{i=0}^d\gamma_i\ne0`$. This is precisely a bend at a top tie of its two anchors when only the local terms are considered. A block is complete when marked and $l=d$.
* Count each internal tag node as soon as its coefficient occurs nontrivially. Call it present.

We show that each present node has required both children beforehand, and that one physical maximum increases the sum of the indices, marks and present-node counts by at most one. Assume the assertions for the preceding readings. Write $f$ for the next reading.

**Tree dependencies.** Suppose some new internal node occurs. Consider a highest such node $D$. No ancestor was previously present by the inductive requirement, and no ancestor has a coefficient in $f$. If a child is an absent internal node, choose two words from opposite children of that absent node. For an incomplete leaf choose its anchors if unmarked, or $`a,s_{l+1}`$ if marked with $`l\lt d`$. Add a third word from the other child of $D$, and use a generic top triple tie.

Every earlier reading is locally affine. For an absent internal child none of the earlier maxima in the basis can compare the chosen two words. In the unmarked leaf the $`C_i`$ terms all reduce locally to $`\max(a,b)`$ with zero total coefficient in each earlier reading. In the last leaf case all earlier local terms omit $`s_{l+1}`$. Other equalities were excluded. Yet $`H_D`$ gives a bend between the first and third words when the second lies just below, and no such bend when it lies just above. No lower term compares those two words. Taking opposite short segments crossing that tie contradicts test 1. Thus both children were ready before this step. By induction every new internal node is incomparable with every other new one, and none can contain a block changing its local counts now.

**No skipped index.** In a block increasing from $l$ to $`j\gt l+1`$, suppose first that $`\alpha_j`$ or $`\gamma_j`$ is nonzero. Use a triple tie of $`a,s_{l+1},s_j`$, with $b$ just above or just below it and all remaining words strictly lower. This uses the four-word simplex above. Previous local terms see neither new score and are locally affine. There is no active ancestor by the tree dependencies. A bend across $`a=s_j`$ when $`s_{l+1}`$ is lower has coefficient $`\alpha_j`$ or $`\alpha_j+\gamma_j`$, according to the placement of $b$. Choose a nonzero one. With $`s_{l+1}`$ higher the bend vanishes. Segments crossing $`a=s_j`$ can be taken short relative to the separation of $`s_{l+1}`$ on either side, so unrelated pairs do not cross them. This violates test 1. If only $`\beta_j`$ is nonzero, exchange the anchors.

**The first mark costs its own step.** Suppose an unmarked block also raises its index to $j$. At a top triple tie $`a=b=s_j`$, all earlier $`C_i`$ terms there cancel in each reading, since they involve only smaller indices and have zero total. All earlier readings are locally affine. Across $`a=s_j`$ the bend changes by $`\gamma_j`$ as $b$ passes the tie. Test 1 forces $`\gamma_j=0`$. Now a nonzero new mark gives a full bend on $a=b$ and the raised index gives a full bend on at least one of $`a=s_j`$ or $`b=s_j`$. These are distinct lines on the two-dimensional slice. A single hinge is impossible, since its only possible nonlinearity lies on one line. This reasoning also allows both new prefix coefficients to be nonzero.

## Two changes in different places cannot share a step

It remains to exclude two incomparable increases. We specify one pair for each so that the two ties can be imposed simultaneously. At the resulting price the earlier readings are locally affine and $f$ has two transverse full bends, contrary to test 2. A local tie need only be high within its relevant prefix.

* For an index increase to $j$, use $`a=s_j`$ with every earlier nonanchor lower. Put $b$ strictly above or below to obtain a nonzero coefficient $`\alpha_j`$ or $`\alpha_j+\gamma_j`$. If both vanish, use $`b=s_j`$ instead and the nonzero $`\beta_j`$. Earlier readings omit $`s_j`$.
* For a new mark, tie both anchors above every nonanchor in the block. Earlier $`C_i`$ terms cancel there, and the new bend is the nonzero sum of coefficients.
* For a new internal node, tie two words with empty payload (all payload bits zero), one in each child, that differ only on the splitting tag bit. Require them to beat the other words of that node. The bend is the coefficient of the node. All earlier tree nodes separate the pair or are disjoint.

Here are explicit feasibility checks for all three pairings of locations.

**Two local tests.** In the two distinct tags, arbitrary different payload singleton fields are available simultaneously by using interactions with one tag bit on which the tags differ. Use a common interaction of $+2$ between the first payload bit and each tail bit, and zero other within-payload interactions. In a mark test use first-bit field zero and large negative tail fields. In an index test set the first-bit field to $+1$ or $-1$ for the desired strict anchor order. On the required nonempty tail, adjust one field to make the designated word tie the chosen anchor. All earlier different tails contain a bit outside this tail by the decreasing-size order. Give those outside bits sufficiently negative fields. The only possible earlier word with the very same tail has bit zero when the designated bit is one. It is strictly lower since the first-bit advantage there is at least $-1+2=1$. Later words impose no condition.

**One local and one internal test.** A tag bit fixed throughout the new internal node differs on the outside local tag. As above, choose the local fields and independently give all payload bits in the node sufficiently negative fields to favor the empty payload, even with the common quadratic. Tag singleton prices select the two neighboring tags within the node by forcing all nonsplitting bits and leaving the splitting bit free. These prices shift the entire other block by a constant.

**Two internal tests.** The four designated words include a neighboring pair. Expose their simplex, then separate the two tied pairs in height by a small perturbation. They remain top within their respective disjoint nodes.

In each case perturb generically within the two equalities to remove all other ties. Earlier active ancestors are excluded by the dependencies already proved. No term in $f$ can couple the selected pairs through a higher node, since such a node would require the new progress earlier. Thus both full bends are visible in $f$ at the same price. This proves the one-step assertion.

Finally $`h_n`$ is the root function, or $`C_d`$ for one block. Its presence even as a free output combination requires all progress counts to have been reached, by independence and the tree dependencies. Consequently the number of physical maxima is at least

```math
                     B(d+1)+(B-1)=N-1.                              \qquad (25)
```

This is an exact lower bound in the stated span, even if no old reading is requested. It leaves open whether a cheaper scalar graph exists without that span condition.
