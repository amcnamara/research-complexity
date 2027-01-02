# How many independent functions must participate in one column?

**REFLECT · slack · candidate.** Every polynomial-width payment on the [whole grid](../../../../MODEL.md) needs many independent functions even after quotienting out **all** low-degree polynomials on a specific family of genuine strings. The bound holds within a single column, in fact in almost every column of that family. It applies to the joint price of signed mismatch ranks and an arbitrary nonnegative remainder, or directly to arbitrary factorizations of either shifted distance table. It rules out a class of restricted representations. On the same strings a recursive payment meets the dimension order at polynomial width for fixed degree. Thus this dimension bound alone cannot exclude polynomial cost.

## Statement

Use the [cycle substitution](cycles.md#the-restriction) with $`m(t+h)\le2r-1`$, $t$ the first odd integer at least $h$, and $`m\gt2(h-1)`$. Denote the $`mh`$ variable bits by $z$, the printed string by $`x(z)`$ and the two sides by $`A=\{G=1\}`$ and $`B=\{G=0\}`$. Use the space $`\mathcal P`$ of multilinear real polynomials of degree **less than** $h$ on $z$. For a list of functions on $A$, measure its dimension in $`\mathbb R^A/\mathcal P|_A`$. Equivalently this is the minimum number of additional arbitrary real functions needed to span the list together with all of $`\mathcal P`$. In the next statements **active at $y$** means that the opposite coefficient at $`x(y)`$ is nonzero. Restrict the functions to $A$ before measuring. Write $`q_y`$ for this dimension of just the active list at $`y\in B`$.

* For each signed mismatch matrix choose a rank decomposition on its rectangle and extend by zero. Use $s$ signed products altogether. Add all $u$ products of a nonnegative factorization of $E$ with $`\sum D_{ib}=\mathbf1+E`$. Measure the **combined** list of left factors. Put $`L=2s+u`$. Every choice works, including at $`s+u=\lambda`$.
* Alternatively take **any** nonnegative factorization of $`H-\epsilon\mathbf1`$ with $L$ products. Use its left factors. Every positive admissible shift works. The same statement holds for $`(f_1(x)-f_1(y))^2-\epsilon`$ using $`h\ge3`$ and the printed fields in consecutive bit order as below.
* In each case the conclusion applies separately in reverse with the right functions on $B$, using the opposite active coefficients on $A$. For a full-grid witness, functions or products can coincide or vanish upon restriction. Count the physical products once before restriction. One may delete inactive products.

Let $`D_0=\sum_{i=0}^{h-1}\binom{mh}{i}`$, $`R=4D_0 D_0!+1`$ and $`\delta=(2+\ln R)\exp(-2m/4^h)`$. Uniform mass below is on the entire $`mh`$-bit cube. For every integer $`q\ge0`$,

```math
 \Pr_z[z\in B,\ q_z\le q]\ \le\space
 \delta\sum_{j=1}^{\min(L,q+1)}\binom Lj. \qquad (3)
```

In particular fix $`h\ge2`$ and take maximal $m$. Then $`m=\Theta(n)`$. At every polynomial budget almost every column on $B$ needs $`\Omega(n/\log n)`$ active dimensions, with exponentially small exceptional fraction. More generally take $`h=\lfloor c\log_2 n\rfloor`$ for $`0\lt c\lt1/2`$. Here $`\ln(2+\ln R)=O(\log^2 n)`$, whereas $`m/4^h=\Omega(n^{1-2c}/\log n)`$. At polynomial budget the required dimension becomes $`\Omega(n^{1-2c}/\log^2 n)`$. The constants can depend on the budget exponent. The probabilities of the two sides tend to $`1/2`$, since $`\mathbb E(-1)^G=(1-2^{1-h})^m`$.

In either regime, to allow at most $q$ simultaneous extra dimensions in every column, one needs $`(q+1)\ln(L+1)=\Omega(m/4^h)`$. This excludes **every** polynomial budget if $`q=o(m/(4^h\log n))`$. The same obstruction applies if the dimension bound is imposed on the original bit polynomials of degree below $h$ plus $q$ arbitrary functions before substitution. All input bits restrict to literals or constants. Arbitrary signed recombinations of these functions are allowed. There is no bound on the precision of any submitted factor.

## A certificate with one test per support

Let $`F_1,\ldots,F_L`$ be nonnegative functions on $A$. Suppose every $`y\in B`$ has a nonnegative combination of these functions equal on $A$ to a member of $`\mathcal P`$ whose value at $y$ is strictly negative. In this paragraph measure $`q_y`$ on the support of that combination.

Restriction to $A$ is injective on $`\mathcal P`$, as is restriction to $B$. Indeed through any point take an $m$-cube, one bit per segment. In a segment with zeros vary all those zeros together, fixing the other bits to one. In an all-one segment vary its first bit. Each segment conjunction now equals its variable, so $G$ becomes parity. On this cube a polynomial vanishing on one parity class is equal up to sign to itself times the full parity character. Its character degrees are at most $`h-1`$ on the left and at least $`m-(h-1)`$ on the right. Orthogonality forces zero. This covers the original point and works for either side.

Choose a fixed linear complement to $`\mathcal P|_A`$ and decompose $`F_i=P_i|_A+U_i`$ with $`P_i\in\mathcal P`$ unique. The coefficients of the combination kill the $`U_i`$. By injectivity, after positive normalization they solve

```math
 \sum_i a_i U_i=0,\qquad \sum_i a_i(-P_i(y))=1,\qquad a_i\ge0.
```

Choose a solution of minimum support within the given support. The augmented vectors $`(U_i,-P_i(y))`$ on it are independent. Otherwise orient a dependence to have a positive coefficient and subtract the smallest ratio of a positive solution coefficient to a positive dependence coefficient. This preserves both equations and all signs, and removes a term. Hence the support size is at most $`q_y+1`$. Moreover the $`U_i`$ on it have a one-dimensional relation space. Thus the **same support** anywhere fixes the positive combination up to scale, regardless of the normalizing point. One test $`\sum_i a_i P_i`$ suffices per support. It is nonnegative on $A$ and negative at each $y$ covered by that support. The next section bounds the mass of its negative set by $`\delta`$. Counting supports proves (3), even if a different combination could be chosen in every column.

## A low-degree test can reject only a small set

Here is a self-contained estimate, using the classical generalized inner product discrepancy method and integer weights for polynomial threshold functions. Let $`P\in\mathcal P`$ be nonnegative on $A$. Its strict negative indicator $I$ agrees with $`(-1)^G I`$. The other orientation changes only the sign.

**Bound the coefficients of a test with the same strict negative set.** Add a sufficiently small positive constant on the finite cube to move all ties to the nonnegative side without losing a negative. Scale the resulting two strict signs to margin one. In the $`D_0`$ monomial coefficients impose these weak margin inequalities. The signed monomial rows span since the monomials are independent on the cube. A feasible point can be moved until $`D_0`$ independent constraints are tight. While their span is deficient, move orthogonally to the tight rows, choosing the sign to decrease some other slack, and stop at first contact. Clearing the determinant in absolute value at that solution gives an integer polynomial $Q$ with the same strict signs, no zeros and coefficients of magnitude at most $`D_0!`$ by expansion. We use these integers only to count sign patterns. It makes no assumption on the original shift, numerical precision or uniformity.

**Expand one interval.** As $`|Q|\le D_0 D_0!`$, reduce modulo $R$ from (3). Then $I$ is the indicator of the last $`D_0D_0!`$ residues applied to $Q$. The normalized Fourier coefficients of this interval have absolute sum at most $`2+\ln R`$. The constant term is at most one. At frequency $`j\ne0`$ the geometric sum has magnitude at most $`1/(R|\sin(\pi j/R)|)\le1/(2\min(j,R-j))`$. Sum the two halves. It suffices to bound correlation with each phase $`\exp(2\pi\mathrm{i}jQ/R)`$.

**Average away the phase.** View $z$ as $h$ independent columns of $m$ bits. Each monomial misses at least one column. Assign it to such a column and split the phase into $h$ unit complex factors, the $j$-th independent of column $j$. Apply Cauchy–Schwarz successively. At step $j$ condition on all other columns and all earlier copies. Remove the unit factor independent of column $j$, square the inner absolute expectation by introducing two independent copies of column $j$, and conjugate the second copy. Products of the remaining factors still miss their respective columns. Thus the absolute correlation to power $`2^h`$ is bounded by the expectation of the product of $`(-1)^G`$ over the $`2^h`$ choices of one copy of each column. For a single segment its exponent modulo two is

```math
 \sum_{\omega\in\{0,1\}^h}\prod_{j=1}^h z_{ij}^{(\omega_j)}
    =\prod_{j=1}^h(z_{ij}^{(0)}+z_{ij}^{(1)})\pmod 2.
```

This is odd with probability $`2^{-h}`$. Independence gives $`(1-2^{1-h})^m`$. Taking the root gives at most $`\exp(-2m/4^h)`$, proving the negative-set bound including the Fourier cost.

## Why each model pays

**Arbitrary signed payment.** Write the signed products as $`a_i(x)b_i(y)`$ with $`a_i`$ supported on the literal $`r_i(x)=1`$ and $`b_i`$ zero whenever $`r_i(x(y))=1`$. In this paragraph $x$ ranges over the printed rows, and $`b_i`$ includes restriction to the printed columns. Let $`M_i\ge\max_x |a_i(x)|`$. Use the two nonnegative functions $`M_i r_i\pm a_i`$ per signed product and the left factors of $E$. At $y$, take weight $`|b_i(y)|`$ on the choice **opposite** to its sign, taking neither for zero. Use the actual right coefficients of $E$. Their sum on the row side is

```math
 \sum_i M_i |b_i(y)| r_i(x)-\mathbf1,
```

because the negative signed contributions cancel the remainder exactly. This affine function of the input bits evaluates to $`-1`$ at the forbidden string. Modulo $`\mathcal P`$ the active dimensions are exactly those originally charged. The argument does not count the rank of $E$ over the reals in place of the number of nonnegative products. It needs each of their signs. Transposition exchanges the two opposite literals.

**Shifted distances.** The column itself is the combination. Its continuation to its own string is $`-\epsilon`$. Hamming is affine there. For the reflected distance, concatenate fields using ordinary consecutive binary place order in either direction within each field. Every doubled block of [the construction](cycles.md#one-literal-per-bit) has a constant product of the signs $`2x_i-1`$ because every variable digit appears twice. Each initial interval intersects at most one incomplete doubled block, so the product of signs on that interval is constant or a signed variable character. The expansion of $`f_1`$ is the weighted sum of these initial products, hence affine. Squaring gives degree at most two. This proof also works for any field permutation, with no assertion for an arbitrary interleaving of individual digits. A general internal interval touches **two** incomplete ends. It can be quadratic. Treating all tails as affine would be unjustified.

**Lifts.** For a cube separator pick one preimage at every printed required point, with its nonnegative slacks as row functions. On every forbidden string the Hamming affine form has a strictly positive minimum on the projected polytope. Subtract that minimum and use supporting multipliers on the lift. This gives the certificate even for unequal shifts. Equations and unbounded fibers do not affect the argument. Consequently polynomial cost requires the same excess dimension in these active slacks, regardless of which preimages were chosen. We measure how slack values vary across rows. The [grid review](https://github.com/amcnamara/research-complexity/blob/0229dcfad04f55ed1f5223e97474fc43c76e6d8e/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-check-grid/review.md) gives the corresponding full-grid comparison.

## Control at the same dimension order

Partition the $m$ segments into $`g=\lceil m/b\rceil`$ consecutive groups of at most $b$ segments. Write $`a_j(z)\in\{1,-1\}`$ for the sign of the cumulative parity after group $j$, starting with $`a_0=1`$. Use one displayed bit per underlying variable and pay remaining Hamming mismatches separately by the ordinary rectangles. Let $`H_j`$ count the displayed mismatches in group $j$ and put

```math
 T_j(x,y)=\frac{a_{j-1}(x)a_{j-1}(y)-a_j(x)a_j(y)}2 .
```

Here $`x,y`$ denote the **underlying** words in $`A,B`$. The sum telescopes to one. If the group inputs agree, $`T_j=0`$, otherwise $`|T_j|\le1\le H_j`$. Thus $`H_j-\epsilon T_j`$ is nonnegative for $`0\lt\epsilon\le1`$. Split columns by the group input and the preceding column sign. Each part uses one product since the next sign is determined. The resulting full $`H-\epsilon`$ on this restriction costs at most $`2N+g2^{hb+1}`$ products, using one common list for all columns at the chosen shift. Its entire left list lies in the affine functions plus just $`g-1`$ additional functions, the internal prefix signs. Both terminal signs are fixed on a side.

For the signed price use the directed rectangles scaled by $`1/\epsilon`$ as the signed summands and the displayed factorization divided by $`\epsilon`$ as the **paid** remainder. Total cost is at most $`4N+g2^{hb+1}`$. For the reflected table add $`D'-H`$ using $`4N`$ products from the [two splits](../../../../MODEL.md#pay-for-one-common-decrease). Its left factors are literals times constants or left tail factors, including their differences with constants. These are quadratic on the paired strings. In the expansion of a tail, multiplication by a literal forms a signed half-sum of two interval products, starting at that digit and just after it. Both have degree at most two. Thus for $`h\ge3`$ the added terms contribute no excess dimension. The prefixes can be generated by a scan and the group list by enumeration in polynomial time for fixed $h$ and $`b=O(\log n)`$. There are $`O(N)`$ bits per integer tail or distance, plus the shift bit length at rational shifts. This construction is per restricted table, with explicit work per string and product. Listing an exponential row set is not part of the size assertion.

With fixed $h$ and $b$ of order $`\log n`$, $`g-1=O(n/\log n)`$ matches the dimension order in (3) at polynomial cost. The [alternative with no remainder](cycles.md#a-common-unrestricted-payment-on-these-same-strings) can instead place the nonlinear functions in the signed terms. Hence the proof must measure both lists together. It cannot compel the remainder alone to be large here.

## Attribution and coverage

[Hrubeš, Theorem 2.5](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=13) is the separation comparison for a shifted Hamming table. The [decrease review](https://github.com/amcnamara/research-complexity/blob/3ae94155c3936688a54d10b43900d888ae42519d/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-check-shrink/review.md) addresses signed support payments. The [parity dimension calculation, (3)](https://github.com/amcnamara/research-complexity/blob/595d59281ed0831e7714c694a4cb50bc6e8874e6/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-shift/tradeoff.md) already gives a width tradeoff for global rank modulo affine functions on parity and a grouping construction. Here we charge the functions participating in a column, allow nonlinear polynomial dependence for free in that dimension count, and use the actual clique promises.

[Kabanets et al., Theorem 1 and p. 5](https://arxiv.org/pdf/2002.08533#page=5) consider formulas with polynomial threshold leaves. Our step concerns a union of individual one-sided tests. The generalized inner product estimate uses the [Babai–Nisan–Szegedy method](https://doi.org/10.1016/0022-0000(92)90047-M). See especially [Viola, Theorem 5 and the paragraph following it](https://www.ccs.neu.edu/home/viola/papers/ccsum.pdf#page=4) for Nisan's threshold comparison and the known exponential majority lower bound for fixed degree. We give the direct phase calculation to track $h$ and the mass of **each** exceptional set. No priority claim for these methods or this combination.

I searched the program and historical indexes, semantic search, primary statements and the offline academic graph. S2AG CS v2 is dated 10 November 2026, with citing years from 2020. Crossref preprint links are from July 2026 and arXiv metadata through 29 December 2026. The historical index warned of staleness. Reference and citation probes included the journal identifiers for Hrubeš on distances and separation, Babai–Nisan–Szegedy and Viola, Nisan's corpus identifier, arXiv `2002.08533` and its conference and journal identifiers, and arXiv `2105.11996` and its journal identifier. Several reference sets were empty, including the communication papers. The CCC identifier of the formula paper was unresolved locally. Recent overlaps and editions remain incompletely checked.

[Support.lean](Support.lean) verifies dependence removal and proportionality from independence of the augmented vectors, coordinatewise. Both declarations report only `propext`, `Classical.choice` and `Quot.sound` with Lean 4.19.0 at trust zero. The dimension counts, character arguments, comparison to actual factors and asymptotics are hand proofs. [support.py](support.py) checks 65,280 grouped payments across four choices at $`h=2,m=4`$, rational ranks on the first and last active supports at shifts one and $`2^{-193}`$, four negative supports with a unique minimal one, and 215 suffixes on synthetic doubled fields. The suffix test exposed the need for degree two inside the recurrence. The full location is affine and the unpaired control fails even a quadratic cap. None of these checks is an independent review.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect
python3 -B "$d/support.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Support.lean")
```
