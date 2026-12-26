# A final-norm obstruction with arbitrary binary tree layout

TIMING · `rep-dec25/cr-paired-chain` · [simulation](../../../../../../OBLIGATIONS.md) · 26 December 2026 UTC · candidate restricted lower bound

**Scope.** Suppose a vector with $m$ real multilinear coordinates satisfies [the paired identity (1)](chunk.md) for every real tuple. Set all $`v_{ia}=0`$. Write $V_z$ for its vector coefficient on the word $`z\in\mathbb F_2^k`$ choosing $`u_{i,z_i}`$ at every site. Then $`\lVert V_z\rVert^2=w(z)`$ from the diagonal monomial. Make just the following additional assumption on these coefficients.

```math
V_z=\sqrt{w(z)}\,(-1)^{Q(z)}u_{Hz},\qquad
H:\mathbb F_2^k\to\mathbb F_2^h\ \text{linear},\quad
\deg Q\le 2. \qquad (2)
```

Here $Q$ is a binary polynomial. The directions $`u_{\lambda}`$ are arbitrary real unit vectors, unrelated to the scalar input variables. They may be dependent or repeated. Take $h$ to be the rank of the label map by discarding redundant bits. Constant offsets can be absorbed in the directions. There is **no** assumed statewise factorization, prefix norm law or action on arbitrary incoming vectors. No condition on coefficients containing the other variables is needed.

Let $D$ be the maximum of two, $m$, and all the joint ranks of this restricted vector of coefficients on one proposed target tree. At a tree edge the rows are indexed by the word on the descendant sites. Columns contain jointly the exterior word and output coordinate. Set $`L=\lceil\log_2 D\rceil`$.

**Theorem.** For the specified $M$ and arbitrary positive boundaries,

```math
k\le 4(h+1)(40L+1)(2h+44L+4). \qquad (3)
```

On a chronological tree one can drop $`40L+1`$ in (3). Thus with distinct coordinate outputs for the labels, any such identity takes $`2^{\Omega(k^{1/3})}`$ total edges on **every** tree, and $`2^{\Omega(\sqrt k)}`$ on a chronological tree. The latter matches [the signed upper bound](chunk.md) in order of the exponent. Even allowing arbitrary directions, polynomially many labels and polynomial total edges together are impossible. With exponentially many implicit labels and overlapping directions (3) need not bound size.

Indeed $`m\ge2^h`$ in the distinct coordinate case, since all words have positive weight. A circuit with $S$ explicit squared edges including the output sum has $`m\le S+1`$. By [the explicit product convention](../cr-scope/scope.md#edges-and-sharing) at `53fe687748feab72029df70c98ab5ecc5ab58c3d`, copying out the amplitudes costs at most polynomial in $`S+1`$. Their coefficient ranks on the same tree are bounded by the numbers of gates at those scopes, by expanding from the root and leaving the corresponding scopes unevaluated. Hence $`L=O(\log(S+2))`$. This counts every output and allows sharing.

## The mixed coefficient is a path moment

Write $B$ for the alternating polar form of $Q$ over the binary field. For a nonzero difference $`d\in\ker H`$, let $I$ range over maximal consecutive runs of ones in $d$, and write $`d_I`$ for restriction by zero outside $I$. We claim that

```math
\text{some }I\text{ satisfies } B(d,d_I)=1. \qquad (4)
```

Fix any common bits on the complement of the support of $d$. Compare the coefficient in the squared norm with one copy of each variable at every differing site and two copies of the fixed variable at every other site. It must be zero. Its ordered pairs are all $`(z,z+d)`$ with the indicated fixed bits. Since $`Hd=0`$, the directions within each pair have inner product one, even though the two directions in different pairs may be unrelated.

The sign of each pair, up to a common factor, is $`(-1)^{B(d,z)}`$. A link outside the runs or meeting just one differing endpoint contributes a fixed positive factor to the geometric mean of weights. A link within a run contributes $`\sqrt2`$ for equal bits of $z$ and one for unequal bits. The boundary factors are constant in this comparison. Hence up to a common nonzero factor the coefficient is a product over runs of

```math
\sum_{z\in\{0,1\}^I}
(-1)^{\sum_{i\in I} b_i z_i}
\prod_{i,i+1\in I}
\begin{cases}
\sqrt2 & z_i=z_{i+1},\\[0pt]
1 & z_i\ne z_{i+1},
\end{cases}
\qquad b_i=B(d,e_i).
```

Such a factor vanishes exactly for odd parity of $`(b_i)_{i\in I}`$. For a direct proof, initialize a pair at $`(1,1)`$ and update from right to left by

```math
(p,q)\mapsto (\sqrt2 p+q,\;(-1)^{b_i}(p+\sqrt2 q)).
```

This introduces only a common positive factor $`1+\sqrt2`$ at the rightmost site. By induction $`p\gt0`$ and $`q=(-1)^{\mathrm{parity}}p`$ at each step, where parity is taken over the sites already processed. Summing the two final coordinates proves (4). The same argument gives the **converse** of (4) for a binary identity with distinct orthogonal coordinate directions, since pairs with $`Hd\ne0`$ then have inner product zero. The converse is not asserted for general directions.

This calculation uses precisely the fixed link weights. There are no independent formal link variables to separate orientations. With a positive rank-one link at every gap, even a two-site run with both $b_i$ equal to one can have zero moment. The single-letter construction in [the control](chunk.md#compiled-cost) then uses a constant number of labels.

## Two bounds from a proposed layout

Cut at most three edges in the proposed tree. Let $A$ be the sites of one connected piece and $C$ its complement. Across this partition the joint rank of the coefficient vector, with output on the $C$ side, is at most $`D^4`$. For each severed exterior component, its flattening with the remaining sites on the other side has rank at most $D$ if output stays on its original side. This uses the transpose of an edge matrix when the component contains the output. Thus the exterior factors lie in the tensor product of at most three spaces of dimension at most $D$, as can also be seen by choosing bases simultaneously in the disjoint exterior factors. If the current piece holds the output, move that index to the exterior at cost at most $m$.

Let $p$ count links of the original path crossing between $A$ and $C$.

1. The table $`w(x,y)=\sum_j V_{x,y,j}^2`$ across this split has ordinary rank at most $`D^8`$, by multiplying out the row decomposition. From the $p$ crossing links take at least $`p/5`$ with indices pairwise at distance at least three, greedily discarding at most five links per choice. On fixing all bits outside their endpoints, their submatrix is a tensor product of invertible matrices $M$ up to positive row and column scaling. So $`p\le40 L`$.
2. Let $s$ be the binary rank of the cross matrix $`B_{A,C}`$. Restrict the inside words $x$ to the kernel of $`H|_A`$, retaining binary cross rank at least $`s-h`$. For each exterior word $y$ take the linear combination of its output columns against $`u_{H(0,y)}`$. It leaves $`\sqrt{w(x,y)}(-1)^{Q(x,y)}`$. Multiply entrywise by the reciprocal square root of the weight. This matrix of reciprocals has real rank at most $`2^p`$ since each crossing link contributes a rank-at-most-two table, with other factors on one side only. The entrywise product of two matrices has rank at most the product of their ranks, by expansion into rank-one terms. Remove row and column signs. The result has entries $`(-1)^{B(x,y)}`$ and rank at least $`2^{s-h}`$ by orthogonality of distinct binary characters over the exterior words. It follows that $`s\le h+44L`$.

The second bound controls interactions in the sign polynomial **without assuming a tree decomposition of the polynomial itself**.

## Many independent intervals

Put $`R=2h+44L`$. Suppose $n$ disjoint pieces as above each contain $`R+4`$ consecutive path positions. Use the middle $`R+2`$ positions in each, leaving gaps between the selected intervals. For one such interval take as its $`q=R+3`$ letters the binary prefixes of ones of lengths zero through $`R+2`$, extended by zero everywhere else. The difference of two distinct letters is a single nonempty run.

Encode each letter of piece $i$ by the following linear features of its extended word $v$.

* Its label $`Hv`$.
* Coordinates of the functional $`B(v,\cdot)`$ on words supported outside piece $i$, in a basis of the image of this map.

By the two bounds above there are at most $R$ bits per encoding. For a difference $`d_i`$ of two letters write $`\eta_i`$ for the feature difference. These features determine $`Hd_i`$ linearly and $`B(d_i,d_j)`$ bilinearly in $`\eta_i,\eta_j`$ for distinct pieces. Indeed the corresponding kernels annihilate the whole opposite space, so the form descends to the two images. Each encoding is injective on its letters. Otherwise $`d=d_i\ne0`$ would have zero label and a single run, contradicting (4) since $B$ is alternating.

For $`d=\sum_i d_i`$, its runs are exactly the nonzero $`d_i`$. Over the binary field the polynomial

```math
\prod_{j=1}^h(1+(Hd)_j)
\prod_{i=1}^{n-1}\left(1+\sum_{\ell\ne i}B(d_i,d_\ell)\right)
\qquad (5)
```

is therefore the indicator of the all-zero difference on the product of the local feature difference sets. The omitted last parity is redundant by alternation. This is the [degree test](../cr-build/labels.md#test-and-compiler) at `9710b9a50d7d03281abdee22ad5db5d66bb278a7`, now applied to path intervals after the layout bound.

For clarity, on one local difference set its zero indicator cannot be represented by a polynomial of degree at most two. On evaluating such a polynomial on each pairwise sum of two letters' features, one would obtain the $`q\times q`$ identity matrix. The polar expansion gives rank at most $`R+2`$, counting the bilinear part and two one-sided terms. Hence there is a linear functional on functions on this finite difference set vanishing on degree at most two and taking the zero indicator to one, by basis extension. Tensor these functionals over all pieces. The tensor functional kills every polynomial of degree below $`3n`$ since every such monomial has local degree at most two somewhere. On (5) it takes value one. Consequently $`h+2(n-1)\ge3n`$, or $`h\ge n+2`$ when $`n\ge1`$.

## Finding pieces on every tree

For a chronological tree take disjoint intervals of $`R+4`$ leaves in order, using two cuts per interval at most. This gives $`\lfloor k/(R+4)\rfloor\le h`$, including the case of no interval.

In general put $`b=(40L+1)(R+4)`$. Traverse the target tree from the leaves. Whenever the remaining subtree of a nonroot vertex contains at least $b$ leaves, cut it off at its parent edge. All resulting pieces have at most $`2b`$ leaves since each remaining child had fewer than $b$. Only the root piece might have fewer than $b$. If there are $N$ pieces, the tree on these pieces has total degree $`2(N-1)`$, so at least half have at most three incident cut edges. Discard the root piece if necessary. Every remaining such piece has at most $`40L+1`$ runs of sites in the original path, by the first layout bound. At least one run has length $`R+4`$ or greater. Thus $`N/2-1\le h`$ and $`k\le2bN\le4b(h+1)`$, proving (3).

## Controls and limits

The earlier [fixed-link obstruction](../cr-switch/link.md) at `56b972c0ee379624a0b86730288326bba0043a5f` imposes a product of square register maps along each path and a norm law on every seed. The present argument can use arbitrary global quadratic signs and does not need those premises. The two restrictions concern different objects. In particular the [earlier width-eight label test](../../../../../../../../metrics/information-dec20b/j20-coins-monotone.md#a-more-restrictive-path-compression-fails-at-fixed-width) at `c2bc923ad874277db32fc9a3329ed97e755e965a` distinguished monomials using explicit edge flags. Here the state alphabet is binary on the tested slice, the links are fixed, and all pairs differing at the same sites with the same common letters contribute. Separating the orientations without summing them would be invalid.

Small circuits alone do not bound the number of **directions of a given representation**. Given any identity, concatenate its vector with $k$ more versions, one with the two state-one variables negated at each possible single site, scaling all copies by $`1/\sqrt{k+1}`$. This still satisfies (1), with the same tree and at most a linear factor in cost. All normalized word vectors on the binary slice now have different directions even modulo sign. Their first copies fix relative sign, and comparison to copy $i$ recovers bit $i$. This works on the polynomial rank-one control too. To infer an unrestricted obstruction from (3) would require a theorem giving a **replacement** of low cost with small $h$, or a different bound on general unit vectors. No such implication is used.

## Checks

[Lean](Run.lean) proves positivity and signed orientation of the two-state recurrence at any equal-bit weight greater than one, the exact parity test and a two-site reset failure. Its three trust-zero axiom reports use `propext`, `Classical.choice` and `Quot.sound`. The [earlier two degree lemmas](../cr-build/Labels.lean) are in the cited label revision. The layout, extraction, coefficient comparison and use of the degree argument are hand proofs.

[Python](run.py) compares direct mixed coefficients with the run rule on all four-site binary polar forms and linear two-bit labels, for the full and reset matrices. The 32,768 checks include zero successes for the full link and 1,095 for the reset. It separately sums 19,682 moments with up to nine sites in the basis $`1,\sqrt2`$. No optimization or inference from a finite sample is needed by the proof.

```sh
python3 -B "$T/run.py"
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$T/Run.lean")
node graph/github_math.cjs "$T/run.md"
```
