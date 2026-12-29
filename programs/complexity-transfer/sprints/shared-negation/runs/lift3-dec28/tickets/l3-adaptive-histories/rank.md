# A necessary rank on the actual shared computation

There is a version with **no read, proof width or prior port hypothesis**. It gives a lower bound on a matrix resource of the implementation. A restriction on that resource then gives a lower bound on negations. The resource is evaluated on one fixed circuit, with its actual inputs to the upstream NOTs included. Even if some old proof would fail, the gates can supply a different proof for the mixed input.

## Terminal histories

Keep the [same experiment](merge.md#common-experiment). Use the basic dimensions there with $`\rho=1/20`$, or the [larger range](scaling.md#how-many-stages-fit) under (6) with its $`\rho`$ and $m$. Only one specified perfect matching is needed within the list. Take $H$ bounding strict changes of the actual word on positive chains, $D=H+1$ in range and any positive integer $k$ at most polylogarithmic in $P$. Suppose

```math
 6kD\le g.
 \qquad (9)
```

At each base there exists a step $`j\lt D`$ and a history $A$ on at most $j$ copies with $`|A|\le6kj`$ such that no addition of at most $6k$ doubles in **any one** untouched copy changes the word. Otherwise start with the empty history and repeatedly choose such a change, contradicting $H$. Call such a choice terminal. Different bases can stop at different steps.

Select any fraction at least $`P^{-b}`$ of bases, for fixed $`b\ge0`$. At each select just **one** terminal choice, any untouched copy and a matching there. Record $t$ and any [allowed sets of required indices](merge.md#a-certificate-that-can-be-combined) $`J_0,J_1`$. They always exist, for instance take all bits with their respective values. Use the positive AND of the continuation and all inputs to the NOTs indexed by $`J_0`$, with recorded bits in $`J_1`$ clamped high and all others clamped low. Call this positive function $Q$. Use the same paid substitutions as in the experiment. The only extra operation for the test is the virtual AND. In particular, zero NOT outputs without a certified high input cannot be used to justify a required one through an unchecked dependency.

For each such donor $x$, cover the ordinary positions in its chosen copy by two sets $`R_x,B_x`$, allowing overlap. At least $m$ matching edges must each have one red-only and one blue-only endpoint. This can always be achieved by orienting the matching. Make all choices before comparing pairs.

## A directed test

Group by step, chosen copy, all base bits outside that copy, history **size**, matching, word and index sets. Within each group form a square Boolean matrix $C$ on the chosen donors. Evaluate $Q$ on the following raw inputs for row $x$ and column $y$.

* Outside the chosen copy take the row alone, with **its** history and padding.
* At information leaves and the common parity take the union of the two donors' menus. Keep all other fixed menus.
* At ordinary leaves use the row tuple on $`R_x`$ and the column tuple on $`B_y`$. Use their union if both apply and the empty menu if neither applies.

This is a computation with clamped bits. No promise is needed on these raw masks themselves. $`C_{xx}=1`$ by the choice of the index sets and the full diagonal menus. Let $r(C)$ be the least rank over the rationals of a matrix $`M_C`$ satisfying

```math
 (M_C)_{xx}\ne0,\qquad
 C_{xy}=0\ \Longrightarrow\ (M_C)_{xy}=0.
```

Nonzero weights may have either sign. Off-diagonal successes need not receive weight. In particular, a partition into $r$ labels with every ordered pair in each class passing gives $`r(C)\le r`$ by summing the class squares. The same estimate holds for $r$ all-one rectangles covering the diagonal.

**For every choice above, some group has**

```math
 r(C)\ge P^{\rho k-b-9}.
 \qquad (10)
```

The same conclusion holds even for the largest rank needed on a single center within a group, as defined below. There is no charge here for reporting the histories to a decision circuit. They are used to specify its test inputs.

## Proof

At each donor retain $m$ split edges. As in [the one-history argument](merge.md#why-one-past-suffices), take every $k$-subset $F$ of these edges and record the center obtained by flipping those information bits. Fix a center within a group. A donor in this slice determines its flip set, and vice versa.

Take any ordered pair $(x,F),(y,E)$ in this slice, and put $`l=|F\setminus E|`$. At an edge in $`F\setminus E`$ pin the blue-only endpoint of the row to the column value. At an edge in $`E\setminus F`$ pin the red-only endpoint of the column to the row value. Use the union elsewhere in this copy. Keep the row history alone. Pad by the ordinary rule for $`|A|+4l`$ doubles to obtain $Y$. This contains the whole raw input used for $`C_{xy}`$. For example, at the first kind of pin the row cannot supply a conflicting ordinary tuple. Empty menus cause no difficulty.

The larger positive $W$ with all $6l$ differences doubled and the same past has actual word $t$ by terminality at the row. If $`C_{xy}=1`$, positivity gives all joint high proofs on $Y$ with the stated bits clamped. The [signed induction](merge.md#substituting-the-physical-producers) now gives actual acceptance on $Y$. At each required zero the high input proof uses only earlier certified ones. At each required one all incoming zeros of the word are certified, so the actual input to that gate stays below the low input on $W$. This remains valid after any number of earlier resets. For odd $l$, the common equation and the $2l$ pinned ordinary equations give an actual negative in the disagreement, a contradiction. Thus $`C_{xy}=0`$ whenever $l$ is odd.

On this slice take a fitting matrix and multiply it entrywise by

```math
 \prod_{i=1}^{\lfloor k/2\rfloor} (|F\setminus E|-2i).
```

The product matrix is diagonal and has nonzero diagonal. Each displayed factor has rank at most $1+n/2$ by expanding the intersection of two $k$-sets. The entrywise product of matrices of ranks $r,s$ has rank at most $rs$, by multiplying the two sums of rank-one matrices. If $`r_*`$ is the maximum of the minimum fitting ranks of these slices, there are at most $`r_*(1+n/2)^{\lfloor k/2\rfloor}`$ donors per slice. Restricting a fitting matrix never increases its rank.

Count the centers and exterior base strings together. For a fixed copy they give just the number of all bases. Writing $M$ for the number of copies as before, cancellation gives

```math
 P^{-b}\binom mk\le
 DM(g+1)2^{3q}T r_*(1+n/2)^{\lfloor k/2\rfloor}.
```

The prefactor on the right before $`r_*`$ is at most $`P^9`$ since $`DM\le P^3`$, $`g+1,T\le P`$ and $`2^{3q}\le8P^3`$. The [binomial ratio](scaling.md#how-many-stages-fit) is at least $`P^{\rho k}`$ at the specified dimensions. This proves (10).

## Consequences

1. Suppose a choice as above achieves $`r(C)\le P^\lambda`$ throughout for polylogarithmic $`\lambda\ge0`$. Taking $`k=\lceil(\lambda+b+20)/\rho\rceil`$ excludes (9). More precisely one needs this hypothesis only if (9) holds, for the terminal histories at this $k$. Thus $`g+1=O_b((1+\lambda)(H+1))`$ with constants also depending on the fixed dimensions. Use $`F=1+\lambda`$ in [the NOT bound (8)](scaling.md#consequences-for-one-implementation). Even the terminal condition only concerns one chosen history per selected base.
2. The [producer condition](merge.md#a-certificate-that-can-be-combined) implies this rank hypothesis. Assign each split endpoint only to its certified color and all unsplit positions to both. A common crossing record gives a block of ones. The [physical induction](merge.md#substituting-the-physical-producers) works already at the raw test input, since padding sizes agree and all raw extra demands from the blue proof are absent. In this deduction even the producer, [width](width.md), [read](extraction.md) and [partial sharing](sharing.md) assumptions need only hold at chosen terminal histories. To deduce the read condition by averaging across copies, retain its requirements on the selected untouched copy.
3. **Conversely, keep only the circuit and stage hypotheses.** Let $`N\le\ell-S+O(1)`$ for $S$ growing, $S=O(L)$, and use the most frequent configuration in (8), where $`N\ge u+q`$, $`D=H+1\le2^q`$ and $`L=\log_2\ell`$. Then $`(g+1)/D=\Omega(2^S)`$. Taking $k$ a small constant times $`2^S`$ rounded down gives (9). Some actual clamped computation on these tests requires fitting rank $`P^{\Omega(2^S)}`$. This holds at each fixed gate degree and on any subsequence within the stage range, for every selection on the indicated fraction. In particular the halfway and endpoint savings force exponents of order at least $`\sqrt\ell`$ and $`\ell`$, respectively. Larger savings imply every such truncated test. This is a necessary matrix cost, with no upper bound of the required kind inferred from polynomial size alone.
4. A physical interpretation uses two parties holding row and column, both knowing the group and the circuit. A deterministic computation of $C$ using $z$ transmitted bits gives at most $`2^z`$ accepting rectangles for a protocol tree with labeled leaves. Each transcript fixes independent conditions on the two private inputs. The same rank bound holds for any diagonal cover by that many rectangles. For example, place raw contributions and gates on the two sides, join the two contributions to a shared raw port by OR where necessary, and send each distinct wire crossing the partition once in topological order. Include any crossing needed for the joint answer. A result held privately can be announced for one extra bit. Thus under the saving in item 3 some slice requires $`\Omega(\ell 2^S)`$ such bits, including any sent raw contributions. This counts communication across the partition. It does not multiply the physical gate charge by fan-out.

The [controls](comparison.md) separate this matrix condition from a count of labels and also show why one cheap common producer need not have small fitting rank.
