# A bounded sum of powers suffices for every length in the block

SYNTH · [Density hypothesis and estimator](rows.md) · [Arithmetic in Lean](Walk.lean) · [Finite controls](walk.py)

**Theorem.** Assume the density-zero error guarantee in [the scalar model](rows.md#quantifiers). There is one deterministic fraction estimator with all the guarantees there and the following additional property. For every fixed valid table $e$, fixed positive integer $a$ and fixed finite $C$, along **all** dyadic blocks satisfying

```math
\sum_{N\le r\lt 2N}p_e(r)^a\le C
\qquad (1)
```

we have $`\max_{N\le r\lt2N}|v_r(e)-p_e(r)|\to0`$. In particular, if (1) holds in every sufficiently large block for some $`a,C`$, the promised bit is eventually correct at **every** promised length. The procedure takes none of $`a,C`$, a list of exceptional lengths or a modulus as input. Its common bound is $`2^{O(r+1)}`$. There is no requirement that the table have a total promise.

For example, a bounded number of arbitrary fractions per block, with all remaining fractions at most $`N^{-1/4}`$, satisfies (1) at $`a=4`$. Even the locations of the large fractions may be unknown. A positive constant fraction of lengths with $`p_e(r)\ge1/3`$ violates (1) for every fixed power as $N$ grows.

## A linear-time selection test

For each $a$ we construct a fixed test of the kind used in [the row argument](rows.md#realizing-a-row-by-legal-gap-inputs). It uses one common random seed of length $4N$. Its output set $S$ will satisfy

```math
\left|\Pr(r\in S)-p_e(r)^a\right|\le c_a/N
\quad\text{for all }r\in I_N
\qquad (2)
```

for a constant $`c_a`$ and all large $N$. No independence **between** candidates is needed. Fresh full words for every repetition would need a seed length whose ratio to $N$ grows with $a$. That change would invalidate the common time bound on the deterministic procedure.

### Short increments with small parity bias

Let $B$ be the least power of two at least $4a$. For $`2N\ge B^2`$ define integers

```math
M=2N/B,\qquad H=M/B.
```

On the finitely many smaller blocks use an empty set. An increment $Z$ is a string of $2N$ bits, made of $B$ chunks of $M$ bits each. Use a fresh uniform $2M$-bit string $Y$ and an independent uniform stride $h$ in $`[0,H)`$. Chunk $j$, for $`0\le j\lt B`$, is the length-$M$ window of $Y$ beginning at $jh$, indexing from zero. The last window ends before position $2M$. Both $`M,H`$ are powers of two.

For a fixed nonzero parity mask, encode its chunks by binary polynomials $`P_j(z)`$ of degree less than $M$, using the bit positions as exponents. For fixed $h$ the parity is a linear form in $Y$ whose coefficient string is the polynomial

```math
\sum_{j=0}^{B-1}P_j(z)z^{jh}.
```

It is unbiased unless that polynomial is identically zero. Such a stride supplies a root $`T=z^h`$ of the **nonzero** polynomial $`\sum_j P_j(z)T^j`$ over the integral domain $`\mathbb F_2[z]`$. The monomials for different strides are distinct. Hence at most $`B-1`$ strides fail. The absolute expectation of the parity sign is bounded by

```math
\lambda=\frac{B-1}{H}=\frac{(B-1)B^2}{2N}.
\qquad (3)
```

The uniform string $Y$ is shared within an increment. Between increments **both** the string and stride are fresh. This uses the polynomial root method of [Alon, Goldreich, Håstad and Peralta, Construction 3 and Proposition 3](https://www.math.tau.ac.il/~nogaa/PDFS/aghp4.pdf#page=10). Here the evaluations use distinct monomials and ordinary window copies. No field representation needs to be found.

### Joint frequencies

Start from a uniform $2N$-bit word and form $`a-1`$ further words successively by exclusive-or with independent increments. The seed length is at most

```math
2N+(a-1)(2M+\log_2 H)\le 2N+3aM\le4N.
```

Ignore unused bits. For $`a=1`$ only the first word is used. A candidate $r$ is selected exactly if the $r$-bit prefixes of **all** $a$ words have accepting paths through tick $32N$ inclusive. The $a$ paths need not be distinct.

Here is the error bound for this walk. In the real inner product given by uniform mean, let $P$ send a function $g$ to the function $`u\mapsto\mathbb E_Z g(u\oplus Z)`$. Let $J$ be the projection onto constants. The parity signs form an orthonormal basis by the same pairing as for the row inversion. Each is an eigenvector of $P$ with eigenvalue the expectation of its sign on $Z$. The constant eigenvalue is one. Equation (3) gives $`\|P-J\|_{2\to2}\le\lambda`$. For a fixed candidate let $D$ multiply by the indicator of its accepted-prefix event. The joint probability is

```math
\langle 1,D(PD)^{a-1}1\rangle.
```

Replacing each $P$ by $J$ gives $`p_e(r)^a`$, since taking the uniform mean resets the word. Replace the factors one by one. Each change has magnitude at most $`\lambda`$ by Cauchy–Schwarz, since $`D,P,J`$ are contractions and the constant function has norm one. This proves (2) with $`c_a=(a-1)(B-1)B^2/2`$. Compare the [expander walk hitting estimate, Theorem 4.17](https://people.seas.harvard.edu/~salil/pseudorandomness/expanders.pdf#page=14). We use the direct two-sided additive calculation above.

**Cost.** A fixed table can form all windows by scans. Compute the stride in unary by doubling a tally and appending the next bit, with total work linear in $H$ plus the number of bits. Form the $B$ offsets by repeated copying. Even a separate scan for every chunk of each increment costs $`O_a(N)`$ ticks. Each choice of paths uses a fixed number of tapes, initializes the prefix with blanks thereafter, checks the initial state, and stops checking at $32N$. The entire membership test has an effective linear clock depending on $`a,e`$. No single branch enumerates all $N$ candidates. To witness a tuple, guess only the fixed number requested, rerunning the test with the **same** seed. The subsequent [paid grouping](https://github.com/amcnamara/research-complexity/blob/1cdac24eab0725851694b3b35a6b4fc1fa217e88/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/one-deadline.md#exact-comparison-of-deadlines) applies to the complete row test including this work. The deterministic computation uses the fixed lengths $`8N+t`$ and the bounded affine lengths of the fraction estimator. All dependence on $a$ is in codes, constants of linear simulations and finite exceptional blocks.

## Turning bounded mass into pointwise accuracy

Let $`K=|S|`$. For any fixed positive integer $b$, put

```math
q_r=\Pr(r\in S,\ K\le b),\qquad \tau_b=\Pr(K\gt b).
```

Sum the unweighted [inverted rank masses](rows.md#recovering-all-coordinates-and-sharing-one-estimator) for all cardinalities $`1,\ldots,b`$ and each rank within each cardinality. The events for one $r$ are disjoint. This estimates every $`q_r`$ to uniform $`o(1)`$ error for fixed $`a,b,e`$. The separate overflow table estimates $`\tau_b`$ to $`o(1)`$. Clip the estimates to $`[0,1]`$. Equation (2) gives

```math
q_r-c_a/N\le p_e(r)^a\le q_r+\tau_b+c_a/N.
\qquad (4)
```

Include in the [common fitting rule](rows.md#recovering-all-coordinates-and-sharing-one-estimator) a local loss for each fixed $`a,b`$. It is the distance of $`v_r^a`$ to $`[\widehat q_r,\widehat q_r+\widehat\tau_b]`$. This lies in $`[0,1]`$. Use explicit unary repetition parameters capped by $N$, generating all needed rank tests within the same construction limits. Exact powers of grid values require $`O(a\log(2N))`$ bits. For each fixed loss, (4) and $`|x^a-y^a|\le a|x-y|`$ on $`[0,1]`$ imply uniform vanishing loss on the rounded truth **whether or not (1) holds**. Thus these tests cannot spoil the fitting theorem on dense blocks.

At the minimizing vector every such fixed loss tends uniformly to zero. The two powers lie within $`o(1)`$ of the same interval, so

```math
\max_{r\in I_N}|v_r-p_e(r)|^a
\le\max_{r\in I_N}|v_r^a-p_e(r)^a|
\le\tau_b+o(1).
\qquad (5)
```

The first inequality follows by expanding the larger base as the smaller plus their nonnegative difference. By (2) and linearity of expectation, on blocks satisfying (1),

```math
\mathbb E K\le C+c_a,\qquad \tau_b\le (C+c_a)/(b+1).
```

Take a limit superior along these blocks for each fixed $b$, then let $b$ tend to infinity. This proves the assertion. More generally (5) only needs that for one fixed $a$ the counts $K$ are tight along the blocks of interest, meaning $`\lim_{b\to\infty}\limsup_N\tau_b=0`$ there.

**Boundary.** This gives a sufficient condition for upgrading a single estimator. It does not assume that arbitrary tables satisfy the condition. In particular, if every word accepts, $`K=N`$ for every seed on large blocks and (5) is vacuous, although direct decision is trivial. In the other direction, an estimator with the two [row guarantees](rows.md#quantifiers) and this additional conclusion already implies the density hypothesis by its identity-map mean error and thresholding. The strengthening costs no extra hypothesis for obtaining the estimator. Its all-length conclusion remains conditional on the specified blocks.
