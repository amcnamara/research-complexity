# Converting dependent integer identities without an integral column basis

**Result for `binary`.** On the supplied list of violation columns, a polynomial bound on two quantities suffices at any degree. Check the inverse of one row minor of a column basis, then the individual denominators of the remaining columns in that basis. The conversion keeps the CNF, degree, allowed source clauses and integrality. It can remove exponentially large multiplicities even when **no linearly independent sublist admits an integer proof**, and every full-rank minor has an exponentially large cofactor. The [degree-three obstruction](degree.md) shows why a small rational replacement alone does not suffice.

## Inputs and test

Use the pointwise convention of [the program strategy](../../../../../../STRATEGY.md) at `bda3f83ca9c30216f2b64e944a9e7ac628b9d8b1`. Input is an explicit CNF and an integer identity $`Az=\mathbf 1`$ on $k$ listed columns, with binary signed coefficients. Each column fixes a consistent partial assignment extending one specified clause violation. Degree $d$ counts all fixed literals including the violation. Keep one source for each merged column. Let $n$ count the used variables, and $N$ the total input bit length including the formula, literal and clause indices, and all coefficient bits. No assignment oracle, randomness, error or change of relation is used.

Take a rank-$r$ basis $B$ of the columns, reorder $`A=[B\ C]`$, and choose $r$ assignments $I$ for which $`R=B_I`$ is invertible. Define

```math
L=\max_i\sum_{\ell=1}^r |(R^{-1})_{i\ell}|,\qquad
T=R^{-1} C_I,\qquad b=R^{-1}\mathbf 1_I.
```

For each extra column let $`q_j`$ be the least positive integer clearing all denominators of its coordinate column $`T_j`$. Write $`Q=\max(\{1\}\cup\{q_j\})`$. Both $L$ and $Q$ depend only on the chosen support and pivots. A family may for example require $`L,Q\le k^c`$ for a fixed $c$. The individual order $`q_j`$ divides $`|\det R|`$, but using that determinant as the common modulus can lose exponentially.

Because restriction to $I$ is injective on the column span and the identity is supplied, $C=BT$ and $`\mathbf 1=Bb`$ on **all** assignments. Write $`z=(z_B,z_C)`$. For every $j$ subtract from $z$ the nearest integer to $`z_{C,j}/q_j`$ times the integral dependency $`q_j(-T_j,e_j)`$, with $`e_j`$ the corresponding unit vector. The result has the form $(b-Tv,v)$ with $`|v_j|\le q_j/2`$. It is integral by subtraction, even when $b$ is fractional. No integral spanning claim about those dependencies is needed.

Every entry of $b,T$ is bounded in magnitude by $L$. The new coefficient maximum and unary mass are at most

```math
\max\{Q/2,L(1+(k-r)Q/2)\},\qquad
rL+\frac{1+rL}{2}\sum_j q_j,
```

respectively. Support stays within the $k$ columns. Repeated signed copies of the new weights now give the unary proof. At full column rank the old cofactor bound $H$ gives $`L\le rH`$ and recovers the old $`k^2H`$ bound.

## Finding the pivots and charging for bits

One can accept pivot indices and assignments as a checkable certificate of the condition, or find a particular set deterministically.

1. The Gram matrix of $A$ augmented by the constant column is available without listing the $`2^n`$ assignments. For each pair of partial assignments use zero on conflict and $`2^{n-h}`$ otherwise, where $h$ is the size of their union. This takes $`O(k^2 n)`$ bit-position inspections on dense masks and entries have at most $n+1$ bits. The squared norm of the claimed residual verifies the input. Greedy independent columns of the Gram matrix on the original $k$ columns give a basis because a real matrix and its Gram matrix have the same kernel.
2. To extend a list of fewer than $r$ independent rows of $B$, find a nonzero rational vector $v$ annihilated by those rows. The sum of squares of $Bv$ over all assignments is positive. Bisect successively by each bit, keeping a side with positive sum. The same intersection counts with the prefix fixed compute both sums. The final row has nonzero pairing with $v$ and extends the list. At most $nr$ bisections suffice. Pivots found this way need not minimize either parameter.
3. Compute $T,b,L$ by exact elimination and each $`q_j`$ by least common multiples of reduced denominators. Greedy selection, row construction and these tests take polynomial bit time. For example, clearing a null vector by pivot minors needs $`O(r\log(2r))`$ bits per entry for zero-one rows. Gram minors take $`O(k(n+\log(2k)))`$ bits by the determinant expansion. Fraction-free elimination or ratios of minors suffice throughout. Orders divide the same nonzero minor determinant. Quotients of the input coefficients and the accumulated corrections use polynomially many bits, including the original coefficient lengths. Rounding costs one signed division per extra column followed by $O(kr)$ integer updates. There is no loop up to the input mass.

For output mass $M$ the merged list uses $`O(k\log(2+M))`$ coefficient bits in addition to its column descriptions. Printing the unary list costs $`O(M(1+d)\log(2+N))`$ bits and comparable copying time with indexed literals. Thus the promised case is a polynomial-time transformation. Failure of the chosen test says nothing about a different basis or replacement.

The same calculation works directly for a **formal** sparse twin identity when the test is applied to its formal columns, including the supplied Boolean and complement multiples. Use coefficient rows for monomials, the unit vector of the constant monomial as target and the supplied product degrees. Each clause violation is one twin monomial and each side generator has at most three signed terms. The matrix is explicit with entries bounded by one in absolute value. The argument and bounds above apply by restricting the actual target. Passing the semantic test alone does not assert that the formal test passes. For fixed degree the elementary completion in [degree.md](degree.md) preserves degree. For general degree the separate completion bounds in [the SYNTH comparison](../ge-synth/conversion.md) allow degree overhead.

## A more flexible condition and its limit

Let $u$ be any rational coefficient vector for the same identity. Let integral dependencies $`g_i`$ span the kernel over the rationals, and decompose $`z-u=\sum_i\alpha_i g_i`$. Then

```math
y=z-\sum_i\mathop{\mathrm{round}}(\alpha_i)g_i,\qquad
Ay=\mathbf 1,\qquad
\|y\|_1\le\|u\|_1+\tfrac12\sum_i\|g_i\|_1 .
```

Indeed $y$ is integral and the coefficients of the moves in $y-u$ have magnitude at most one half. Rank and coordinates are checkable by the same Gram method and rational elimination. For polynomially many polynomial-bit supplied moves this takes polynomial time in the descriptions. This gives a bound even for overlapping dependencies. For instance if all available parent-minus-two-children literal splits on the list span the kernel, select $k-r$ independent ones for additive cost $3(k-r)/2$. They can be listed by trying each free literal of each parent and testing membership of both children. No integral generation or sign constraints are needed. In the earlier test use $u=(b,0)$ and the displayed dependencies. In [the obstruction](degree.md) every nonzero integral dependence changes $`a_0`$ by a nonzero integer, hence changes $`a_t`$ by at least $`2^t`$. This defeats short spanning moves even though a small rational identity exists.

[Rounding.lean](Rounding.lean) proves the general inequality and exact integer identity from the signed input, pointwise zero moves and rational decomposition. Rank extraction, finding a good minor, the bit bounds and the examples are hand arguments. The pinned Lean 4.19.0 check of `UnaryRounding.replace` reports only `propext`, `Classical.choice` and `Quot.sound`.

## An infinite family requiring all dependent columns

Use $`p\ge 1`$ disjoint groups of seven unknowns each. Within a group write $`u_1,\ldots,u_4,v_1,v_2,v_3`$. A row $(i,j)$ sums all seven except $`u_i,v_j`$ and sets that sum equal to one. Use $(1,3),(2,3),(3,3),(4,3),(4,1),(4,2)$ in order. Concatenate groups into a single zero-one system $`Ew=\mathbf1`$, with zeros outside the indicated group. Use the exact width-three construction of [degree.md](degree.md) at `134f9727602d705d7be97948a4ea90c0eaad2802`.

Subtracting rows forces each group to have common values $u,v$ with $3u+2v=1$. Every integer solution has $u=1+2z$, $v=-1-3z$ for an integer $z$, independently by group. Neither value can be zero. The exact correspondence forces every clause coefficient to be one of these up to sign, so **every** degree-three integer proof needs all $`k=\Theta(p)`$ columns. The choice $z=0$ gives minimum mass $k$. Taking $`z=2^{10p}`$ gives an input with $`O(p^2)`$ bits and exponential mass.

The full dependence space splits into $p$ disjoint directions. On one group the corresponding primitive vector has entries of magnitude two on the $u$ clauses and three on the $v$ clauses. Thus $r=k-p$, and any column basis must omit exactly one clause per group. In any nonsingular $r$-row restriction of any such basis, if $a$ omitted clauses have magnitude two, exchange those $a$ clauses simultaneously for included magnitude-three clauses in their respective groups. The absolute determinant is multiplied by $`(3/2)^a`$ by column multilinearity and the disjoint dependencies. The new determinant is integral, so $`2^a`$ divides the old determinant. Exchanging instead in the other groups shows $`3^{p-a}`$ divides it as well. Thus every nonsingular minor of order $r$ has magnitude at least $`2^p`$ and some cofactor at least $`2^p/r`$ by expansion along one row.

### Explicit good pivots

Omit the all-zero pad of each $`v_3`$ base cube $`x_j`$. Keep all other clauses. Use the following selected rows. A reference copy has all pad bits zero, including a cube with no pads. Keep every pad bit zero until the last step.

1. Use the $6p$ row assignments in the projection of [degree.md](degree.md). They see only reference base cubes. On the six kept base unknowns in each group the determinant has magnitude three. Subtract row $(4,3)$ from the last two to isolate $`v_1,v_2`$ up to signs. The other four columns have matrix $`J_4-I_4`$ with $`J_4`$ all ones.
2. For each column $j$ of $E$ and each of its blocks $(l,r]$, take the projection row for $l+1$ and flip only $`x_j`$. Among block terms exactly this falling reference cube fires. This gives a unit pivot after the base coefficients.
3. For each internal block $(l,r]$ of $j$ set only cut $`y_r`$ to one among internal cuts. This activates its rising transition. In each other column at most one rising transition is possible, since a rise must end at $r$. Choose its $x$ bit to kill the corresponding mismatch and set $`x_j=1-e`$ to activate the desired one. This isolates a unit pivot among rising terms. Base and falling terms are already accounted for.
4. For every nonreference copy satisfy its cube and keep all unrelated private bits zero. Only that nonreference term fires among the remaining columns, again giving a unit pivot.

This square minor has determinant of magnitude $`3^p`$. Its diagonal blocks are a direct sum of fixed six-by-six matrices followed by three identity layers. Solving in this order with input of maximum magnitude one bounds the first layer by a constant and each subsequent layer by one plus $k$ times the prior maximum, giving $`L=O(k^3)`$. The fundamental dependencies have $`q_j=3`$ since the omitted position has magnitude three and some included position has magnitude two. The rational basis proof has $v=0,u=1/3$. Nearest reduction sends every omitted coefficient to $-1$, forcing $z=0$ and attaining the optimum. In particular the distinguished basis itself does not carry an integral proof.

[orders.py](orders.py) checks the selected rows, full rank by independent multilinear expansion, determinant, inverse row norm, orders and both integer identities exactly for $p=1,2,4,8$. At eight groups it gives $k=956$, $r=948$, $`|\det R|=6561`$, $L=379/3$, and mass 956 from 2,785,365,088,392,105,618,523,030,460. [two.py](two.py) separately compares the path criterion with exact rank on all 256 two-variable supports without the constant. Both accept the same 157. Run from this directory with the pinned sibling math environment.

```sh
python3 -B orders.py
python3 -B two.py
file="$PWD/Rounding.lean"
cd "$(git rev-parse --show-toplevel)/lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
```

## Attribution and decision

* The closest local sufficient condition is the full-column-rank minor argument in [STRATEGY.md](../../../../../../STRATEGY.md). The historical [OH-COMPLETE](../../../../../../../../branches/odd-hitting-side-terms.md) at `bda3f83ca9c30216f2b64e944a9e7ac628b9d8b1` completes sparse semantic identities with side terms and preserves signs of individual copies up to reversal. It gives no binary-to-unary conversion.
* Integer proximity and primitive circuit bounds have a substantial history. Compare [Cook, Gerards, Schrijver and Tardos, 1986, Theorem 1](https://www.math.uwaterloo.ca/~bico/papers/sensitivity.pdf) and [Ekbatani, Natura and Végh, v2, §9](https://arxiv.org/pdf/2108.03616v2#page=36). They address proximity of optima using global subdeterminant or circuit parameters. Here unconstrained signs and a supplied integral point allow elementary rounding with one spanning list. No new general proximity theorem or priority claim is intended.
* The pre-disclosure prediction was that the terminal intersection still needs an independent unary certificate. Accept [SYNTH's comparison](../ge-synth/conversion.md) at `1c0209351e20a6fc95c80c70d595084bb6a461a4`. [Alekseev and Gaevoy, ITCS 2026, Theorem 25](https://doi.org/10.4230/LIPIcs.ITCS.2026.8) require Resolution and unary weighted Resolution with terminals on the same formula. This supplies no replacement for the test above. [Göös et al., v3, question 3 and Theorem 16](https://arxiv.org/pdf/2205.02168v3) allow larger degree in simulation and give a general magnitude bound exponential in a degree-dependent polynomial. [Braulov, Filmus and Smal, v1, December 22, 2026, Theorems 3.4 and 4.1](https://arxiv.org/pdf/2612.37676v1#page=14) report failure of unrestricted simulation by personal communication. The attributed separation was not found as a public proof in this search. No external separation is a premise here.
* The search used the shared program and historical indices, semantic search with lexical fallback on stale shards, the local academic index (S2AG CS v2 2026-11-10, Crossref to arXiv 2026-07, arXiv updates through 2026-12-23), and primary web sources. Checked references and citations under arXiv 2205.02168, FOCS and JACM identifiers, plus the new preprint whose citation coverage was missing. Search terms included unary Nullstellensatz, Signed and Weighted Hitting, coefficient lower bounds, subcube partitions and circuit imbalance. Private results and recent editions remain coverage gaps.

The conversion question has a positive answer under the stated tests and an unconditional negative answer for general exact degree preservation. This does not establish or refute unrestricted simulation. The next distinct test is whether a constant amount of extra degree beyond the input **clause width** can still force exponential integer mass in a family with a short binary identity at that budget. The single-row correction in [degree.md](degree.md) rules out using that construction unchanged.
