# One first maximum per dimension suffices on all generic flags

**Sharp failure of the proposed charge.** Fix a supplied valid $s$-gate graph in the [sprint model](../../../../SPRINT.md) with $`n\ge2`$, $`D=n(n+1)/2`$, $`N=2^n`$. Its input and output parity requirements, signed price domain, arbitrary depth and unlimited sharing are unchanged. At a cost polynomial in $`s+D`$ the number of distinct first-changing maxima, counted over **all generic centers of positive-dimensional target faces together**, can be made exactly $D$. This holds in **every** topological order of the same modified graph.

In detail there are fixed physical maxima $`h_D,\ldots,h_1`$ such that at every generic center of dimension $k$ the first gate with two exposed vertex residues is $`h_k`$. All physical gates preceding it are monochromatic there. On generic true edges $`h_1`$ is the only odd maximum, at the output. At triangles $`h_2`$ misses every true side and carries at least $`\binom N3`$ distinct odd internal lines in total. Requiring exponentially many such lines from first gates therefore still permits a single physical maximum to supply them.

The [full flag lemma](flags.md) proves the lower bound $D$ for every order on every valid graph. Thus the bound is tight as a count of **first indices**. This is a control on an already supplied graph. No bound on the cost of obtaining that graph, and no improvement in its size, is asserted. The extra comparisons in the proof have even total contribution to the final answer.

## Setting up the failure test

For the statement about the last gate take the [reviewed terminal form](../po-check-wall/review.md) at `56ca805054e5d2316c346e0f40436257aa7b86bd` as the supplied diagram $G$. That result on [this source](../po-edge/result.md) at `36f62235494ea83b670c2282df818456ce933f81` has a polynomial relative cost and guarantees even changes on **every** predecessor at every generic true wall. The tests for dimensions above one work on any supplied valid diagram, independently of its terminal property. Write $m$ for its number of maxima. All bounds below are polynomial in its physical size and $D$.

Use [the exposure conventions](flags.md#exposure-and-the-first-index). At a generic center $u$ of target face $A$ of dimension $j$, the space of differences of **all** exposed wires of $G$ is exactly $`W_A`$. Containment follows by genericity. The output contains a translate of $A$ in its exposed face by $`C_n+2Q`$. In particular $`r(u)=j`$ in the [rank lemma](guards.md). For positive $j$ the output changes there.

We prove the claims first on dense relatively open sets in each normal cone, allowing finitely many auxiliary exclusions. For any final physical graph the exposed faces of all its wires at a generic center persist on a relative neighborhood in the target cone. Indeed their differences belong to $`W_A`$ and the other vertices lose strictly. Thus statements about these faces and the first indices extend to every center generic for the final graph. A relative neighborhood includes the center itself. Claims about interior lines counted across triangles only need one such center per triangle.

### Choice of large constants

For every target face $B$, the space $`W_B^\perp`$ has a spanning set of integer vectors with coordinates bounded by $`D!`$. Solve the independent equations given by word differences using a nonsingular pivot minor. Give one free coordinate at a time its determinant and use Cramer's rule. Entries of the equations have magnitude at most one. Below call all integer vectors of sup norm at most $`D!`$ probes, including the unit axes.

Here is the basic precaution against accidental ties. Suppose $x,y$ are integer linear pieces and $J$ is a positive integer larger than $`|y(p)|`$ on every probe $p$. If $`Jx+y`$ vanishes identically on $`W_B^\perp`$, so do $x,y$ separately. Evaluate on the bounded spanning set and use integrality. Consequently an equality that fails this test can be excluded at generic centers of $B$. This also applies to any finite piecewise linear list by testing the possible linear pieces. When the small term or the large term is known to be nonzero at a center, the necessary identity is impossible for the pieces in question.

All constants can be taken with polynomial bit lengths. At each step only bounds on the **previously fixed** pieces are needed. With polynomially many additions, maxima and signed operations on integer data, a coefficient bound doubles at most once per elementary arithmetic gate. Fixed integer multipliers of polynomial bit length use polynomially many additions by doubling and summing. Evaluation on probes adds $`O(D\log(D+1))`$ bits to the bound. We use a fixed number of successive size bounds per dimension and independent copies of $G$ throughout. No enumeration of faces or pieces is paid or needed.

## A block for one intermediate dimension

Fix $`2\le k\lt D`$. We want the last maximum of this block to change at rank $k$, its predecessors to be quiet there, and the whole block to be quiet at ranks below $k$ on generic target centers. Write

```math
 R=R_k(u),\qquad B=R_{k-1}(u)
```

for the two even [rank guards](guards.md). Here $B$ denotes a scalar, no longer a face. At the nonzero centers of interest $`R\gt0`$, and $B$ is zero at rank $k$ and positive at lower ranks. All signed expressions use the two physical slots of the cited conversion. A signed comparison is a single maximum of cross sums. When it is strict or an identical tie in a neighborhood and all earlier slots are monochromatic, its slots are monochromatic too. In the identical case the cross sums agree as functions there. Every auxiliary expression required to have even coefficients uses doubled inputs from the start.

### Two close readings of the gaps

Number the gaps of $G$ by $`i=1,\ldots,m`$, with $`g_i`$ left minus right. Every reference gap row under any fixed choices has bounded integral coordinates. Fix a positive integral vector $v$ such that every nonzero formal gap row has nonzero evaluation on $v$. Powers of a base exceeding the coefficient bound suffice by the lowest nonzero digit argument. Choose an integer $H$ strictly greater than the absolute value of every such evaluation. Use the same shifts throughout the block,

```math
 z=Ku+2Rv,\qquad z'=(K+1)u+2Rv .
```

Choose $`K\gt12H+6`$ and large enough for the probe precaution with small term $`2n(v)R`$ for every formal gap row $n$. At a generic center of rank at most $k$ **neither shifted point is on any nonzero formal gap hyperplane**. Indeed a forced equality would require $`n\in W_A`$ by that precaution. But then $`n(u)=0`$ and $`2R n(v)\ne0`$. This protects even the comparisons of inactive copies. In each shifted copy all choices are locally strict or identical, so all physical slots through these readings are monochromatic. Shift inputs themselves use only linear terms and even signals.

At rank $k$, a nonzero gap at $u$ has magnitude greater than $`R/3`$. Each gap is Lipschitz with constant $H$ along $v$, by its piece slopes. Thus its shifted readings retain the sign and have magnitude greater than $`(2H+2)R`$. A tied gap selects the same reference pattern at the two shifts, breaking ties by $v$ and taking the right slot on identical forms. To see this, induct in physical order. The resolved choices of predecessors give a row $`n_i`$ with $`n_i(u)=0`$ at a tie. Its two readings equal $`2R n_i(v)`$, of magnitude below $`2HR`$, with the same sign. Zero means the row is zero. This establishes the induction. Take $`n_i=0`$ for all originally strict comparisons in the list below. The list spans $`W_A`$ by the row lemma, and some row has an odd coordinate.

### Selecting one odd row without an early odd switch

Only at rank $k$ do we need a selector bit. At scale $R$ the large-gap and positive-slot signals are respectively

```math
 \min(R,\max(0,2|g_i(z)|-(4H+1)R)),\qquad
 \min(R,\max(0,2g_i(z)-R)).
```

Use the separate copy on $`2z`$ for these expressions. It starts on doubled coordinates and even signals, so all its physical slopes are even. The bounds give stable Boolean values in a neighborhood at rank $k$, since nonzero small readings have magnitude at least $`2R`$. The zero readings are identical ties. Retain small rows and use the positive bits to propagate the reference choices. As in [the Boolean calculation](guards.md#the-rank-guard-is-an-even-expression-with-polynomial-cost), only a polynomial number of bits is needed. Let $`b_i`$ be the scaled bit selecting the first retained row having an odd coordinate. In the rank-$k$ neighborhood exactly one, indexed by $l$, equals $R$, and the rest are zero. Below rank $k$ this interpretation may fail. We use only that $`0\le b_i\le R`$ and that the signals are even there.

Put $`[x]_w=\max(-w,\min(w,x))`$ and define

```math
 \begin{aligned}
 U &=(2H+1)R+L B, & V_i&=R+2H b_i+L B,\\[0pt]
 Y_i&=[g_i(z')]_U-[g_i(z)]_U,
 & Z_i&=[g_i(z')]_{V_i}-[g_i(z)]_{V_i}.
 \end{aligned}
```

At **lower** rank, $`B\gt0`$. Choose the positive integer $L$ by the probe precaution for all possible equalities of a shifted reading to either signed threshold. The large term is $`\pm L B`$, with all remaining terms fixed before choosing $L$. Hence these equalities cannot be forced and are absent generically. The widths are positive. All comparisons implementing the clips are strict or pass identical expressions, including the outer maximum when the inner minimum selects the upper bound.

At rank $k$ the two widths at the center are either $`(2H+1)R`$ or $R$. Large readings saturate both with the same sign and the difference is zero. For a nonzero tied row the wide clips pass both readings and the narrow ones saturate both with the same sign. All these comparisons have strict margins. A zero row stays zero. Therefore on a full neighborhood of the rank-$k$ center, writing $w$ for its argument,

```math
 Y_i(w)=n_i(w),\qquad Z_i(w)=
   \begin{cases}n_i(w)&i=l,\\[0pt]0&i\ne l.\end{cases}
```

Indeed the two readings of a passed row differ exactly by its evaluation on $`z'-z=w`$. The widths can vary with $w$ and $B$ can become positive. Saturating the same side of a common width still cancels exactly. This proves both the formula and the monochromaticity of **every** physical predecessor of the last comparison of the block.

### The last comparison

Choose an integer $T$ exceeding the magnitude of every formal gap row on every probe. Let

```math
 P=\sum_{i=1}^m(2T^iY_i+Z_i),\qquad \Delta=M P+B .
```

Take $M$ positive odd and larger than every absolute piece evaluation of $B$ on a probe. For the signed pair $`\Delta=P^+-P^-`$ use the single physical maximum $`h_k=\max(P^+,P^-)`$. All operations after clipping and before this gate are linear in the slots. Below rank $k$, a forced tie on a target cone would imply $`B=0`$ there by the probe precaution, impossible. The whole block is therefore monochromatic at the lower generic centers.

At rank $k$ the local form of $P$ is the integral row

```math
 a=2\sum_{i=1}^m T^i n_i+n_l .
```

It vanishes at $u$ and has an odd coordinate. Moreover it lies outside the direction space of **every** proper target subface of $A$. For such a subface choose a probe $p$ annihilating that space and detecting some $`n_i`$, possible by spanning. If $`a(p)=0`$, reduction modulo $T$ first gives $`n_l(p)=0`$. Divide away the factor $`2T`$ and successively reduce modulo $T$ to obtain $`n_i(p)=0`$ for all $i$, a contradiction. Also $`Ma+b`$ lies outside every such space for every linear piece $b$ of $B$, by the choice of $M$.

At $u$ the final gap vanishes. Moving slightly in opposite directions along a coordinate with $`a_j\ne0`$ gives both strict signs, since the magnitude of each directional slope of $B$ along that axis is below $M$ and $`B(u)=0`$. The two child residues differ by $`a\bmod 2`$, since $M$ is odd and the pieces of $B$ are even. Both child residues consequently occur at the output of this maximum. No earlier wire in the block changes at the center.

### The triangle gate really uses different lines

At each generic triangle center the [strict-winner argument](flags.md#the-triangle-test) gives an internal odd switch at $`h_2`$ in the local neighborhood. Take a relatively open generic piece of that wall. The two input residues are distinct and each input has constant residue there, so the comparison must switch. One linear piece of the gap on an adjacent open region is $`Ma+b`$ as above. It vanishes on the wall by continuity, and is nonzero. Its line is the direction of the exposed segment. This line belongs to the triangle plane and to no side span. It consequently uses all three labels in its unique affine difference expression in that plane.

The same line cannot serve another word triangle. Up to six distinct augmented correlation labels are linearly independent even modulo two, by [the small-face argument](../po-lattice/propagation.md) at `70b9362cc6b03793df1bca4908053e0dfcc3fa8d`. Two triple expressions with a nonzero coefficient on every label would contradict real independence on their union. This proves the claimed lower bound on lines **at this one gate**, using the intrinsic support argument of [the triangle note](../po-glue/triangles.md) as published at `b46df4ee0da53fe7b8cdae180bb7cb3a48c289c5`.

## Stacking the blocks in an order forced by ancestry

At zero use $`h_D=\max(0,v_0\cdot u)`$, with positive entries of $`v_0`$ successive powers, starting with exponent zero, of a base exceeding $`D!`$. This has two residues at zero. Its direction belongs to no proper target face span by the probe argument. It has no change at generic centers of smaller dimensions.

Take this comparison, then the blocks for $`k=D-1,\ldots,2`$, then the supplied terminal graph. Use fresh copies for the diagram readings. There is a simple accounting device to force the block order even if the topological order is chosen **after** seeing the graph.

For each new block translate every one of its leaves, including its zero, by the same signal $`t=2h`$ where $h$ is the preceding block's actual last maximum. This signal has even slopes at all prices. Give each translated leaf degree one. At sums add degrees. At a maximum pad the lower degree child with enough copies of $t$ to equalize degrees, and use the common degree. Inductively each physical wire is its original value plus its degree times $t$. Every old comparison is unchanged as a comparison of values. Every old wire has the same exposed vertex residues as before. Indeed on nearby full-dimensional regions its slopes differ by even vectors, and such common refinements realize every exposed vertex of each summand. The auxiliary multiples of $t$ have even slopes. The extra additions for balancing inherit their child's residue behavior. In particular an earlier odd change cannot be introduced by those additions when the child is monochromatic.

Degrees have at most one more bit than the number of gates in the unshifted block, so all padding costs polynomially many physical gates. Different blocks need no iteration of a polynomial transformation on the accumulated graph. Each has its own bound in terms of $G$ and $D$, and uses only the last signal from the previous one. The final output differs from the terminal output by an even support, at all prices including zero and all ties. The terminal comparison keeps its strict switches. All gates of a later block depend on the previous maximum, apart from linear input wiring for constants such as doubling. We can omit unused operations within blocks. Thus in any order no later block can change before its predecessor. The earlier blocks are quiet at the required centers by the lower-rank tests. This proves the statement.

The proof works for one graph across **all** generic refinements, with all exposed vertices considered at each center. Internal switches also occur at other prices. It does not assert that an arbitrary nongeneric lower-face price has the lower-face index. Requiring the earlier block to be quiet at every interior wall of every winner would contradict the triangle test itself.

## Verification

[Exact replay](masks.py) checks the arithmetic on two fixed four-dimensional simplex fixtures from [the rank tests](guards.py). Both have $60$ complete flags. In each it tests $5$ ordered facet centers, $20$ ordered triangle centers and $60$ ordered edge centers, the latter including all strict orders of the losing labels. It checks point faces at every wire of the shifted copies, the two clips, strict lower-rank gaps, the odd direction, all ten triple supports, and transverse coordinate perturbations at scale $`2^{-2000}`$. The second diagram has repeated terms, shared sums and a bypassed comparison. The test uses fixed large integers and the signed formulas directly. It does not synthesize a positive graph or verify all prices.

[Lean](Masks.lean) checks the integer probe precaution and digit argument, strict margins, the passed and rejected clip identities, odd coordinate, opposite signs and balanced comparison identity. The reported axioms are contained in `propext`, `Classical.choice` and `Quot.sound`. The finite-dimensional geometry, activation of the hypotheses, simultaneous generic extension, slot induction and asymptotic costs remain written proofs. This is author evidence, with priority and independent verification open.

```sh
d=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-lattice-flags
python3 -B "$d/masks.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Masks.lean")
node graph/github_math.cjs "$d/reuse.md"
```
