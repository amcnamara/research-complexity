# A smaller power in the exponent by successive edge cuts

TIMING · `rep-dec25/cr-free-range` · [simulation](../../../../../../OBLIGATIONS.md) · 26 December 2026 UTC · candidate

**Theorem.** Keep the assumptions of [the marked tensor theorem](slice.md) at `65bc2c341de01cc1a3fd5d867a282cab70e1ddcb`. There are $`n\ge2`$ observed bits on a full binary tree of fixed bond $`r\ge2`$. The $d$ marked vertices may carry arbitrary nonnegative real entries. All other positive ratios at one vertex, at a leaf for a fixed observed letter, are bounded by $`2^B`$ with $`B\ge0`$. Zeros are unrestricted. Put

```math
\phi=\frac{1+\sqrt5}{2},\qquad
c=\log_{\phi} r,\qquad
\alpha=\frac{c}{2c+1}=\frac{1}{2+\log_r\phi}.
```

One signed real square list on one binary tree gives the exact output on all inputs with total expanded edge cost at most

```math
[n(1+B)]^{O_r(1)} 2^{O_r(d^\alpha)} . \qquad (1)
```

If the internal vertices form a path use $`c=\log_2 r`$ and $`\alpha=1/(2+\log_r 2)`$ instead. With one-dimensional bonds take a product of literal roots. Constants, including those in the exponents, are independent of the entries and of the mark locations.

* With **every** vertex marked this gives $`2^{O_r(n^\alpha)}`$ for unrestricted entries, with $`\alpha\lt1/2`$ at every fixed bond. At bond two the exponent is below $0.372$ on trees and equals $`1/3`$ on paths of internal vertices.
* With $B$ polynomial, polynomial size follows for $`d=O_r((\log n)^{2+\log_r\phi})`$, or $`d=O_r((\log n)^{2+\log_r 2})`$ on those paths. This improves the sparse regime in [the first bound](slice.md) by more than a logarithm of the logarithm. The unrestricted polynomial question remains open.

The change is in how to add the alternatives of one outer piece. If there are $s$ cuts one could list $`r^s`$ possible settings as alternatives at a single sum. Instead each edge cut branches over just its own label. The products of the two remaining parts use the **maximum** matrix order. The number of cuts along a single descent, including those in the larger child, is the quantity to control.

## A depth bound with marks anywhere

Consider a connected subcubic piece with $a$ marked vertices. Fix a threshold $`b\ge6`$. Stop with this piece if $`a\le b`$. Otherwise there is a vertex such that every branch left by its removal has at most half the marks. Move to a branch with more than half whenever there is one. This walk never reverses an edge and therefore terminates.

Let the three branch counts be $`x\ge y\ge z`$, padding absent branches with zeros. The central vertex contributes $`u\in\{0,1\}`$. Put $`t=1/\phi`$, so $`t^2=1-t`$. Cut the edge to the largest branch. There are two rules.

1. When $`x\ge t^2a`$, both parts have size at most $`ta`$ in marks, since $`x\le a/2`$. Recurse on each after this one cut.
2. When $`x\lt t^2a`$, the separated branch has size at most $`ta`$ as before. In the remaining part, if it still has more than $b$ marks, cut off the branch of size $y$. It exists since $`a\gt6`$, $`x\le a/2`$ and $`u\le1`$. Now recurse on the parts of sizes $y$ and $`z+u`$. Each has at most $`t^2a+1`$ marks.

The quantity $`a-2`$ therefore decreases by a factor at most $t$ on passing to recursion after one cut and at most $`t^2`$ after two. Indeed $`t^2 a+1-2\le t^2(a-2)`$. Before the final group of cuts on any descent the current mark count is still greater than $b$. That group costs at most **two** cuts, even if one of its pieces stops immediately. For a starting count $`a\gt b`$ the cut depth obeys

```math
D\le 2+\log_{\phi}\frac{a-2}{b-2}. \qquad (2)
```

For the path variant, a piece with more than $b$ marks contains a path of internal vertices. Group with each such vertex its adjacent original leaves still in the piece. Each group has at most three marks. When passing half the total, one of the two adjacent prefix counts is within $`3/2`$ of half. Since $`a\gt6`$, that prefix and its complement are nonempty, so a path edge realizes the split. Each child count minus three is at most $`(a-3)/2`$. The corresponding bound is $`1+\log_2((a-3)/(b-3))`$. This applies after arbitrary exterior cuts because any connected piece containing internal vertices retains a contiguous interval of them.

## A uniform circuit before substituting the small pieces

First make the [initial cuts](slice.md#two-levels-of-cuts) with integer threshold

```math
T=\lfloor b^{1+1/c}\rfloor .
```

There are at most $`d/T`$ such cuts and each outer piece has at most $`2T`$ marks. Fix the labels on the initial cuts for now. In **each** outer piece run the new edge recursion until every terminal piece has at most $b$ marks. For $D$ the maximum cut depth inside any outer piece, (2) and its path version give

```math
r^D\le r^2 (4T/b)^c = O_r(b). \qquad (3)
```

Use depth zero for an outer piece already small enough. The factor four allows either slack since $`b\ge6`$.

The scope of each terminal piece is its set of observed bits. At most $D$ additional labels can be incident to it because only ancestor cuts can supply them. For each terminal piece $i$ with nonempty scope, introduce an alternative $`P_{ia}`$ per possible incident setting $a$ of the additional labels. There are at most $`q=r^D`$ alternatives per piece. Initial labels stay fixed. A piece without inputs is a nonnegative scalar for its given labels. The tree of cuts, including which pieces are empty, is independent of the assignments.

Replace each $`P_{ia}`$ by a formal variable $`y_{ia}`$. Recursively express the contraction for the specified exterior setting as

```math
\sum_{j=1}^{r_e} F_{{\rm left},j} F_{{\rm right},j}
```

at a cut edge $e$ of dimension $`r_e\le r`$. The children inherit their own previous boundary labels and the new value $j$. The resulting polynomial, multiplied across the outer pieces, is nonnegative in its coefficients and linear homogeneous in the entire variable group at each nonempty terminal piece. This follows by the same partition of hidden assignments at each cut, with the terminal scopes disjoint. In particular every monomial chooses one variable per group. The polynomial may be identically zero.

Use the [matrix construction](../cr-build/lift.md#construction) at `920affd4871ad26e48b977431fb8a757bc85bc3e` for the uniform paired-input identity of [the substitution theorem](lift.md) at `f51848f858f5e3d250e74930d5b25159afb0bf6c`. With $`y_{ia}=u_{ia}^2+v_{ia}^2`$ use the real two-by-two multiplication matrix of $`u_{ia}+\mathrm i v_{ia}`$ at a terminal input. A constant uses its scalar square root. If $N$ is the order of a scaled orthogonal matrix put $`m=1+\log_2 N`$. With the indicated constructions the costs satisfy

```math
m_{\rm terminal}\le2,\qquad
m_{\rm product}=\max(m_1,m_2),\qquad
m_{\rm sum}=m_1+m_2 .
```

Indeed the product pads by diagonal copies, and the sum has order twice the product of the two orders. Fold computations on empty scopes into coefficients. Thus a subtree of cut depth $h$ needs $`m\le2r^h`$ by induction. Multiplying all outer pieces still costs at most $`2r^D`$ in this measure. Keep a single column of the root matrix. Its squared norm is the desired formal polynomial for all real pairs. This is the same column construction for every evaluation.

All orders are at most $`2^{2r^D}`$. There are $`O(n)`$ structural nodes and at most $`r^D`$ copies at any node for ancestor assignments, even without sharing across those settings. Each copy has at most $r$ terms, with at most cubic cost in the maximum order, including scalar products and sums. Hence the outer size $S$, including designated outputs, is at most $`n^{O(1)}2^{O_r(b)}`$. The product bracketing is the cut tree with the empty scopes suppressed, then a common binary tree across the outer pieces. Matrices at sums copy and scale entries or add gates at the same scope. Repeated occurrences of the same terminal piece are linear forms there. All copies use this same tree.

## Recovering arbitrary terminal values and counting edges

At a terminal piece all boundary labels of a given alternative are fixed. Even many exterior edges cause no table of joint states at this step. Delete those fixed arguments locally. Apply the [Boolean relation count](slice.md#a-piece-with-few-marks) and the [scalar construction](gauge.md) at `f765a88ac6f0485669a0ea1384e48245596dac93`. Each alternative has an unambiguous estimate on its internal tree of width $`2^{O_r(b)}`$ and log distortion at most $`(2n-1)(B+\log_2 r)`$. Suppress unobserved subtrees and unary steps in the same way for every setting. Choose all internal separator trees independently of the labels and entries. There are $`k\le n`$ nonempty terminal pieces.

The tightened scalar construction for $k$ groups gives a cost $E$ per scalar and a reserve list length $M$ both bounded by $`[n(1+B)]^{O_r(1)}2^{O_r(b)}`$. This uses the constant exponent on the width in that construction. For each fixed initial assignment use derivative interpolation **once**, on the entire outer polynomial above. The cost is not iterated through the cuts. The [substitution bound](lift.md#only-one-block-needs-its-longer-list) gives list length at most $`J=k^2 q(M+1) S`$ and expanded edges at most

```math
O\left(J\left(S+kq(E+1)\right)^2\right)
\le [n(1+B)]^{O_r(1)}2^{O_r(b)} .
```

This charge includes explicit compatible self-products and final links. The simultaneous joint rank at each edge is bounded by the count of gates at its scope over the amplitude copies. For each further initial assignment the structure and brackets can be held fixed. Zero cases may use identically zero gates on those same scopes. Concatenate the lists, summing all initial labels, for a bound of

```math
[n(1+B)]^{O_r(1)}2^{O_r(b+d/T)}
```

on all three costs. With $`b=\max(6,\lceil d^\alpha\rceil)`$, $`d/T=O_r(b)`$ since $`\alpha(2+1/c)=1`$. This proves (1), including $`d=0`$. It is a representation size bound without a precision, inference or running-time guarantee.

For the unrestricted case marking every vertex, each terminal piece has at most $b$ vertices. Use a literal table root in $`2^{O(b)}`$ edges on any one chosen internal tree per terminal piece, and give zero as the other paired input. Thus this special case only needs the initial partition, successive edge cuts, the matrix rule and elementary tabulation. It has no dependence on the interpolation or the interval estimates.

## Checks

[Lean](Edges.lean) verifies the inequalities for the one- and two-cut alternatives at a centroid, the path split and the bound on the sum of the child order budgets. The three axiom reports use `propext`, `Classical.choice` and `Quot.sound`. The recursion, global circuit construction and asymptotics are hand arguments.

[Python](edges.py) checks 192 parameter and shape choices with 573 initial cuts, 1,607 single steps, 47 two-cut steps and 703 path splits. The shape test uses floating point for the depth and power comparisons. The first trial exposed the need to allow a final group of up to two cuts in (2). A separate exact test assembles matrices for a nested sum over two binary bonds and three paired-input terminal pieces. It checks 16 full Gram identities of order 128, then the entire distinguished-coordinate substitution with 12,288 signed coordinates carrying nonnegative rational square weights. The small interpolation uses the rational test nodes in [lift.py](lift.py). The proof uses the general interpolation rule. No independent review or priority claim.

```sh
python3 -B "$T/edges.py"
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$T/Edges.lean")
node graph/github_math.cjs "$T/edges.md"
```
