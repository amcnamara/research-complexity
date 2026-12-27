# Comparison and checks for the period separator

[Proof](period.md) · [Rank obligation](../../../../../../OBLIGATIONS.md)

**Candidate for deletion.** All costs below use the [same exact slice](period.md#decision-and-inner-budget) with $`N=2^n`$. The charged inner gate budget is $`n^2`$. The outer predicate recognizes just the edited functions of at most $k$ parities, denoted by $X$. Its accepting rows pair with every rejecting MCSP column. Real nonnegative factors give ordinary Hamming distance less the same positive shift on every entry.

## What changed relative to the cubic trees

Let $Y$ denote the [earlier edited cubic-tree family](https://github.com/amcnamara/research-complexity/blob/dd7c3935b09ae217a90ec96960fce00d78aa9ef0/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-rank-sparse/sparse.md#statement-and-inner-costs) with its original edit radius $`t_0=\lfloor n\lfloor\log n\rfloor/8\rfloor\le t`$. Use base-two logarithms. Put

```math
P(z)=\prod_{j=1}^4 \left(\bigoplus_{i\in A_j}z_i\right),\qquad
Q(z)=\bigoplus_{i=1}^{\lfloor n/2\rfloor} z_{2i-1}z_{2i},
```

where the four $`A_j`$ partition the address coordinates as evenly as possible, and each parent parity in the product is evaluated as a bit. For a fixed table $g$ let $`D(g)`$ be its Hamming ball of radius $t$. Assume sufficiently large $n$.

1. **New rows.** $`D(P)\subseteq X\setminus Y`$. Four linear forms suffice. A path of depth at most $`\lfloor n/5\rfloor`$ leaves a free bit in each of the four parts. On a leaf subcube, fix every other free variable. On the resulting sixteen inputs $P$ is a product of four possibly complemented distinct bits. Its weight is one. Every polynomial of degree at most three has even weight there, since each monomial misses a variable. This includes the tree's constant and any allowed mask. Each such cell has at least one disagreement, so the distance including both edit sets is at least $`N/16-t-t_0\gt0`$.
2. **Old rows.** $`Q\in Y\setminus X`$, even allowing up to $`t_0`$ edits on $Q$. For any linear map $A$ in the new family, its kernel has dimension at least $`n-k\gt1`$. Choose $d$ there with a nonzero coordinate in some matched pair. Then $`Q(z)\oplus Q(z+d)`$ is a nonconstant affine bit, one on half of all addresses. A center $`T(Az)`$ has no change along $d$. Each disagreement of the centers can account for at most two starts of a changed pair. Thus the centers are at distance at least $`N/4`$, still positive after both edit sets.
3. **Joint residual.** $`D(P\oplus Q)\subseteq\mathcal A\setminus(X\cup Y)`$. In the first argument absorb $Q$ into the degree-at-most-three part. In the second choose $d$ in the common kernel of $A$ and the four parities, of dimension at least $`n-k-4\gt1`$, so $P$ contributes no change. The translate adds only $`O(n)`$ gates to an edited center in $X$.

Each radius-$`t`$ ball has $`2^{\Theta(n^2\log n)}`$ elements already from $`\binom Nt`$. The [inner description bound](https://github.com/amcnamara/research-complexity/blob/d9b84af06d275a6aad8e712d0c64312d7cd85b86/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-target/witness.md#the-comparison-and-the-maps) gives the same order for the log size of the whole accepted set. The residual count therefore persists after both deletions. It supplies no superlinear rank lower bound.

At any $`0\lt\epsilon\le1`$ the ordinary rank on the new rows alone is $`N+1`$. Indeed $`D(P)`$ contains $P$ and its unit flips. The rejecting set contains a table and its unit flips because $`(N+1)|\mathcal A|\lt 2^N`$. The two sets affinely span, and on the augmented sign coordinates the bilinear form has nonsingular diagonal $`(N/2-\epsilon,-1/2,\ldots,-1/2)`$. This is also a lower bound on nonnegative rank.

## Precision and the shift

In the [two choices of partitions](period.md#gate-wire-and-precision-costs), $q$ is the bucket length. The integer score weights have up to $q$ magnitude bits. With $W$ wires, listing source indices and signed coefficients and the cuts takes $`O(W(n+q)+Gn)`$ bits. This is separate from threshold gate count, the number of products and the bit cost of each rational factor entry. The first circuit meets the specified gate count, the second achieves polynomial precision with a larger gate count. Both give $`4N+o(N)`$ width.

**Adverse test for a single bucket.** Suppose integer coefficients $`a_i`$ in one score $`\sum_i a_i(x_i-y_i)`$ are used to test equality by whether the score is zero on two arbitrary $q$-bit strings. All $`2^q`$ subset sums must be distinct. Their range has length at most $`\sum_i|a_i|`$. Therefore $`\max_i |a_i|\ge(2^q-1)/q`$. This explains the high precision of the first circuit for this particular operation.

More generally, if a threshold subcircuit on two arbitrary raw blocks of length $L$ detects equality with $g$ gates, $w$ wires and integer weights of magnitude at most $`2^b`$, then

```math
L\le g\log(2w2^b+1).
```

Indeed the vector of contributions of the first block's primary wires to all gate scores must be injective. Equal vectors would give equal gate traces by induction for every fixed second block. Choosing that block equal to one of the two first blocks contradicts equality detection. A circuit computing clipped distance also detects equality from the same bits. This bound applies to an independent raw-block comparison, with output read from gate bits. It leaves open shared comparisons under other representations.

In the displayed circuit a comparison between distinct blocks has a path from a magnitude-$`2^{q-1}`$ port to the final gate through the count and selection tests. All other path weights have magnitude at least one on this path. Hence the **particular unit-gap backward budget** in the proof satisfies $`M\ge2^{q-1}`$. The endpoint $`1/M`$ can be tiny even after the parameter change. This restriction on the sufficient interval is not a rank lower bound at larger shifts. The full minimum could only grow superlinearly if that growth persists outside $X$. The rank on this residual, the small-width question at shift one, and ordinary decision-circuit lower bounds remain unresolved.

## Replay and scope of verification

Run at the repository root with the sibling math checkout and its built dependencies.

```sh
p=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-rank-period
python3 -B "$p/trace.py"
python3 -B "$p/controls.py"
d="$PWD/$p"
(cd ../math && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$d/Verify.lean")
node graph/github_math.cjs "$p/period.md" "$p/checks.md"
node --test graph/test_markdown_math.cjs
```

**Formal results.** [Verify.lean](Verify.lean) passed on Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Printed axiom lists contain only `propext`, `Classical.choice` and `Quot.sound` or a subset.

* `periodTest` proves exact period detection given the sampled change count for a nonperiod. It derives the $`2t`$ perturbation bound from an arbitrary permutation of addresses. `fiberVote` proves strict majority on a sufficiently populated constant fiber.
* `clipped_exact` proves (2) from separation of every set of $`t+1`$ positions. `exists_clean` proves that more than $t$ candidate blocks suffice in the presence of at most $t$ errors. `verify` proves both directions of the full clipped sum test, including the nonempty clean representative checks. The candidate may depend on the input. The hypotheses require enough positions, separating partitions, target sets of size greater than $t$ and identical predicted blocks within each target set.
* The sample and partition existence proofs, period span, assembly and cost of both circuits, application of the gate transfer, rank interval and residual comparisons are hand arguments. The [peer formalization](https://github.com/amcnamara/research-complexity/blob/71b757648e634c9f00911385f871d300d56ea915/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-threshold/Threshold.lean) checks the signed trace identity given its routing and separation hypotheses. There is no formal proof of the assembled MCSP statement here.

**Exhaustive small case.** [trace.py](trace.py) evaluates a threshold circuit simultaneously on all 65,536 truth tables for $`n=4`$, $`k=t=1`$. The direct comparison is the union of unit balls around the 32 affine centers. The finite circuit uses the 13 directions and starts from address 3 through 15, all four high indices, and two balanced partitions of four low positions into pairs. The span is formed by adjoining each passing direction to the previous finite span. This tiny realization substitutes enumeration of sixteen vectors for the polynomial elimination step. The samples suffice here because the only nonperiod differences of affine centers are constant one, each hyperplane retains at least five sampled points and a proper subspace of it has at most four, and each high type has at least two representatives.

There are 544 positive and 64,992 negative tables. Of the latter, 288 pass the dimension test and fail verification. This instance has 1,618 gates, 3,976 ports and backward budget $`100213953688`$ with repeated ports paid separately. The check uses one seeded opposite input per positive input, both the endpoint and one third of it, and integer arithmetic after scaling. It checks score cancellation, every margin and 1,088 exact sums of oriented products.

Holding the candidate at zero and varying just the verification stage gives the following numbers of wrong decisions on the same universe.

| Changed check | Errors | Failure mechanism |
| --- | ---: | --- |
| Cap at $t$ | 44 | Two differences in one block |
| Use the first partition only | 8 | Two differences in one bucket |
| Allow missing representatives | 50,625 | Empty ORs report zero |
| Drop cleanliness and take all matching blocks | 31 | One damaged representative can be counted against multiple blocks |

**Nonlinear and arithmetic controls.** [controls.py](controls.py) takes $`n=14`$, $`k=3`$, $`t=2`$. A full sample of 3,473 points of weight at most five and 99 high indices of weight at most four suffice. Every flat of codimension at most four leaves ten freely assignable bits, giving at least eleven full hits by assignments of weight at most one on ten of them. High fibers of codimension at most three have at least five hits by the same argument. The 22 balanced partitions separate all 341,376 triples of low positions. The centers are products of three or two of three disjoint parities. The latter has a larger period space than the kernel of the displayed three forms. Both quotient sizes, eight and four, are recovered. Errors in two sampled blocks of the same type and two errors together are accepted. Three errors together are rejected. There are also 435 simultaneous edits invisible to all period pairs and sample votes, with no change to sampled high blocks. Both verifications give clipped total 87 and reject.

These are finite identities on synthetic tables. No MCSP labels are evaluated. The two small cases vary $`k,t`$ independently of the asymptotic schedule. The separate cost calculation uses that exact schedule at six powers of two from $`2^{10}`$ to $`2^{256}`$ and checks the integer inner upper bound, the polynomial bucket regime and the ratio $`DR_0/q`$. It does not enumerate those truth tables.

## Dependencies and attribution

* The supervisor supplied the proposed transfer, period samples, half-address verification, clean representative and bucket isolation construction, and four-parity control. The [threshold comparison](https://github.com/amcnamara/research-complexity/blob/71b757648e634c9f00911385f871d300d56ea915/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-threshold/gates.md) is used with a positive answer. I checked the signed cancellation independently for unit-gap gates. The [existing separate review](https://github.com/amcnamara/research-complexity/blob/a7d5ede1bc4903c2f753c98421448b65fd7a08c1/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-review-eight/review.md) confirms the general gate statement on its specified interval. Its verdict does not cover this ticket. Equal-size buckets and the second choice of their length give the precision tradeoff here.
* [Gopalan, O'Donnell, Servedio, Shpilka and Wimmer, SIAM Journal on Computing 40 (2011)](https://doi.org/10.1137/100785429), [`8.2, Lemma 8.3 and Theorem 8.4 in the author copy](https://www.cs.columbia.edu/~rocco/Public/4-27-2011-gossw.pdf#page=23), test invariance by disagreements, span accepted directions and take coset majorities. The later copy clarifies the disagreement convention compared with [the earlier `6.2 pseudocode](https://www.cs.columbia.edu/~rocco/Public/icalp09sparse-full.pdf#page=18). The recovery guarantee assumes proximity and is randomized. Here one fixed sample handles all tables within the specified edit radius, and verification prices every other input as well. We do not rely on a recovery claim outside its promise.
* [Naor, Schulman and Srinivasan, FOCS 1995, Lemma 2 in the author version](https://www.wisdom.weizmann.ac.il/~naor/PAPERS/splitters.pdf) give explicit splitters into a quadratic-sized range. We need existence only and constrain every bucket's total size to bound the score lengths. [Hrubeš, 2020, Theorems 2.3 and 2.5](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=13) give the full Boolean circuit and separation comparisons. The gate comparison lets this application use a sublinear number of high-precision threshold tests even when the total wire count is large.
* The search included the program index and semantic matches, local history, the pinned mathlib index, public sources and the academic graph. The latter reports S2AG CS v2 dated 10 November 2026, arXiv metadata through 25 December and Crossref to arXiv through July. Queries in both citation directions for the Fourier testing, splitter and Hrubeš DOIs returned respectively 26, 127 and 2 citing records in the S2AG subset, with no references returned for the first two. Local vectors were stale. Coverage of other versions and terminology remains incomplete. Priority and independent review of this application are open.

**Decision.** The rank test must survive removal of these rows together with the earlier cubic trees. For a further test of this transfer, separate access to a short description from verification. If the type of a high block occurs only once, an edit there can remove its only clean representative. A replacement argument would have to verify such blocks within the same sublinear gate count.
