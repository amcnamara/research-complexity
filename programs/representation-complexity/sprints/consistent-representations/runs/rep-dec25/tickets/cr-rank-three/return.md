# What ordinary rank three buys on a common tree

TIMING · `rep-dec25/cr-rank-three` · 26 December 2026 UTC · [simulation and witness](../../../../../../OBLIGATIONS.md) · candidate results

**Decision.** The rank-three simulation question stays open. Retire the proposed reduction to small cones after removing unobservable coordinates. It fails even for strictly positive polynomial-bit monotone sources with ordinary rank at most three across **every** split. There is also a direct cost in the joint rank of the real amplitudes, even allowing unlimited output count, unbounded precision and any common target tree. Two sufficient constructions go beyond the previous polyhedral test.

## Main comparison

Use a smooth monotone structured-decomposable source on $n$ Boolean variables with nonnegative polynomial-bit rational parameters. For a full-scope real vector $v$ with $`\|v(x)\|^2=P(x)`$, use the matrix at an edge with row the subtree input and column the complementary input paired with the coordinate of $v$. The same $v$ must serve every edge. Charge all explicit compatible self-products, sharing and the final sum as in [the scope audit](../cr-scope/scope.md#edges-and-sharing) at `53fe687748feab72029df70c98ab5ecc5ab58c3d`.

An integer linear form $D$ on bits and $`L=2^n`$ give the pair

```math
P_0=1+T(LD)^2,\qquad P_1=1+T(LD)(LD-1),\qquad T\gt4 .
```

One can use $`T=8`$ throughout the rank comparison. The graph defining $D$ is chosen once for each size. Its crossing matchings give many distinct integer partial sums on the two sides of every balanced split of the marked variables. The pointwise relative change from the first table to the second is at most $`2^{-n}`$.

| Resource | Squared distance | Consecutive-root quadratic |
|---|---|---|
| Ordinary rank on each partition | At most three | Identical to the first |
| Monotone source on a suitable tree | $`O(n\log n)`$ edges | $`O(n\log n)`$ edges |
| Strictly positive parameters on any prescribed tree | $`O(n^4)`$ source edges | $`O(n^4)`$ source edges |
| Bounded-dimensional polyhedral quotient with polynomially many inequalities | Impossible on every tree | Impossible on every tree |
| Bounded-dimensional disk realization | Passes the local test | Impossible on every tree |
| Exact joint amplitude rank | Two suffice everywhere | $`\Omega(n)`$ somewhere on every tree, even with arbitrarily many amplitudes |
| Explicit compatible list on any tree | Two outputs, $`O(n^2)`$ edges | $`O(n^3)`$ outputs, $`O(n^4)`$ edges |

The sharp comparison at a **single balanced cut** for the second table is linear. To see the lower bound, a joint rank $r$ on the matching submatrix would give linear readouts $`B_j`$ on $r$ real row features. The quadratic equations

```math
\|B_j a\|^2 = 1+T(t-t_j)(t-t_j-1)
```

in $`(a,t)`$ have a solution above each of $`2^{\Omega(n)}`$ integer samples $`t_j`$ and none half a unit to the right of any sample. [Milnor, Theorem 2](https://www.math.uchicago.edu/~shmuel/QuantCourse%20/Milnor%2C%20betti%20numbers%20of%20real%20varieties.pdf#page=1) gives at most $`2\cdot3^r`$ connected components. The same test applies at all smaller cuts by expansion. The sum of joint ranks is at least $`\Omega(n\log n)`$ on every tree. Conversely [the opposite-parity folds](gap.md#opposite-parity-supplies-the-upper-bounds) give a separate linear-size factorization at each cut. The simultaneous upper bound in the table uses one list and counts all its edges. No simultaneous linear upper bound on its ranks is claimed.

With a special common polynomial-bit choice of $T$, **one** arbitrary real square costs exponentially many edges for both tables. This additional conclusion uses the [private-prime argument](../cr-build/lift.md#why-one-square-can-be-expensive-here) at `920affd4871ad26e48b977431fb8a757bc85bc3e`. The rank comparison is independent of it.

## Proof record

* [Distance](distance.md) at `bda708e36565056dd9aa37168fa884157225d7c5` constructs the graph restriction and strict source. Removing unobservable directions leaves exponentially many necessary rays and facets. Allowing polynomially many positive coordinates still requires span dimension $`\Omega(n/\log n)`$ on some edge. The growing-direction test fails as well. This directly tests the [scope criterion](../cr-branch/cone.md) at `611964bd940be92011a955bed24b00a565ddb2a7` and the [packing bound](../cr-branch/directions.md) at `6ccfee94f2e17481865d773192967f9d80fb7e39`. Those sufficient results stand.
* [Gap](gap.md) at `c809177849a5323a5af82f02323441a53622e187` proves the unrestricted joint-rank lower bound and the small monotone and squared constructions. Polynomially many polynomial-degree sign tests and polynomial readouts require $`\Omega(n/\log n)`$ real variables counting all existential coordinates. Signed parametrizations are allowed. Nonnegativity throughout the stated domain is essential. The handback corrects the Fawzi–Safey El Din locator to Theorem 1 in the linked preprint.
* [Disk](disk.md) at `6782ce249a2f8086fd825350fb25b1e7885ecead` gives a fixed-size local Gram test for biaffine disk updates. All contractions homogeneous in either child pass, as do convex mixtures and a separate quadratic example. Propagating each correction as four real numbers bounds the cost at arbitrary depth. Even an arbitrary nonnegative biaffine root pairing uses $`O(n^2)`$ compiled edges with sharing.
* [Integer interval](interval.md) at `ea004e5062839490d4709a7d064bd88100391f17` covers every quadratic nonnegative on an integer interval when the argument is a difference of two words whose digits depend on individual logarithmic-size blocks in one partition. The simulation works with repeated bits, translations and all fixed degrees. An affine form qualifies if at most two absolute coefficients use each binary column after fixing logarithmically many exceptional bits. The positivity requirement includes missing integers.

## Attribution and coverage

[Hrubeš, Theorem 1](https://users.math.cas.cz/~hrubes/PDFs/mrank.pdf#page=3), [Gillis and Glineur, Theorems 5 and 8](https://arxiv.org/pdf/1009.0880) and [Bogomolov et al., Lemma 1](https://arxiv.org/pdf/1401.8138#page=3) supply the key earlier matrix comparisons. Small extensions of distance and consecutive parabola matrices and failure of restricted nonnegative rank at diagonal zeros precede this work. [Fawzi and Safey El Din, Theorem 1](https://arxiv.org/pdf/1705.06996#page=2) use degree of the polar boundary for positive semidefinite lift lower bounds. Our application counts components with rank-one row factors and embeds the test at every tree in a strictly positive table. [Basu, Pollack and Roy, (3.3)](https://arxiv.org/pdf/math/0603256#page=5) and [Dritschel and Rovnyak, Theorem 2.1](https://arxiv.org/pdf/0903.3639#page=4) are inputs to the semialgebraic and disk arguments respectively. These arguments do not settle [Loconte, Mengel and Vergari, Section 6, Question 1](https://arxiv.org/pdf/2408.11778v3#page=6).

Priority is open. The program and paper indexes, semantic search and live primary-source checks covered restricted nonnegative rank, squared distances, cyclic polygons, positive semidefinite lifts, real components, Fejér–Riesz and compatible squares. The local academic snapshot has the S2AG CS subset of 10 November 2026, Crossref-to-arXiv data of July 2026 and arXiv metadata through 25 December. The 26 December OpenAlex snapshots for `arxiv:2408.11778` and `doi:10.1609/aaai.v39i18.34100` each have 33 incoming works. The [scope audit](../cr-scope/scope.md) records the comparison with the earlier screen. The S2AG subset gives 23 incoming and 59 outgoing for the preprint.

For the matrix inputs the same subset gives twelve incoming and zero outgoing for Hrubeš, two and zero for the cyclic polytope article and three and zero for `arxiv:1705.06996`. The Fawzi–Safey El Din venue DOI did not resolve there. Neither Gillis–Glineur identifier resolved there, with only one incoming and one outgoing via Crossref. The sign-condition article has one incoming and no outgoing there. Milnor's DOI, the operator theorem preprint and its chapter DOI lacked resolved S2AG identifiers. These gaps, limits of citation matching and the possibility of different formulations prevent a novelty finding.

## Verification and next decision

All four Python checks passed, including the integer folds, private-bit placements, both orientations of the small cuts, exact quaternion transport and shifted carry cases. The three Lean files at trust zero give twelve axiom reports containing only `propext`, `Classical.choice` and `Quot.sound`. This is local formal coverage. The external theorems, asymptotic graph argument, existence constructions and final edge accounting remain hand proofs awaiting independent review. The individual proof files give the commands and finite sizes. No runtime, learning or approximation guarantee is inferred.

The missing implication is a **polynomial** bound on one shared vector and its output count from ordinary rank three and monotonicity alone, or a superpolynomial obstruction to every list. A fixed-dimensional summary cannot be the whole answer. The next distinct test would be products on disjoint blocks of the consecutive-root tables, allowing a redesign of the common tree. Joining the block roots by products retains the rank-three source premise. Multiplying all lists directly can make their length exponential, while the component argument on one block forces only linear rank. A successful rule must control joint ranks and output count together without requiring norm identities on the full span. This is a recommendation for reassessment, with no automatic continuation.
