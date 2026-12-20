# One bounded-degree field suffices for exact noisy stationary quantum output

RANK · `j20-rank-algebraic` · 20 December 2026 · start `4b2b6cb97`. Hand proof with finite and partial formal controls. Independent review and priority open.

## Statement

Fix physical dimension $d$ and alphabet size $q$. Let the symbol maps $`E_a`$ be completely positive on complex matrices, with trace-preserving sum $T$. Supply their linear map entries and a stationary density $X$ with rational real and imaginary parts, taking $B$ bits altogether. Replace every output independently by a uniform letter with probability $`1/100`$.

An exact homogeneous hidden Markov model (HMM) for this law exists with
```math
 \begin{aligned}
 \text{states and deterministic explicit compilation bit cost}&\le2^{O(B)},\\[0pt]
 \text{common real number field degree}&\le C(d).
 \end{aligned}
 \qquad (1)
```
One initialization and one rule for jointly emitting and transitioning give every finite word probability at all lengths. There is also a succinct version with $`O(B)`$ persistent bits, polynomial transient work to compute the next transition probabilities and expected polynomial bit cost per emission with fresh fair coins. Count the component, phase and all control. The output law is stationary from initialization. A stationary hidden initialization is optional and also possible within the explicit bound.

The exponential state cost is necessary in the worst case by [the qutrit family](j20-rank-gap-realization.md) `8a9d925b7` even over arbitrary reals. The field cannot always be rational by [the reducible qubit](j20-rank-rational.md) `4b2b6cb97`, a direct application of [Denis and Esposito, v1, Proposition 9](https://arxiv.org/pdf/cs/0602093v1#page=14). No minimum degree beyond this distinction is claimed.

## Split stationary inputs by rank

Use $`L=d!`$. A node in the construction consists of a positive integer $g$ and a trace-one density $Y$ fixed by $`T^g`$. Start at $`(1,X)`$. On $`S=\mathrm{supp}(Y)`$, the density $Y$ is faithful. Each length-$`g`$ product $`E_u`$ maps the matrix algebra on $S$ into itself. Indeed $`0\preceq E_u(Y)\preceq T^g(Y)=Y`$ and every positive matrix on $S$ is bounded above by a multiple of $Y$. Use positivity and linear span. The same holds for observed block maps since they are nonnegative sums of the products.

Denote the restriction of $`T^g`$ by $U$. It is a trace-preserving channel on $S$. Compute the real linear space
```math
 \mathcal V=\{H=H^*\ \text{on }S: U^L(H)=H\}.
 \qquad (2)
```
There are two cases.

**One dimension.** Then $U$ is primitive. To see this, any invariant Hermitian direction for $U$ lies in $`\mathcal V=\mathbb RY`$. The complex fixed space is its complexification. The eigenvalue one is semisimple because the powers of a channel are bounded. For instance the trace norm is contractive on Hermitian inputs by positive and negative parts, and real and imaginary parts suffice for boundedness on all matrices. Hence the spectral radius is one and this eigenvalue is simple. Both fixed matrices $Y$ for $U$ and the identity for its adjoint are positive definite on $S$.

By [Szehr and Wolf, v1, Definitions 1–2 and Lemma 1, pp. 3–4](https://arxiv.org/pdf/1506.07550v1#page=3), the unital adjoint is irreducible and its peripheral eigenvalues are precisely the roots of unity of some order $`m\le\dim S`$. The primal has the conjugate spectrum. All those eigenvalues would give fixed directions for $`U^L`$, so (2) forces $`m=1`$. Trivial peripheral spectrum in this irreducible case gives primitivity. This is a leaf.

**More than one dimension.** Find a nonzero traceless $`H\in\mathcal V`$ by linear algebra. Since $H$ has both signs, $`Y+tH`$ is positive semidefinite exactly on a bounded closed interval $`[a,b]`$ with $`a\lt0\lt b`$. The endpoints are singular on $S$. They are the closest negative and positive real roots of $`\det_S(Y+tH)`$ since $Y$ starts positive definite and a zero eigenvalue first occurs at the boundary. Equivalently diagonalize $`Y^{-1/2}H Y^{-1/2}`$ to justify the test. Make two children
```math
 (gL,Y+aH),\qquad(gL,Y+bH)
 \quad\text{with weights}\quad \frac b{b-a},\ \frac{-a}{b-a}.
 \qquad (3)
```
The trace remains one, both densities are fixed by $`T^{gL}`$, and their weighted sum is exactly $Y$. Each child has smaller rank, so the depth is at most $`d-1`$, the leaf count at most $`2^{d-1}`$ and each $g$ at most $`L^{d-1}`$. These are constants for this theorem.

[Carbone and Pautrat, v1, Proposition 5.7, p. 10](https://arxiv.org/pdf/1507.08404v1#page=10) identify minimal enclosures with supports of extremal invariant states. Here the explicit split uses fixed directions of a **power** to include the periodic case. It never requires a unique decomposition, orthogonality of the two supports, or a way to distinguish the components from emitted letters. At each split linearity in the initial density gives the mixture identity on *every* word, including prefixes shorter than the new block. Only the initial density is split. There is no physical measurement of which child occurred.

## Compile the leaves

Use an orthonormal basis for each support, for example by Gram–Schmidt on independent columns of its density. The primitive channel $U$ of a leaf is the sum of the restricted length-$`g`$ clean maps. Its observed alphabet consists of words of length $g$ and the observation channel on these words is the product of the original channels. Its entries are at least $`w^g`$ for $`w=1/(100q)`$. The intermediate one-letter updates need not preserve the leaf support.

Use the [primitive construction](j20-rank-primitive.md) `fec081b47`. In dimension $`k=\dim S`$, [Sanz et al., v2, Proposition 3 and Theorem 1](https://arxiv.org/pdf/0909.5347v2#page=2) give some $`1\le h\le k^4`$ with positive definite unnormalized Choi matrix $`J=J(U^h)`$. Test powers by determinant. Since $`\mathrm{Tr}\,J=k`$, its least eigenvalue is at least $`\alpha=(\det J)/k^{k^2-1}`$. Pairing the Choi matrix with a transposed density and a one-dimensional projector gives $`U^h(Z)\succeq\alpha I`$ on every density $Z$. Thus the leaf's stationary density $Y$ has this lower bound. With $`n=gh`$, each length-$`n`$ observed map $`F_y`$ dominates $`w^n U^h`$ on positive inputs in this support. Its output on any density has trace in $`[w^n,1]`$. Consequently
```math
 F_y(Z)/\mathrm{Tr}(F_y(Z))\succeq\beta I,\qquad
 \beta=w^n\alpha\ge2^{-O(B)}.
 \qquad (4)
```
The bit estimate is justified below.

Set $`M=\lceil6k/\beta\rceil`$. As in the primitive proof, independently round all but one diagonal coordinate and the real and imaginary parts of each strict upper entry to adjacent multiples of $`1/M`$ with unchanged mean. Fill in the missing diagonal by trace one and reflect by conjugation. Maximum absolute row error is at most $`3(k-1)/M`$ including the last diagonal. Hence every corner of positive probability used for $Y$ or for (4) is a density. Round $Y$ to initialize. At grid point $Z$ emit block $y$ with probability $`\mathrm{Tr}(F_y(Z))`$ and round the normalized successor in (4). The probability-weighted expected successor for this word equals $`F_y(Z)`$. By linearity this propagates the entire sequence of unnormalized block states in expectation and gives the correct probabilities by trace.

Pay for individual outputs by retaining the grid point, the leaf and the prefix $v$ of the current block already emitted. Use successive conditional probabilities
```math
 \frac{\mathrm{Tr}(F_{vc}(Z))}{\mathrm{Tr}(F_v(Z))}
 \qquad (|v|\lt n)
```
for the next letter $c$, and reset the prefix only at the block end. For partial blocks embed $Z$ back into the original space, apply the actual observed maps there, and take trace there. At block end the image is again supported on $S$. No denominator is smaller than $`w^{|v|}`$ by expansion. This rule is exact at intermediate lengths by telescoping.

Choose the initial leaf with the product of the weights along its path, store that choice forever and use its own block length. The total number of states is bounded by
```math
 \sum_{\text{leaves}}(2M+1)^{k^2-1}
       \sum_{j=0}^{n-1}q^j .
 \qquad (5)
```
In particular no common alignment of the different leaf clocks is needed.

## Arithmetic without a field extension per state

**Degree.** Count real and imaginary parts separately. Before enumerating any grid, the whole tree requires only a bounded number, depending on $d$, of square roots for orthonormal bases and degree at most $d$ roots for line endpoints. Linear systems can use pivoting and rational operations in the current real field. The letter entries introduce no generators. In particular the field $K$ generated by these finitely many selected real numbers has degree bounded in terms of $d$ by the tower law. Choi determinants, ceiling integers, grid corners, interpolation probabilities and all transition probabilities use only arithmetic in this same field. A separate choice of roots at every grid point would not give this conclusion.

**Size and root selection.** Here are explicit implementation details for the fixed-dimensional algebraic step. Describe a real number by a square-free integer polynomial and rational isolating interval. For the fixed number of operations making the tree, every such polynomial has bounded degree and $`O(B)`$-bit coefficients, with polynomial bit work. Use [Emiris and Tsigaridas, v1, Theorem 19 and Remark 20, p. 7](https://arxiv.org/pdf/cs/0512072v1#page=7) for univariate root isolation and separation. In fixed degree the interval endpoints can have $`O(B)`$ bits and distinct roots are separated by at least $`2^{-O(B)}`$. Further bisection to $N$ bits costs polynomial work in $`N+B`$. A nonzero selected number has absolute value between $`2^{-O(B)}`$ and $`2^{O(B)}`$, by elementary root bounds applied after removing zeros and also to the reciprocal polynomial.

For clarity, these univariate facts suffice even for dependent coefficients.

* For a sum or product of two numbers, take the polynomial with roots the sums or products over **all pairs** of roots of their describing polynomials. It can be computed by a resultant or a determinant in the tensor product of the two rational polynomial quotient algebras. For reciprocals first test for zero and strip any zero root. Clear denominators and take square-free parts. Degrees stay bounded and coefficient bit lengths stay $`O(B)`$ by fixed-size rational arithmetic. Refine intervals to select the intended result using separation, including when several pairs coincide. This also gives exact sign tests.
* For a univariate polynomial with real algebraic coefficients, trim zero leading terms and remove any zero root of the leading coefficient's describing polynomial. Take the product of the polynomials over all independent choices of conjugate candidates for the coefficients. This product is nonzero because each leading term is nonzero. It is rational and computed as the determinant of multiplication by the polynomial in the tensor product of the coefficient algebras, treating the variable as an indeterminate. Indeed over the complex numbers evaluation at the Cartesian product of roots diagonalizes multiplication by the univariate Chinese remainder theorem. The bounded size gives the same bit bounds. Isolate the real roots after clearing and square-free reduction, then keep only those testing to zero in the actual polynomial by the preceding arithmetic. This suffices for (3). No continuous choice of eigenvectors is needed.

The number of such operations along the tree is bounded independently of $B$. Each individual grid rule then takes just a bounded number of operations on the fixed algebraic data and rational entries of $`O(B)`$ bits. In particular a positive Choi determinant is bounded below as claimed in (4), and $M$ takes $`O(B)`$ bits. Integer parts of quantities of size at most $`2^{O(B)}`$ are found by binary search with exact comparisons.

**A single output encoding.** If a common parameter is desired, let the generators be $`\xi_1,\ldots,\xi_t`$ with square-free describing polynomials. The tensor product of the rational polynomial quotients has bounded dimension $D$. A linear form $`\theta=\sum_{j=1}^t h^{j-1}\xi_j`$ separates all $D$ candidate tuples of roots for some small integer $h$. Each pair excludes at most $`t-1`$ values, so try more than $`(t-1)\binom{D}{2}`$ values. Test separation by square-freeness of the characteristic polynomial of multiplication by the form. The power vectors of the form are then a rational basis, by the Vandermonde determinant on all tuples. Thus each generator is represented by a rational polynomial in the selected real $`\theta`$. Identify that root by its interval as above. In the rational-only case no parameter is needed.

The describing polynomial of $`\theta`$ need not be irreducible. Keep each output probability as a rational **function** evaluated at the specified root, with denominator tested nonzero there. Reduce numerator and denominator separately modulo the describing polynomial. This handles factors vanishing on other tuples without treating the product algebra as a field. All probabilities in the ordinary initialization and transition table have $`O(B)`$-bit descriptions in this encoding, since each formula has bounded size starting from the fixed data and a label. The actual field is $`\mathbb Q(\theta)=K`$.

**Work.** Expand reachable labels by exact positivity tests and the finite sets of interpolation corners. The count (5) is $`2^{O(B)}`$, with polynomial bit work per label apart from dictionary lookup. Even linear search through the current table suffices for (1). For the implicit version, retain only the label in (5). Recompute probabilities from it and the fixed data with polynomial transient work. A fresh uniform binary expansion samples a finite list of algebraic probabilities by comparison with cumulative endpoints. At precision $j$ the probability of needing more bits is bounded by the number of endpoints times $`2^{1-j}`$, by a union bound on adjacent binary cells. Exact comparison of an endpoint with a $j$-bit rational takes polynomial bit work in $`B+j`$. Each rule has boundedly many outcomes, so the expected work is polynomial. The same argument initializes the leaf and first grid state.

### Optional stationary hidden initialization

For the initial row just constructed the output law is stationary because it equals the supplied law, but each leaf need only be stationary at block starts. Taking an arbitrary closed class could discard part of the required mixture.

For the full finite hidden transition matrix $A$ let $`\mu`$ be the initial row. The Cesàro limit of $`\mu A^j`$ is the unique row $`\nu`$ satisfying
```math
 \nu A=\nu,\qquad \nu-\mu=\gamma(I-A)
 \quad\text{for some row }\gamma .
 \qquad (6)
```
Indeed powers are bounded, so the fixed space and the image of right multiplication by $`I-A`$ are complementary. On the image the averages telescope to zero. Each shifted row gives the same cylinder probabilities by output stationarity, so the limit does too. Equation (6) is a consistent linear system over $K$. The row $`\gamma`$ need not be unique.

For a direct bit bound, use a maximal invertible minor of the coefficient matrix to solve on independent columns and set the remaining unknowns to zero. Find the minor by extending a nonsingular minor one row and column at a time, using the Schur complement to justify extension until full rank. For each minor clear row denominators as polynomials in $`\theta`$, using products nonzero at the selected root. The polynomial matrix entries now have polynomial degree and bit size in the explicit table size. The determinant has polynomial degree and its coefficients have polynomial bit size by expansion. Compute it by rational evaluation and interpolation at consecutive integers, using exact rational determinant algorithms with minor bounds at each evaluation. Reduce the resulting polynomial modulo the describing polynomial, then evaluate its sign at the selected root. All steps are polynomial in the explicit size because the parameter degree is bounded. Cramer's rule uses the same operations for solution entries, preserving the common field and the $`2^{O(B)}`$ explicit bit bound. The implicit cost claim uses the first initialization.

## Scope and checks

The [stationary positive-observation result](j20-check-stationary-noise.md) `493850120` gives existence over the reals for finite Hankel rank. The [rational gap construction](j20-rank-description.md) `fcb1f7d60` uses contraction in minimal coordinates. Here the physical quantum presentation supplies the fixed-dimensional supports for the split and the bounded full Choi rank time on each leaf. No gap, irreducibility or aperiodicity is promised on the input. No bound for general signed presentations without a gap follows. The constants can be very large as functions of $d$. The result concerns exact realization with supplied data, with no lower bound on the running time of sampling.

**Exposure.** I knew the primitive compiler, the irrational-weight example and the supervisor's suggestion to use extremal supports. Primary and archive searches on decomposition, peripheral spectrum, real algebraic sampling and noisy realization located the comparisons above. The contribution tested is their joint use in an exact cost bound. No independent novelty verdict.

**Finite tests.** Run `python3.13 -B metrics/information-dec20b/j20-rank-algebraic.py`. [Python](j20-rank-algebraic.py) checks the following with exact arithmetic.

* Modify the conjugate qubit of `4b2b6cb97` to measure its projectors $`P_s`$, emit a clean sign $y$ with probability $`1/2+sy\sqrt5/6`$, and prepare $`P_{-s}`$. This gives a period-two source with rational maps by conjugacy. The average fixes $`I/2`$. Check all 2047 words through length ten after replacement, comparing rational propagation with two algebraic phases. Projecting a one-letter prefix immediately back onto the starting line would give zero instead of a positive probability.
* For the identity channel split a mixture of two nonorthogonal pure states of trace overlap $`1/2`$. Check 28 determinant and endpoint cases through a mixture weight $`2^{-512}`$. A separate two-cycle mixture checks (6) where a single closed class would change the law.
* Use dependent roots $`x=\sqrt5`$, $`y=-\sqrt5`$ of the same polynomial. The form $`x+2y`$ separates all four candidate tuples. The denominator $`x-y`$ is valid at the selected tuple despite two spurious zeros elsewhere.

[Lean](j20-rank-algebraic.lean) verifies positivity and normalization of the two weights, preservation of an arbitrary linear word test, telescoping for (6) and the nonorthogonal determinant control. Run with Lean 4.19.0, repository Mathlib and `--trust=0 -DwarningAsError=true`. The four declarations print standard axioms. The decomposition and channel arguments, root algorithms, bit analysis and HMM construction are by hand. The controls do not implement the general compiler.
