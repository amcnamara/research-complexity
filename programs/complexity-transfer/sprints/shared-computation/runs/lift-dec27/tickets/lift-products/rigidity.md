# Why degree reduction is a separate problem for the ternary source

The [bundle lower bound](bundle.md) has a high fixed degree. There is a structural obstruction to replacing its high-degree vertices by subcubic gadgets through separate maps with fixed output labels. It permits arbitrary global input maps and even allows defects at the inserted checks. It is independent of the degree lower bound and the status of the lifting argument.

## Claim

Take a connected loopless source graph on $t$ vertices. Each source edge has a bundle of $M$ distinct [ternary cells](ternary.md). On inputs where every cell passes, the logical bit is the XOR within the bundle, and a correct answer names a defective source vertex for a fixed odd charge. Make no demands on inputs with failed cells.

Let the target be a graph of maximum degree $D$ with **every edge subdivided once**. Put charge one on all the insertions, with arbitrary core charges making the total odd. Use one-bit products at the target. Suppose two separate maps send the source inputs to the two target strings. For each target vertex $v$ let $`L_v`$ be a fixed list of possible source vertex labels. Whenever $v$ is defective on an all-passing source pair, at least one member of $`L_v`$ must be a genuine defective source vertex.

For every core vertex $v$ let $`K_v`$ be the union of its list and the lists of its incident insertions. If

```math
M\ge5,\qquad M\gt D,\qquad |K_v|\lt t\quad\text{for every core vertex }v,
```

these maps cannot exist. In particular the obstruction covers fixed vertex decoders for $`t\gt D+1`$. For fixed decoders of wrong patterns and $`D\ge1`$ it suffices that $`t\gt2^{D-1}+2D`$, counting two wrong patterns per insertion and at most $`2^{D-1}`$ at a core vertex. Clause outputs can be mapped to their underlying vertices. Taking a simple cubic expander as the core gives a family of simple bounded-degree expanding targets. There is no upper bound here on the actual target DAG complexity.

## A local lemma on a union of parity fibers

Write $z$ for the full binary word of all common cell values, and $`\pi z`$ for its vector of bundle parities. Let $`S=\pi^{-1}(T)`$ for any nonempty set $T$ of parity vectors. A partial word specifies a bit or a wildcard per cell. Call $x,y$ compatible at $z$ if the two partial words have that unique common completion. In particular they have no simultaneous wildcard and agree wherever both specify a bit.

Suppose that for all pairs compatible at a word $`z\in S`$, one target insertion passes. Its first product is $h(x,y)$ and the other is the complement. Then on these pairs

```math
h(x,y)=u(x)\oplus v(y)\oplus f(z),
```

where $f$ is constant or a single cell bit up to complement. The local functions are arbitrary. Only the values on the indicated pairs are prescribed. We give the proof in three steps.

### 1. Separate the contribution of a truth word

Regard the two incident input bits on each side as a subset of two letters. On the required pairs the subsets are nonempty and meet in exactly one letter. Use the two opposite orders in [ternary.md](ternary.md) to obtain colors $P(x),Q(y)$ in $`\{0,1,2\}`$ with $`P(x)\ne Q(y)`$ and $`h=[P(x)\gt Q(y)]`$. The colors are defined on every partial word extendable to some $`z\in S`$, since the other party can use that full word. On every rectangle of four required pairs the sum of $h$ is zero modulo two. The two row colors and two column colors form disjoint sets, so one side repeats its color.

Let $w$ be the all-wildcard word. For any extension $`z\in S`$ of $x$ set $`u(x)=h(x,z)\oplus h(w,z)`$. This is independent of the extension by the preceding rectangle identity using the two possible full columns. Define $`v(y)=h(z,y)\oplus h(z,w)`$ in the same way. Applying the identity on rows $x,z$ and columns $y,z$ to a compatible pair gives the required decomposition with

```math
f(z)=h(w,z)\oplus h(z,z)\oplus h(z,w).
```

### 2. Disjoint changes cannot both matter

If $`P(w)\ne Q(w)`$ then the three comparisons in this formula, together with the comparison between $P(w)$ and $Q(w)$, form a rectangle of different opposite colors. Its comparison sum is zero, so $f$ is constant. No source requirement at $(w,w)$ is used.

Otherwise let $P(w)=Q(w)=a$. For any $`z\in S`$ the two intermediate colors $P(z),Q(z)$ are the other two colors in some order. If $f$ changes between $z,z'$ both intermediate colors must change. Every partial row extending to both words must therefore have color $a$ since it sees both column colors. Likewise every partial column extending to both must have color $a$.

Suppose at a word $`z\in S`$ there were disjoint sets of positions $A,B$ with both $`z\oplus\mathbf1_A`$ and $`z\oplus\mathbf1_B`$ in $S$ and with $f$ changed at both words. Give Alice the word $z$ erased on $A$ and Bob the word $z$ erased on $B$. Both colors would equal $a$, yet this is a compatible pair at $z$. This is impossible. Thus $f$ has no two disjoint sensitive changes from the same word in $S$.

### 3. Classify such functions

For a pair of coordinates $i,j$ in the same bundle, flipping them both stays in $S$. The change in $f$ depends only on their two starting bits. In fact if $z,z'$ agree on these bits, then flipping the pair and changing $z$ to $z'$ are disjoint operations and all four combinations are in $S$. On this square $f$ cannot have exactly one or exactly three ones, since the unique minority corner would have two disjoint sensitive changes. Thus the two pair differences agree.

Mark every within-bundle pair which can change $f$ somewhere. Any two marked pairs intersect. Otherwise choose the witnessing bits on both pairs simultaneously, and extend to a word above any chosen $`t_0\in T`$. This is possible because at most four bits in any bundle were fixed and $`M\ge5`$. The difference property gives two disjoint sensitive changes at the resulting word.

If there are no marked pairs then $f$ is constant on each fiber, since pair flips generate all even changes. It cannot differ across fibers either. From a fixed word in one fiber one can reach the other fiber in two disjoint ways by picking two different positions per differing bundle, one for each change. This would contradict step 2.

Otherwise the marked pairs are all in one bundle. Within that bundle take the graph of unmarked pairs. If connected, its edge flips generate all even changes by telescoping along paths, contrary to a marked pair. If disconnected, all cross-component pairs are marked. No cut with two or more positions on each side can have all cross pairs marked because two such pairs could be disjoint. Since $`M\ge5`$, the components must be a singleton $i$ and its connected complement. Indeed any component of size between two and $M-2$ is ruled out, and all singleton components are impossible. Thus at fixed $`\pi z`$ the function depends only on $`z_i`$.

Take a marked pair $i,j$ and fix its witnessing bits. They can be extended above every parity vector in $T$, so the function changes with $`z_i`$ on every fiber. It is therefore $`z_i\oplus b(\pi z)`$ for some bit function $b$. If $b$ varied, take two parity vectors witnessing a change, realized by words agreeing on both $i,j$. The change between the words and the flip of $i,j$ are disjoint sensitive changes. Thus $b$ is constant. This proves the lemma.

## Applying the lemma at every insertion

A proper set of vertices of the connected source can be made simultaneously correct. Choose an omitted vertex as sole defect and realize the resulting even boundary by pairing vertices and adding paths modulo two. For each insertion use as $T$ all logical words making its list correct. This is a nonempty set because that list is contained in some $`K_v`$. On any all-passing source pair above these logical words the insertion must pass by the decoder hypothesis.

Replace the two product values at that insertion by the displayed expression and its complement, extending the local functions arbitrarily elsewhere. This defines two **formal edge bits** on every compatible source pair. They need not be products. They always satisfy the inserted check and agree with the actual wires where the insertion's list is correct.

At a core vertex $v$ the resulting defect bit, including its charge, has the form

```math
U_v(x)\oplus V_v(y)\oplus\lambda_v\cdot z,\qquad
\lvert\mathrm{supp}(\lambda_v)\rvert\le D .
```

It is zero whenever the source vertices in $`K_v`$ are all correct. Indeed all neighboring replacements then agree with the actual values, and a true defect at $v$ would itself require a defective label. For a full word $z$ above such logical data evaluate this zero identity at $(w,z),(z,z),(z,w)$ and XOR the three equations. It follows that $`\lambda_v\cdot z=U_v(w)\oplus V_v(w)`$ throughout the indicated fibers. Flipping any two positions within one bundle shows that the coefficients on that bundle are all equal. Since $`D\lt M`$, every coefficient vanishes.

Now take a single compatible pair of partial words such that each party has at least one wildcard in every bundle. For example erase the first position on one side and the second on the other in the all-zero word. For each $v$ the row and column can **separately** be extended to full words above any prescribed logical vector making $`K_v`$ correct, since every bundle has a free position. On every such row $`U_v(x)=U_v(w)`$ by comparing with the all-wildcard row at its full extension. Similarly $`V_v(y)=V_v(w)`$. Thus the formal defect is zero at every core vertex at this same pair. It was already zero at every insertion. An undirected graph with odd charge admits no assignment satisfying all its checks. This is the contradiction.

The argument needs no information about the separate maps beyond their output constraints on actual defects. It leaves open reductions with genuinely nonlocal decoding and methods that operate directly on the target graph. It does not refute the product lower bound, even on the family used here.

## Coverage

[Winding.lean](Winding.lean) checks the comparison identities, including the case of equal wildcard colors, by finite color analysis. Run `(cd lean && ~/.elan/bin/lean ../programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-products/Winding.lean)`. Lean 4.19.0 reports no axioms for the five listed declarations. Run `python3 -B sensitivity.py` here. [The finite check](sensitivity.py) tests the disjoint pair condition on all 65,536 functions on a single even five-bit fiber. Only the two constants and ten signed literals survive. At three and four bits respectively 16 and 18 functions survive the necessary condition, compared with 8 and 10 constants or signed literals. The smaller cases are not claims of realizability by color maps. Multiple fibers and the global contradiction are hand proofs. This is a candidate method obstruction.
