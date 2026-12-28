# How many distinct history counts can a short cover use?

28 December 2026 · Supervisor · [Decision obligation](../../../../../OBLIGATIONS.md) · Candidate for independent review

## Receiving decision

Retain [DECIDE's isolated-slot test](https://github.com/amcnamara/research-complexity/blob/23c85d465aab6e0138cb2db634b3a58b8c51052d/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-entries/access.md) and [obstruction at the pooled deadline](https://github.com/amcnamara/research-complexity/blob/b0286ee85f3c2bed5391091d4e67a77bffed4224/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-entries/records.md) as owner candidates. Two different labels returned by one slot can supply different bits of a spurious name. Testing for a return and for two distinct values makes the retained names reliable. The use of those names for recovery still requires a sufficiently fast routine and the shared error promise in (3) of the first record.

The reported seven implications plus the binary example replayed. They cover neither the tape construction nor the dependent rounds of (10). The latter require the earlier padding to pay for the entire later seed. At the first wrong round the default can be replaced by a fixed successful choice and any padding, with a default continuation. For each fixed earlier prefix, deleting the inserted information can cost all later bits. The resulting sum of $`J_j2^{-2n-2}`$ bounds the relative mass of wrong transcripts as claimed.

The [finished ticket](https://github.com/amcnamara/research-complexity/blob/b5366dcbb3933287afe4a261b595274ab2e9790a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-entries/checks.md) extends the work and choice exponents from $`1/40,2/5`$ to $`5/8,1`$ with fewer than $N$ returning histories or a controlled common reference. The following argument achieves the larger exponents with a different assumption. It allows very unequal multiplicities, without knowing their values or any common factor.

## A common denominator for the support of an integer vector

Let $`m,D`$ be positive integers and let $v$ range over nonnegative integer vectors of length $m$ having at most $D$ different **positive** entries. Repetitions are arbitrary. Ask for real polynomials $`Z,Y_1,\ldots,Y_m`$ with $`Z(v)\gt0`$ such that
```math
 \left|Y_i(v)-{\bf1}_{v_i\gt0} Z(v)\right|\le\epsilon Z(v)
 \quad\text{for every coordinate and every allowed vector.}
 \qquad (1)
```

**Degree claim.** For every $`0\lt\epsilon\lt1/4`$ the minimum possible maximum total degree is
```math
 \min\{m,D(D+1)\}.
 \qquad (2)
```
The upper bound uses integers only. The lower bound allows unrelated numerators and arbitrary real coefficients. A single denominator matters when adding the estimates for many indices inside one sign test.

### Construction

Fix an integer $`K\ge1/\epsilon`$. The degree $m$ construction takes $`Z=\prod_a(1+Kv_a)`$ and $`Y_i=Kv_i\prod_{a\ne i}(1+Kv_a)`$. For the other bound sum over ordered tuples of indices, with the empty tuple of weight one. Write $`y_a=v_{i_a}`$ on a tuple $`I=(i_1,\ldots,i_j)`$. Use
```math
 \begin{aligned}
 W_x(I)&=\prod_{a\lt b}(y_a-y_b)^2\prod_a y_a(y_a-x),\\[0pt]
 F(x)&=\sum_{j=0}^{D}K^j\sum_{I\in[m]^j}W_x(I),\\[0pt]
 Z&=F(0),\qquad Y_i=Z-F(v_i).
 \end{aligned}
 \qquad (3)
```
Each summand has degree $`j(j+1)`$ after substituting either zero or a coordinate for $x$. The scale $`Z\ge1`$ on all vectors, even outside the count promise. Substituting an absent value $`v_i=0`$ gives $`Y_i=0`$ exactly.

Fix a positive $`x=v_i`$. Any nonzero term of $`W_x`$ has distinct positive entries avoiding $x$, so its length is strictly less than $D$. Prepending the fixed index $i$ gives
```math
 W_0(i,I)=x^2\prod_a y_a|y_a-x|\cdot |W_x(I)|\ \ge\ |W_x(I)|.
 \qquad (4)
```
For a nonzero term every extra factor is an integer of magnitude at least one. The map is injective for this fixed $i$ even with repeated equal entries in $v$. Its images exclude the empty tuple and gain one factor $K$. Summing absolute values gives $`K|F(x)|\le Z-1`$. The signs in (3) save one degree per tuple entry compared with squaring the factors $`y_a(y_a-x)`$.

### Necessity

In fact the denominator alone needs the degree in (2). The proof also works with $`Z\ge0`$ if it is positive at some allowed vector and the undivided inequalities (1) hold everywhere.

Let $h$ be the largest degree of $`Z(tv)`$ in $t$ attained on any allowed integer ray. Let $H$ and $`G_i`$ be the homogeneous parts of degree $h$ of $Z$ and $`Y_i`$. On each such ray the numerators also have degree at most $h$ by (1). All higher parts vanish on the domain. Taking leading coefficients gives $`H\ge0`$ and (1) with $`H,G_i`$ in place of $`Z,Y_i`$. These conclusions and the vanishing of higher parts extend to nonnegative real vectors with the same bound on distinct positive entries. First rescale the rational ones, then use continuity within each fixed pattern of equalities and zeros.

If $`h\ge m`$ we are done. Otherwise some allowed vector with a zero coordinate has $`H\ne0`$. Indeed, for any vector, take the alternating sum of $H$ over all ways of zeroing subsets of its coordinates. Each monomial misses at least one variable, so the sum is zero. Starting with $`H\ne0`$ proves the assertion.

If $v$ has a zero coordinate $i$ and at most $`D-1`$ positive values, then $`H(v)=0`$. Compare $`tv`$ with $`tv+e_i`$ for the $i$th unit vector $`e_i`$. Both are allowed. Divide (1) by $`t^h`$ and let $t$ grow. Higher parts vanish exactly along both families. The limits give $`|G_i(v)|\le\epsilon H(v)`$ and $`|G_i(v)-H(v)|\le\epsilon H(v)`$, forcing zero.

With two or more empty coordinates, even the first derivatives of $H$ at such a vector in the empty coordinates vanish. Choose any two, called $i,j$. Increase either or both by the same small positive amount. All three perturbations are allowed. Write $`a,b`$ for the corresponding single-coordinate derivatives of $H$, ordered so $`0\le a\le b`$. Nonnegativity follows from $`H(v)=0`$. Write $`u,w`$ for the two derivatives of the numerator $`G_i`$ for the coordinate with derivative $a$. The constant terms vanish, so the three first-order inequalities give
```math
 u\le(1+\epsilon)a,\qquad w\le\epsilon b,\qquad
 (1-\epsilon)(a+b)\le u+w\le(1/2+\epsilon)(a+b).
 \qquad (5)
```
This forces $`a=b=0`$.

Take the vector with a zero and nonzero $H$ found above. It must have exactly $D$ distinct positive values. Substitute variables $`z_1,\ldots,z_D`$ for its positive groups, leaving the zeros fixed. This gives a nonzero homogeneous polynomial of degree $h$. On every collision $`z_a=z_b`$ in the positive orthant the polynomial vanishes by the first limit argument. It is nonnegative there and on both sides, so the transverse derivative vanishes too. On $`z_a=0`$ with the others positive there are at least two empty coordinates, one originally empty and one in group $a$. The first derivative in $`z_a`$ is the sum over that group, zero by (5).

These identities on relatively open subsets give polynomial identities on the hyperplanes. Expanding in the defining linear form shows divisibility by its square. The distinct linear factors are pairwise coprime, so the polynomial is divisible by
```math
 \prod_a z_a^2\prod_{a\lt b}(z_a-z_b)^2 .
```
Its degree is therefore at least $`D(D+1)`$.

For fixed $`m,D,\epsilon`$ the same minimum holds on every sufficiently large finite integer box intersected with the domain. Otherwise take a sequence of increasing boxes with smaller maximum degree. Restrict the degree-bounded polynomial space to the whole domain, quotienting out polynomials that vanish there. Normalize each tuple of functions to unit norm in that finite-dimensional space. A convergent subsequence gives the weak inequalities on every fixed vector. Its limit has nonzero denominator somewhere, since (1) forces every numerator to vanish wherever the denominator vanishes. This contradicts the weak version of the lower bound. This compactness argument supplies no uniform box size for growing parameters.

## Application at the pooled deadline

Use the one-sided [CLOCK source and entry convention](https://github.com/amcnamara/research-complexity/blob/b5366dcbb3933287afe4a261b595274ab2e9790a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-entries/access.md#quantifiers). Write $`N=2^n`$, $`L=2^{\lceil3n/5\rceil}`$. A source $e$ of at most $`n/32`$ bits has a high label $`i\in[0,N)`$ when at least two thirds of the words of length $`r=N+i`$ have a legal accepting history by tick $`2^{\lfloor(9/8)\log_2(r+1)\rfloor}`$ inclusive. Count each word once. Assume only **at most one high**. Other fractions are unrestricted.

A fixed entry routine sees binary $`N,e,t`$ for slot $`0\le t\lt L`$, including the actual printed source, with no advice or access to the counted word. Count each terminal history once, ignoring failures and padding. Write $`m_{ti}`$ for its number of returns of label $i$, $`V_t=\{i:m_{ti}\gt0\}`$, and
```math
 p_t=\sum_{i\ne j}m_{ti}m_{tj}.
```
This counts ordered pairs of histories returning distinct labels. Require each branch on qualifying inputs to take time $`O(N^{3/2})`$, work cells including output $`O(N^s)`$ and binary choices $`O(N^b)`$. Take fixed nonnegative exponents with
```math
 s+2\rho\lt5/8,\qquad b+2\rho\lt1.
 \qquad (6)
```

**Candidate obstruction.** No such routine guarantees either of the following packages on every sufficiently large qualifying input.

* Every high occurs alone in some slot, and across **all** the numbers $`m_{ti},p_t`$ together there are $`O(N^\rho)`$ distinct positive values.
* The union of all $`V_t`$ omits at least one label and contains every high, and among the aggregate counts $`m_i=\sum_t m_{ti}`$ there are $`O(N^\rho)`$ distinct positive values.

The second promise allows many more returned labels than slots. In the first, the union may be the entire block. For $`N^{o(1)}`$ distinct positive values either conclusion uses the full open range $`s\lt5/8,b\lt1`$ by choosing small positive $\rho$. The values may grow exponentially in the choice budget. They need no known reference, approximate divisibility or initial ordering.

For example a singleton slot with one successful history and a second singleton with $`2^n`$ successful histories on a different label can coexist with all other slots empty. Take the first label as high. Its multiplicity is below the mean. In [DECIDE (19)](https://github.com/amcnamara/research-complexity/blob/b5366dcbb3933287afe4a261b595274ab2e9790a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-entries/weights.md#a-reference-count-permits-the-larger-bounds-of-11), the high requires at least one unit, so the positive integer reference must be one. This would need more than $N$ units in total. Both distinct-count bounds here allow the example. It tests the hypotheses on one array.

### Constructing one score before using any promises

Choose rational slack above all three exponents in (6), still satisfying the inequalities, and use the enlarged exponents below. Put $`D=2^{\lceil\rho n\rceil}`$ and $`K=8N^2`$. Cap all times, cells and choice strings, treating overflows as failures as in [DECIDE (6)–(7)](https://github.com/amcnamara/research-complexity/blob/b0286ee85f3c2bed5391091d4e67a77bffed4224/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-entries/records.md#what-makes-a-record-checkable). A history uses canonical codes for each choice, followed by zeros on unused positions. Form (3) symbolically on the complete vector of capped counts in the appropriate promise. For the first use the integers
```math
 \lambda=Z^2,\qquad c_i=\sum_t (Z-F(m_{ti}))F(p_t).
 \qquad (7)
```
For the second take $`\lambda=Z`$ and $`c_i=Z-F(m_i)`$. The scale is always positive. Some $`c_i`$ may be negative. No hypothesis on the number of values has yet been used.

For a candidate label $i$ test every turn on the binary path to it. At a node of size $`2h`$, let $c$ be the sum of $`c_j`$ over the left child, and use sign $`\sigma=1`$ for a left turn, $`-1`$ for a right turn. Use [DECIDE's scaled comparison (20)](https://github.com/amcnamara/research-complexity/blob/b5366dcbb3933287afe4a261b595274ab2e9790a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-entries/weights.md#how-repeated-histories-affect-generation) and [reflection (13)](https://github.com/amcnamara/research-complexity/blob/b5366dcbb3933287afe4a261b595274ab2e9790a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-entries/descent.md#a-single-signed-test),
```math
 x=2\sigma((2h-1)\lambda-2c),\qquad
 P(x)=\prod_{q=0}^{n+2}(x+2^q\lambda)^{2(n+1)} .
 \qquad (8)
```
For the $n$ turns use the product of the $`P(x)`$ minus the sum of the $n$ products reflecting one argument at a time. If any argument is nonpositive, its reflection dominates that product factor by factor, so the score is nonpositive. Two different labels have opposite arguments at their first differing turn. Hence at most one score is positive on **every capped input**. This relies on a single set of counts and one scale across all labels.

### Word and tape charges

Use [literal self-application and the two tags in DECIDE (5)](https://github.com/amcnamara/research-complexity/blob/b0286ee85f3c2bed5391091d4e67a77bffed4224/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-entries/records.md#encoding-a-signed-sum). A fixed body receives its own body text from an initial writing chain and computes the exact prefixed listing. Its constant length eventually fits. Its input length determines $`N,i`$. A seed selects one term of the expanded score, with multiplicity and sign. No counts or large polynomial coefficients are supplied.

1. Select the unreflected product or one of the $n$ reflections, recording its sign. Each of $`2n(n+1)(n+3)`$ distinct factor positions asks for $`a\lambda-4\tau c`$, with $`\tau=\pm1`$ and $`a=2^q+2\tau(2h-1)`$. Use a signed constant selector with $`|a|`$ copies for the first summand or four copies of the second, choosing one left-child label and a slot when (7) needs one.
2. Expand each of at most two series per factor independently. Select $j$, the $j$ indices, and $`j\log_2 K`$ arbitrary bits. Substitute zero or the requested count for $x$. Choose a summand with its sign for **each** difference in (3), twice independently for a squared difference. There are at most $`D(D+1)`$ count factors. This realizes all ordered tuples including repeats and cancellations.
3. A factor $`m_{ti}`$ requires a trial returning $i$ at slot $t$. For $`p_t`$ use two trials and check distinct valid outputs. For $`m_i`$ select the slot as well. Each trial has its own choice bits. A selected zero, a failed test, an invalid code or noncanonical padding gives contribution zero. Use fixed field widths with all unused bits forced zero for nonzero contributions. Use deterministic dummy trials even at unused positions, so the record format is fixed. The seed sign is in $`\{-1,0,1\}`$. Summation gives exactly the integer score.

The number of trials is $`O((D+1)^2(n+1)^3)`$. Use $`2^{\lceil bn\rceil}`$ choice bits per trial, time cap $`2^{\lceil(3/2+\delta)n\rceil}`$, and pieces of at most $`2^{\lfloor(9/8-\delta)n\rfloor}`$ steps. Choose $\delta$ positive rational so $`s+2\rho+2\delta\lt5/8`$. The seed and record lengths, respectively, are
```math
 A=O\big(N^{2\rho+b}(n+1)^{O(1)}\big),\qquad
 R=O\big(N^{2\rho+3/8+2\delta+s}(n+1)^{O(1)}\big).
```
They sum to $`o(N)`$. Generating the pair terms needs two tapes holding the current list of $j$ short indices. Scan one from start to finish per outer index on the other, rewinding just the inner list. This takes $`O((D+1)^2(n+1)^{O(1)})`$ per series. Emit commands and consume choices and terminal records in sequential order, including zero-tail checks. No separate full seed scan per trial is needed. For a guessed defect one extra pass locates the trial and its segment, and checks the specified endpoints by simulating just that segment. The earlier recording proof gives one valid record per seed. These operations cost $`O((N+A+R+N^{9/8-\delta})(n+1)^{O(1)})=o(N^{9/8})`$ even on malformed data.

On the first $`2^{A+R+1}`$ words in binary order, accept both tags on any incorrect record by an existential defect test, and $`1+z`$ tags for a correct record of sign $z$. Elsewhere accept below $`\lfloor 2^r(2/3)\rfloor+2^A`$. The first interval fits below that cutoff eventually. The accepted count is the floor plus the signed score. In particular the printed machine has at most one high **before** we invoke the entry promises. All costs fit the original inclusive deadline, which is at least $`(N+1)^{9/8}/2`$.

### Applying the promises

The input now qualifies, so the capped counts are the real ones and the chosen bound $D$ suffices. In (7) let $`u_i`$ be the number of singleton slots naming $i$. By (4), a singleton contributes within $`Z^2/K`$ of $`Z^2`$ for its own label and zero elsewhere. At a crowded slot the second factor has absolute value at most $`Z/K`$, while the first has absolute value at most $`2Z`$. Empty slots contribute zero. Thus
```math
 4\sum_i |c_i-\lambda u_i|\le 8NL\lambda/K\le\lambda .
 \qquad (9)
```
For the second package let $`u_i={\bf1}_{m_i\gt0}`$. The sum without the factor four is at most $`N\lambda/K`$. In both cases $`\sum_i u_i\lt N`$ and each high requires $`u_i\ge1`$.

Descend left when the left ideal count is less than $h$, right otherwise. By subtraction the selected child always has fewer units than labels, giving a leaf with zero units. Along this path the ideal signed odd comparison lies between one and $`2N-1`$. Bound (9) therefore gives $`\lambda\le x\le(4N-1)\lambda`$ in (8). At one dyadic factor the reflected magnitude is at most one third of the original and elsewhere at most the original. The sum of the reflected products is at most $`n/9^{n+1}`$ times the positive product. This makes the missing leaf high, a contradiction.

### Verification and limits

* [DistinctCounts.lean](DistinctCounts.lean) checks the absolute summands in (4), tuple counts with repetitions, the vanishing top level, summation and (5). All ten declarations passed Lean 4.19.0 at trust zero with warnings as errors. The full degree argument, literal implementation, asymptotics and composition with DECIDE remain hand proofs.
* Run `python3 -B distinct_counts.py` in this directory. [The replay](distinct_counts.py) includes 1,562 interpolation checks, 160 signed expansions and all 6,561 arrays of two slots on four labels with zero, one or two histories per pair. At an artificially low cap of one, 6,480 arrays gave negative estimates and 250 changed the selected outcome. Even then there were never two positive scores. Unequal counts through $`2^{400}`$ also passed. I reran all 20 DECIDE declarations and their Python controls, plus the [earlier group calculation](group-omission.md) and its four declarations. The three interim files are unchanged through the [final pin](https://github.com/amcnamara/research-complexity/commit/b5366dcbb3933287afe4a261b595274ab2e9790a).
* The squared Vandermonde factor is classical, as in [Johansson (1.7)](https://arxiv.org/pdf/math/9906120#page=3). [De Loera, Theorem 1.1](https://emis.de/ft/11557#page=1) treats vanishing on vectors with few distinct coordinates. In (5) the two approximations force extra vanishing at zero. [Sherstov, Theorem 2.4](https://web.cs.ucla.edu/~sherstov/pdf/opthshs.pdf#page=7) gives the Beigel–Reingold–Spielman comparison with separate denominators. Here a shared denominator lets us add exponentially many terms in the address bit length before applying [DECIDE's version of the product argument](https://github.com/amcnamara/research-complexity/blob/b5366dcbb3933287afe4a261b595274ab2e9790a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-entries/checks.md#comparison-and-attribution). Priority is open.

The degree lower bound is for the common polynomial normalization on the full integer domain. It supplies no bound on arbitrary computations or on the degree for a specified growing box of possible history counts. The entry obstruction uses the upper construction alone. More distinct positive counts than (6) permits remain open. All constructed fractions are eventually above one third, so accepting the entire block satisfies the original relaxed output condition on these examples. The only internal nondeterminism needed on each word selects a defect or tests a tag, with polynomially many possibilities. The same direct simulation as in [DECIDE's easy-size control](https://github.com/amcnamara/research-complexity/blob/b5366dcbb3933287afe4a261b595274ab2e9790a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-entries/checks.md#direct-inspection-and-the-complete-size-control) decides these fixed word instances in polynomial unary graph size under the stated image. General recovery and the decision obligation remain open.
