# What the unit tree complement costs

**Finding for [priority](../../../../../../OBLIGATIONS.md).** The unit summand and the cheap positive lift are prior results. A short deduction from classical matroid intersection already supplies the budget in [the assigned construction](../subtour-neighborhoods/complement.md) at `f283e8b56e1950407da8c43ba0f7e3945b88b754`. The [signed path construction](paths.md) gives a smaller lift of the very same negative polytope. A [separate lower bound](matchings.md) survives every change of pair **if the positive lift respects vertex relabeling**. These are candidates. This comparison gives no independent verdict or claim to priority.

## Price both images

Take the complete graph $`K_N`$ with $`N\ge3`$ and $`m=\binom N2`$ edges. Write $P$ for the spanning-tree polytope, $`R=\Pi_m`$ for the edge permutahedron with levels $`1,\ldots,m`$, and $Q$ for the unique summand satisfying $`P+Q=R`$. Fix all lifts before the price. Count inequalities of real polyhedra, allowing free equations, arbitrary affine projections and unbounded fibers. All support and face claims are exact for every real price.

| Image | Ordinary lift for that image | Symmetry restriction |
|---|---|---|
| $P$ | Rooted orientations give $`2Nm`$. The numerical lower bounds below are nearly cubic. | At least cubic after any addition. The minimum over additions has order $`N^3`$. |
| Positive $R$ | $`\log_2(m!)\le\mathrm{xc}(R)=O(m\log m)`$ by counting and sorting. | At least cubic after any addition. Splitting one unit per edge pair costs $`m(m-1)`$ for $R$ itself. |
| Negative $Q$ | $`\log_2(m!)-(N-2)\le\mathrm{xc}(Q)\le2m(m-1)`$. | At least cubic after any addition. The displayed upper bound for $Q$ itself respects vertex relabeling. |

Here a symmetric lift admits an affine automorphism for each permutation of the vertices fixing a chosen root, compatible with projection. For $`n=N-1\ge16`$ the [matching argument](matchings.md) gives $`\lfloor n/8\rfloor\binom n2`$ for a symmetric lift of $`P+H`$ and $`(\lfloor n/4\rfloor-1)\binom n2`$ for either $`Q+H`$ or $`R+H`$, with arbitrary added polytope $H$. The first row's matching upper bound concerns the **minimum** over additions, attained in order by $`H=\{0\}`$. No uniform upper bound over arbitrary additions is asserted.

### What was available before pricing $Q$?

[Hertrich and Loho, v4, section 4.3](https://arxiv.org/pdf/2411.03006v4#page=15) expressly permit unit scale for matroid bases and discuss the remaining summand cost. [Goemans, Theorem 3](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=4) prices $R$. See [the source comparison](prior.md) for editions, the generalized permutohedron statement, and the exact LP deduction.

* Given an $a$-inequality lift of $P$, the assigned note gives $`(m-1)(a+5m+1)`$. Marking a forest in a cardinality-constrained set of edges and applying Edmonds' theorem and support duality gives $`(m-1)(a+4m+1)`$. The $m$ saved per test also follows by removing a redundant lower bound in the note. Both counts are $`O(N^5)`$ at $`a=2Nm`$.
* [Signed paths](paths.md) use one right inverse of the reduced incidence matrix and two inequalities per ordered pair of different edges. A forest for the **row** gives a trace identity against the **same** right inverse for the column. This costs $`2m(m-1)=O(N^4)`$ without a supplied tree lift. Dropping a sign fails already on a triangle.
* [Counting and readouts](readouts.md) distinguish the output alone from two stronger demands. Any affine allocation readout valid at every lifted point costs at least $`1+\binom{m-N+1}{2}`$. Retaining the potential matrix that way costs at least $`1+(N-2)\binom{N-2}{2}`$, for $`N\ge4`$. The diagonal need not be a tree point. Hence a tree lift cannot simply be read back from the construction.

### Compare the ordinary lower bounds

These are three versions of one line of work by Pelleriti and Pokutta. See the [version and layer comparison](../comparison-scope/layer.md) at `7bcf3c190a60d6f1c628b19b5786fd9eccdd4d50`. The external preprints are comparison points. None supplies a premise of the path or matching proofs.

| Source | Lower bound on $`\mathrm{xc}(P)`$ |
|---|---|
| [9 December 2026, arXiv v1, Theorem 1.1](https://arxiv.org/pdf/2612.14834v1#page=2) | At least $`\lfloor\binom N2(\lfloor(\log_2 N)/4\rfloor-3)/25\rfloor`$ for $`N\ge2^{20}`$. |
| [14 December, arXiv v2, Theorems 1.1–1.2](https://arxiv.org/pdf/2612.14834v2#page=2) | Strictly above $`N^3/(10^{90}(\ln N)^7)`$ for $`\ln N\ge10^4`$. |
| [18 December, Hexagon v1, Theorems 4–6](https://hexagonmath.org/pdf/2612.04008v1#page=3) | Strictly above $`N^3/(10^{430}(\ln N)^3)`$ for $`\ln\ln N\ge500000`$. |

The numerical versions price the original entries on a subtour layer. For any collection of points $`p_j\in P,q_j\in Q`$, keep a single preimage of each $`p_j+q_j`$ in the sorting lift across all rows $w$. Farkas' lemma factors

```math
 \big(h_P(w)-w\cdot p_j\big)+\big(h_Q(w)-w\cdot q_j\big)
 =h_R(w)-w\cdot(p_j+q_j)
```

with $`O(m\log m)`$ nonnegative factors. Support tightness somewhere in the lift removes the additive constant. Thus even the summed slacks for **all** prices can be cheaper than the tree layer by an asymptotic factor. There is no rule subtracting two nonnegative factorizations to get a nonnegative factorization of the difference. The vertex count for $Q$ is below the near-cubic scale and the path upper bound is above it. Neither settles whether the cost of $Q$ reaches that scale.

## Scale, ties and redesign

Unit scale is minimal on each of these graphs. Put a triangle $`e,f,g`$ first in a strict order and let $T$ be the greedy tree. For $`P+Q'=\lambda R`$ with $`\lambda\ge0`$, a required point of $`Q'`$ is the scaled level vector minus $`\mathbf1_T`$. Adding the tree obtained by exchanging $f$ for $g$ exceeds the scaled top-two bound on $`\{e,g\}`$ by $`1-\lambda`$ if $`\lambda\lt1`$. Larger scale adds $`(\lambda-1)R`$ to the unit complement. A change of levels can change the image one has to lift.

At ties $`F_R(w)=F_P(w)+F_Q(w)`$ as sets, including after any common linear projection. Subtracting arbitrary tied winners can give $`(2,0,0)`$ on the [triangle](prior.md#scale-and-ties). Common additions preserve the scalar difference and can destroy simultaneous prefix winners. The [first symmetric proof](symmetry.md) needs those winners. The [matching projection](matchings.md) instead forces new permutations of matching classes on the averaged slack arrays of a putative small lift. This gives an obstruction for all symmetric redesigns, including the adverse segment sum. Compare the use of small orbits for the ordinary tree polytope in [Pokutta, Theorem 1.1](https://arxiv.org/pdf/2606.17017v2#page=2) and [the later discussion, Remark 3.7](https://arxiv.org/pdf/2612.35578v1#page=18).

With completely free choice, $`Q'=\{0\}, R'=P`$ costs only $`2Nm`$ in total and nothing on the negative side. Holding $R$ fixed pins $Q$ by support subtraction. Dropping symmetry permits the cheap positive sorting lift. Whether one can attain $`O(m\log m)`$ on **both** images at once remains open here.

**Scalar budget.** A single signed network can sort for $`h_R`$, compute $`h_P`$ using the [Hertrich–Sering network, v5, Theorem 1](https://arxiv.org/pdf/2102.06635v5#page=4) with signs reversed, and subtract to get $`h_Q`$. Count each physical binary maximum once, including one per comparator since the minimum follows affinely. The total is $`O(N^3)`$ even with both outputs. The [balanced price split](joins.md) forces large real rank on at least one value table after any redesign. One maximum can itself have large rank. Only the stated restricted gate and separated-product bounds follow. No lower bound for general shared scalar networks follows from the symmetric lift result.

## Other nearby statements and search limits

* [Althoff, v3, Theorem 3](https://arxiv.org/pdf/1512.02794v3#page=8) changes the halfspace right sides for the difference of two zonotopes. [Yang, Zhang, Jeannin and Ozay, v4, Theorem 3](https://arxiv.org/pdf/2207.04272v4#page=8) require a prepared constrained representation and a zonotope subtrahend for their nonempty exact case. [Vinod, Weiss and Di Cairano, v2, Proposition 2](https://arxiv.org/pdf/2403.13730v2#page=8) use a centrally symmetric subtrahend, with [exactness conditions in Proposition 6](https://arxiv.org/pdf/2403.13730v2#page=10). The tree polytope lacks central symmetry. Every coordinate ranges from zero to one, so the only possible center has all entries one half. The total fails except at $`N=4`$, where the complement of a star isolates a vertex. A [graphical zonotope](https://arxiv.org/pdf/2409.15227v2#page=3) uses edge segments and can be complemented by omitted segments. That argument would confuse two different graph polytopes.
* [Aprile, Lemmas 2–3 and Theorem 4](https://arxiv.org/pdf/2106.12453v1#page=5) use basis exchanges to price ordinary base slacks. [Hertrich, Kober and Loho, v2, Corollary 2](https://arxiv.org/pdf/2511.02406v2#page=2) price regular matroid **values**. [Black et al., v1, Theorem 1.2](https://arxiv.org/pdf/2610.15909v1#page=2) give exponential virtual cost for almost all matroids. This precludes a cheap complement theorem for all matroids, since sorting already prices the positive side. The [December conversions](prior.md#exact-prior-implications) allow a new pair. None of these statements supplies a cheaper ordinary lift of this prescribed $Q$.
* The search on 30 December 2026 UTC used the program and historical indexes, semantic and term queries, the academic graph, primary PDFs, and web searches. Terms covered virtual extensions, generalized permutohedra and permutahedra, summands, Minkowski and Pontryagin difference, containment under projection, graphic bases and rank, signed paths, join matrices, communication of connectivity, symmetric lifts and matching projections. [The join comparison](joins.md) distinguishes component counts from the connectivity indicator in Hajnal, Maass and Turán, STOC 1988, pp. 187 and 189–190.
* Offline coverage was arXiv snapshot 316 with metadata through 29 December, S2AG CS v2 dated 10 November 2026 with CS-to-CS citations from 2020 and abstracts from 2018, Crossref to arXiv dated July 2026, and selected updates. References and citing records were queried separately by preprint and available publication identifiers. For example `arxiv:2411.03006` gave 12 citing and 45 reference records in S2AG and 18 and 55 in the 30 December Semantic Scholar update. OpenAlex showed 23 citing records each at that preprint and `doi:10.1137/25M180130X`. These sets overlap. The Goemans and STOC 1988 DOIs returned 35 and 24 S2AG citing records respectively, with no S2AG references returned. The December tree and regular matroid identifiers lacked S2AG matches. Further local PDF and citation updates were pending at comparison time. Manuscript locators apply to the specified versions. The SIAM publisher page exposed the abstract here, and final journal wording and coverage of recent citations remain unresolved. No search miss establishes priority.

**Review target.** First test the trace identity on arbitrary feasible lifts and the signed average that permutes cyclic matching classes without moving any one-block slack. The five finite replays and nine selected Lean lemmas are described beside the arguments. They leave the complete proofs for independent review. The open cost question for the prescribed complement is whether an asymmetric lift can avoid both affine readouts and compress the negative side to the sorting scale.
