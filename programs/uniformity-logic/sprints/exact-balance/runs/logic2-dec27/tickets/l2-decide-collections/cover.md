# A bound for separately corrupted collections

DECIDE · [Decision obligation](../../../../../../OBLIGATIONS.md) · [Formal checks](Cover.lean) · candidate for independent review

**Conclusion.** The supervisor's difficult-label argument works. With $m$ collections of $W$ disjunctions, $E$ arbitrary errors per collection and $`L=\lfloor W/(2E+1)\rfloor`$, the recoverable support size is at most $`2L\sqrt m`$ when enough labels remain after at most $`mL`$ exclusions. In the assigned range this gives exponent $`\gamma+\sigma/2`$. The same bound applies to arbitrary monotone rows under the intermediate-reply model below. With exact full-or-empty inputs, monotone rows can escape this argument.

## What the decoder knows

This continues the [finite experiment after equation (17)](https://github.com/amcnamara/research-complexity/blob/e3d8d2959628d43d981375fce23feaca89a7e561/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-batch/batch.md#a-matching-exponent-for-one-collection-of-disjunctions). Fix $N$ labels in $X$, $`m\ge1`$ collections, at most $W$ binary rows per collection, and $`E\ge0`$, all integers. The layout is fixed before seeing any support or reply. Row positions count with multiplicity. We may pad shorter collections with constant zeros. A column $`C_j(i)`$ is the set of row indices in collection $j$ whose pools contain label $i$. On full set $`S\subseteq X`$ and all other labels empty, the set of positive row indices is

```math
 F_j(S)=\bigcup_{i\in S} C_j(i).
```

Require exact recovery for every $`|S|\le d`$ with $`1\le d\le N`$, under every pattern of at most $E$ flipped bits **separately in each collection**. The decoder knows the layout and the reports. It has no additional information about $S$. Computation is unrestricted within this finite comparison. Two clean inputs can yield a common report precisely when their distances are at most $`2E`$ in **every** collection. Necessity is the triangle inequality. For sufficiency split each collection's differing positions into two sets of size at most $E$, taking the first vector's value on one and the second's on the other.

For **intermediate replies** take mandatory and possible sets $`H\subseteq S\subseteq X`$, $`|S|\le d`$. Allow as clean output any vector between $`F_j(H)`$ and $`F_j(S)`$ in the coordinatewise order, independently in each position. Then apply the same flips. Equivalently at most $E$ positions per collection can violate a forced bit. The decoder must output a set containing $H$ and contained in $S$. Here we also allow any fixed monotone Boolean functions in the rows, so $`F_j`$ need only preserve inclusion. This interval convention deliberately allows even repeated unforced positions to disagree. It matches the conservative guarantees used for [pooled tests](https://github.com/amcnamara/research-complexity/blob/e3d8d2959628d43d981375fce23feaca89a7e561/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-batch/batch.md#the-bit-read-at-a-row). It is a separate assumption when considering other observations.

## The supervisor's masking argument

For a support $B$ missing $i$, put $`U_j(i,B)=C_j(i)\setminus F_j(B)`$. These are exactly the rows that change on adding $i$ to $B$ for disjunctions. The key fact is that adding competitors only shrinks $`U_j`$.

**Finite lemma.** For any integer $`1\le p\le N-mL`$ there exist $`i\in X`$ and $`B\subseteq X\setminus\{i\}`$ such that

```math
 |B|\le h(p)=p-1+L\left\lfloor\frac{mL}{p}\right\rfloor,\qquad
 |U_j(i,B)|\le 2E\quad\text{for every }j. \qquad (1)
```

1. For any subset $P$ and collection $j$, at most $L$ labels $`i\in P`$ have more than $`2E`$ incident rows unique within $P$. The row sets $`U_j(i,P\setminus\{i\})`$ are disjoint as $i$ varies. Each such label needs at least $`2E+1`$ of the $W$ positions.
2. Say $i$ is difficult in $j$ if **every** set of at most $L$ other labels leaves more than $`2E`$ rows in $`U_j(i,\cdot)`$. If $`L+1`$ labels were difficult, take them for $P$ in step 1. Each has only $L$ competitors within $P$. This contradicts the bound. Remove the union of difficult labels over collections from consideration as choices of $i$. At most $`mL`$ labels are excluded. They remain available as competitors.
3. Choose any $p$ remaining labels for $P$. By step 1 there are at most $`mL`$ pairs of a member of $P$ and a collection with more than $`2E`$ unique rows for that member. Some $`i\in P`$ has at most $`\lfloor mL/p\rfloor`$ such collections.
4. Start $B$ at $`P\setminus\{i\}`$. In each of these exceptional collections the chosen $i$ is not difficult. Take a set of at most $L$ other labels leaving at most $`2E`$ rows there, and adjoin it to $B$. Different collections may use disjoint sets of competitors. Their **union** works because all of them omit $i$ and uncovered rows only disappear. Counting even repeated competitors at full cost gives (1).

The supervisor supplied steps 1–4 and the balancing choice of $p$ in the assignment. [Cover.lean](Cover.lean) proves the joint existence statement `mask`, using `unique_count`, `difficult_count`, `pivot` and `decreasing`. There is no assumption that the covers can be found from the replies.

For exact disjunctions the inputs $B$ and $`B\cup\{i\}`$ now coincide up to the allowed flips, so **$`d\le h(p)`$** is necessary. For the intermediate convention already **$`d\lt h(p)`$** is necessary, as shown next.

## When higher positive certificates cannot help

For any monotone layout under the intermediate convention, take the singleton columns $`C_j(i)=F_j(\{i\})`$. A necessary condition is that for every $i$ and every $`B\subseteq X\setminus\{i\}`$ of size at most $d$, some $j$ satisfies

```math
 \left|F_j(\{i\})\setminus F_j(B)\right|\gt2E. \qquad (2)
```

Compare the input $`H=S=\{i\}`$ with $`H=\varnothing,\ S=B`$. These demand opposite answers at $i$. For the second input the intersection $`F_j(\{i\})\cap F_j(B)`$ is a legal clean vector since both sets contain $`F_j(\varnothing)`$. If (2) fails for all $j$, this vector and the first clean vector permit a common perturbed report in every collection. This is exactly where an unforced reply may hide a difference. See `common` in [the formal check](Cover.lean).

By monotonicity $`F_j(B)`$ contains the union of the singleton columns at labels in $B$. Thus the left side of (2) is at most the count of uncovered singleton-column rows in (1). This inclusion is `singleton` in the formal check. If $`h(p)\le d`$, (1) contradicts (2).

In fact (2) is sufficient as well. Given the sets $`Y_j`$ of received ones, keep label $i$ exactly when

```math
 |F_j(\{i\})\setminus Y_j|\le E\quad\text{for all }j . \qquad (3)
```

Every mandatory label passes. For a label outside the possible set take $`B=S`$ in (2). More than $`2E`$ of its singleton ones are forced to zero in one collection, so at least $`E+1`$ are received as zero. This rejects the label. Replacing the original rows by disjunctions on their singleton columns preserves the singleton values and can only decrease the upper vector on $B$. Consequently any successful monotone interval layout gives a successful disjunction layout at the same parameters, even with unbounded positive certificate width. A function with positive sufficient certificates on all true supports is monotone because every such certificate survives enlarging a support.

## Range and boundaries

If $`L\ge1`$ and $`N-mL\ge\lceil L\sqrt m\rceil`$, choose $`p=\lceil L\sqrt m\rceil`$. Then

```math
 d\le h(p)\le p-1+\frac{mL^2}{p}\lt 2L\sqrt m . \qquad (4)
```

For $`0\lt\gamma\lt1/2`$, $`0\lt\sigma\lt1-\gamma`$, $`m=O(N^\sigma)`$, $`W=\Theta(N)`$ and $`E=\Theta(N^{1-\gamma})`$ we have $`L=\Theta(N^\gamma)`$ and $`mL=o(N)`$. There is room eventually, so $`d=O(N^\gamma\sqrt m)=O(N^{\gamma+\sigma/2})`$. This refers to the true separate budgets. Charging $`mE`$ unrestricted edits on the concatenation would change the experiment.

* With $`L=0`$ no collection can distinguish even the empty set from a singleton under these errors. Equation (1) with $`p=1`$ agrees.
* If every label is difficult somewhere then $`N\le mL`$. The exclusion step can genuinely run out. Conversely whenever $`N\le mL`$ assign each label to one of the collections with at most $L$ assigned per collection. Repeat its private singleton $`2E+1`$ times there. Every label is difficult somewhere and majority recovers every support, also with intermediate replies in the sense of the interval requirement. No bound (4) is asserted without its room condition.
* The exact-support obstruction considers two supports differing by one label. For monotone rows that contain multi-label terms the newly turned-on rows can **increase** when competitors are added. Without the interval requirement (2) no longer follows from recovery. For example the row $`x_i\land x_j`$ is insensitive to $i$ on the empty support and sensitive on $`\{j\}`$.

There is no step from this finite bound to an unrestricted deterministic time lower bound. A description might directly expose a sparse pattern such as the powers of two. The easy scaled positive squares in the sprint can also be recognized by divisibility and an integer square test.
