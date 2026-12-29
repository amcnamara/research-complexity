# Joint count for the regional pair and a residual decision

**PREFIX · circuit · candidate, by hand.** Write $`\ell=\log_2 P`$, $`L=\log_2\ell`$. Use the [fixed comparison](../../../../SPRINT.md) with host and premises at `c060812c806717c8acbca153a2de1d39121b3dfc`. Keep all labels, split trees, requests, matching and the singleton charge at the first core vertex. The input $x$ has $P=16v$ raw ports, one per incident four-bit star. Accept all supersets $U$ of coherent edge rows and reject all subsets $V$ of words satisfying the charged local parities of common two-entry edge tables. Only physical binary AND, OR and unary NOT gates cost, once per gate including shared producers and input complements. Wires, inputs, depth, constants and fan-out are free. Use nonuniform circuits.

## Statement

Take the exact [reviewed pair](../l3-review-projections/review.md) from [the construction](../l3-projected-budget/budget.md) at `812d6c58bf954295bbc902deddfc45780f44b82a`. $`F_+`$ tests local affine feasibility with free boundary on each listed region. $`F_-`$ requires, for each vertex, a response in some containing region, supported on internal edges, satisfying its own affine list and the direction spaces elsewhere. Keep the list and both Boolean functions unchanged. Put $`Z=\{(F_-,F_+)=(0,1)\}`$, interpreted on raw inputs.

There are monotone integers $R,T$ below, bounded by $`O(P/\ell)`$ and $5v$ respectively. For positive integers $B,A$ with $`A+B\max R=O(P)`$, one circuit computes both regional outputs and

```math
 F_-\lor(F_+\land G),\qquad
 p=B R+\min(A,T),\qquad
 k=\left\lceil\log_2(1+B\lfloor N/w\rfloor+A)\right\rceil.        \qquad (1)
```

Here $p$ is the actual word of NOT inputs in topological order, first bit most significant, $`N=\Theta(P)`$, $`w=\Theta(\ell)`$, and we take $`B\lfloor N/w\rfloor=O(P)`$. The size is $`O(P^{7/2})`$ on every sufficiently large order. The decision is correct on both full closures outside $Z$, and inside $Z$ whenever $`T\le A`$. With $A=5v$ it is a **full separator**. Internal flags and producers may be shared by all three outputs.

* For $`1\le f\le\ell`$, take $`A=\lceil P/f\rceil`$, $`B=\max(1,\lfloor\ell/f\rfloor)`$. Then $`k=\ell-\log_2 f+O(1)`$. This gives both the halfway and endpoint upper targets on the indicated restriction by setting $`f=\sqrt{\ell}`$ or $`f=\ell`$. All constants in the degree are independent of the saving. With $T$ capped only on the required positive inputs one may additionally require rejection on **all** $V$ by using the safe branch below.
* For the full comparator fix $A=5v$ and $`B=\lfloor b\ell\rfloor`$ with fixed $`b\gt0`$ so small that $`B\lfloor N/w\rfloor\le P/16`$. Then $`K=2^k=\Theta(P)`$ and $`k\le\lceil\ell\rceil-1`$ eventually. Its use here is to test what can force concentration at prefix depths $j$ of order $L$. The existing full-host upper bound is stronger.
* **Obstruction.** For this last full separator, on every descending positive path varying only groups that start in small components, every strict word drop is at least $B$. With any $m+1$ distinct retained words and nonnegative prefix score of maximum depth $j$, average $`\alpha`$ and positive uniform mean $W$,

```math
 \alpha(m+1)/W\le 2^j+K/B.                                    \qquad (2)
```

This excludes **any unbounded factor** over $`P/\ell`$ for that method at $`2^j=O(P/\ell)`$, even given the path, all its choices, repeat visits and a row law picked after the circuit. The calculation is specific to these paths. The condition $K=o(P)$ would exclude this full comparator.

## Which data stay large?

Group the physical vertices of one skeleton owner together, including its socket cycle, tuples, anchors, cycle cell and unit tree interiors and its own half of every split link tree. Use the [actual root-to-root edges](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-split/review.md) as a bundle per link, with one edge per value. Each other vertex is a singleton group. Every remaining crossing edge is a separate bundle. Sizes, degrees and bundle arities are bounded by family constants.

Start with the affine hull over the binary field of the enabled stars at each vertex, preserving the empty list. In a group take all common boundary assignments extendible across its internal edges subject to these hulls. These lists are affine or empty, and monotone in inclusion. Each membership bit costs constant size by a monotone truth table. In parallel in each round remove a boundary assignment unless its projection on every incident bundle appears also at the other end of that bundle. This is an AND of ORs including the requirement of old membership. Iteration takes $O(P)$ rounds and $`O(P^2)`$ binary gates as there are $O(P)$ entries. The final lists $`Y_g`$ form the greatest sublists with matching projections. Indeed every such system survives every round. Intersections with inverse images of affine projections preserve affinity. A global witness survives throughout.

Reject in $G$ if any list is empty. Otherwise each bundle has a common nonempty set of values. Call it active when there are at least two. The graph of active bundles is monotone. Distinct components have only fixed, consistent bundle values between them. Consequently common feasibility on each component with free outside coordinates suffices for simultaneous feasibility. The converse is immediate.

Fix a catalogue of $`O(P^{5/4})`$ sets of $`O(\ell)`$ groups before the input. Include all singletons and all bounded-size connected sets up to the maximum physical core cycle length. Include a superset of each expanding induced owner piece up to $`C\ell`$ owners with the fixed packing expansion, for **any fixed** $C$ specified in advance. This follows from the [net count](../l3-projected-budget/budget.md#cover-all-regions-without-determining-the-partition) directly on the owner skeleton. For maximum degree $`\Delta`$ and expansion $h$, take a maximal set at pairwise distance greater than $2r$ inside the piece. Disjoint radius-$r$ balls grow to $`(1+h/\Delta)^r`$ vertices except possibly one larger than half the piece. Connecting centers along a tree of the nearest-center quotient uses at most $`1+(4r+1)C\ell/(1+h/\Delta)^r`$ vertices. Choose fixed $r$ large enough that this is at most $`\delta\ell`$ eventually with $`2\delta\log_2\Delta\lt1/4`$. Enumerate ambient radius-$2r$ neighborhoods of connected sets up to this size. Doubling a spanning tree bounds the count by summing $`v\Delta^{2(i-1)}`$ at each size $i$. Bounded degree gives the required volume.

A component is small if it fits in some catalogue set. Mark a group as large if for **each** containing set it reaches some outside group by active bundles. This monotone test takes $`O(P^3)`$ gates including transitive closure and scanning the sets with their $`O(\ell)`$ members. Let $`D_g`$ equal $`Y_g`$ on marked groups and the empty set elsewhere. Define

```math
 t_g=\begin{cases}0&D_g=\varnothing,\\1+\dim D_g&\text{otherwise},\end{cases}
 \qquad T=\sum_g t_g\le v+4v .
```

These are positive unary computations. A level $`i\ge1`$ uses a witness of $i$ affinely independent list entries. The dimension bound counts each boundary incidence once.

## Local and remaining checks

For **every** catalogue set require joint feasibility on its groups with free exterior using $`Y_g`$. For exact monotonicity on arbitrary list bits first take each list's affine hull, including the empty case. On actual lists this changes nothing. Global feasibility implies these tests, and passing them gives a solution on every small component by restriction from a containing set. For the remaining test require joint feasibility on groups with nonempty $`D_g`$, ignoring all other groups. After checking that all lists are nonempty, the conjunction is equivalent to original global hull feasibility by component gluing and group extension. This accepts all $U$. If a covering table existed, write its entry on edge $e$ as $`p_e+s_e x_e`$. Its affine equations hold on the hulls. Summing at a common solution cancels every edge and leaves the odd charge, impossible. This proves rejection on all $V$. The reviewed guarantees $`F_+=1`$ on $U$ and $`F_-=0`$ on $V$ now suffice.

For $n'$ groups the signed feasibility circuit costs $`O((1+n')^3)`$. Use the finitely many local affine equations, activated when they hold throughout the list, testing emptiness separately or imposing contradiction. In the remaining test disable all equations at ignored groups. Eliminate one column at a time with first unused pivot flags by prefix OR, broadcast the chosen row, XOR into the other unused rows and test for contradiction. Each stage takes quadratic size. Keep both signs by De Morgan duals once signs of list bits are available.

## Physical implementation of (1)

Concatenate $x$ and every entry of every $`Y_g`$ into a positive vector $y$ of length $N=O(P)$. Use $`R=\lfloor |y|/w\rfloor`$. The regional pair uses its original local predicates on raw coordinates. The new catalogue checks use the filtered entries. All are monotone in their own arguments and have signed size $`O((1+\ell)^3)`$. Their total count is at most $`O(P^{3/2})`$. Bound support by $`H'\ell`$ for a fixed $H'$, and choose $`w=\lfloor c\ell\rfloor`$ with $`0\lt c\lt H'/2`$ and $`c\log_2(eH'/c)\lt1/2`$.

Use the [cleared-set construction](../l3-projected-budget/budget.md#physical-circuit-cost) on these supports. In brief, for a local monotone $u$ on coordinates $I$, compute unary cuts of $`|y_I|+wu(y_I)`$. Cut $i$ needs the signed test only on weights $[i-w,i-1]$. Guard below by zero and above by one. Replace a negative literal by the same construction with this coordinate cleared and upper endpoint reduced by one. At width zero use the lower threshold. On required true inputs an absent bit clears without harm, and on required false inputs a present bit clears to a false input still below or within the shortened interval. Since the two-rail computation is monotone in the supplied literals, these one-sided implications suffice. Share by cleared sets of size at most $w$, numbering at most $`P^{1/2}`$ eventually by the binomial bound. This costs $`O(P^{1/2}(1+\ell)^4)`$ per predicate. Append the outside coordinates to the unary bits with a triangular threshold table. Cut $(r+1)w$ now gives $u$ on $R=r$. This costs $`O(P^2)`$ per predicate. Dependence of coordinates of $y$ is immaterial.

Compute unary $R,T$ and the sum $`S=BR+\min(A,T)`$ by triangular tables including repeated wires for $B$. Route the unique flag down the padded binary tree of possible values of $S$. At each level OR the active-flag and upper-half threshold conjunctions and use one NOT to route the lower branches. These are exactly the $k$ NOTs and their word is $S$. All tables and the tree take $`O(P^2)`$ gates. At flag $s$ try every $r$ with $`0\le u=s-Br\le A`$ and require $`R\ge r`$, $`\min(A,T)\ge u`$. Their weighted sum is already exact, so both comparisons are tight. OR the resulting simultaneous flags to recover the indicators of $R$ and of $`\min(A,T)`$ in $`O(P^2)`$ gates. Select the local answers by the $R$ indicators.

For each missing sign of a $`D_g`$ entry $z$, OR over clipped total $u$ and local rank $i$, requiring its total flag,

```math
 \sum_{g'\ne g}t_{g'}\ge u-i
```

and a witness of $i$ affinely independent members of $`D_g`$ whose affine span excludes $z$ (empty span for $i=0$). This last predicate is a positive constant-size truth table. When $`T\le A`$, necessarily $`i=t_g`$, and these witnesses give exactly the complements by affinity. All such signs cost $`O(P^3)`$ including separate tables omitting a group. The signed remaining check then costs $`O(P^3)`$. To ensure rejection even when $`T\gt A`$, use clipping at $A+1$ instead of $A$ throughout (increasing the stated range by one) and AND the decision $G$ with the union of flags through $A$. No such change is needed in (1) on its stated promise. These prices include all output gates and give the claimed exponent with slack at $`P^8`$.

## Why concentration can fail

Start at a positive. Between a union of its small components and the other groups each bundle has singleton projection. At a lesser positive these projections remain identical, by monotonicity and survival of a witness. If only the union was edited, combine the new lists inside with the old lists outside. Projections match everywhere, giving a consistent family of sublists on the edited instance. Maximality and monotonicity therefore give **unchanged** outside lists. All original small components can only split. Large status outside the union stays fixed, so $T$ is constant. The same argument compares the start with each later positive, regardless of the selection rule.

Distinct values of (1) are now spaced by at least $B$. In a prefix of depth $i$ at most $`1+2^{k-i}/B`$ occur. Multiply by each weight and sum, using $`2^i\le2^j`$, to obtain (2) with the [uniform word mean](../../../../CONTROL.md). The argument uses neither a minimum nor a bound on the mass of the surviving class. It also works with $A$ clipped. Thus concentration here needs changes outside this class or a different circuit hypothesis.
