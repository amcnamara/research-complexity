# A sharp size threshold for balanced derivations

WIDTH · [Exact balance](../../../../SPRINT.md) · candidate · [Formal check](Minor.lean) · [Finite tests](cutoff.py)

Take a finite ranked tree grammar. Count $q$ states, with any subset allowed at the root, so no extra start production is necessary. Rules have zero, one or two ordered child states. Only unary rules may emit a letter, either $G$ or $B$, one at most. Other rules emit nothing. The size of a derivation is its number of emissions. Call it balanced when there are equally many of each. Ambiguity, silent cycles and repeated child states are allowed.

**Threshold.** If a positive balanced size $n$ starts no infinite positive-step arithmetic progression of balanced sizes, then

```math
 n\le 2^{q-1}.
```

**Coloured nice decompositions.** Suppose in addition each state fixes its live bag with a bit per occupied slot. Accepting roots and leaves have empty bags. A binary rule joins identical coloured bags. Reading upward, a unary rule either introduces one coloured vertex silently, forgets one and emits its colour, or preserves both colour counts silently. Then the sharper bound is

```math
 n\le 2^{q-3}.
```

Both exponents are best possible in their stated grammar models. They are independent of the number of rules. The second gives a bound on [balanced graph witnesses](width.md) after including **all** automaton information in the state. The sharpness examples allow free colours. They do not show tightness for a sentence defining its own successful vertices.

## Why progressions are the right exception

Fix an actual derivation of size $n$, root state $r$, and use only its production support. The column $`F_j`$ of a production is the unit vector of its parent minus the sum of the child unit vectors with multiplicity. Let $G,B$ also denote the two emission indicator rows. The production multiplicities $x$ satisfy

```math
 Fx=e_r,\qquad (G-B)x=0,\qquad Gx=Bx=n/2. \qquad (1)
```

A nonnegative rational direction $z$ with $Fz=0$, $`(G-B)z=0`$ and $`Gz\gt0`$ would contradict the hypothesis. Clear denominators. Make $`z_j`$ fresh copies of each production. Match their child slots to their roots by state. Zero flow allows a bijection for each state. Each resulting node has one incoming arc and its prescribed ordered child slots. In each weak component following the unique incoming arc backwards reaches a cycle, the same cycle across adjacent nodes. Cut one cycle arc. The result is a derivation context whose root and sole hole have the same state, including for a self-loop. Each such state occurs in the **original** derivation. Insert every context around an occurrence, leaving the original occurrence inside the hole. Even nested insertions retain every old occurrence. Repeating the whole batch gives sizes $`n+2jGz`$ for every integer $`j\ge0`$, using the cleared vector.

A cycle with positive imbalance alone need not work. For example, loops adding two $G$ letters or three $B$ letters from the same state work together in batches of three and two. A detached balanced cycle on states absent from the derivation could give a false prediction. This is why the support restriction precedes linear algebra.

## Reduce the support over the rationals

Keep the first two equations of (1) and nonnegativity. Seek a point with at least the old value of $Gx$. If the columns of the stacked flow and balance matrix on the current positive support are dependent, take a nonzero rational dependence $z$ there. Choose its sign so $`Gz\ge0`$. If $Gz=0$, choose a sign with some negative coordinate. If $`Gz\gt0`$, a negative coordinate is forced by the context argument. Add

```math
 \left(\min_{j:z_j\lt0}\frac{x_j}{-z_j}\right) z
```

to the current point. At least one positive coordinate is lost, none are gained, and the value cannot decrease. Iterate to independent columns. The resulting rational point $u$ need not describe any tree. Only the original derivation was used for pumping.

Write $m$ for the remaining support size, so $`m\le q+1`$. Let $g,b$ count the remaining $G,B$ productions, $h$ the binary ones and $a$ all silent nullary and unary ones. These count **distinct columns in the support**, not total uses. Thus

```math
 g,b\ge1,\qquad g+b+h+a=m,\qquad y=Gu=Bu\ge n/2.
```

Summing all state equations gives leaf mass minus binary mass equal to one, so $`a\ge1`$. For the coloured version weight the equations by the number of live slots of a given colour. Root and leaf weights vanish. A join contributes minus its live count of that colour. An introduction contributes one and a forget minus one for that colour only. Hence the introduction mass of each colour equals $y$ plus the corresponding live counts summed over joins with weights $`u_j`$. In particular both colours require distinct silent unary productions and $`a\ge3`$. This calculation still holds at the rational point.

## Bound one numerator

On the $m$ positive columns, the balance row is nonzero. Extend it by $m-1$ state rows to a row basis. These rows must include the root row, since otherwise $u$ solves an invertible homogeneous system. In place of the balance equation use $Gu-y=0$ and $Bu-y=0$, now with $y$ as an additional unknown. The new square integer matrix is nonsingular by eliminating $y$. Its determinant has absolute value at least one.

Cramer's rule for $y$ replaces that last column by a unit vector in the root row. Expanding along it leaves a square matrix $A$ with rows $G,B$ and the $m-2$ selected state rows other than the root, up to row order. Thus

```math
 n\le 2y\le 2|\det A|\le 2gb\,2^h. \qquad (2)
```

To see the last inequality, expand first along the two output rows. At most $gb$ terms survive with coefficients of magnitude one. In each remaining minor a unary or leaf column is a restricted incidence column, with at most one positive unit and one negative unit. A binary column is the sum of two such columns, by writing $`e_p-e_i-e_j=(e_p-e_i)+(-e_j)`$ before restricting rows. This also covers $i=j$. Multilinearity gives at most $`2^h`$ terms. Every incidence determinant has magnitude at most one. Expand along a column with at most one nonzero entry and induct, or, if every column has both signs, the row sum is zero.

Since $`d\le2^{d-1}`$ for every positive integer $d$, (2) gives

```math
 n\le 2^{g+b+h-1}=2^{m-a-1}\le 2^{q-a}.
```

This proves both bounds. The argument needs neither a maximal semilinear representation nor a guess at a common eventual period.

## Sharpness and exact finite checks

In the first model take two states $X,E$ and rules $`X\to GX\mid BE`$ and $`E\to\epsilon`$, writing the letter before the child. In the second replace those two alternatives by

```math
 X\to GU\mid BV,\qquad U\to X,\qquad V\to E,\qquad E\to\epsilon .
```

Only $U,V$ have an occupied slot, respectively good and bad. In either case set $`X_0=X`$. Add $d$ doubling states with rules $`X_i\to X_{i-1}X_{i-1}`$ for $`1\le i\le d`$, and accept at $`X_d`$ only. There are exactly $`2^d`$ blocks, each with any nonnegative number of good emissions and one bad emission. Balance is possible, for instance with one of each per block. Its only size is $`2^{d+1}`$. There are $d+2$ or $d+4$ states respectively. The second family describes edgeless coloured graphs. On edgeless uncoloured graphs every singleton is equivalent, so this is deliberately only a grammar test.

When there is no infinite progression anywhere, one can recover the actual maximum for a given grammar by saturating attainable pairs per state, truncating each coordinate at half the relevant bound (discard anything larger). Nonnegativity makes the truncation exact. Include the empty pair where generated and exclude size zero in the answer. This is an exponential bound in the state count, even before accounting for compilation from a graph sentence.

[Minor.lean](Minor.lean) checks the incidence induction, binary splitting, both row expansions and the exponent calculation. In `cutoff`, $g,b$ in the Lean statement are one less than the respective positive counts used here. The Cramer comparison, column shapes, output masses and support budget are hypotheses. The context construction, rational reduction and mapping to that statement are hand proofs. [cutoff.py](cutoff.py) checks both extremal families for $`0\le d\le6`$ by bounded count saturation and rational determinants. It also tests opposite loops and the three-vertex join. See [sources and replay](checks.md).
