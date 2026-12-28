# A row without an observed time order

Use [the reviewed named observations](https://github.com/amcnamara/research-complexity/blob/24ec71b5b6d129c2c75cdb19df72175723032a06/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-order/review.md#scope-and-exposure) at $`n=2cs^2`$, with $`s=S(j)=2j+4+(j+2)^d`$, $`j\ge1`$, $`d\ge7`$. Keep the sole isolate named one, prescribed first-half winners at queried centres, common graph extension of the named induced balls including boundary edges, radius $`10c(W+5)`$ and full conditional integer inventory. Replace the preorder by **only** the following information.

* Give an equivalence relation $`\sim`$ on the queried checked cell roots. Flagged first-row roots $Y$ are mutually equivalent and cannot tie to any other row. Horizontal steps tie their endpoints. Vertical steps separate them.
* Two observed vertical steps have tied sources exactly when they have tied targets. Require the inverse tests as well. These conditions refer to queried endpoints. All answers including the ties restrict together, and the counts of the original unannotated unlabelled types condition on that entire answer through one less than the level, including the empty answer and counting previously queried names in each sum.

We prove the following for sufficiently large $s$. Any queried root has **exactly one first column in conditional mass** in its class. The two axis masses are both $s$. At a first-column root any bounded test true initially and preserved by nonwrapping steps holds everywhere, under the budget below. There is no assumption that the classes in different experiments have a common ordering.

## Transport at a fixed conditioning

Fix any positive external observation. In brackets sum over name variables with their root indicators, taking expectation term by term at this conditioning. Use the [pair and tail calculations](https://github.com/amcnamara/research-complexity/blob/b291d19f5068e2a5bee202b845d6df31a5ffa0d4/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-upper/returns.md#local-accounting-by-names) and [compiler](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md). To recall the inputs, counting checked cell slots in either direction gives

```math
 1+2cm-A+u=n,\qquad 1+cm-A-f=n/2,\qquad A+u+2f=1 .
```

Here $m$ counts roots, $A$ corners, $u$ uncovered nonisolates and $f$ missed eligible votes. Disjoint ownership can be checked on the observed balls. The four totals are nonnegative integers fixed by the type sums. The alternative $`A=0,u=1`$ would require $`2c\mid 2`$. Hence $`A=1,u=f=0,m=s^2`$. A queried root can be extended to its first eligible tail which must succeed. This licenses the letter tests, commuting moves $`h,v`$ with inverses, horizontal preservation of $Y$ and vertical preservation of the first-column flag $X$. The [two sign differences](https://github.com/amcnamara/research-complexity/blob/24ec71b5b6d129c2c75cdb19df72175723032a06/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-order/review.md#what-a-comparison-determines), with $`P,N,Z`$ for positive, negative and zero sign, are

```math
 P(hx)-P(x)=Z(x)-X(hx),\qquad N(vx)-N(x)=Z(x)-Y(vx).
```

Consequently $`[X]=[Y]=[Z]=w`$ is fixed across conditionings. Corners have unit mass, so two distinct ones cannot be observed together.

For each bracket one can reindex any tuple of roots by simultaneous vertical steps, or just one variable by a horizontal step. Expand by name pairs for the moves with their incidence indicators. Summing the sources or the targets gives the same result by the inverse joins. Products in a bracket always use the joint law, including the ties to the external names. Repeated names use one reading. A bounded path read by following names is an adaptive query tree, each branch having the probability of its fixed answer tuple. To compare paths take their union, testing extra diamonds one at a time. These arguments apply after retaining any indicated witness. In particular, an equality on every positive edge branch follows from equality of two finite sums and a termwise inequality. It then remains true on refinements by restriction.

## A second moving root

Let $a$ be a tuple of roots with first member $z$. Allow $a$ to have one member. Let $B(a)$ indicate an error read by bounded requests, supported on $X(z)$, impossible when $Y(z)$ and satisfying $`B(va)\le B(a)`$ on steps off the wrap. Apply $v$ to **all** tuple members. The inequality holds at the wrap too. Summing gives equality on support. Restrictions such as distinctness and tying to $z$ can be built into $B$ when invariant both ways.

Introduce another root $x$ and multiply the vertical sign difference at $x$ by $`B(a){\bf1}_{x\sim z}`$. This weight is invariant under the simultaneous step. At an arrival in $Y$ of a tied $x$, the tuple arrives in $Y$ at $z$ too, where $B$ vanishes. Thus

```math
 0=[B(a){\bf1}_{x\sim z}Z(x)]
   =[B(a){\bf1}_{x\sim z}X(x)] . \qquad (1)
```

The second equality uses the horizontal sign difference, now moving **only** $x$. The terms are nonnegative. The diagonal $`x=z`$ rules out the error. In particular two distinct tied $X$ names are impossible by using that pair for the error, since at $Y$ they would be distinct corners. This induction never follows a putative long vertical orbit.

For comparison, omit the error, take $a=z$ unrestricted and repeat both sign calculations. The wrap now counts all ordered pairs in $Y$, diagonal included. By the conditional count $w$ after retaining one of them,

```math
 [ {\bf1}_{x\sim z}X(x)]=[Y(x)Y(z)]=w^2 . \qquad (2)
```

## Returns and strips

Put $`L=2\lceil\log_2(12s^2+1)\rceil`$. Work with $`2L\lt s`$. Suppose two successive visits to $Y$ in one column are observed at distance $`l\le2L`$. Adjoin a corner by unit mass and follow its column for those $l$ steps. The two lists stay tied at corresponding positions. The corner returns to itself, with no intermediate $Y$. Retain that closed list of $l$ distinct $X$ names. The complement of the list within $X$ is invariant by the inverse tests, is empty at $Y$ and hence is impossible by (1). Thus $`w=l`$.

The union of the classes of the list is preserved and reflected by $v$. The complement contains neither $X$ nor $Y$. If it has a positive observation, retain that root. On its class a forward strip of $L$ vertical steps is available at every tested root, since the complement is invariant. This class has no horizontal cut. We next rule out such a class, also for use without a short return.

**Strip calculation.** Fix a class by a retained root and an available strip direction in it. Use the [multiplier and carry calculation](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/order.md#a-cut-and-a-cyclic-residue) in increasing vertical direction. Along any uncut horizontal step the same multiplier word is used on the two strips by the commuting squares and preservation of $X$ vertically. For the products $`P_*,Q_*`$ of the multiplier numerators and denominators, the modulus $`M=\max(P_*,Q_*)\ge2^{L/2}\gt12s^2`$. The weighted sum of carries has horizontal change $`P_*D_0-Q_*D_L`$. Reducing modulo the larger product and inverting the other with the indicated sign gives a residue $`\phi`$ with

```math
 \phi(hx)=\phi(x)+D(x)\pmod M,\qquad 1\le D(x)\le6 .
```

On any invariant part of the class with no horizontal cut, restrict to one supported multiplier word and retain one occurrence. Cover residues by cyclic intervals starting at $`\phi(x)`$ of lengths $`D(x)`$ over this part. Expected coverage is constant by subtracting consecutive coverages and reindexing starts by $h$. Its sum is at most $`6s^2\lt M`$, yet the retained interval gives coverage at least one at its start. This is impossible.

Thus the short list covers all classes. The classes are distinct by uniqueness of tied first columns. Each has conditional root mass $w$ by transport along the retained list from $Y$. Hence $`s^2=lw=l^2`$, a contradiction. Consequently every class admits the forward strip if it does not enter $Y$, otherwise the backward strip without a wrap. Failure in both directions would give the short return just excluded. The choice is by this fixed trial rule and agrees on tied roots by the simultaneous step tests.

## Removing the first-column witness

Under **any** retained reading including a root $b$, one can extend to some $X$ tied to $b$. Otherwise there is no cut in that class and the strip calculation applies. This is initially only support existence. We cannot yet project a probability sum over that extra root.

Temporarily retain such an $X$ and its horizontal predecessor, with strips. They are the unique endpoints on support by (1) and the inverse test. The indexed row tag and strip word agree across this class. Indeed disagreement with the first reading is constant on uncut edges and vanishes upon entering the first column. Transport makes it invariant, hence it avoids the cut. The strip calculation excludes it. Translate the common residues to start the first interval at zero. The [integer loss argument](https://github.com/amcnamara/research-complexity/blob/833f29d103c868b50206df09dcf7b3fc73b9a911/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-axis/bounds.md#one-row-with-a-retained-transcript) applies with $`6s^2`$ replacing $`6s`$. In detail, for translated representatives $`r\in[0,M-1]`$, the loss $`r(x)+D(x)-r(hx)`$ is nonnegative, with total at most $`6s^2`$ by horizontal transport. An uncut wrap would contribute $M$ after retaining it, impossible. The loss at the fixed cut is the last endpoint $`T=r_{\rm last}+D_{\rm last}\le6s^2`$. Coverage differences give exactly one on $`[0,T)`$ and zero elsewhere, by cancellation and absence of wraps. Any two observed intervals overlapping, or one extending beyond this range, contradict these conditional bounds after retaining the offenders. Uncut steps are immediate in the resulting order.

Now drop the endpoint witnesses. On any observed pair of strips from the class define $`x\lt y`$ by the positive cyclic difference $`(\phi(y)-\phi(x))\bmod M`$ lying in $`[1,6s^2]`$. The common word, disjointness and agreement with the translated order follow by extending the **tested tuple** to some first column, since $`2T\lt M`$. No probability involving that extra endpoint is needed. On any horizontal step in the class of $b$ we therefore have

```math
 {\bf1}_{hx\le b}={\bf1}_{x\lt b}+X(hx).
```

At the cut its source is last. Else the formula is immediacy with the anchor $b$ included. Summing within the class and cancelling leaves exactly the contribution $`x=b`$ on the left. Thus $`[{\bf1}_{x\sim b}X(x)]=1`$. This holds also when the strip of $b$ was initially unobserved by summing out its trial readings. Applying this normalization in (2) gives $`w^2=s^2`$, so $`w=s`$. It now costs just one name to sum in the first column of any class and then project back.

The horizontal comparisons are preserved by a vertical move. With $b,vb$ retained, compare the tests $`x\lt b`$ and $`vx\lt vb`$. Their changes agree on horizontal steps by the formula above and injectivity. They agree at $X$. A disagreement would be invariant off the cut and avoid it, excluded by the same strip calculation.

## Observation cost and adverse cases

All statements concern tuples with room for the indicated tests. For a violation read with at most $p$ roots including its paths, allow $`10^4(p+L+1)`$ extra names for this proof. Equation (1) uses two copies of its paths plus a paired root and one local rule test at a time. The short list uses two paths of at most $`2L+1`$ each. The strip and comparison arguments need fewer than forty trial strips simultaneously, including a retained discrepancy, endpoints and their neighbours, each using up to $`2L+1`$ names. Diamonds and tail queries use fewer than fifty additional centres one test at a time. No number of names proportional to the number of summands is charged.

In the [exchanged-join construction](https://github.com/amcnamara/research-complexity/blob/bc9d0d4f3c6bcc03b3f37e89d51429bb19a45817/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-scans/seam.md) the first column in the Split region has a fixed cycle avoiding $Y$. Use membership in that set of names at $X$ as the error in (1). Testing a single edge at a time suffices. The cycle need never be observed in full. Independently, if two distant centres tie, switching the join at just one of them must respect that same tie between their successors and the reflected comparison between predecessors. An involution preserving just the two named balls need not preserve this four-centre event. Equation (1) also handles randomized joins whenever a bounded invariant witness is available. It does not assume that any particular hidden permutation is fixed.

A skipped horizontal anchor would break the last displayed identity on the offending edge. Vertical immediacy was never supplied or used here. A separate time measurement is needed before testing skipped **vertical** anchors.
