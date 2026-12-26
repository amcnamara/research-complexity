# Both directions of every winner cut

**Decision.** For a class containing a balanced direct-difference proof, arbitrarily refined full outward fans, and **all** columns covered by three vertices, the least signed mass is

```math
2^{(L^2+L)/2+O(1)},\qquad L=\log_2 n. \qquad (18)
```

The cover can change with the term. It counts all fixed edges, including the violation. The proof allows signed **real** coefficients and the upper bound uses signed units. A column outside the class can escape the charge. The unrestricted coefficient exponent remains open.

## Model and exact hypotheses

Use the [tournament model and star notation](average.md). Assign each term to a violation it forces, once. Merge equal columns and charge absolute coefficients. Write $`S_v`$ for the full star at $v$, $`F=1-\sum_v S_v`$, and a proof as

```math
1=\sum_v S_v M_v+\sum_W c_W W.
```

Each $W$ is a triangle column. Each $`M_v`$ is a signed sum of literal multipliers on labels other than $v$. Remove inconsistencies and repeated literals. The representation is pointwise on every tournament.

For the basic case fix $`a=3`$, $`b=3`$, $`r=4`$, $`k=31`$ and $`M=kbr^2`$. The result holds with any fixed larger $b$ and $r$ as well. Use one common binary tree on the labels. At every node of size $`q\ge2M`$ split into sets of sizes $`\lfloor q/2\rfloor,\lceil q/2\rceil`$. Stop below this threshold, so for $`n\ge M`$ each leaf has size in $`[M,2M)`$.

* **Star terms.** Bare stars are allowed. More generally, in each multiplier occurrence, on **each** leaf the comparisons internal to that leaf involve fewer than $r$ labels. Arbitrary comparisons between leaves are allowed. In particular this accommodates every star refinement at degree at most $`n-1+\lfloor(r-1)/2\rfloor`$. At degree $n$ even the earlier affine normalization suffices.
* **Triangle terms.** Use the path count below. Each triangle column is allowed at most a fixed constant $C$ of charged paths. Alternatively allow a constant $K$ of choices at each node, which gives the leading exponent with a linear error.

At a node choose **any** of its $q$ vertices as pivot. Discard its side and keep the opposite child. Apply the [two substitutions](average.md) with that pivot first on its side and fixed auxiliary order for the others. Thus all retained labels beat the discarded block, minus the evaluation where just the pivot beats all retained labels. Recurse on the retained child only. A path records all pivots down to a leaf. It does not record the signs in the expansion of the differences.

For a single triangle column take its literal restriction by deletion along the path. If any difference is zero, there is no charge. Otherwise the result is a signed copy of the triangle column induced on the final leaf. Indeed all comparisons removed at a cut have constant values in each substitution and any triangle meeting the discarded block would have failed both. Also the only possible retained child of a live term is the one containing its forced triangle. If the triangle straddles the split, neither choice works.

Exempt a surviving path from the charge if the leaf column satisfies at least one of the following.

1. Its fixed comparisons are covered by at most $a$ vertices.
2. Its literals force some vertex to lose at most $`b-1`$ comparisons within the leaf.
3. Fewer than $r$ labels are active in its literal graph.

Let $`p(W)`$ count the remaining paths, without signs. All triangle columns with a global cover of size three have $`p(W)=0`$ in the basic case. The same holds for every triangle-rooted full fan and its arbitrary refinements. A surviving triangle center beats every other leaf member except its triangle predecessor. Even one omitted outside comparison is allowed. In particular this test admits every term of the [signed completions](completions.md), which gave inverse-polynomial responses to both fair-core tests.

## Price of all paths

On a leaf apply the [grouped terminal law](groups.md) $U$. It has mass one, annihilates each exempt residual, gives identical expectations to a uniform transitive order on fewer than $r$ active labels and costs at most $`2rJ`$ on **any** subcube, for a fixed $J$. Its support has no winner. In the basic case the only numerical premise is the finite [31-label check](groups.py) of the rank input. The group construction and the calculation below are hand proofs.

For each path the composed differences send $F$ to its namesake on the leaf. Thus with normalized stars the triangle sum has value one after applying $U$. To see why this still holds with the stated multipliers, set $`D=\sum_v S_v(M_v-1)`$. Expand the path differences in signed branches. If all evaluations used the first substitution, the leaf is above every other label and has no winner on the support of $U$, so $`D=0`$. In any other branch the first pivot moved above its retained set wins globally. Call it $v$. All comparisons outside the leaf are fixed. Each multiplier occurrence restricted to the leaf involves fewer than $r$ labels, so its expectation agrees with a uniform transitive order there. A transitive leaf makes the entire tournament transitive, forcing $`M_v=1`$ by pointwise equality. Thus the signed evaluation of $D$ is zero branch by branch. Since $`F=D+\sum_W c_W W`$, this proves the assertion.

Let $`N(q)`$ count paths from size $q$. For each path bound its unit value by the sum of absolute contributions, then sum over paths. Each occurrence is paid with its actual coefficient every time it survives. In particular mixed-triangle repairs and terms that cancel each other are included. This gives

```math
\begin{aligned}
2rJ\sum_W |c_W|p(W)&\ge N(n),\\[0pt]
N(q)&=1\quad (M\le q\lt2M),\\[0pt]
N(q)&=vN(u)+uN(v)\quad(q\ge2M),\quad
u=\lfloor q/2\rfloor,\ v=\lceil q/2\rceil. \qquad (19)
\end{aligned}
```

In particular $`N(M2^h)=M^h2^{h(h+1)/2}`$. For arbitrary sizes, put $`f(x)=(x^2+x)/2`$. Since $`f(x)-f(x-1)=x`$, on each root-to-leaf path the sum of base-two logarithms of the internal sizes equals $`f(L)-f(\log_2 q_{\rm leaf})+O(1)`$. In fact the rounding error at size $q$ is $`O((\log q)/q)`$, summable along the geometrically shrinking sizes. Choosing each pivot uniformly gives each path probability equal to the reciprocal product of those sizes. The probabilities sum to one, so

```math
\log_2 N(n)= f(L)-f(\log_2 M)+O(1+\log M).
```

For constant parameters and $`p(W)\le C`$ this proves the lower side of (18). Even $`p(W)\le n^{O(1)}`$ gives $`2^{L^2/2-O(L)}`$. This includes the variant with at most $K$ live choices at each visited node, since the depth is $`L+O(1)`$. No choice bound is required on paths ending in exempt columns.

This tree condition differs from the [one-chain condition](average.md). Asking for a bounded count on one descending chain need not bound choices on other children. The one-chain result already gives a strict enlargement of that earlier class. Here both complementary retained sides are tested. The improvement in the linear term comes from counting all $q$ pivots at a split while each triangle can only follow one side.

## Why the sharper construction belongs

Use the exact two recursions [(6) and (7) for the insertion difference](../ge-primal/difference.md) at `64201003c662c7d8c5763c77323ca869dd77e937`. The choice of **which** labels go into balanced blocks is made here. The sizes, occurrence counts and signs of that construction do not change. For clarity, with $`B,R`$ the blocks and $`B_i,R_j`$ their local stars, the ordinary expansion and the change $`D_x(S)=F(S+x)-F(S)`$ obey

```math
\begin{aligned}
F(B\cup R)&=F(R)+\sum_{i\in B}B_i D_i(R)+\sum_{j\in R}R_j F(B+j),\\[0pt]
D_x(A\cup R)&=B_xD_x(R)-\sum_{i\in A}s_i(A)x_{xi}D_i(R)
                    +\sum_{j\in R}R_j D_x(A+j),\quad B=A+x .
\end{aligned}
```

The second line uses $`s_i(A)`$ for the star at $i$ on $A$. These are full expansions on the displayed labels. The additional labels in a recursive call are deleted **only when testing a column**, never in the proof.

Inductively a call has the node's $q$ labels and a list of zero, one or two extra labels from outside the node. In a change call the inserted label $x$ is the first extra. Start with no extras. For purposes of aligning the proof one can extend the tree down to sizes two and three, splitting whenever $`q\ge4`$.

* With no extras, put the larger child in $B$ and the smaller in $R$.
* With one extra, put the smaller child and that extra in $B$ and the larger child in $R$.
* With two extras, put the larger child and the first extra in $B$, and the smaller child and the second extra in $R$.

Either orientation of a tie is possible. In each case $B$ has the ceiling half of the actual call size. In the ordinary expansion the bare call on $R$ inherits its extras. A call on one side with an additional pivot inherits that side's extras and the new pivot. In the change expansion the first and middle children have the extras of $R$ and their inserted label. The last child has $x$ and $j$ as extras. Put the inserted label first whenever needed. Thus the rule is closed. Below size four in node labels finish by the original recursion on the full call.

Follow a live term from the root. In its current restriction the extras have already been removed. A bare child, or a guard whose center was deleted, leaves no edge across the cut, so the difference is zero. This includes the first change child, since $x$ is deleted. In the middle change group the edge $`x\to i`$ disappears and the rest of the guard is exactly the local star on the actual node labels of its side. In every remaining guarded case there is a full star on one side rooted at an actual node label. The triangle must lie in the opposite child for survival, because it belongs to the recursive copy and can use at most the guard center on the guarded side. Thus the guarded side must be discarded and only its center can be the first label there. Removing that side leaves exactly the appropriate child with its extras deleted. This proves inductively that each occurrence follows **at most one** complete pivot sequence.

Consequently $`p(W)\le1`$ for each term in the resulting aligned proof. The earlier count gives $`2^{(L^2+L)/2+O(1)}`$ signed unit mass including the $n$ bare stars, degree at most $n$ and the same sign and distinctness checks by block sizes and edge sets. This proves the upper side of (18). It gives a choice of labels achieving the bound. No claim about an arbitrary independently permuted copy at each recursive call is needed.

## Scope and checks

With unrestricted degree the star condition still allows arbitrary extra comparisons between different leaves. It can also be removed entirely when the path condition holds on the products by full stars as in [equation (13)](interpolation.md), at a loss of a factor at most $`n+1`$ and up to $`n-1`$ extra literals per term. That loss retains the leading exponent only. For normalized proofs arbitrary triangle degree has already been included.

The [finite test](aligned.py) uses the parent expansion at `6b36e56d4ff6c3b8ebf5eacf6c41572b155493fe` for small calls and the sign-count comparison. It checks both complementary directions on every live step with the tree continued down to sizes two and three, irrespective of the terminal exemptions. It checks all tournaments through seven labels and all columns through twenty. At twenty, mass including stars is 16,412 and 800 triangle occurrences reach a leaf under this finer test. At sixteen no triangle reaches a surviving leaf of size two, as required. These small tests check the alignment independently of the large constant terminal size.

[Tree.lean](Tree.lean) proves the finite charge given the per-path evaluations and column bound, and the exact dyadic count given its recurrence. It does not certify the graph restrictions or the rank computation. The [growing cover version](groups.md) has a separate input assumption. The [unrestricted support comparison](../../reports/2026-12-26-052058-hour-one.md) at `2f928da38e59c1289fb452411836b2be567077dc` gives a candidate $`2^{L^2/4-O(L)}`$ lower bound for real support and hence for integer mass. Equation (18) concerns absolute mass with the path and star hypotheses. It does not improve that unrestricted lower bound.
