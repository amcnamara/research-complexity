# The signed cost of the scalar square under agreement on duplicate names

**REFLECT · [slack](../../../../../../OBLIGATIONS.md) · candidate.** Fix any positive scale $C$ of the [packed square](packed.md), and any distribution of its total $`C\Delta^2`$ among the physical directed bit mismatches. Suppose that within each directed rectangle the corresponding charge depends only on the two decoded arrays. Then

```math
 \sum_{i,j}\mathrm{rank}(D_{ij})\ \ge\ 4N .                    \qquad (10)
```

In fact the hypothesis is needed only on eight-by-eight sections per edge, using different names on those sections. There is no restriction on how the excess is factored. [Formula (9)](packed.md#back-to-the-exact-physical-strings) attains equality at **every** scale. Thus the optimum joint price in this class is $`\kappa+4N`$. By [(8)](packed.md) this is within $`6N+10m`$ of the unrestricted optimum. The unrestricted [least signed sum alone](fields.md#two-normal-forms) is $`2N`$ with a different total. Agreement of the sum on duplicate names is weaker than agreement of each charge on its rectangle.

## A genuine interval and a forbidden interval on each axis

Fix an edge. Set every other edge to 16 on both sides and keep the same canonical names there. Use these two parity classes on the selected edge,

```math
 O=\{1,3,5,7\},\quad B=\{2,6,10,14\},\qquad
 z\in16+(O\cup B),\quad t\in-(O\cup B).
```

Columns are forbidden by negativity. To obtain the row at $`z=16+u`$, put $`L=\binom{k-2}{r-2}`$. Give each clique containing $j$ endpoints of this edge weight $`(16+u a_j)/L`$ where

```math
 a_2=1,\qquad a_1=-\frac{r-2}{k-r},\qquad
 a_0=\frac{(r-1)(r-2)}{(k-r)(k-r-1)} .
```

All weights are nonnegative. Every edge lies in $L$ cliques. On an incident edge the perturbation sum before dividing by $L$ is proportional to $`(r-2)a_2+(k-r)a_1=0`$. On a disjoint edge it is proportional to

```math
 (r-2)(r-3)a_2+2(r-2)(k-r)a_1+(k-r)(k-r-1)a_0=0.
```

These are the counts obtained by sampling the other $`r-2`$ members after fixing the tested edge. The selected edge gets the full perturbation.

Divide its charges by $C$ times the square of this edge's radix weight. Other edges never mismatch here. The required sum on every pair of names is now $`\delta^2`$ with $`\delta=z-t`$. For each slot take its value on the mismatch rectangle at $`(z,t)`$ as a matrix on this section. This is well-defined by the hypothesis. Both values of every bit occur on each side, since each unsigned field varies on an interval longer than half its range. Thus a slot matrix on decoded values is a submatrix of the corresponding physical charge after scaling. Choose one name per decoded value realizing the specified bit on each side separately.

## Slopes forced by the high bits

Number the bits in each field starting at zero. Give a directed mismatch weight $l$ equal to its signed contribution to $`\delta`$. On the positive field at place $j$ the two weights are $`2^j,-2^j`$ according as the row bit is one or zero. On the negative field they have the opposite signs. A slot of weight $l$ has **normalized value** equal to its charge after the axis scaling above, divided by $l$.

For each fixed $`(z,t)`$ with $z$ or $t$ odd, **all** slots at $`j\ge1`$ have a common normalized value $`c(z,t)`$. Here is the argument for $z$ odd. Freeze the column name $y$. The total as a function of the row name is affine in the raw bits, since each mismatch contributes a constant on its directed rectangle. For a bit with column value zero its coefficient is the charge for row bit one. For column value one it is minus the charge for row bit zero. Write $`p,q`$ for the two coefficients at place zero in the positive and negative fields.

The affine reading is constant on all names of $z$. By the [odd probe calculation](profile.md#what-the-probes-force) the coefficient at positive place $`j\ge1`$ is $`2^{j-1}(p-q)`$, and that at negative place $j$ is its negative. Indeed the increment at a carry of length $j$ is the coefficient there minus the sum of all lower coefficients. The increments are $`-q`$ in the positive field and $`-p`$ in the negative one. This proves the formula by induction.

With the column's two low bits fixed, $`p,q`$ are fixed. Either value of each higher column bit is still possible. After restricting to an allowed parity the upper digits in each field run through more than half their range since $`|t|\le14`$ and $`w\ge6`$. Hence both directions at each higher place have the same normalized value $`(p-q)/2`$. These are fixed slot entries for $`(z,t)`$, independent even of the chosen low bits. When $t$ is odd, interchange row and column, reversing the sign of the place weights. The probe argument for a negative odd value simply exchanges the two unsigned fields.

This gives the following matrix $c$ on all four parity blocks for **every** normalized slot at $`j\ge2`$.

* When $`z,t`$ are odd choose names with identical low bits on both sides. The total is $`c\delta`$, so $`c=\delta`$.
* When both are twice odd, fix both low bits to zero and divide the four fields by two. Apply the odd argument to the shorter fields and choose matching low bits there. In original units every slot at $`j\ge2`$ again has normalized value $`\delta`$. The intervals used above still have more than half their range.
* For opposite parities the high slots from $`j=1`$ on share $c$. Exactly one low bit mismatches. **Each** of the four possible low slots can be realized by the allowed parity choices. The low slot with weight $`s\in\{1,-1\}`$ therefore has charge

```math
 P(z,t)=\delta^2-(\delta-s)c(z,t).                             \qquad (11)
```

The two opposite-parity blocks use the **same** $s$ for a given slot. No relation between different low slots on the other blocks is assumed.

## A saving at the lowest place propagates a cost to every higher place from two on

Every slot above place zero has rank at least two already on the odd-odd block, since the difference of two nonconstant coordinates has rank two. Suppose some lowest slot has rank at most one, and some slot at $`j\ge2`$ has rank two. Then $c$ has rank two, and its two equal-parity diagonal blocks are the ordinary difference matrices. On each row parity the restricted columns lie in the span of one and $z$, since the matching column parity already gives that two-dimensional space. Likewise on each column parity the restricted rows lie in the span of one and $t$. Consequently each mixed block is the evaluation of a polynomial $`c(z,t)`$ affine in each variable separately. One can interpolate on two rows and then two columns.

By (11) the low-slot matrix on that mixed block is given by a polynomial of degree at most two in each variable. Its rank is at most one, so it separates even as a polynomial. Interpolate the two factors on three respective nodes and use uniqueness on the three-by-three product. This also handles the zero matrix. On the formal diagonal $`z=t+s`$ the polynomial equals one. A product of two univariate polynomials in $t$ equal to one makes both factors constant. Thus $`P=1`$ identically and $`c(z,t)=z-t+s`$ on each mixed block, by cancellation in (11).

Take two distinct odd rows $`a,b`$ and two distinct odd columns $`x,y`$, then a twice-odd row $f$ and column $h$. The resulting determinant of $c$ is

```math
 \begin{vmatrix}
 a-x & a-y & a-h+s\\[0pt]
 b-x & b-y & b-h+s\\[0pt]
 f-x+s & f-y+s & f-h
 \end{vmatrix}
 =2s(b-a)(x-y)\ne0 .
```

This contradicts rank two. Hence a low slot of rank at most one forces **every** slot at $`j\ge2`$ to have rank at least three. There are $`4(w-2)`$ such slots per edge. Every low slot costs at least one by the [single-flip examples](fields.md#two-normal-forms) on the full grid. Relative to charging two per slot, the extra $`4(w-2)`$ covers even the loss of four. Summing over all edges proves (10).

## Verification and scope

[Slots.lean](Slots.lean) checks polynomial constancy given the translated product, slope recovery, vanishing of the determinant for two products and its nonvanishing for the forced blocks. All four declarations use only `propext`, `Classical.choice` and `Quot.sound` with Lean 4.19.0 at trust zero. The membership, probe, interpolation and rank arguments are by hand. [slots.py](slots.py) checks all 155,904 name pairs in the displayed sections at six bits per field. Fraction-free row elimination checks 1,344 constraints on **all** solutions of the simultaneous charge equations. It also tests 2,500 small mixed polynomials and 288 genuine clique coordinates at $`r=3`$. The field width is shortened only in the test. No independent review or claim of priority.

The [earlier search](active.md) concerned general signed and nonnegative products. This is a sharpness argument for the prescribed total in [the scalar reduction](packed.md), using the specific cancellation tests of this grid. The first failure for arbitrary name-dependent charges is affineness after freezing the column. The reduction makes that extra case unnecessary for polynomial equivalence, but it could change the exact minimum. The unresolved step even at cost $`4N`$ on the signed side is the scale-optimized nonnegative width of the remainder.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect
python3 -B "$d/slots.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Slots.lean")
```
