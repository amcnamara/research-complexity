# Every exact reweighting can have large losses on almost all marked rows

**Supervisor counterexample for [signed reuse](../../../../../OBLIGATIONS.md).** If supplied with a polynomial family of exact covers, one can change it at polynomial cost so that **every** expression of a wall normal by its new physical comparison slacks has arbitrarily high cancellation on almost every marked row, for almost every balanced word. The statement is simultaneous over real coefficients. Even choosing the best expression after seeing a large set of rows does not help. The size assumption in the asymptotic statement refers to the supplied cover. No small exact cover is assumed to exist.

[SUBTRACT's layer test](../tickets/ac-subtract/layers.md) suggests finding low conditional means of two nonnegative losses with prescribed difference. The [previous padding control](net-padding.md) was specific to coefficients obtained by following paths. Its old comparison slacks were still available unchanged. Here the physical slacks themselves change. Arbitrary exact linear dependencies, global cancellation across different comparison gates and signed coefficients are allowed. A different **paid presentation** can undo this change. That remains the key limitation.

## Quantifiers

Use the full [model](../../../SPRINT.md) and write $`s\ge1`$ for total physical size, $`g`$ for the number of maxima. Take $`k\ge4`$, $`n=4\lfloor k/4\rfloor=4r`$ and a nonnegative integer $`j`$. Put

```math
 \ell=\lceil\log_2(4(s+1))\rceil,\qquad h=\lfloor n/(4\ell)\rfloor .
```

For $`h=0`$ the probability bound below is automatic. The interesting case is $`h\ge1`$. Balanced sets $`B,X`$ have size $`2r`$ on the first $`n`$ positions. Extend words by zeros. Use height $`r^2`$, singles $`2r-1`$ in $`B`$, pairs $`-2`$ inside $`B`$, other free coordinates zero and spare singles $`-1`$ at price $`w_B`$. With $`H_X=e-c_X`$ the gap is $`H_X\cdot w_B=(|B\cap X|-r)^2`$. A row is marked for $`X`$ if this is zero.

There is a single physical graph of size $`O(s+n(s+n+j))`$ representing every old wire as a difference of two wires. If the original graph covers, this one covers. Write $`\delta_\alpha(w)`$ for the value of a new physical maximum minus the value of one of its two inputs, one slot per occurrence. Permit **any** real coefficients satisfying

```math
              H_X\cdot w=\sum_\alpha c_\alpha\delta_\alpha(w)
                        \quad\text{at every price }w.                 \qquad (1)
```

Write $`U=\sum_\alpha(c_\alpha)_+\delta_\alpha`$ and $`V=\sum_\alpha(-c_\alpha)_+\delta_\alpha`$. For all but a fraction at most $`(n+1)2^{-3n/4}`$ of balanced words, **each** such expression satisfies

```math
 \Pr_{B\,\mathrm{marked\ for}\,X}
       [\,U(w_B)=V(w_B)\le 2^j\,]
     \ \le\ (2r+1)^2(3/4)^h .                                        \qquad (2)
```

The probability is uniform. In fact (1) need only hold on the marked rows and at the positive unit prices of the first $`\binom n2`$ pair coordinates. Allowing two different nonnegative coefficients on a slot can only raise both losses after their common part is reinstated.

For polynomial $`s`$ the right side is $`\exp(-\Omega(n/\log n))`$. For each good word a set of rows with uniform mean of either loss at most $`2^{j-1}`$ occupies at most twice this fraction of its marks. At least half of that set has loss at most $`2^j`$. Hence even a list of $`\exp(o(n/\log n))`$ such sets, each with its own expression, covers a vanishing fraction of marks. The small set can depend on the expression. A different expression **per individual row** escapes this conclusion.

## One change to each maximum

Use signed pairs, representing $`u`$ by $`u^+-u^-`$. Addition uses both sums. Negation swaps references. The maximum of $`u,v`$ uses the pair

```math
        \left(\max(u^++v^-,v^++u^-),\ u^-+v^-\right).
```

Its two physical input slacks are exactly the slacks of the signed maximum. A minimum uses negation and one maximum, so its slacks are inputs minus the minimum. Repeated wires use the same pair.

At each old maximum of $`x,y`$ put $`d=x-y`$. Give the gate two signed shifts $`u,v`$ depending on the first $`n`$ singles only, at least one zero at **every** price. With $`p(d)=\max(d,0)`$ define

```math
 F(d,u)=\max(p(d+u),p(d-u)),\qquad
                 y+\min(F(d,u),F(d,v))=\max(x,y).                   \qquad (3)
```

Indeed $`F(d,u)\ge p(d)`$ and $`F(d,0)=p(d)`$. Use exactly the seven displayed binary comparisons. All other new comparisons generate the shifts and depend only on singles. Induction preserves every old value by (3). At a generic wall point of the new graph also generic for the old graph, a bend of an old wire forces a bend in at least one of its representing wires, hence a nonpoint maximum. These simultaneous points are dense in each simple wall. The finite union of nonpoint maximum loci is closed, giving coverage on the full required set. This argument uses no minimum margin, distinguished output or bound on irrelevant breaks. Extra bends are allowed. No equivalence for noncovers is needed.

At every balanced row the shifts at any block will have one of the four values

```math
  (T,0),\quad (-T,0),\quad (0,T),\quad (0,-T),\qquad
          T=2^{2s+2n+j+20}(2r-1).
```

Call these four values colors. Every old wire has absolute value at most $`2^s\|w_B\|_\infty`$ by induction. Thus $`|d|\le T/4`$. For **each of the fourteen slots** there is a color at which its slack is at least $`T/2`$ regardless of $`d`$ in that interval. When $`u=T`$, the two inner maxima take opposite arms, with gaps at least $`3T/4`$. Their outputs differ by at least $`3T/4`$. The outer minimum has the shifted branch larger by at least $`3T/4`$. Reversing the sign swaps the inner roles. Moving the shift to the other branch covers the remaining slots.

## Simultaneous choice of colors

Give each block two binary linear forms on the indicator of $`B`$ so the forms of any at most $`h`$ blocks are jointly independent over the two-element field. Such forms exist. For independently uniform coefficient vectors any specified nontrivial sum vanishes with probability $`2^{-n}`$. There are at most $`(1+g)^h`$ subsets of at most $`h`$ blocks, by listing in order and padding. There are at most $`4^h`$ sums per subset, and $`(4(s+1))^h\le 2^{n/4}`$. The union bound suffices. The forms are fixed before prices.

For realization take absolute values of the first $`n`$ singles scaled by $`2^{2s+2n+j+20}`$ with shared doublings. Let $`t`$ be their maximum. For each form combine its selected entries from zero by absolute differences, obtaining $`a,b`$ for the two forms. At the rows these are exactly $`T`$ times their binary values. Use

```math
 m_0=p(t-2a),\quad m_1=p(2a-t),\qquad
 (u,v)=\big(\mathrm{clip}_{m_0}(t-2b),\mathrm{clip}_{m_1}(t-2b)\big)
```

where $`\mathrm{clip}_m(z)=\max(-m,\min(m,z))`$. At least one bound vanishes at every real price. All gates use the stated pair operations, with $`O(n)`$ gates per block after scaling. This proves the size claim including additions, unused gates and the shared shifts.

On **all** $`2^n`$ binary rows, colors of any $`h`$ blocks are independent uniform. For balanced marked rows use only counting. A set omitting a specified color at each of $`h`$ different blocks has at most $`2^n(3/4)^h`$ rows, whereas the number of marks per column is $`\binom{2r}r^2\ge2^n/(2r+1)^2`$. Here the color functions on unrestricted binary rows are just the two forms. The identity with actual shifts is needed only on marked rows.

## Why arbitrary reweighting fails

Evaluate each physical slot on all positive unit pair prices to get its row vector $`R_\alpha`$. Shift-generating slots give zero. Both shifts vanish at these prices. Inside each block the only possible vectors are zero and the **two original slot vectors** at this maximum, by (3). All entries are at most $`2^s`$, since the original graph there has nonnegative inputs of size at most one. By (1),

```math
                -(\mathbf 1_{\{i,l\}\subseteq X})_{i\lt l\le n}
                       =\sum_\alpha c_\alpha R_\alpha .               \qquad (4)
```

Suppose the set of small-loss marks in (2) exceeds the bound. Fewer than $`h`$ blocks omit any color on this set. In each remaining block every slot is large somewhere on the set. Nonnegativity of each side of (1) gives $`|c_\alpha|\le 2^{j+1}/T`$ there. Thus the vector on the left of (4) lies within sup distance

```math
       \varepsilon=14s\,2^s\,2^{j+1}/T \lt 1/(4(2h+1))
```

of the span of the original slot vectors from some at most $`h`$ blocks. This step controls all coefficients without requiring bounded weights inside the exceptional blocks.

A fixed $`m`$-dimensional linear space with $`m\le2h`$ comes this close to at most $`2^m`$ vectors in $`\{0,-1\}^{\binom n2}`$. In a column basis matrix choose $`m`$ pivot rows of greatest absolute determinant. Every row is their linear combination with coefficients of magnitude at most one by row replacement. Two binary targets agreeing on those pivots have approximants differing by at most $`2\varepsilon`$ there, hence by at most $`2m\varepsilon`$ everywhere. The targets then differ by less than one in each coordinate and coincide. The zero space gives the same conclusion directly.

There are at most $`(1+g)^h`$ choices of blocks, so at most $`(4(s+1))^h\le2^{n/4}`$ possible exceptional vectors. Pair indicators distinguish all balanced words since each has at least two positions. Division by $`\binom n{2r}\ge2^n/(n+1)`$ proves (2).

## Relation to the physical test

Expressions (1) exist for every word of an exact cover. At a generic simple contact choose the first nonpoint maximum and an attaining trace through its point inputs. The oriented gap $`D`$ of the inputs is the difference of its two slot slacks, and its gradient is $`\lambda H_X`$ with $`\lambda\gt0`$. [The trace identity](../tickets/ac-subtract/signs.md#net-loads-on-physical-slots) expresses $`D-\lambda H_X\cdot w`$ as a signed sum of earlier slots **globally**. Subtract and divide by $`\lambda`$. Where the chosen comparison ties, its two own slacks vanish. Thus even row filters requiring that tie and arbitrary other slots tight obey the bound, with the size measured after all filtering. One common last comparison or multiple witnesses do not change the argument.

**A consequence for supports.** Even an unlimited menu of polytopes can be allowed if their two endpoint slacks are nonnegative linear combinations of the new physical slacks. Indeed, for endpoints $`p,p-\lambda H_X`$ with $`\lambda\gt0`$, subtract their support slacks in the opposite order and divide by $`\lambda`$ to get (1). Their normalized common slack on marks dominates both net losses. If the segment is exposed at the mean of a set of marks, the mean common slack before division equals the Jensen gap there. This covers any nonnegative weighted sum of wire polytopes with arbitrary translation. At a vertex, expand support minus linear value through sums, and through a maximum add its chosen slot slack and continue into the chosen child. Convex combinations cover all other points. No bound on the number of such readouts is needed. A new lift with other row functions need not have this property.

**Nonvacuous restricted control.** The same argument applies to a graph meeting just one relatively open patch of each word's wall. This is enough for the trace identity for each word. For example, [ESCAPE's dominance control](../tickets/ac-escape/chambers.md) at `87456f66c55361fdaa3ab902d963a644cf5fe852` has quadratic cost and includes such patches by taking strict signed singles and sufficiently small pair coordinates. Thus (2) with actual expressions on all columns has polynomial examples under restricted coverage. This does not extend those examples to all prices.

This defeats a uniform inference from low physical cost to low losses after free linear recombination of the supplied slots. The shifts are removable by (3) if changing the presentation is allowed. Nothing here excludes a polynomial family, proves low loss in a minimum, or yields a class conclusion.

**Evidence.** Supervisor argument building on SUBTRACT's [signed identity](../tickets/ac-subtract/signs.md) and [layer tests](../tickets/ac-subtract/layers.md) at `039415ad3efb8bbfbba007871c6793593f21e009`. The [earlier padding](net-padding.md) preserves the old slots. The present counting and seven-comparison change are separate. [Lean](MaskLoss.lean) checks local identities, both signs of the shift, the weight and pivot inequalities in eight reports using only `propext`, `Classical.choice` and `Quot.sound`. [Exact tests](mask_loss.py) cover 70,980 signed blocks, all fourteen slots, 160 joint color counts and 11,200 marked checks. Existence of the forms, the geometric transfer, counting argument and asymptotics are written proofs. Independent review and novelty remain open.

```sh
D=programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/reports
python3 -B "$D/mask_loss.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/MaskLoss.lean")
```
