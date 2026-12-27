# How far can the overlap radius grow?

REALIZE · [integer transfer](signs.md) · [profile](https://github.com/amcnamara/research-complexity/blob/9cc336398f368b23c8dfb307558b8d3d1aaa77ef/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize/clock.md) · [replay](levels.py)

**Claim.** Conditional on the specific published CLOCK, square compiler and one-exception recoding, at all sufficiently large scheduled rejections there are impossible integer histograms passing the following joint tests, even for radii $`r\ge\rho`$ growing through a sufficiently small positive constant times $`\log_2\log_2 n`$. Here $`\rho`$ is the fixed profile radius.

* Use the full induced unmarked closed $r$-balls of one simple subcubic graph. Require total $n$, the allowed list after truncation, and exactly one occurrence of the exceptional type at radius $`\rho`$.
* Impose **every** linear comparison on those counts of height at most $`2^{O(r)}`$ that holds on every genuine witness, with fixed growth constants. Indeed all signs can agree simultaneously with a single larger witness. An arbitrary Boolean combination of these comparisons which is necessary on all witnesses also passes.
* Include reverse counts and symmetric parity for overlapping pairs of neighborhoods as specified below. The fake vector can even have exactly the support of the larger witness. It keeps every count up to the height bound and has normalized discrepancy $`n^{-1+o(1)}`$ or smaller when $`r=o(\log\log n)`$.

At each level the tests must be necessary at **all** accepted sizes, including much larger ones, after replacing the size by the total of the histogram. A different globally necessary collection may be chosen at each level. For this conclusion the entries of the target vector are unknown counts. No bits of the target clock index are given as separate tests.

## An exponential bound on the types we need

It suffices that at every yes size there exists **one** witness using at most $`2^{O(r)}`$ distinct $r$-ball types. This estimate is for a choice of genuine witnesses. It is unnecessary to bound the number of types in arbitrary subcubic graphs or the number of possible histories.

Take a legal history and use exactly the canonical flags, signs, slopes, floor differences and carries from [the square compiler](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md). Rebuild the fixed cells of the recoding. One graph step traverses at most one grid adjacency. A ball is determined by the center's position in its cell and the letters in the square of offsets from $-r$ through $r$ in each axis, including wrap information. All paths of length at most $r$ stay in that square. Also retain **every** edge between vertices reached. If the side is at most $`2r+1`$, take the entire square once and specify the center. Otherwise split each cyclic interval at the cut into at most two intervals. At most four ordinary rectangles result. Specifying cut locations, sizes and the center costs $`O(\log(r+2))`$ bits. For a larger side, two opposite patch ends have no extra adjacency beyond the indicated cyclic grid edges.

For a rectangle of width $w$ and height $h$ at most $`2r+1`$, count the following data.

1. Flags and the sign of column minus row use the cut positions and the initial difference clipped outside the range where the sign can change. This needs only $`O(\log(r+2))`$ bits.
2. For the machine record the symbols and head bits at the first row of the rectangle, then one joint transition or stop tag per row and the head bits just outside the two horizontal ends at every step. Missing neighbors across a cut send no head. These data determine every later symbol and head inside by the local transition rule. A vertical reset starts another rectangle. The machine has a fixed number of tapes and a fixed alphabet, so $`O(w+h)`$ bits suffice even with nondeterministic transitions.
3. The multiplier fields need care. Arbitrary row choices of carries have not been counted as free bits. Use the canonical floor construction below.

### Floor data in a rectangle

Suppose the first column is $j$ and the first row slope is $`\alpha\in[1,6]`$. Record $h$ multiplier choices $`p_i/q_i`$ in $`\{2,1/3\}`$, including the unused successor of a final row. Write $`\lambda_0=1`$, $`\lambda_{i+1}=\lambda_i p_i/q_i`$. The successive slopes are $`\lambda_i\alpha`$. Write $`j\alpha=k3^h+\phi`$ with $`0\le\phi\lt3^h`$ and integer $k$. The floors used by the rule are

```math
 \lfloor(j+v)\lambda_i\alpha\rfloor
 = k3^h\lambda_i + \lfloor\lambda_i(\phi+v\alpha)\rfloor,
 \qquad 0\le i\le h,\quad 0\le v\le w .
```

The first term is integral. It cancels both in successive column differences and in the carry, which takes $`p_i`$ times the current floor minus $`q_i`$ times the next row's floor at the same column. Thus the unbounded column number costs no extra field.

For fixed choices the remaining floors are constant on each face of the arrangement of lines $`\lambda_i(\phi+v\alpha)=z`$ in the two real variables $`(\phi,\alpha)`$, with integers $`0\le z\le 2^h(3^h+6w)`$. This is a sufficient range since $`\lambda_i\le2^h`$. Include points and edges as faces, so equality cases are covered. There are $`2^{O(r)}`$ lines. After deleting repetitions, each added line meets at most all earlier lines, giving at most quadratically many faces in total. The number of floor arrays is therefore $`2^{O(r)}`$, even after allowing all $`2^h`$ multiplier strings. Combining the constantly many rectangles, fields and center choices proves the type bound.

Compare [Siefken, Proposition 9](https://arxiv.org/pdf/1410.1572#page=9) on angle and phase parameters for a subsystem of Kari–Culik tilings. [Durand, Gamard and Grandjean, `3](https://arxiv.org/pdf/1312.4126v2#page=6) exhibit positive entropy for the tile set they study. The argument here uses a particular choice of witnesses for a finite cut square. It does not infer a bound for unrestricted multiplier tilings.

## Passing simultaneous overlap tests

Take $`D=2^{O(r)}`$ large enough for the support bound, $`H=2^{O(r)}`$ for coefficient height and $Q=2$ for coordinate parity. Use [the sign transfer](signs.md) with the histogram as the vector. Inactive coordinates are zero on both sides. Its explicit target threshold $L$ satisfies

```math
 \log_2 L=O(D\log_2(D(H+1))+\log_2 Q)\le 2^{O(r)}.
```

Consequently there is a constant $`\gamma\gt0`$, depending only on the fixed data and growth bounds, such that $`r\le\gamma\log_2\log_2 n`$ implies $`L\le n^{1/2}`$ for all sufficiently large $n$. The threshold uses the **same** chosen radius on the larger witness and on the target. The necessary tests must hold on the larger graph at that radius. Enlarging the comparison graph also enlarges the set of sizes from which a correct residue can be chosen.

For a concrete test let $`a=\lfloor r/2\rfloor`$. For each vertex and every second vertex at distance from one through $a$, record the ordered two-root isomorphism type of the **induced union** of their two closed $a$-balls. The whole union, the root identities, all intersections and internal edges are readable in the $r$-ball at the first vertex. Counting each such ordered pair is a linear operation with entries at most $`3\cdot2^r-2`$. Reversing the roots preserves the total for opposite types. A self-reverse type has even total since the two vertices are distinct. Thus all these constraints pass, simultaneously also for all smaller choices of $a$. No choice of identifications around different cycles has been shown to assemble a graph. The assumed rejecting index rules this out.

The same conclusion covers extra integer coordinates with joint support size $`2^{O(r)}`$ on the chosen genuine witnesses. For example counts of a fixed number of distinguished vertices within distance $`O(r)`$ of a first vertex, with their balls of radius $`O(r)`$, are determined by a patch of radius $`O(r)`$ with several indicated points. The number of choices per patch is at most $`2^{O(r)}`$ for fixed arity. Verify the height and joint support bounds separately for other auxiliary data. The argument does not grant unlimited auxiliary dimension to an arbitrary existential formulation.

## Where the extension stops

* **Unknown costs.** Each fixed ordinary Presburger level has its own threshold. Some unbounded sufficiently slow schedule always works by imposing the first finitely many levels and waiting past their thresholds. Their finite conjunction can be expressed at the largest radius by truncation. No particular growing rate follows from fixed-level eventual periodicity alone. Arbitrary growing quantifiers require a bound after elimination or another direct argument.
* **Unbounded coefficients.** Even for an arbitrarily slow computable nondecreasing unbounded integer schedule $`r(n)`$, choose infinitely many reached levels each containing a scheduled rejection $E$ from the dead table in [the residue proof](residues.md). For a chosen level impose the following single extra condition with $`z\in\mathbb N`$.

```math
 (E+1)z\le n\le E-1+(E+2)z .
```

It rejects just $E$. Indeed $`z=\lfloor n/(E+1)\rfloor`$ works at every other positive size. This condition is globally necessary and can be conjoined with the local checks. For each level, one may search the finite initial segment up to the first size above that level and use the first dead-table query there **at** that level, or skip the condition if none exists. The example uses large constants and unrestricted preparation. It shows why knowing only the radius cannot control all arithmetic filters. It is not an obstruction from local overlaps alone.
* **Large neighborhoods.** The recoded graph is connected and has diameter at most $`C\sqrt n`$ for a fixed integer $C$. Each cell has constant internal diameter and any two cells of its square are within twice the side in grid steps. At level $r$ one may require, when $`C^2 n\le r^2`$, that the histogram equal that of one whole graph of the profile on $n$ vertices. This is a finite Presburger list per level, obtainable by enumerating the possible full balls and checking them. It retains every genuine witness and becomes exact at that radius. There is no claim of a sharp growth transition between the two regimes.

[The arithmetic checks](levels.py) compare 134 strips including cut crossings, very large columns and rational endpoints, with 5,898 floor and carry checks, and test the single excluded size on 7,320 pairs. The dimension estimate and the growing-radius conclusion are candidate proofs. Neither the comparator graph nor enumeration of the full ball list is offered as an efficient procedure.
