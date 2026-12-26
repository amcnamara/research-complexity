# Exact ceiling when each addition is checked one position at a time

For the following class of local constructions the one-degree gap between [the family](family.md) and [the general conversion](ceiling.md) closes. If the input proofs use degree $d$ then polynomial integer mass suffices by $2d-2$, and the family attains the bound for every $`d\ge 4`$ in the polynomial-size regime below.

## Local hypothesis

Keep the incidence pattern, global and index trees, and node values equal to parity of $`m\ge 2`$ raw bits as in [the construction](family.md). Allow the following freedom at each addition of $P,Q$ to $R$.

* For each position $h$ and each input pair $`p_h,q_h`$, the correct bit is $`r_h=p_h\oplus q_h`$. An arbitrary nonempty set of legal auxiliary bit strings is allowed at that position for this pair. The set may depend on $h$ and the gate. This includes deterministic functions of both bits.
* For every choice of input words with $PQ=0$, **all** choices of legal local strings independently across positions, with the correct output bits, must annihilate every violation used in the addition identity. Free pads are allowed. A violation may read many positions.
* Require a pointwise signed integer expansion of $P+Q-R$ on the whole gate cube using violations and refinements of width at most $d$. Keep the bare exposed and root tests, or polynomial-mass signed integer expansions of the same functions within that degree. All of the unweighted local lists together have polynomial mass. Work at $`m=O(\log t)`$ or charge the explicit factor $`2^m`$ below.

The first two hypotheses apply to the intended input-output relation of each gate. This permits copies, redundant observations and nondeterministic local labels. It need not apply if a global identity does not realize each gate error separately, or if auxiliary choices couple several positions.

## Why one extra literal above the parity width fails

In fact the local error expansion alone needs $`d\ge m+2`$, even with real weights. Consider one gate. Leave every $`p_h`$ free and set $`q_h=r_h=0`$. For each auxiliary bit at $h$, separately form the two sets of its possible legal values given $`p_h=0`$ and $`p_h=1`$, allowing either $`q_h`$. If the sets intersect, restrict that bit to one common value. If they are disjoint, they must be distinct singletons, so restrict the bit to the corresponding copy or complement of $`p_h`$. Set pads arbitrarily. This slice need not be a legal gate assignment, and the expansion is required on the slice.

A surviving cube of width at most $m+1$ that sees every free bit on the slice must include a literal representing $`p_h`$ or its complement at each position. Every chosen copy or complement has that value on **all** legal realizations of the given $`p_h`$. There is at most one additional literal. Fix a point of the slice satisfying this cube.

If the extra literal is local at position $h$, choose a legal realization at $h$ matching it while keeping $`p_h`$. This is possible by the restriction rule. For $`q_h`$ or $`r_h`$ the chosen value zero is likewise possible for either $`p_h`$. Use one other position to make the parity of the $q$ word zero and set all remaining $q$ bits to zero. If there is no extra local literal, simply take the zero word. Choose legal strings at all remaining positions and leave any pad unchanged. All the selected copies still match, and $PQ=0$. The cube is therefore satisfied on a legal assignment on which it was required to vanish, a contradiction.

Consequently each nonzero restricted term misses a free bit. Their sum has zero coefficient on the product of all $m$ free bits. The desired error on the slice is parity of $p$, whose top coefficient is $`(-2)^{m-1}`$ by expanding

```math
\frac{1-\prod_h(1-2p_h)}2.
```

This proves the obstruction. In particular adding more flags for arbitrary local truth tables cannot reduce the guard cost to one extra literal. With only one position the parity adjustment at another position is unavailable.

## Why every such construction escapes by the matching degree

Group the local lists before applying [rectangular rounding](ceiling.md). Put $`G_0=K`$ and use one $`G_j`$ for each index, with the following two simultaneous realizations.

```math
G_0=1-\sum_i Y_i,\qquad G_j=Z_j+T_j=\sum_{i\in I_j}Y_i.
```

On the outside these are signed integer violation lists of degree at most $d$. Let $W$ be their combined unweighted mass. On the inside each is linear in the formal coordinates $`1,Y_1,\ldots,Y_{3t}`$. This second identity follows by telescoping and uses no assumption about assignments to the auxiliary bits. Use the usual integer and rational weights $`w_j,r_j`$ from seeds two and one third. Set $`w_0=r_0=1`$. The row equations imply both weighted sums equal one even in these **formal linear coordinates**.

Set $`n_{ij}`$ to a nearest integer to $`w_i r_j`$ for group indices including zero. Use the integer multipliers

```math
U_i=w_i-\sum_j n_{ij}G_j,\qquad
V_j=\sum_i n_{ij}G_i.
```

By cancellation $`\sum_i G_i U_i+\sum_j G_j V_j=1`$. Moreover **all multiplier coefficients in the formal coordinates are zero or signed units**. To see this let $`\epsilon_{ij}=w_i r_j-n_{ij}`$. Each error has absolute value at most $1/3$ and $`\epsilon_{i0}=0`$. As in the general conversion,

```math
U_i=\sum_j\epsilon_{ij}G_j,\qquad
V_j=r_j-\sum_i\epsilon_{ij}G_i.
```

Each leaf occurs in $`G_0`$ and at most three other groups. Its coefficient in either multiplier has magnitude at most $4/3$, hence at most one by integrality. The constants are zero in $`U_i`$ and $`n_{0j}`$ in $`V_j`$, also of magnitude at most one.

Now each $`Y_i`$ is a sum of $`2^{m-1}`$ conjunctions of width $m$. Printing the multipliers on the outside lists gives degree and mass at most

```math
d+m\le 2d-2,\qquad 2W(1+3t\,2^{m-1}).
```

This works without assuming a separate expansion of $PQ$. The rounding table has $`O(t^2)`$ entries of $O(t)$ bits. Accumulate $O(t)$ formal coordinates per multiplier with integer arithmetic before printing. The time is polynomial in the input lists, $t$, $`2^m`$ and the length of the printed unit list. Each printed term adds at most $m$ indexed literals and one sign to an existing source. The usual formal side-term overhead applies if those terms are charged, polynomial for logarithmic $d$.

## Checks and scope

Run `python3 -B barrier.py` here. For $`2\le m\le 8`$, [the first check](barrier.py) tests every word, extra position and one-bit table of possible outputs for each input pair. There are $`3^4`$ possible tables, allowing nondeterminism. It checks the legal completion with even second input parity and the top coefficient by alternating sums. The second check forms both integer multiplier lists, checks all coefficient bounds and verifies the ordered tensor identity on the formal coordinates before identifying the two leaf lists. It tests up to 128 stages with 129-bit integer input weights.

The restriction and grouped bounds are hand proofs. The [Lean cancellation lemma](Ratio.lean) applies to these grouped columns. The example [in the family proof](family.md) has legal deterministic pair flags and satisfies all three hypotheses. For other homogeneous constructions the unrestricted choice of local checks still leaves the general upper bound $2d-1$. This local argument makes no claim to exclude that last degree outside its hypotheses.
