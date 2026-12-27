# How much does affine preprocessing cost?

**Candidate finding for SHIFT.** Every binary $m$ by $N$ map $A$ with $N,m\ge1$ satisfies

```math
 \mathrm{rank}_+\big(H(x,y)-m^{-1} H(Ax,Ay)\big)_{x,y\in\{0,1\}^N}
 \le O((N+m)\log(2m)).
```

This is exact nonnegative real rank on **all ordered pairs** at the largest shift guaranteed for every matrix of that shape. Every outer product vanishes on the diagonal. Nested prefixes and repetitions of a single parity have linear width. **Whether $O(N+m)$ always suffices at some positive shift is open here.** The obstruction is that several ways to try to get linear width provably fail, even at arbitrarily small shifts.

## Which width is being charged?

Write $W_\delta(A)$ for the displayed rank with multiplier $\delta$ and $W(A)$ for its minimum over $\delta\gt0$. For affine maps the translation of the outputs cancels. Here are the main comparisons.

| Hypothesis | Width bound | Guaranteed shift |
|---|---|---|
| [Every map](endpoint.md) | $O((N+m)\log(2m))$ | $1/m$ |
| [Direct signed counts](transfer.md#direct-prices-for-a-parity-layer), distinct nonempty supports of sizes $k_j$ | $`4N+2\sum_j\lceil\log_2 k_j\rceil`$ | At least $1/(Nm)$ |
| [Any XOR circuit](orbits.md#converse-with-a-price-for-reuse) with $G$ gates | $2N+4G$ | Reciprocal of the largest input demand, capped at one |
| Separate prefixes with maximum column weight $b\gt0$ | $`2N+4\sum_j(k_j-1)`$ | $1/b$ |
| One nonconstant output, or $w$ copies of it | $O(N)$ | One, or $1/w$ for copies |

The universal endpoint improves [the supervisor's fixed-fraction result](https://github.com/amcnamara/research-complexity/blob/a8b471d86b8527d236973bc8715532ce6fef3693/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/reports/transport.md). The key change is to flip all columns heavier than $m/2$. One common parity controls whether the new output distances agree with the old ones or sum to $m$. This leaves a fixed margin for the signed estimates and rounded completion in the equal case. The opposite case costs one ordinary parity prefix and the new output disagreements. The individual endpoint is $1/b$ by a heaviest edge and subadditivity of output weight. A zero map allows any shift.

If an exact product for a predicate on the output bits has width $r$ at shift $\eta$, [pull it back](transfer.md#transport-an-existing-factorization) along the affine map. Provided the composite is nonconstant, it gives a product of width at most $r+W_\delta(A)$ at shift $\delta\eta$ on its entire accepting by rejecting cut. No factor evaluation algorithm is assumed. [The transfer calculations](transfer.md) compare simultaneous threshold digits, weighted sums of parity disagreements, thresholds of signed sums, absolute count differences, mixed circuits with shared wires and the linear-letter correction. They do not replace the given cut by a distribution or require injectivity.

## Three restrictions that force extra cost

For a random square matrix with independent uniform bits, with high probability the following hold simultaneously.

1. [Closure under translations](orbits.md) on just one side costs $`\Theta(N^2/\log N)`$ terms at the optimum shift. The minimum with this restriction lies between XOR circuit size and four times that size plus $2N$. Even a subgroup chosen after seeing the map has dimension at most $`O(\sqrt{N\log N})`$ at any fixed linear width bound with that symmetry. Without symmetry, the common Fourier supports of the two factors in a term must collectively generate every output mask by the local rule proved there.
2. [Separate scalar losses](prices.md#scalar-losses-with-shared-parity-intermediates) for a DAG of parity intermediates require at least $`(1-o(1))N\log N`$ terms. This allows arbitrary reuse and arbitrary univariate readouts of real affine scores. Few attainable score values force generation by few earlier masks.
3. [Grouped integer lifts](prices.md#many-distinct-scores-in-a-group) with separate payments for groups of size $k=o(N)$ still need superlinear total width. The bound is $`(N-O(1))\log(N/k)-O(N)`$ even after adaptive column complements, on any input block containing a fixed positive fraction of the coordinates. It only assumes positivity on unequal lifted scores with the same output labels and control bit, and diagonal zeros in each group's payment.

These statements allow different freedoms. The unrestricted problem imposes none of these three restrictions. For instance summing independently proved lower bounds for the scalar losses would be invalid if one were factoring their sum jointly.

An ordinary rank check indicates the size of the remaining gap. Write $w_s$ for the number of occurrences of each nonzero mask $s$ and $\chi_s$ for its Walsh column. Then

```math
 2(H-\delta H_A)=\left(N-\delta\sum_{s\ne0}w_s\right)J+
 \sum_{s\ne0}\left(\delta w_s-[|s|=1]\right)\chi_s\chi_s^\top .
```

For $m$ distinct rows all of weight at least two, the constant coefficient is at least $N/2$ at any feasible shift because $Nb\ge2m$. Orthogonality gives ordinary rank $1+N+m$ at every positive feasible shift. The hypotheses hold for a random square map with high probability by a union bound over zero, singleton and repeated rows. This yields only a linear lower bound on the unrestricted quantity. Cancellations at the endpoint really can occur without the hypotheses, for example $A=I$ at unit shift.

## A reformulation that permits arbitrary mixing

Here is an equivalent linear-size question without a symmetry or a gatewise hypothesis. For any Boolean vector function $F$ let $E(F)$ be the minimum number of inequalities in a real polyhedron, with equations free, whose projection onto $(u,z)$ lies in $[0,1]^{N+m}$ and has exactly the singleton output $F(x)$ above every binary input $u=x$. Lifts of that output need not be unique or integral. Count the inequalities enforcing the boxes if they are used. Then

```math
 W(F)\le E(F)\le W(F)+2(N+m).
```

For fixed binary $y$, denote the affine continuation of distance by $`h(u,y)=\sum_{i:y_i=0}u_i+\sum_{i:y_i=1}(1-u_i)`$. Given a product $`H-\delta H_F=UV^\top`$, impose the boxes and use nonnegative variables $\lambda_i$ with equations for **every** binary $y$,

```math
 h(u,y)-\delta h(z,F(y))=\sum_i\lambda_i V_{yi}.
```

Every graph point lifts using $\lambda_i=U_{xi}$. At $u=y$ the equation forces the boxed output $z=F(y)$. This proves the upper bound on $E$.

Conversely the projection of a feasible polyhedron is a polytope by boundedness of the boxes. Choose a common positive $\delta$ so $`h(u,y)\ge\delta h(z,F(y))`$ for all its vertices and all $y$. This is possible by taking the minimum of finitely many ratios with positive denominator, or any positive number when there are none. A zero numerator forces $u=y$, hence a zero denominator. Each affine inequality is therefore valid on the whole lift. By affine Farkas it is a nonnegative combination of the defining slacks plus a nonnegative constant, modulo the equations. The constant vanishes at a lift of $(y,F(y))$. Evaluate these identities at one fixed lift of each graph point to obtain the claimed product, with one term per defining inequality.

Compare [Avis, Bremner, Tiwary and Watanabe, v5, Definitions 1–2](https://arxiv.org/pdf/1408.0807v5#page=4), [their scalar slack comparison, Theorem 3](https://arxiv.org/pdf/1408.0807v5#page=18) and [Hrubeš, Lemma 3.4 and Theorem 2.5](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=12). Here only the projected output is forced at binary inputs, and both output directions enter the Hamming penalty. The equivalence counts inequalities alone. It gives no prescribed shift in the reverse direction and makes no succinctness claim. A linear bound may use arbitrary joint lifts of the output bits with fractional auxiliary variables.

## Evidence and status

* [Endpoint proof](endpoint.md), [integer replay](endpoint.py) and [six local Lean lemmas](Endpoint.lean) cover the complement, the score products and the merge. Python checks the complement on 32,768 ordered pairs over all three-by-three maps and produces complete factors on eight more examples.
* [Symmetry proof](orbits.md), [finite checks](orbits.py) and [Lean](Orbits.lean) test the signed local functional. [Separate prices](prices.md), [finite checks](prices.py) and [Lean](Support.lean) test the support, readout and subset-sum arguments.
* [Transfer replay](transfer.py) checks three full affine squares, cut pullbacks including a four-word image, signed threshold compositions, a mixed circuit with reuse and a threshold layer, a 32-tuple letter example and all 120 permutation patterns on five bits. [Lean](Transfer.lean) checks the finite summation, mixed cancellation, pullback identity and the centered letter sum. The gate bounds, general combinatorics, probability, polyhedral argument and final asymptotic estimates are hand proofs.

Run the four Python files with `python3 -B` in this directory. The Lean files were checked from the repository's `lean` environment with `--trust=0 -DwarningAsError=true` and the sibling mathlib build on `LEAN_PATH`, Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The 14 axiom reports use only `propext`, `Classical.choice` and `Quot.sound`.

Literature comparisons in the linked notes are scope checks. Discovery covered the shared program index, local semantic and lexical matches, title and citation samples under available DOI and arXiv identifiers, and the linked primary texts. The local vectors were partly stale. The offline snapshot covered arXiv metadata through December 25, 2026, Crossref-to-arXiv through July 2026 and S2AG CS v2 from November 10, 2026, with CS-to-CS citing records from 2020 and abstracts from 2018. Missing versions, non-CS citations and unindexed results leave priority unresolved. Independent verification remains open. No explicit unrestricted Boolean lower bound follows.
