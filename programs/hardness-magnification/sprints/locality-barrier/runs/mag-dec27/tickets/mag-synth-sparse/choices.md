# Accounting for the description of the positive identifier

This is a strengthening of [the decision transfer (1)](transfer.md). An unrestricted language may remember an entire choice of wiring per length. What if the block test must receive the map description on its pins? Even then the same bounds hold. For the square MCSP slice **one fixed language in $`\mathsf{NP}^{\oplus\mathsf P}`$ suffices** with nonuniform wiring. This is a structural upper bound with an external counting oracle. The argument below gives no efficient ordinary implementation of the test.

## A short description for the map

Pad $H$ to at least $n$. Keep $`F=2^{\lfloor n/10\rfloor}`$ and $`m=N/F`$. Set

```math
d=2^{\lfloor(\log n)/2\rfloor},\qquad
K=64d(H+1),\qquad p=n+2H+4.
```

We describe an identifier with $p$ output bits. All its choices take $`O(nK+p)=o(B)`$ bits. The first maps are independent of $Y$. Later choices can depend on $Y$. The probabilistic argument selects constants and wiring once, before any input.

**Spread.** Map the $N$ positions to $m$ buckets in each of three independent rows. For each row take independent uniform coefficients for a polynomial of degree below $K$ over $`\mathbb F_{2^n}`$. Evaluate at the position in binary, projecting to $`\log m`$ coordinates. Any $`j\le K`$ distinct labels are independent and uniform by polynomial interpolation, since the evaluation map onto $j$ field values is surjective linear.

Some choice simultaneously has the following properties.

1. Every support of $j$ positions with $`1\le j\le K`$ hits strictly more than $`j/2`$ buckets in at least one row.
2. Every bucket has load at most $`2F`$.

Indeed put $`t=\lfloor j/2\rfloor`$. A fixed support with $`j\ge 2`$ hits at most $t$ buckets in a given row with probability at most

```math
\binom mt(t/m)^j\le e^t(t/m)^{j-t}\le (ej/(2m))^{j/2}.
```

The sum of the three-row failure bounds over all supports is at most $`\sum_{j=2}^K (C\sqrt{KF^3/N})^j=o(1)`$ for an absolute $C$. Singletons always work. For a fixed bucket of load $X$,

```math
\Pr[X\ge 2F]\le \frac{\mathbb E\binom XK}{\binom{2F}K}
=\frac{\binom NK m^{-K}}{\binom{2F}K}
\le \left(\frac{F}{2F-K+1}\right)^K .
```

This is $`o(1/m)`$ since $`K\gg n`$ and $`K=o(F)`$. Fix the rows. Take the unmasked parity of every bucket. Property 1 gives a singleton in some row of each small support, hence detection. A support larger than $K$ hits at least $`K/2`$ buckets in one row by considering a subset of size $K$. This latter fact counts **occupied** buckets, whose parities may all vanish.

**Choose a few extra bucket tests.** Select buckets with probability $`1/d`$ using another polynomial of degree below $K$ over $`\mathbb F_{2^n}`$ on distinct bucket names across all rows. This is possible since $`3m\le N`$ eventually. Require $`\log d`$ designated output bits to vanish. The expected number selected is $`3m/d`$, so with probability at least $`3/4`$ there are at most $`12m/d`$.

For each pair of positives at distance above $K$, designate $`K/2`$ occupied buckets in **one** such row before the selection. The indicators there are independent with mean sum $`32(H+1)`$. The probability that fewer than $`16(H+1)`$ are selected is at most $`e^{-4(H+1)}`$ by the lower-tail Chernoff bound. The sum over fewer than $`2^{2H}`$ pairs is below $`1/4`$. Fix a choice with both guarantees.

**Mask.** On each selected bucket compute one additional parity restricted by a common binary mask $D$. We use the [third small-bias construction of Alon, Goldreich, Håstad and Peralta](https://johanhastad.se/almostindep.pdf#page=3). Pick independent uniform $`\alpha,\beta`$ in $`\mathbb F_{2^p}`$. In a fixed binary basis let $`D_i=\langle\beta,\alpha^i\rangle`$ for $`0\le i\lt N`$, with $`\alpha^0=1`$. For every nonempty set $U$,

```math
\mathbb E(-1)^{\sum_{i\in U}D_i}
=\Pr_\alpha\left[\sum_{i\in U}\alpha^i=0\right]\le N/2^p .
```

Average first over $`\beta`$ and use the root bound for a nonzero polynomial. For a fixed distant pair take $`k=2H+4`$ selected occupied buckets among the designated ones. The intersections $`U_j`$ with the difference are disjoint and nonempty. Write the indicator that every masked parity vanishes on the difference as

```math
2^{-k}\prod_{j=1}^k (1+(-1)^{\sum_{i\in U_j}D_i}).
```

Each nonconstant term of the expansion has a nonempty union of indices. Thus its expectation before the scaling is at most $`N/2^p`$. The joint failure probability is at most $`2^{-k}+N/2^p=2^{-2H-3}`$. Union over positive pairs fixes one good mask. Disjointness within one row is essential here.

**Compress.** Write the unmasked bucket bits and then the additional bits in fixed row and bucket order, using a zero in every unselected slot of the second half. This gives $`M=6m`$ bits $`z_j`$ indexed from zero, injective on $Y$. Use the $p$ coordinates of

```math
f(x)=\sum_{j=0}^{M-1}z_j(x)\gamma^j\in\mathbb F_{2^p}.
```

A uniform $`\gamma`$ gives any distinct pair of these vectors a collision probability below $`M/2^p\le 2^{-2H-4}`$ for large $n$. Union over positive pairs fixes $`\gamma`$. The map is binary linear. Its matrix has at most $`pM=o(N)`$ entries.

## Price and uniformity

The three polynomials for spreading and one for bucket selection cost $`4nK`$ bits. Field representations by monic irreducible polynomials, the mask, $`\gamma`$, dimensions and tags take $`O(n+p)`$ further bits. Write $c$ for a padded header containing all these fields and the chunk address. Since $`K=O(\sqrt n H)`$, we have $`c=O(n^{7/2}\log n)=o(B)`$. Reserve it even on the auxiliary calls. Use data arity $`b=\lfloor B\rfloor-c`$ and chunk width $`b-p`$, both $`(1-o(1))B`$.

* The unmasked bucket parities have $`3N`$ data leaves. The additional parities use at most $`(12m/d)2F=o(N)`$ leaves. There are $`O(m)=o(L)`$ trees, with depth at most $`\lceil\log_b(2F)\rceil`$. A zero slot uses one shared constant.
* The linear forms on $M$ inputs have depth at most $`\lceil\log_b M\rceil`$. Since $`FM=6N`$, the sum of the two depths is bounded by $`\log_b N+O(1)`$.
* Apply [the same checks (3)](transfer.md#exact-block-checks) at this identifier, including the header in each query. Their conjunction adds at most $`\log_b N+O(1)`$ levels. Headers use $`o(N)`$ pins in total. The tree count from the transfer proves the same bounds on $`Q,A,W,J`$ as there.

The oracle can now be defined **before** the maps are chosen. It takes the choices as operands. For any given family it uses only the positive relation, the map convention and the stated tags. An effective positive relation gives a decidable language. No oracle call has to validate success of a choice. Correctness only uses the chosen constants. The circuit layout is obtainable in time polynomial in $N$ given those $`o(B)`$ advice bits and the dimensions, by forming the buckets and linear map. There is no efficient uniform selection assertion.

For exact MCSP with $`s=n^2`$, the check language admits a more specific description. Guess a legal paid gate list of size at most $s$ with its output. Verify the requested raw chunk against this list. To enforce the identifier, for each of its $p$ bits compare the requested value to the parity over binary addresses $i$ of the following predicate.

* Evaluate the guessed list at $i$.
* Take the AND with the coefficient of position $i$ in the specified identifier bit.

Given $i$ and the header, this coefficient takes polynomial time in the query length. Position $i$ enters three unmasked buckets and at most three masked buckets, whose indices follow from the polynomials. Add the corresponding powers of $`\gamma`$ for the contributing slots and read the requested coordinate. Exponents have $`O(n)`$ bits, so repeated squaring suffices. The guessed list is shared by every parity test. These are $`\oplus\mathsf P`$ queries inside a nondeterministic polynomial-time check. The unary $n$ and explicit fields bound all check dimensions by polynomials in the query length, except for the addresses quantified in the parity predicates. Encode the chunk start and width directly. Ill-formed syntax can be rejected and field arithmetic on syntactically valid but unsuitable moduli can just use polynomial remainders. The auxiliary tags for AND and parity are polynomial time. This establishes one $`\mathsf{NP}^{\oplus\mathsf P}`$ language for the slice, with all computations inside that language charged as single external answers.

## Why one language needs an order of quantifiers

Fix **one** arbitrary oracle before *all* sparse families. With this oracle, $`O(N/B)`$ gates of arity $`O(B)`$ including ordinary gates, two constants, and one decision output give at most $`2^{O(N\log N)}`$ possibilities at a length. Each ordered pin names an input, a constant or an earlier output, and the gate types and lengths fit this same description cost. But already sets of $N$ positives, with $`H=n`$, give

```math
\binom{2^N}{N}\ge (2^N/N)^N=2^{N(N-n)}
```

different functions. To allow family-dependent big-O constants one can count even $`nN`$ pins and $`nN`$ gates with any fixed finite list of ordinary types alongside the fixed oracle. This still gives only $`2^{O(n^2N)}`$ descriptions. Choose a missed set at every sufficiently large length. No family within the target orders for this oracle decides that sequence. This quantifier reversal is strictly stronger than the locality definition. It raises no obstruction for a single specified MCSP family.

The seeded proof and counts are hand arguments. The proof uses the finite-field mask as a distribution with small parity bias. It does not assume the outputs on several buckets are independent.
