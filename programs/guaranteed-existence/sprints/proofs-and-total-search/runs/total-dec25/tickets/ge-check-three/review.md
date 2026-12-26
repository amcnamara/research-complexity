# Independent review of the degree-two and degree-three claims

**Both claims hold in the Boolean pointwise model.** This verdict covers the [degree claims in ge-unary](https://github.com/amcnamara/research-complexity/blob/687def1de032af7963a4922f810d037e20fb9f50/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary/degree.md) at `687def1de032af7963a4922f810d037e20fb9f50`. The separate sufficient criteria in `conversion.md` are outside the assignment. I had reviewed the two ordering tickets and seen the program's minor criterion before freezing the tests. I reconstructed the literal path argument before reading the parent proof.

A column is a clause violation with optional extra literals. Drop inconsistent columns and repeated literals. Count all remaining fixed variables, including those from the clause. Work on the original assignments with both polarities. Coefficients of repeated copies can be added without increasing mass.

## Degree two on the supplied list

Use the unique multilinear representation of functions on the Boolean cube. For example, evaluation on each subset of variables set to one gives the sum of the coefficients indexed by its subsets, so subtraction in increasing subset size recovers every coefficient.

On each unordered variable pair the quadratic coefficients of the available patterns are signs. Whenever a linear combination gives an affine function, the quadratic sum must vanish separately on each pair. Choose a pivot pattern. Every other pattern cancels its quadratic term against the pivot by either addition or subtraction. After those eliminations the remaining pivot coefficient is zero. The resulting generators are the following differences of literals or constants.

* Two adjacent patterns sum to the common literal, viewed as its difference with zero.
* Two opposite patterns give $`LM-(1-L)(1-M)=L-(1-M)`$.
* Each supplied literal or constant one is already a difference with zero.

Connect the endpoints of each difference in the graph on $0,1$ and the $2n$ literals. Connect their complements too, reversing signs. If the constants lie in separate components, give those components their corresponding values and all others $1/2$. This respects complements and evaluates all edge differences to zero. Applied **after** eliminating the quadratic terms, it contradicts a real representation of one. In particular, an odd cycle forcing a half value elsewhere is harmless.

A simple path between the constants telescopes to one. It has at most $2n+1$ steps with at most two signed copies per step, giving $4n+2$. Every copy refers to an actual listed column, including when only degree zero or one was available. Grouping by variable pair and searching this graph needs only sorting the input and a linear traversal after deduplication.

**Stress test.** On $n\ge4$ variables use patterns 10 and 01 for each difference $`x_i-x_{i+1}`$ along a chain, and patterns 11 and 00 for $`x_{n-2}+x_n-1`$. No Boolean point avoids them all, yet the all-half assignment after elimination kills all these differences. Add $`x_1x_3`$ and $`x_1(1-x_3)`$. Now

```math
2x_1-2\sum_{i=1}^{n-3}(x_i-x_{i+1})
 -(x_{n-2}-x_{n-1})-(x_{n-1}-x_n)-(x_{n-2}+x_n-1)=1.
```

The distinct pairs each carry just two patterns. Quadratic cancellation hence leaves one coefficient per pair. Matching the constant fixes the coefficient on the last pair of the triangle, and matching variables backwards along the chain fixes every other one. Thus even over the reals the unique listed proof has mass $4n-2$. This tests the leading constant of the bound.

## Reconstructing the degree-three family

For $t\ge1$ let $E$ be the zero-one coefficient matrix of these rows, in order, for $`0\le i\lt t`$.

```math
a_i+c_i=1,\qquad b_i+c_i=1,\qquad a_i+b_i+a_{i+1}=1.
```

There are $m=3t$ rows and $q=3t+1$ columns. The unknowns in this system are weights. The Boolean variables are one $`x_j`$ per column, cuts $`y_1,\ldots,y_{m-1}`$ with fixed endpoints $`y_0=1,y_m=0`$, and the private bits specified below.

In each column $j$ split the row sequence into singleton ones and maximal runs of zeros. For each block $(l,r]$ with value $e$ include violations for $`x_j=1-e`$ together with either a fall or a rise from $`y_l`$ to $`y_r`$. Include the separate violation $`x_j=1`$. Simplify constants and omit impossible events. Complete every short event to width three with fresh private bits in all possible patterns. A violation specifies its clause by negating its literals.

**Size and occurrences.** Each column with $h$ blocks uses two private bits on the base event and one on each endpoint block. Both endpoints are distinct blocks since $m\ge3$ and every column is nonzero with singleton ones. The variable count is $`m-1+5q=18t+4`$. Each block gives two clauses, including each boundary fall after padding. Different internal blocks of one column have different endpoint pairs or orientations. Private bits separate padded groups and the base variable identifies the column. Thus every clause fixes three distinct variables and all the cubes are distinct.

A cut is a block boundary in exactly those columns in the union of its two adjacent row supports. Those unions have sizes three and four within a stage and four across stages. There are $`3t+4t+4(t-1)=11t-4`$ such boundaries counted over columns. Hence the number of clauses is exactly

```math
4q+2(q+11t-4)=40t-2\le46t+6.
```

A cut occurs four times per boundary, at most 16 times. A base variable occurs $4+2h$ times. Each column has at most three ones, and if three, two are adjacent, so $h\le6$. Private bits occur at most four times. Thus 16 suffices, below the requested 24.

## Why every replacement obeys the same equations

At degree three a consistent refinement of a clause cannot fix another bit. There are no missing replacement columns. Consider an identity with constant target $d$, either zero or one. In any padded group, hold its unpadded event true and vary the private bits. Only that group changes, forcing equal coefficients within it. Collapse the groups for evaluation.

Write $`w_j`$ for the base coefficient and $f,g$ for the fall and rise coefficients of a block in column $j$. Toggle just $`x_j`$ from zero to one. The base contributes $`w_j`$ to the change. Each active transition contributes its coefficient times $`1-2e`$. The total change is zero.

1. Set the cuts to fall just once inside the chosen block. This forces $`f=(2e-1)w_j`$.
2. At an internal block set the block endpoints in sequence to have a fall immediately before it, a rise across it, and a fall immediately after it. All other block transitions are flat. Both falls contribute $`-w_j`$ each, so the rise contributes $`w_j`$, giving $g=-f$. No rise exists on a boundary block.

The cuts are independent input bits, so these tests are legal even for nonmonotone patterns. They force every coefficient, including zeros. Conversely the resulting contribution for each column is

```math
w_j\left[x_j+\sum_{(l,r]}(y_l-y_r)(e-x_j)\right]
= w_j\sum_{k=1}^m E_{kj}(y_{k-1}-y_k).
```

Summation telescopes to $d$ if $`Ew=d\mathbf1`$. A single fall at each row in turn gives the converse. This correspondence is one-to-one and preserves integrality in both directions. For $d=0$ the solutions have $`b_i=a_i`$, $`c_i=-a_i`$ and $`a_{i+1}=-2a_i`$ with $`a_0`$ free. The dependence space is exactly one-dimensional over the rationals or reals.

## Costs on the same CNF

For target one, write $`z=a_0`$. Then $`b_i=a_i`$, $`c_i=1-a_i`$ and $`a_{i+1}=1-2a_i`$. The signed clause weights for each column are its unknown up to sign, repeated $4+2h$ times. The recurrence gives

```math
3a_i-1=(-2)^i(3z-1).
```

* Taking $z=1/3$ keeps every magnitude at most $2/3$, hence the rational mass is linear.
* Taking $z=2$ gives integral coefficients with $O(t)$ bits each, hence $`O(t^2)`$ coefficient bits in all. The clause names and literal lists add $`O(t\log(2t))`$ bits. Repeated doubling and copying are polynomial in this output size.
* An arbitrary integer replacement gives an integer $z$ since it is an actual base coefficient. Thus $`|3z-1|\ge1`$ and $`3|a_t|+1\ge2^t`$. Even one terminal copy forces mass $`\Omega(2^t)`$. Merging repeated signed copies only decreases the mass.

**Independent degree-four check.** Use column $`c_i`$ for the first two consecutive rows of each stage and $`a_{i+1}`$ for the third. For each chosen run $(l,r]$ in column $j$, add the falling terms minus the rising terms for its singleton ones, summing all pads. This gives $`(y_l-y_r)(1-x_j)`$. Add $`y_l x_j-y_r x_j`$ by refining the four padded base events at the two endpoints, omitting the zero boundary term. This requires at most one additional literal per copy. The contributions telescope to one. There are two transition copies per row and four base copies per nonzero endpoint of each of $2t$ runs, for $`6t+4(4t-1)=22t-4`$ signed copies before merging. All padding bits belong to the fixed CNF. No extension or dynamic rule is used.

## Verification and limits

[Independent replay](audit.py) reads the pinned generator by digest and discards its coefficient and block annotations. In independent coordinates $`u_i=2x_i-1`$, a fixed bit $b$ gives $`(1+(2b-1)u_i)/2`$. Expanding every cube in these coordinates gives exact signed multilinear rows. Fixing a single base entry as $z$, rational row elimination on the remaining columns solves simultaneously for the intercept and slope. The free entry and integral intercepts and slopes certify the integer parameter for each test. The mass is a convex function of $z$, so comparing zero with its two integer neighbors certifies the finite minima. The degree-four replay checks containment in the original clause family and expands its entire sum in the same coordinates.

| Stages | Columns | Rank | Minimum integer mass at degree three | Rational mass at one third | Degree-four copies |
|---|---|---|---|---|---|
| 1 | 38 | 37 | 18 | 16 | 18 |
| 2 | 78 | 77 | 42 | 100/3 | 40 |
| 8 | 318 | 317 | 3,906 | 412/3 | 172 |
| 32 | 1,278 | 1,277 | 65,856,165,186 | 1660/3 | 700 |

The [Lean check](Transitions.lean) proves `CutCheck.jumps` and `CutCheck.forced` over an additive commutative group. It takes the collapsed contribution of one column and invariance under the base-bit toggle, and forces all fall and internal rise coefficients. I also reran the pinned `two.py`, `degree.py` and `Projection.lean`. The parent's `UnaryProjection.projected` proves terminal growth given the active sets for its row tests. All three named axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. The path argument, correspondence to the actual CNF, counting and general degree-four construction are hand proofs. Replay from the repository root with Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` in the sibling math checkout.

```sh
work="$PWD/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-three"
python3 -B "$work/audit.py"
cd ../math
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean -t 0 -DwarningAsError=true -j 3 --root="$work" "$work/Transitions.lean"
```

**Scope of the binary obligation.** [Göös et al., v3, §2.5 question 3 and Theorem 16](https://arxiv.org/pdf/2205.02168v3) distinguish polynomial simulation and fixed-degree coefficient bounds. [Braulov, Filmus and Smal, v1, Definitions 2.1–2.2 and Theorem 4.1](https://arxiv.org/pdf/2612.37676v1) define semantic Hitting variants and attribute an unrestricted separation to Cavalar et al. by personal communication. No such separation is needed here. The local program and academic searches covered unary Nullstellensatz and Signed and Weighted Hitting, including citation checks for arXiv 2205.02168 and the [journal DOI](https://doi.org/10.1145/3663758). S2AG CS dated 2026-11-10 did not resolve the newer preprint. The arXiv metadata through 2026-12-23 and targeted web search are partial. Priority remains open.

This confirms an obstruction to exact degree preservation in the given semantic model. The example itself loses the obstruction at degree four. No lower bound on higher-degree replacements or separate accounting for formal side axioms follows from this verdict.
