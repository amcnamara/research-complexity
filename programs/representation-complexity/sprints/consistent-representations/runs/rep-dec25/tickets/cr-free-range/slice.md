# A bound in the number of unrestricted tensors

TIMING · `rep-dec25/cr-free-range` · [simulation](../../../../../../OBLIGATIONS.md) · 26 December 2026 UTC · candidate

**Theorem.** On a Boolean tree contraction with $n$ leaves and fixed nonnegative bond $r$, mark any $d$ vertices, including leaves if desired. Their nonnegative entries are unrestricted. At every other vertex assume a positive-entry ratio at most $`2^B`$, for $`B\ge0`$. At a leaf compare separately for each observed value. All zeros are allowed. There is a single exact sum of compatible signed real squares with total expanded edge bound

```math
[n(1+B)]^{O_r(1)}\,
2^{\,O_r\left(\sqrt{d/\log(d+2)}\right)} . \qquad (1)
```

Take $`n\ge2`$ and use the elementary table root at one bit. The tree can be redesigned. All constants are uniform over the locations of the marks and the magnitudes of the entries. This is a size theorem and makes no bit complexity or construction time claim.

* For polynomial $B$, polynomial size follows for **arbitrary placement** of $`O(\log^2(n+2)\log\log(n+3))`$ unrestricted tensors.
* Marking every vertex gives $`2^{O_r(\sqrt{n/\log(n+2)})}`$ edges for **every** source in the assignment. This is still superpolynomial as an upper bound. It does not separate the models.

The [one-stage slicing argument](../../../../../../../../metrics/information-dec20b/j20-coins-monotone.md#a-general-subexponential-upper-bound) at `c2bc923ad874277db32fc9a3329ed97e755e965a` directly gives $`2^{O_r(\sqrt n)}`$ for fixed bond. For the all-marked case of (1), one can use two levels of slicing, literal roots of small Boolean tables and [matrix composition](../cr-build/lift.md#construction) at `920affd4871ad26e48b977431fb8a757bc85bc3e`. For sparse marks each piece may instead contain nearly all observed bits. Below we handle such pieces by one estimate, then substitute them simultaneously.

## A piece with few marks

Fix any connected piece with arbitrary prescribed values on the edges cut away from it. Write $p$ for its vertex count and $u$ for its mark count. With all exterior edge labels fixed their arguments are simply removed. Root the piece at its highest vertex in the original tree. It may now have unary steps and unobserved terminal vertices.

At each unmarked vertex divide by its largest positive entry, using a separate divisor for each local observed letter. Use divisor one for an all-zero table or letter. Every positive unmarked entry is now in $`[2^{-B},1]`$. Each removed factor is a constant or a function of one bit. One may restore them in the estimate too, preserving its ratios.

For a hidden assignment let its marked product be the product of entries at the $u$ marked vertices. Count it as feasible if all unmarked factors are positive. Define $Q$ as the largest feasible marked product or zero if none exists. For the normalized contraction $P$,

```math
2^{-pB} Q\le P\le r^p Q . \qquad (2)
```

One assignment attains any positive maximum, and there are at most $`r^{p-1}`$ assignments. In particular this estimate detects zeros exactly.

**State bound.** There is a deterministic bottom-up tree computing $Q$ with at most $`2^{O_r(1+u)}`$ states per edge. To define its states, retain the local observed letters at the marked leaves and the Boolean relation between the outgoing label and the labels incident to marked vertices that can be realized through positive **unmarked** entries below. Do not yet impose the entries at the marked vertices. This relation updates by finite existential quantification over child indices, keeping a copy of every needed label. At the root it determines the maximum exactly. Only the number of different relations matters. A count of all abstract relations of this arity would give the wrong bound.

For an edge with $a$ marks below, a subtree with no mark needs just a subset of the $r$ possible labels. Otherwise retain the $a$ marks and the unmarked vertices with two children containing marks. There are at most $`a-1`$ of the latter, by counting branch points in the pruned tree, or by induction adding the positive child counts. At retained vertices, each attached mark-free child is summarized by a subset. Each intervening chain with only one marked direction, including the path to the outgoing edge, reduces by relational composition to a single Boolean relation on at most $`r\times r`$ possibilities. There are $`O(a)`$ chains, independent of their lengths. The locations of all these objects are fixed by the tree and the marks. This description, including marked letters, uses $`O((1+a)r^2)`$ bits and determines the original relation. Thus the number of attainable states has the asserted bound. The description need not be injective.

The state computation uses unit weights until the root readout, and is in particular unambiguous. Restore the removed factors. It can use the same tree as the piece contraction after eliminating unobserved constant subtrees and unary steps. Indeed these subtrees evaluate to fixed states or fixed vectors and the unary operations are respectively deterministic maps or nonnegative linear maps. Compose them into adjacent tables, retaining the output letter at leaves. The bound applies before and after this simplification. One-bit pieces use a table directly and empty pieces give constants.

## Two levels of cuts

Take $`r\ge2`$ since rank-one bonds give a product. Fix an integer $`b\ge1`$ and set

```math
\ell=\max(1,\lfloor\log_r(b+1)\rfloor).
```

With threshold $t$ traverse a rooted component from the leaves. As soon as the remaining subtree of a nonroot vertex contains at least $t$ marks, cut it off by the edge above that vertex. At most the total mark count divided by $t$ cuts are made. Each extracted piece has at most $`2t`$ marks, since each of its at most two remaining children has fewer than $t$, and the vertex contributes at most one. The same upper bound holds for the last piece, including when it has no marks.

First do this with $`t=b\ell`$. Explicitly sum over assignments on these cut edges. This gives at most $`r^{d/(b\ell)}`$ terms, each a product over the outer pieces. For each outer piece apply the same procedure internally with $`t=2b`$. Now at most $`\ell`$ additional edges in that piece are cut. Each inner piece has at most $`4b`$ marks. Thus, for a specified first assignment, each outer piece is a sum of at most

```math
q=r^\ell\le r(b+1)
```

alternatives. Each alternative is a product of inner piece contractions with all exterior labels prescribed. Summing these alternatives is exact by partition of hidden assignments. Empty pieces can be folded into coefficients and a scalar zero can eliminate a whole alternative. The cuts and internal trees do not depend on either assignment.

## Applying the two previous constructions

Inside one outer piece, join the inner trees by any binary tree. This works for every alternative and every first assignment. Products over disjoint scopes preserve fixed source bond. The separate estimates (2) combine by products on this tree with width bounded by their maximum, so each alternative has a single unambiguous estimate of width $`2^{O_r(b)}`$. Its base-two log distortion is at most $`(2n-1)(B+\log_2 r)`$ since the inner pieces are disjoint. The scalar estimate theorem [gauge.md](gauge.md) at `f765a88ac6f0485669a0ea1384e48245596dac93` and the strengthened interval comparison in [lift.md](lift.md) at `f51848f858f5e3d250e74930d5b25159afb0bf6c` apply.

For one first assignment, take the outer polynomial to be the product over outer pieces of the sum of their alternatives. The paired-input matrix construction has order at most $`2^{2q-1}=2^{O_r(b)}`$ and takes $`n^{O(1)}2^{O_r(b)}`$ edges and outputs. To see explicitly that the substitution costs remain valid with these parameters, the width in the scalar proof is raised only to a constant power. Its endpoint count per coordinate is polynomial in $`n,1+B`$, also after tightening for at most $n$ outer blocks. So the cost $E$ per scalar and the stronger list length $M$ there are at most $`[n(1+B)]^{O_r(1)}2^{O_r(b)}`$. In the substitution rule the length is at most $`k^2 q(M+1)S`$ with $`k\le n`$ nonempty blocks and outer cost $S$. Each scalar needs $`O(S+kq(E+1))`$ edges before squaring. In particular, no factor $`2^{O_r(b)}`$ is independently charged **in the exponent** at each block.

Choose the same separator trees inside all alternatives, and the same binary tree on the outer blocks. If a factor is constant on a nonempty scope it retains its leaves with constant tables. Different first assignments have identical cuts and hence admit this common layout. Concatenate the lists for all first assignments. Output length, each simultaneous joint rank of this vector, and the total cost with separate self-products and final links are all bounded by

```math
[n(1+B)]^{O_r(1)}
2^{O_r\left(b+d/(b\ell)\right)} . \qquad (3)
```

For ranks one can simply sum the counts of gates per scope across scalar copies. The bound in (3) pays even for those copies. No tree search, cancellation of incompatible decompositions or manipulation of a local hidden sum as an implicit final list is used.

Take $`b=\max(1,\lceil\sqrt{d/\log(d+2)}\rceil)`$. For large $d$ at fixed $r$, $`\ell=\Omega_r(\log(d+2))`$, and the finitely many smaller cases are absorbed in (1). This proves the theorem.

## Replay

[Lean](Slice.lean) proves the maximum estimate with an empty feasible set allowed, the two-positive-child count step and the second cut bound from the mark inequalities. The three axiom reports at trust zero use a subset of `propext`, `Classical.choice` and `Quot.sound`. [Python](slice.py) checks 540 shape and mark configurations with up to 800 leaves, both levels of cuts and 144 complete small output values over exact rationals. It compares 3,008 local maximum estimates, including 392 zeros. The small replay deliberately chooses thresholds exercising both cut levels before testing the prescribed logarithmic budget on larger trees. It enumerates assignments to test the arithmetic. The relation count, label implementation, parameter substitution and asymptotic proof are hand arguments requiring independent review. No priority claim.

```sh
python3 -B "$T/slice.py"
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$T/Slice.lean")
node graph/github_math.cjs "$T/slice.md"
```
