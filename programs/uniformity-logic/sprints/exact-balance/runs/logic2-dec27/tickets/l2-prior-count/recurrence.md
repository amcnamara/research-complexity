# The forbidden-cycle question in Gessel

PRIOR · [Realization](../../../../../../OBLIGATIONS.md) · Attribution and conditional consequences

**Benchmark.** [Gessel, §10, author PDF p. 26](https://people.brandeis.edu/~gessel/homepage/papers/dfin.pdf#page=26) ([JCTA 1990](https://doi.org/10.1016/0097-3165(90)90060-A)) asks about P-recursiveness for regular graphs with forbidden subgraphs. He singles out cubic graphs without four-cycles and quartic graphs without triangles. His [Corollary 11](https://people.brandeis.edu/~gessel/homepage/papers/dfin.pdf#page=18) already covers finite degree sets with no such extra restriction. The counts are labelled and connectivity is unrestricted. [Fischer, Kotek and Makowsky, §9.2](https://janos.cs.technion.ac.il/RESEARCH/AMS-Book-files/pdfs/01_FischerKM-new.pdf#page=17) ([publication](https://doi.org/10.1090/conm/558/11047)) also discuss this question. Eventual periodicity modulo each fixed integer gives different information.

A P-recursive sequence satisfies a nontrivial linear recurrence with polynomial coefficients at sufficiently large indices. The labelled unary bit-time claim in [COUNT’s five-step calculation](https://github.com/amcnamara/research-complexity/blob/e7af61d56f389c888ed85fada41bb2dbdcdeb6ad/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-four/count.md) alone does not give such a recurrence. For example, the indicator of squares is easy to compute but has unbounded gaps between nonzero terms. Beyond the finitely many roots of the leading coefficient a long enough zero run would force an identically zero tail.

The following comparisons take the earlier signed descriptions **as premises**. They locate the applicable closure results. They do not certify either description, supply recurrence coefficients or settle the priority of any example.

## Which argument reaches four-cycles?

The earlier [flag representation, §§2–3](https://github.com/amcnamara/research-complexity/blob/89212843e0a9841a2b66a3abf2ad777ecc45bd9f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count/supports.md) and [D-finite calculation, §§1–2](https://github.com/amcnamara/research-complexity/blob/89212843e0a9841a2b66a3abf2ad777ecc45bd9f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count/recurrence.md) already suffice conditionally. Take depth four and keep only descriptors of degree three without a detected square at the root. At full flags, inspect nonbacktracking four-step returns. In a simple graph such a return has four distinct vertices before it closes. Chords are allowed. At partial flags the same test is a fixed function of the record. The signed cancellations invoked in the earlier argument permit that function, since toggling an edge on no short support cycle leaves every flag unchanged.

More explicitly, in the paired series of §2 set each rejected descriptor variable to zero. Send every object variable to $z$ and every retained descriptor variable to $`z^{4-l_r}`$, where $`l_r\le3`$ is its number of objects. The exponent totals four per vertex. For $`a_n`$ labelled square-free cubic graphs, the resulting series is

```math
 \sum_{n\ge0}\frac{6^n a_n}{n!}z^{4n}.
```

[Gessel, Lemmas 5–6](https://people.brandeis.edu/~gessel/homepage/papers/dfin.pdf#page=15) give the polynomial substitution and partial Hadamard closures used here. Extracting every fourth coefficient and removing the factorial normalization preserves P-recursiveness, as explained below. Thus the cubic case singled out in §10 would **already follow at depth four**. It would be misleading to credit that case solely to retaining edges between vertices on the rim of a two-ball.

## The extra power-sum step at length five

With the proposed description in [COUNT, §§2–4](https://github.com/amcnamara/research-complexity/blob/e7af61d56f389c888ed85fada41bb2dbdcdeb6ad/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-four/count.md), one can also apply the closure theorems to a fixed exclusion test on full induced two-balls. For instance require cubic degree and forbid any chosen subset of cycle lengths three, four and five. More generally a fixed connected forbidden graph of radius at most two, induced or ordinary as specified, is seen inside the ball at the image of a centre. Use the one-colour input and discard forbidden histogram letters and errors at their local weight. For this argument the block descriptions before power-sum recovery must count the proposed objects with their stated weights, including the independent auxiliary palette for *every* surviving choice. This is stronger information than availability of a polynomial-time table.

Here is how to avoid assuming that arbitrary coefficient recovery preserves D-finiteness. Use the auxiliary alphabet of size $b$, its variables $`X=(X_1,\ldots,X_b)`$, and power sums $`p_i`$ for $`1\le i\le b`$. Write $Y$ for the representative variable. The needed operation on symmetric coefficients is

```math
 p_i\longmapsto u/i,\qquad
 Y^r u^s\longmapsto [r=s].
```

A monomial $`Y^r\prod_i p_i^{m_i}`$ thus contributes $`\prod_i i^{-m_i}`$ exactly when $`r=\sum_i m_i`$. Use Newton identities to specify the elementary symmetric functions of $`\lambda_1,\ldots,\lambda_b`$ from the displayed power sums, over $`\mathbb Q[u]`$. Take the roots with multiplicity in a splitting field. The series

```math
 K(X,u)=\frac{1}{b!}\sum_{\sigma\in S_b}
        \prod_{i=1}^b(1-X_i\lambda_{\sigma(i)})^{-1}
```

is rational over $`\mathbb Q`$ in $X,u$. The common denominator $`\prod_{i,j}(1-X_i\lambda_j)`$ and the cleared numerator are symmetric in the roots and the denominator has constant term one in $X$. For each $X$ exponent the coefficient is polynomial in $u$. Taking the partial Hadamard product in $X$ multiplies each term by its averaged evaluation at the roots. Summing over the exponents of a symmetric coefficient gives its required power-sum specialization. Symmetry follows from the stipulated independence of the auxiliary palette. Averaging an arbitrary nonsymmetric polynomial would give a different operation.

For clarity, the inputs to this operation are D-finite under the stated representation premise.

1. For a finite block type $j$ let $`w_j`$ include the rational local factors, $`s_j\ge1`$ its size, $`a_j`$ the vector of auxiliary exponents, $`r_j`$ the representative count and $`h_j`$ the vector of external port counts. Choose integer $D$ so $`d_j=Ds_j-|a_j|-r_j-|h_j|\gt0`$, using sums of entries for the vector sizes. The block sequence with the ordering factorial divided out has series

```math
 \exp\Big(\sum_j w_j t^{d_j} X^{a_j}Y^{r_j}H^{h_j}\Big).
```

2. As in the earlier [pairing calculation](https://github.com/amcnamara/research-complexity/blob/89212843e0a9841a2b66a3abf2ad777ecc45bd9f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count/recurrence.md), for symmetric compatibility matrix $M$ the ordinary matching series is $`\exp(H^\top M H/2)`$ multiplied coefficientwise by $`\prod_i\sum_{k\ge0} k! H_i^k`$. The factorials restore distinguishable ports. All factors are D-finite. Apply this series by partial Hadamard product in $H$, then use $K$ in $X$.
3. Take the diagonal in $Y,u$, retaining their shared exponent in a fresh variable. Use [Lipshitz, 1988](https://doi.org/10.1016/0021-8693(88)90166-4), or [Chen, Chyzak, Ma and Zhu, Theorem 3.2](https://arxiv.org/pdf/2506.22011v2#page=4). Substitute $t$ for the diagonal variable and every $X$ and $H$ variable. All substitutions have zero constant term. The offset in $`d_j`$ makes the total exponent $Dn$ on every retained term. At any fixed size all the operations involve only finitely many terms.

The resulting D-finite series has coefficient at $Dn$ equal to the proposed count divided by $`n!`$. For a univariate series, equating coefficients of a polynomial differential equation gives a polynomial recurrence. For any fixed stride, use consecutive terms of the recurrence as a state, beyond the last exceptional index. With state dimension $w$, the next $`w+1`$ observations at that stride are linearly dependent as rational linear forms over $`\mathbb Q(n)`$. Clear denominators. Multiplying a sequence by $`n!`$ or dividing by $`6^n`$ also preserves this property since consecutive factors have rational ratio.

This conditional application reaches the specified subcubic exclusions, including pentagons. It does not address quartic graphs, arbitrary forbidden graphs, or the six-step contacts needed for general ordinary rank four. In particular a source asking about **all** fixed forbidden families has broader scope.
