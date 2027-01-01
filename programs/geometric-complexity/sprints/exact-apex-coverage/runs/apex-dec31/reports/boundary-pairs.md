# Separating wall values from the comparisons that supply a slope

**Supervisor candidate for [signed reuse](../../../../../OBLIGATIONS.md).** Suppose an exact cover has $g$ maxima and its values on the high boundary have rank $r$ modulo raw prices. One can move all $`g-r`$ comparisons dependent in value behind the other $r$, make those $`g-r`$ comparisons parallel, and recover coverage with **at most one extra maximum**. The extra comparison can be necessary for a fixed initial graph. Keeping the order gives an exact criterion with no increase in the maximum count. One running signed sum, zero on the entire boundary, preserves the effects of the dependent comparisons needed for coverage.

This gives a restriction on *every* comparison minimum, even when none of the comparisons to be removed are terminal. If removing $j$ of the dependent comparisons leaves marks missing on just one label, a minimum must have $`j\le2`$. Both full wall rank with height readings and irredundancy under simultaneous pruning permit such waste. The unrestricted lower target remains open.

## The data on the boundary

Use the [sprint model](../../../SPRINT.md). Write $`D=1+k(k+1)/2`$, $`H_x=(1,-p(x))`$ for singleton and distinct pair coordinates of a binary word, and $`h_x(w)=H_x\cdot w`$. The boundary consists of real prices with every gap nonnegative and some gap zero. A simple wall has exactly one zero gap. Require a nonpoint face at a physical maximum everywhere on each simple wall except the proper equality cuts between vertices within any one wire. Inputs are price coordinates and zero, with physical binary additions and maxima charged once, unrestricted depth, reuse, repeated inputs and unused gates. There is no output. Write $M(k)$ for the minimum number of maxima and $L(k)$ for the total gate minimum.

For counting maxima use rational signed expressions. A comparison takes two linear forms of the raw prices and earlier comparison values. The [two-slot realization](wall-rank.md) clears positive denominators and represents a signed difference by two physical wires. At equal scales the comparison is

```math
                  \big(\max(u^++v^-,v^++u^-),\,u^-+v^-\big).
```

It costs one physical maximum. If all earlier faces are points, the gap and its slope are exactly the scaled signed differences. In particular a tie with different local height slopes gives a genuine contact. If all tied differences of the two input slopes are zero and earlier faces are points, the physical face is a point. Signed shifts therefore do not supply free bends. We account for sums below.

Choose a graph $B$ of $r$ comparisons whose values on the whole boundary are linearly independent over the rationals modulo raw prices. A **pair** is two rational linear forms $f,g$ in those raw and comparison values satisfying, everywhere on the boundary,

```math
                           f\ge0,\quad g\ge0,\quad fg=0.                \qquad (1)
```

It corresponds to the comparison $`\max(-f,-g)`$, of value zero there. For an ordered list interleaving the pairs and $B$, only columns of $B$ preceding a pair may occur in its forms. The unmodified comparisons in $B$ do not use the pairs.

Consider open patches of simple walls missed by $B$. All wires of $B$ are locally linear there. Subdivide to fix the choices of $B$ and the tight slots of every pair, omitting proper cuts. A tight slot means a zero value. On each patch its ambient slope is a multiple of $`H_x`$ since the local form vanishes on the wall. Call a pair **marked** there if a tight slot has nonzero height slope. Call it **separating** if both slots are tight with different height slopes. A tie of a basis comparison refers just to its two input values agreeing, even if the unmodified slopes coincide.

**Ordered criterion.** The least possible $`r+t`$ over such bases and interleavings of $t$ pairs is exactly $M(k)$ if we require the following condition on each missed patch.

* A pair separates there, or
* some marked pair occurs strictly before a tied comparison, which may be another pair or a comparison of $B$.

All marks and ties in the condition are tested on the unmodified data. A single graph must work on all patches. We can use finitely many records, one per label and ternary choice pattern. At a tie either choice gives the same restriction to the wall. Before the first genuine bend the ambient slopes also agree. Thus the surviving open records suffice by linearity. Coverage on dense open patches implies coverage on the required set by closedness of positive exposed height width for a finite graph. Indeed take the finite union of closed attainment conditions for two vertices of different heights at some maximum. At a generic price every nonzero tied difference has nonzero height.

### Necessity

In the original physical order retain a maximum as a basis value just when it increases boundary value rank. Express every wire value in raw and preceding retained values on the boundary, taking each retained output as its own column. At a retained comparison use the expressions for its two inputs in $B$. These choices reproduce all the required boundary values by induction.

For a dependent maximum with boundary expression $l$ and input expressions $u,v$, enter the pair $`(l-u,l-v)`$. It satisfies (1). In the original graph the difference between this gate and the expression $l$ evaluated on the actual retained wires is a residual of value zero on the boundary. Before substituting the residuals, every input expression is its chosen boundary expression plus a linear combination of earlier residuals. This follows by expanding additions and writing each dependent comparison as its expression plus its residual. The expressions for sums can be chosen by addition.

On a missed patch of $B$, before the first mark all those residuals also have zero slope. In fact the earlier retained slopes agree with $B$ by induction, and every attaining slot at an unmarked pair has slope zero. A first mark can give a bend immediately only if it separates. Otherwise a later tie is necessary, since subsequent strict comparisons cannot create a first bend. If there is no mark at all the original graph misses this patch. This proves necessity, including when several original comparisons could serve a patch.

### Sufficiency with one running sum

Start a signed sum $A$ at zero. At **every** comparison add $`\eta A`$ to the left input. At a basis step keep the new output for its later uses. At a pair step write $R$ for its modified output and replace

```math
                                A\ \longleftarrow\ A+\gamma R.         \qquad (2)
```

Use fresh integer coefficients at each step, common to all prices. Inductively on the boundary the basis values are unchanged, every $R$ is zero, and $A$ is zero. In particular the tie schedule is unchanged. On a patch where a bend has already occurred no further condition is needed, since every physical wire counts.

At a still flat patch write $a$ for the current height slope of $A$. When $`a\ne0`$ and the current comparison is tied, exclude the one value of $`\eta`$ that equates the height slopes. Thus every such patch now has a bend. For a still flat patch at a pair step let $d$ be the height slope of $R$. For $`d\ne0`$ exclude $`\gamma=-a/d`$. This keeps every nonzero $a$ nonzero and registers every first nonzero $d$. At each step a finite list of exclusions suffices. Among integers from zero to the number of exclusions there is an allowed choice. For this induction retain all patches up to their first bend, including ones on which the unmodified basis will bend.

Until a nonzero slope is registered or a bend occurs, the modified basis slopes equal the original ones. Indeed $A$ vanishes on the open patch, so zero height slope there means zero ambient slope. At a first mark either the pair separates or every attaining input has the same nonzero height slope. In the latter case the update registers it. Any later tie therefore suffices. On a patch already covered by $B$ apply this argument up to its first genuine basis bend. Either a registered slope makes that tie effective or the unchanged earlier slopes give the original bend. This proves sufficiency on all patches, including the ones already covered by $B$.

**Sum costs.** At most $`2^k3^{r+t}`$ records are needed for these choices. Thus $`O(k+r+t)`$ bits suffice for each multiplier in (2) and each input change. For a graph extracted from physical size $s$, each rational expression can be taken with polynomial bit length. On every original open choice record use tangent vectors $`e_j+p(x)_j e_0`$ to represent equality of values on the wall. The integral entries have magnitude at most $`2^{s+1}`$ by induction on physical slopes. These finitely many rows characterize equality on the boundary by continuity, including multiple ties approached by penalizing Hamming distance from a tight word. With $`P=D+g`$, independent minors give numerator and denominator lengths $`O(P(s+\log P))`$ by determinant expansion. Use these expressions also for the two arms of every basis gate and the pair forms. Forming differences or adding the coefficients in (2) keeps polynomial bit length.

For clarity, with input coefficient lengths at most $u$ in the resulting signed description there are $`O(P^2)`$ occurrences, including updates. The product of all denominators has $`O(P^2(u+1))`$ bits. Use successive powers of this product as positive scales in topological order, including signed sums as steps. Each coefficient multiplier then has $`O(P^3(u+1))`$ bits. Binary additions and doublings cost $`O(P^5(u+1))`$ gates in total, a loose bound. Every comparison still uses one physical maximum. This controls the overhead from a supplied graph. The minimization over arbitrary rational data by itself imposes no bit bound in $k$.

## Rearranging the comparisons

For fixed $B$ let $`\tau(B)`$ be the fewest pairs satisfying (1) such that at least one pair is marked on each missed patch. They may use the entire basis. This is finite since $`(h_x,0)`$ suffices for label $x$. Put $`F(k)=\min_B(r+\tau(B))`$ over independent bases, allowing the empty one. Then

```math
                       F(k)\le M(k)\le F(k)+1.                          \qquad (3)
```

Necessity follows from the ordered criterion. For the upper bound put all pairs after $B$, leaving their inputs unchanged. Apply just the updates (2) to their outputs, then compare the final sum with zero. A marked pair either already bends or contributes a nonzero derivative to the sum. The same finite avoidance in (2) preserves a nonzero derivative once present. All pairs are parallel, with just one subsequent maximum. The sum costs still obey the preceding bound. This works for the pairs extracted from **each** original graph, with the same value rank, regardless of how often their outputs were reused.

### Why the last comparison can matter

For $`k=2`$ the four independent raw gap forms $`u,v,w,z`$ give linear coordinates. Use the [two-ray expression](../tickets/ac-escape-pruned-rank/pruned-rank.md) from ESCAPE,

```math
           J(x,y)=4(x+y)-|x-3y|-|y-3x|,\qquad V=J(J(v,w),z).
```

Take as $B$ the four maxima for these absolute values. Their boundary values are independent modulo raw forms. On the open part $`u=0`$, first vary $z$ with $v,w$ fixed and positive. The two outer changes occur at distinct positive locations and force their coefficients in a relation to vanish. Varying $v$ then does the same for the inner two.

For positive inputs $J$ is positive, and at a zero input with the other positive it is locally eight times the vanishing input. Thus $`(u,V)`$ satisfies (1) and marks every missed patch. There are open misses on all four walls and $`\tau(B)=1`$. But one further comparison of sums cannot complete this fixed $B$. Its signed gap is $`c u+W(v,w,z)`$. On $`u=0`$ it must vanish for all positive triples by density, with $`c\ne0`$ to have a bend. On $`v=0`$ it must vanish on an open set with $u$ free, forcing $`c=0`$. Hence two further maxima are necessary and sufficient. This shows sharpness for a fixed prefix only. It does not assert a strict gap in (3).

## What a true minimum must pay

Take any comparison minimum with its extracted $B$ and $t$ pairs. Delete a set $I$ of $j$ pairs. Let $`U_I`$ be the missed patches of $B$ where **every** marked pair belongs to $I$. Let $`C_B(U_I)`$ count the least number of comparisons in a fresh single layer of sums of $B$ and raw prices serving that subfamily, as in the [linear criterion](shared-layer.md). No sign condition is required of those gaps. The cost is zero on the empty subfamily. Then

```math
                  C_B(U_I)\ge j-1,\qquad t-1\le\tau(B)\le t.            \qquad (4)
```

Indeed keep the other pairs in parallel, use the one final sum comparison for their marks, and use the fresh layer for $`U_I`$. If the first inequality failed this would use fewer than $`r+t`$ maxima. The second follows by replacing the whole list using (3). In particular at least $`j-1`$ different labels must occur in $`U_I`$ since one raw comparison covers one label. Neither the physical ancestry of the removed gates nor their positions in the original order are charged again.

There is a quantitative version. For $`2\le n\le k`$, assign the patches of $`U_I`$ to $q$ proposed comparisons. If $`r+t-j+1+q\lt M(n)`$, the assignment must have at least

```math
                \frac{1}{r+2}\sum_{i=0}^{k-n}\binom{k}{i}              \qquad (5)
```

monochromatic failed sets of at most $`r+2`$ patches, with pairwise disjoint sets of labels. As in the [packing argument](shared-layer.md#what-a-minimum-forces-after-dropping-positions), take a maximal such collection and remove its labels. All remaining colors admit a comparison. Together with the kept pairs and sum comparison, the same graph now covers every remaining label. Fewer removed labels than the numerator of (5) leave a full projection onto some $n$ positions by the [Sauer bound used in the trace test](../tickets/ac-charge-pruning/traces.md). Set omitted prices to zero. At a simple smaller contact take any surviving full lift, approach on that simple wall and pass to a finite attaining pair of slopes with nonzero height difference. This difference survives projection. All signed expressions still cost the same number of maxima. This contradicts the hypothesis on $M(n)$.

## A local bound at arbitrary depth

The ordered criterion also yields a bound on a **chosen set of open patches**. Take one nonempty relatively open patch on each of $N$ distinct simple walls. Suppose an initial graph has the same fixed point slopes on all these patches. Let $g$ count *all* further maxima, $r$ be the rational value rank added modulo raw prices on these patches alone, and $`t=g-r`$. If the continuation covers them, then

```math
  N \le \begin{cases}
         t\,2^r & t\ge1,\\[0pt]
         2^{r-1} & t=0,\ r\ge1 .
        \end{cases}                                                   \qquad (6)
```

With no comparisons there is no contact. There is no bound on the number of stages, widths, or later ancestor counts in (6). The rank here uses actual value columns on the selected patches. It can be smaller than rank on the entire boundary.

Take the basis in physical order on this restricted domain. The initial graph contributes just raw linear forms. The necessity proof above works unchanged because the equalities and inequalities it needs hold on these patches. Pick a smaller generic open record in each patch, avoiding all proper cuts. Follow the binary choices of the $r$ unmodified basis comparisons on these records. Stop following a label at its first genuine basis bend. Each prefix fixes a single linear form for the next gap.

* A nonzero gap form producing a bend must be proportional to that label's normal. It accounts for just one label at this node. All other labels here proceed to the same child since their prices are strictly on the high side of this wall. Reserve the unused child for the label just counted.
* For a gap identically zero, send all labels to the first child. The entire second subtree is unused. Otherwise follow the strict choices.

At a leaf the pair slots are fixed linear forms. If three or more labels reach it, each pair has at least one slot identically zero as a linear form on ambient prices. Otherwise two nonzero linear forms would vanish between them on open patches of three distinct walls, contrary to their distinct normals. Hence each pair can mark at most one label there. This bounds leaf occupancy by $t$ whenever $`t\ge2`$. Counting up to $t$ labels per binary string also pays for the reserved children. Unused children with empty records can be treated as empty subtrees.

For $`t=1`$ at most two labels reach a leaf. If two do, the single pair cannot separate on both, since its difference has just one fixed slope. By the ordered criterion there must be a later tied basis comparison on one record. Its gap must be identically zero at that prefix, or that label would have stopped there. Charge the second label to the string obtained by flipping the first such zero-form choice, keeping the suffix. These strings are distinct since their first departure from the occupied tree identifies the flipped bit. They cannot be reserved for a nonzero gap. This proves the first line.

For $`t=0`$ there are no surviving leaf labels. A tree of one remaining level takes at most one label. At each further level it can split into two subtrees or take one label and have just one remaining subtree. Induction gives the second line of (6).

For example take the [BUILD middle-layer region](../tickets/ac-build/repairs.md#one-region-for-the-whole-middle-layer) at `295ad06ef56a1fa1d7df17912c4d9484b592f5d0`. At any fixed precision, even with any finite collection of two-coordinate subgraphs, one open linearity region meets all $`N=\binom{k}{\lceil k/2\rceil}`$ walls of that layer. The center has gaps given by the product of an ordinary and a perturbed weight difference and each patch comes from a small Hamming perturbation. Thus $`r=0`$ forces at least $N$ new maxima **even with arbitrary dependencies among them**. More generally a polynomial number of further maxima requires $`r\ge k-O(\log k)`$ on any such selection of patches. This is a local requirement on repairs. Large rank and a polynomial continuation remain compatible with (6).

## Full rank and compulsory comparisons can still waste one label

Here is a separation for fixed original prices. For $`k\ge4`$ put $`m=\lfloor\binom k2/2\rfloor`$. Pair up $`2m`$ distinct weight-two labels into disjoint **pairs of labels** $`(a_i,b_i)`$. Their underlying bit positions may overlap. Write $`s_x=p(x)\cdot y`$. Use the $m$ comparisons $`V_i=\max(s_{a_i},s_{b_i})`$. For a label $z$ in pair $i$ put $`d_z=V_i-s_z`$. Add one terminal comparison per gap below, comparing its two signed sides.

* For each nonempty label $z$ use $`h_z+2d_z`$ if paired, and just $`h_z`$ otherwise.
* For every choice of one label $`z_i`$ from each pair use $`h_{\varnothing}+2\sum_i d_{z_i}`$.

There are $`g=m+2^k-1+2^m`$ maxima and $`O(k^2 2^k+m2^m)`$ additions by direct positive sums on each side. Omit unused additions. All terminal gaps are nonnegative on the high cone. For each nonempty simple wall the corresponding correction vanishes locally, since a paired label strictly beats its partner there. On the empty wall choose each attaining label. These terminals give exact coverage, with the height coefficient one, including by closure near internal ties.

Every branch correction vector is twice integral. After arbitrary simultaneous bypasses among the $V_i$, a terminal can therefore supply an open patch only of its own label. Its height coefficient is one and the Boolean normals distinguish the labels modulo two. Moreover the private pair price of each weight-two label forces every contributing correction to be zero separately if their sum is zero. Bypassing $V_i$ loses the opposite member's wall. The $V_i$ themselves have zero height difference. Every nonempty terminal is thus necessary. On the empty wall take all singleton prices negative and large in magnitude, then vary the small pair prices independently. Every one of the $`2^m`$ strict patterns occurs and forces its own empty-label terminal. Thus the whole graph is irredundant under simultaneous physical pruning.

On each forcing patch only one terminal can have different readings in a [stacked table](wall-rank.md). Subtract the two rows there to eliminate its coefficient in any relation. The $V_i$ are independent modulo linear functions by varying their private pair prices separately across a tie on the empty wall. Hence **every** original stacked table has rank $g$ modulo raw columns. Yet the boundary value basis consists precisely of the $V_i$, since on the boundary each terminal equals its larger side. Its pair can be taken as its displayed gap and zero. Removing all $`2^m`$ empty-label pairs leaves only the empty label to repair. One raw comparison suffices. The deficit from (4) grows as $`2^{\Theta(k^2)}`$.

This example is much larger than a minimum. It does not claim survival under all changes of coordinates. [ESCAPE's different example](../tickets/ac-escape-pruned-rank/pruned-rank.md), [independently confirmed](../tickets/ac-check-projection/review.md) at `5e96e5465b70c9aef832a035c4ad8de9f92d6b3b`, achieves that stronger pruning obstruction for a range of dimensions. Its large rank is already present in the values. Its rank prevents the same deletion argument from disposing of its expensive suppliers. Condition (4) does not pay for deleting value-independent columns of $B$.

## Scope and checks

Compared [boundary value rank](value-rank.md), [stacked rank](wall-rank.md), [terminal completion](shared-layer.md) and [physical pruning](../tickets/ac-charge-pruning/traces.md) on `156d7835884b4cc57ddcce82ba2fff2fa9b96600`. The earlier value argument used a first slope mismatch and two slots per dependent comparison. Here the full pair and the order of later ties suffice for a converse. The local bound (6) uses the same frozen region as BUILD but allows arbitrarily many stages subject to a bound on value rank. The fixed-basis fold is prior as credited above. The graph in the separation, the rearrangement, (4) and (6) are supervisor arguments with no independent verdict. Priority is open.

The three controls remain in force. Exact subtraction $`P+C=Q+K`$ gives no price for $Q$. Approximation at fixed precision can miss open patches at arbitrarily small positive margins. The argument permits a common final maximum, simultaneous witnesses, unused wires and arbitrarily many irrelevant breaks. It concerns real wall geometry only. No class implication follows.

[Lean](BoundaryPairs.lean) checks the local tie and update implications, the common scalar choice, the free coordinate and parity tests, the last arithmetic step of (4) and the tree capacity induction for (6). Ten Lean 4.19 axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. The [integer checks](boundary_pairs.py) cover 8,000 three-step slope records with common coefficients, 108 two-bit cases and 15,309 visits under 243 masks on the five-bit example. The slope records are local tests and need not all occur as actual prices. The geometric induction, rational realization, rank, asymptotics and projection arguments are written proofs. The only imported set-family bound in (5) is identified there.

```sh
D=programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/reports
python3 -B "$D/boundary_pairs.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/BoundaryPairs.lean")
```
