# What changes after looking outside the original vocabulary?

29 December 2026 · [First survey](LITERATURE.md) · [Search history](SEARCH.md) · [Marked covers](PROBES.md) · [Large sprint](sprints/cost-of-cancellation/SPRINT.md)

The [GLₙ comparison](GLN.md) motivated a question about simultaneous witnesses. The strongest new leads came from sparse approximation and robust optimization. The implication from an unrestricted uniform obstruction to P ≠ NP still uses [one of the December compilation results](CONTROL.md). A uniform construction would give a direct algorithm. The comparisons below concern statements and hypotheses. None certifies an external proof or establishes priority.

## 1. Try sparse objectives before adding more rectangles

**S1 · Conditional on a preprint.** [Pelleriti and Pokutta, 21 December, v1, Theorem B.1, pp. 38–40](https://arxiv.org/pdf/2612.35578v1#page=38) give, for each fixed factor $\alpha\ge1$, bounded-degree graphs at every sufficiently large order. Their linear and semidefinite formulation bounds are exponential for stable set even with binary vertex weights. The constants and graph family can depend on the factor. The authors report deterministic polynomial construction and exclude its running time from the Lean claim. Their convention requires common feasible representatives for independent sets.

* Expose the stable-set face by penalizing only the graph edges. The [translate intersection argument](PROBES.md#sparse-observations-and-the-price-of-cancellation) lets **different** translates win on different binary objectives while keeping one feasible set. It gives an exponential tradeoff between approximate optimizer lists and lift size. Small coordinate errors are meaningful here. For degree $D$ greedy coloring gives $`h_S(w)\ge \|w\|_1/(D+1)`$, so a single point deficient by at most $(\alpha-1)/(D+1)$ from every coordinate maximum suffices. Choose the factor before using its degree bound.
* [Main Theorem 1, p. 3](https://arxiv.org/pdf/2612.35578v1#page=3) also suggests a different test. Need both string distributions $2d$-wise uniform, degree at most $d$ for each column as a function of the row string, entries in $[0,1]$ on actual rows and a negative average after the stated noise operation evaluated at corresponding column strings. Keep quantitative control of the normalization, noise and negativity. Adding auxiliary slack can destroy both low degree and the negative average. Calculate them on the **sum** before applying a rank theorem.
* The [algebraic program](../algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-universal/result.md) already examined shifted Hamming distance and cited the preprint. Its [closeout](../algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/reports/2026-12-27-112447-closeout.md) separates approximate width from exact shifts. The relevant new test is the simultaneous graph face and the auxiliary slack. Repeating a shift calculation without this connection duplicates work.

**S2 · A ceiling.** [Sergeev, v1](https://arxiv.org/abs/2607.27014v1) gives a polynomial times $(3/2)^n$ upper bound for OR-rank of the partial unique-disjointness matrix. Thus the disjoint positives and singleton zeros of C1 alone cannot give a larger exponential base by rectangle counting. Changing the specified entries, using values or requiring common factors across restrictions may help. OR-rank and nonnegative rank are distinct. Compare [communication in expectation](https://arxiv.org/abs/1105.4127), [shifted unique disjointness](https://arxiv.org/abs/1204.0957), [approximate cone lifts](https://arxiv.org/abs/1308.2162) and [SAT searches for lower bounds](https://arxiv.org/abs/2610.11950). A fixed shift, additive rounding and an adversarial summand give different matrices.

Further comparators include [Boolean quadratic faces](https://arxiv.org/abs/1408.0948), [Boolean separators](https://arxiv.org/abs/2105.11996), [counting](https://arxiv.org/abs/1105.0036), [average stable set](https://arxiv.org/abs/1311.4001), [matching approximations](https://arxiv.org/abs/1711.10145) and [subexponential Max-Cut relaxations](https://arxiv.org/abs/1911.10304). Distinguish arbitrary graphs from one explicit sparse family and track the error model at every projection.

## 2. Ask a control theorist's question about the two lifts

**R1 · Literature.** For compact nonempty convex sets with $C+Q=R$,

```math
C=R\ominus Q=\{x:x+Q\subseteq R\}.
```

Indeed containment means $w\cdot x+h_Q(w)\le h_R(w)$ for every direction. Subtract and use separation. This operation is the Pontryagin difference. The reverse inference from an arbitrary erosion to a Minkowski summand identity fails in general.

[Sadraddini and Tedrake, Thm 1](https://arxiv.org/pdf/1903.05214v1#page=4) give a sufficient affine certificate for containment of linearly presented images. Check their special necessity hypotheses. [Backward reachability](https://arxiv.org/abs/2207.04272) and [projection-free computation](https://arxiv.org/abs/2403.13730) use constrained zonotopes and approximations. [Two-stage](https://arxiv.org/abs/1801.06751), [multistage](https://arxiv.org/abs/2207.00403) and [lifted piecewise affine](https://arxiv.org/abs/2409.10295) decision rules suggest richer certificates. Check information order, uncertainty and approximation. [Parameterized hardness](https://arxiv.org/abs/2509.22849) and [sampling with an oracle](https://arxiv.org/abs/2605.04183) address different containment tasks.

**R2 · Opening deduction for review.** Let $R$ be the affine image $r(Y)$ of a polyhedron with $m$ inequalities. Take any fixed finite collection of nonempty polyhedra $D_i$ with affine maps $q_i$ whose images cover exactly $Q$. Let $f_i$ count their inequalities. Allow equations freely. Suppose that for every vertex $x$ of $C$ and every $i$ some affine rule $y_i(z)$ satisfies, for all $z$ in $D_i$,

```math
y_i(z)\in Y,\qquad r(y_i(z))=x+q_i(z).
```

The coefficients may depend on the vertex. Rules on overlapping pieces can disagree. The pieces and maps must be shared. Then

```math
\mathrm{xc}(C)\le m\sum_i(f_i+1).
```

To see this, put each domain in coordinates on its affine hull and write $H_i z\le b_i$. Treat $x$ and all rule coefficients as variables. Match coefficients in the affine identities and the lift equations. For each substituted lift inequality $a^\top z\le b$ use Farkas multipliers $\lambda\ge0$ with $H_i^\top\lambda=a$ and $b_i^\top\lambda\le b$. This costs $f_i+1$ inequalities. All constraints are linear since the domains are fixed. The projection contains every vertex by hypothesis and lies in the erosion by containment. Convexity gives equality. Empty pieces may be discarded.

This allows extra fixed lifted features with a cheap polyhedral description. The standard affine containment calculation supplies the proof. No priority claim is made for the consequence. It forces exponential total description for common pieces when $C$ has exponential ordinary extension complexity and $R$ is cheap. Even a cheap system of separate pieces for **each** vertex would escape the proof if their domains vary with the vertex.

**Decisive control.** [Rothvoß](https://arxiv.org/abs/1311.2369) with [V3, Cor. 1.3](https://arxiv.org/pdf/2612.21167v1#page=4) gives the same obstruction for efficiently optimizable matching, conditional on V3 for the cheap virtual pair. V2 gives a second explicit test. Therefore an argument forcing cheap common affine rules from every cheap identity would contradict known examples under those premises. Find the particular mechanism by which a constructive pair avoids shared rules. Ask if its dependence on the vertex can also work on the stable-set faces in S1. Compare R2, an inner certificate assembled over the uncertainty, with the outer approximation in S1 assembled over directions. Their quantifiers differ.

## 3. Preserve the whole action through geometry

**H1 · Closest transfers.** [Kuperberg and Samperton](https://doi.org/10.2140/gt.2018.22.3623) address representation counts and covers on homology spheres. Their [knot paper](https://arxiv.org/abs/1907.05981) addresses prescribed meridian colorings. [Eisermann](https://arxiv.org/abs/0707.3895) already keeps longitude values. [Kawauchi 1989](https://doi.org/10.18910/8213), [1992](https://doi.org/10.18910/4930) and [equivariant hyperbolization by homology cobordism](https://arxiv.org/abs/1804.03777) are essential checks before claiming a geometric realization is new. Require effective output size, the selected filling, both directions on actions, transported based words and no extra responses. I have not verified all imitation variants under these requirements.

**H2 · Read the construction.** [Ennes and Maria, ESA 2025, Thm 1](https://drops.dagstuhl.de/storage/00lipics/lipics-vol351-esa2025/html/LIPIcs.ESA.2025.37/LIPIcs.ESA.2025.37.html) give three Heegaard diagrams with equal specified RT invariant, at least one with the geometric guarantee. Compare the singular wording of [v3, Thm 1.1](https://arxiv.org/pdf/2503.02814v3#page=2) with [Thm 1 and its use on pp. 15–17](https://arxiv.org/pdf/2503.02814v3#page=15). For planning use only the explicit three-output guarantee. Scalar preservation alone says nothing about identification of marked actions. Compare [high distance by twisting](https://arxiv.org/abs/1212.1199) and the [archived plat argument](../../branches/high-distance-cover-transfer.md). That argument concerns a double branched cover. Our proposed application is surgery on the knot itself.

**H3 · Concrete route.** Combine the [existing signed frame rule](../../branches/longitude-phase-gates.md) with the high-distance construction. Check [braiding cost](https://arxiv.org/abs/2610.42077) and [plat conversion](https://arxiv.org/abs/2308.07291) on the named paths. Once the exterior is hyperbolic, [Lackenby and Meyerhoff, Thm 1.2](https://arxiv.org/pdf/0808.1176v1#page=1) exclude exceptional filling at distance fifteen from the exceptional meridian. The remaining burden is peripheral transport at printed cost. Compare [compressed Heegaard data, SoCG 2026](https://doi.org/10.4230/LIPIcs.SoCG.2026.42), [sparse presentations](https://arxiv.org/abs/2512.05779) and [one-vertex triangulations](https://arxiv.org/abs/2312.17556) before converting a bit bound into a cell bound.

**H4 · Nearby classification results.** [Counting homomorphisms](https://arxiv.org/abs/2602.02885) from finitely presented groups to a fixed nonabelian group and [epimorphism testing](https://arxiv.org/abs/2609.07429) have different input and promise conventions. Compare [enumerative invariants](https://arxiv.org/abs/1805.09275), [Seifert regular covers](https://arxiv.org/abs/1110.0186), [quantum invariants and counting](https://arxiv.org/abs/1411.6049), [TQFT dichotomy work](https://arxiv.org/abs/2503.02945) and [Galindo's exact evaluation classification](https://arxiv.org/abs/2605.06984v2). Check the category and input representation. Tractable regimes include specific [Turaev–Viro algorithms](https://arxiv.org/abs/1503.04099), [bounded Betti number results](https://arxiv.org/abs/1607.02218) and [Tambara–Yamagami parameterization](https://arxiv.org/abs/2311.08514). An integral homology sphere makes the first Betti number zero. One must identify the actual invariant before invoking a hardness result.

## 4. Price the boundary variables before importing a circuit bound

**T7 · Preprint.** [Pan and Yan, 27 December, Definition 2.2](https://arxiv.org/pdf/2612.43106v1#page=6) use the formal set-multilinear polynomial with a separate indeterminate for each coordinate in each external block. The block dimensions in the growing-genus examples can themselves be exponential. [Corollary 4.6](https://arxiv.org/pdf/2612.43106v1#page=15) addresses algorithms that first construct that formal half. [Their discussion](https://arxiv.org/pdf/2612.43106v1#page=21) explicitly leaves variable triangulations open. TENSOR should substitute a polynomially described family of local boundary states **first** and measure what survives. Constant specialization can collapse the entire polynomial. A rank bound on one cut alone does not charge a general solver.

**T8 · Signed arithmetic.** [Positive scalar tropical circuits](https://arxiv.org/abs/2607.11540v2) already give an exponential bound for bipartite perfect matching in the restricted model. Subtraction is essential to V3 and V4. [Regular matroids](https://arxiv.org/abs/2511.02406v2) supply uniform cubic signed circuits. Compare [simplex subdivision](https://arxiv.org/abs/2505.14338) and [maxout polytopes](https://arxiv.org/abs/2509.21286) before pursuing depth or counting exposed regions. Require a bound on actual shared gates in the model under test.

## Search and local coverage

Refreshed the local arXiv overlay through 29 December. In the local scholar arXiv view joined title and abstract with a space, replaced line breaks by spaces and lowercased. The following four DuckDB regular expressions yielded 17, 92, 25 and 194 rows respectively, with noise and possible overlap. A further title search on containment and adjustable optimization yielded 24 rows. Separately searched the web by author, terminology and theorem, including the Hexagon host, publisher versions and the archive's competing approaches. Read selected statements and proofs of relevant steps. Other comparisons are abstract-level leads.

```text
virtual (extended formulation|extension complexit)|two linear programs|lp.difference|minkowski (sum|summand).{0,100}extension complexity|extension complexity.{0,100}minkowski (sum|summand)|neural network complexity.{0,100}(polytope|support function)
(knots?|3.manifold|three.manifold|cobordism|heegaard|dijkgraaf.witten|turaev.viro).{0,120}(computational complexity|#p.hard|#p.complete|np.hard|np.complete|polynomial.time|circuit lower bound|homomorphism counting)|(counting|computational complexity|#p.hard|np.hard|#p.complete|np.complete|circuit lower bound|polynomial.time).{0,100}(knot coloring|knot group|3.manifold|three.manifold|heegaard|dijkgraaf.witten|turaev.viro|cobordism contraction)
(approximate|shifted|robust|extension complexity).{0,80}(unique.disjointness|correlation polytope|nonnegative rank|slack matri)|(extension complexity|nonnegative rank).{0,80}(shift|approximat|deformation|perturbation|summand|signed|subtraction)
(tropical|relu|piecewise.linear|convex).{0,100}(circuit(s)? with subtraction|newton polytope|signed tropical|tropical rational|zonotope|polytope algebra|minkowski sum|support functions of polytopes|subtraction gate)|(signed tropical|tropical rational|zonotope|polytope algebra|newton polytope).{0,100}(circuit|relu|neural network|piecewise.linear)
pontryagin difference|zonotope containment|piecewise affine policies|approximability of affine policies|adjustable robust optimization|polytope containment|affine decision rules|minkowski difference|linear decision rules|affinely adjustable
```

The forward search used these arXiv seeds in the order below. Ten matched directly to the local Semantic Scholar CS snapshot, yielding 67 edges and 57 distinct citing IDs. Five seeds had incoming DOI evidence in the Crossref pass. Index dates, the CS filter and the 2020 citing-year cutoff leave blind spots. Recent December records need direct searches. The literature screen cannot certify absence of prior work.

```text
1907.05981 1707.03811 2503.02814 1212.1199 2602.02885 2605.06984 2507.11406 1503.04099 1804.03777 1408.0948 2511.02406 1204.0957 2411.03006 2612.21167 2612.35578 2612.43106
```

Added **47 full texts, 1,217 pages** to the local search cache. Verified nonempty extracted page counts against each document manifest. Versions below are the stored PDF editions, including arXiv counterparts of published records. PDF extraction can damage formulas. Six additional published metadata entries in [the bibliography](../../graph/knowledge/bibliography.jsonl) cover De Simone, Kuperberg–Samperton, the two Kawauchi items and both Ennes–Maria proceedings. Counts of records need not be counts of distinct works. Local page caches do not travel in Git.

```text
2612.43106v1 2503.02814v3 2605.06984v2 2602.02885v2 1907.05981v1
1707.03811v1 1805.09275v1 1503.04099v1 1212.1199v1 1804.03777v2
1110.0186v2 1411.6049v2 1408.0948v2 2105.11996v1 1105.0036v1
2612.35578v1 2511.02406v2 2607.27014v1 2607.11540v2 2507.11406v2
2503.02945v1 2512.05779v2 2609.07429v1 2312.17556v3 2311.08514v2
2505.14338v3 2509.21286v1 1204.0957v3 1105.4127v3 1308.2162v2
1711.10145v1 1311.4001v4 1911.10304v2 1607.02218v1 2610.11950v1
0808.1176v1 2610.42077v1 2308.07291v2 0707.3895v1 1903.05214v1
2207.04272v4 2403.13730v2 1801.06751v1 2409.10295v2 2509.22849v3
2605.04183v2 2207.00403v3
```

Recheck changes to S1, T7 and V3–V4 before depending on them. Closest unresolved comparisons are effective imitation with transported words and exact certificates for a common summand under varying auxiliary choices. Review the [earlier coverage limits](SEARCH.md) as well.
