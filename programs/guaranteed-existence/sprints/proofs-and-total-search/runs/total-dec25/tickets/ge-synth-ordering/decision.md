# What the ordering estimates settle

**Decision for the [ordering obligation](../../../../../../OBLIGATIONS.md).** Both directions of [Potechin and Zhang, ICALP 2024, §4 question 2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=13) follow in the authors’ own cost convention from the two specified reviews alone. The real minimum has superpolynomial total coefficient size. An explicit degree $n$ signed integer list has quasipolynomial cost. Their leading logarithmic exponents agree. The earlier paper already attains degree $n$ with an exponential **positive** list. Priority for the general mass estimates remains unresolved.

This is a synthesis for [proofs and total search](../../../../SPRINT.md). The two existing reviews have separate parents. Neither covers the additional candidates below. The assignment requested an attribution decision for the supervisor. There was no separate receiving prediction or acceptance for these comparisons. The adverse test was whether an earlier size, degree or graph result already priced the same signed expansions.

## The common witness

Use $`n\ge3`$ and $`L=\log_2 n`$. Each unordered pair has one Boolean variable. Say $i$ beats $j$ when $i$ precedes $j$, so a minimum wins all its comparisons. A column fixes a full outward star or a directed triangle, and any further literals of either polarity. One finite list must satisfy

```math
 \sum_W c_W W(x)=1\quad\text{for every tournament }x,\qquad
 M=\sum_W |c_W|,\quad S=\#\{W:c_W\ne0\},\quad d=\max_{c_W\ne0}|W|.
```

Here $`|W|`$ counts all fixed comparisons, including the violation. Discard inconsistent columns and repeated literals, merge equal columns even across different choices of violation, and discard zeros. No auxiliary coordinates, approximation, adaptive choice of list or reuse of a printed line is allowed.

[Definitions 5–9, Remark 10 and Proposition 12](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=4) allow both literal polarities, charge the minimum absolute decomposition cost of each axiom multiplier, and exempt Boolean and twin side multipliers. [Definition 30](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=18) gives exactly these violations.

* Expand each minimizing multiplier, attach its violation and evaluate on the cube. Reduction and merging can only lower the cost. Every real-list lower bound thus prices the authors’ proofs.
* Conversely assign each column to one violation and strip that factor. These are legal multiplier terms. Substituting complementary literals gives a multilinear polynomial identity by uniqueness on the cube. Lifting back allows the exempt twin equations. The printed mass upper bounds the authors’ cost. These two directions equate **minima**, without making any particular list an optimal multiplier decomposition.
* Real and rational minima agree. There are finitely many reduced columns. Split each coefficient into two nonnegative variables and minimize their sum subject to the rational evaluation equations. A finite feasible upper bound cuts out a bounded polytope with a rational optimal vertex. This gives no efficient rounding to integers.

## Which estimates have independent review

| Claim | Fixed evidence | Scope of the conclusion |
| --- | --- | --- |
| Lower mass | [Review of (40)](../ge-check-thirteen/review.md) at `3ea46ef2d1480e6d754ac92f6c79df35fd3e2c9f` on [mass](../ge-order-local/mass.md) and [insertion](../ge-order-local/insertion.md) at `1364ef00983c603e3b6993c044db6d13605d8f88` | $`\log_2 M\ge L^2/2-110L\log_2 L`$ for $`n\ge 2^{65536}`$. Arbitrary real signs, precision, support and degree. The threshold is sufficient. |
| Explicit upper | [Review of the balanced construction](../ge-check-two/review.md) at `56464b631f16faf61c752bee85b0ce4d15356ea7` on [the proof](../ge-primal/proof.md) and [generator](../ge-primal/verify.py) at `bd69bae5f5b897701484e3b7e60b639450b4a55f` | $`M=S=C(n)`$, $`d=n`$, all nonzero coefficients signed units. Strictly below $`2^n-n`$ from six onward. At six it gives 56. |
| Leading exponent | Sandwich using these two reviews | For each coefficient domain $`\mathbb R,\mathbb Q,\mathbb Z`$, both unrestricted and subject to $`d\le n`$, the minimum mass has $`\log_2 M_{\min}=L^2/2+O(L\log L)`$. The leading coefficient is $`1/2`$. |

The lower argument uses a common signed functional. It controls the error on small marked sets by rank insertions, randomizes the leading block and charges the remaining refinements by the endpoint placements of a matching and the order of the tail. Removing stars also requires bounding their intersections with triangle tests. An absolute bound for each refined column permits arbitrary signed coefficients. Merely bounding bare triangle events or using nonnegative weights on tournaments would miss this step.

The upper proof expands the change of the no-winner indicator when one label is inserted. For $`a=\lceil n/2\rceil`$, $`b=\lfloor n/2\rfloor`$, its **specified** recursion has $`C(n)=n+T(n)`$ with

```math
 T(n)=\begin{cases}
 2^n-2n & 2\le n\le5,\\[0pt]
 (2a+1)T(b)+2a(b-1)+bT(a+1) & n\ge6.
 \end{cases}
 \qquad
 \log_2 C(n)=\frac{L^2}{2}+\left(\frac12+\log_2\frac32\right)L+O(1).
```

The pivot prescription matters. The review exhibits a change that saves 24 terms at twelve. Distinct signed units on this prescription cost $`O(n C(n)\log n)`$ indexed bits, including the literals. There are $`n+2\binom n3`$ distinct possible source violations. In terms of $`N=\binom n2`$ input bits the leading coefficient in front of $`(\log_2 N)^2`$ is $`1/8`$. In terms of a full indexed clause list of length $`I=\Theta(n^3\log n)`$ it is $`1/18`$ in front of $`(\log_2 I)^2`$. These follow by substitution. Neither is a lower bound on coefficient bit lengths.

### Separate costs

* **Degree.** The [alternating row argument](../ge-primal/limits.md) at `b032da4373ebd584d814385bc14b73558dd6b86c` makes $n$ sharp. Below $n$ every star is bare and forced to have coefficient one by transitive orders. The alternating sum on its incident bits sees that star alone, since every triangle requires an off-row edge. This contradicts the constant target. Degree attainment already follows from the earlier published construction.
* **Signs.** The same local note gives nonnegative optimum $`2^n-n`$ at degree $n$, or at any degree with only the prescribed bare unit stars. At degree $n$ the star multipliers are affine on the other edges, forced to be one on every total order and hence constant by adjacent swaps. Every remaining positive triangle must force every vertex to lose or it overcounts a winner input. It therefore has uniform mean at most $`2^{-n}`$. This explains the gain from signs at fixed degree. The [six-label partition](six.md) shows why the unrestricted positive problem is different.
* **Support.** A lower bound on $M$ alone does not price arbitrary $S$. It gives $`S\ge M/B`$ if all coefficients have magnitude at most $B$. Independently, [the support calculation](../../reports/2026-12-26-052058-hour-one.md) at `2f928da38e59c1289fb452411836b2be567077dc` and [the capped charge](../../reports/2026-12-26-053558-truncated-mass.md) at `b121d45f6e3cbf2fb67337acb04b9c3c9828c431` give a candidate $`\log_2 S\ge L^2/4-O(L)`$ with unbounded real coefficients. The leading support constant is unresolved here. There is no large individual coefficient requirement in the reviewed upper.
* **Subleading terms.** [Direct insertion](../ge-primal/difference.md) at `64201003c662c7d8c5763c77323ca869dd77e937` gives the candidate $`(L^2+L)/2+O(1)`$ for log mass and log support at degree $n$. [Sequential blocks](blocks.md) at `3e4e8ae7e230ea93210275ae82afbaec265ff6cf` give $`(L^2-L)/2+O(1)`$ at degree at most $2n$. These are printed counts. The [integer degree conversion](../ge-primal-integral/record.md) at `17bba7a6a53d5b4e691100cd1b61588eb3f83b1c` allows $`O(L\log L)`$ overhead in the logarithm, too large to carry this linear saving back to degree $n$. Neither the second term of the general optimum nor a polynomial integer-to-real mass ratio follows.

## Priority by version

1. [Potechin and Zhang, arXiv v1, 7 May 2022](https://arxiv.org/abs/2205.03577v1) is the earliest public text I located for this total coefficient question. [Theorems 2 and 3, Definitions 14–15](https://arxiv.org/pdf/2205.03577v1#page=12) give $`2^n-n`$ for the full list, with the bare stars, unit positive coefficients, and triangle terms with $n$ edges that span the labels from their cycle. Thus size, mass, integrality, partition and degree attainment in that exponential construction all predate the present run. Its two-copy induction is reused in the balanced proof. [Section 6, p. 19](https://arxiv.org/pdf/2205.03577v1#page=19) asks about the two directions of the ordering bound as the **first** ordering question. Its second ordering question concerns resolution-like proofs.
2. [Lemma 6 and §4.2, pp. 14–15](https://arxiv.org/pdf/2205.03577v1#page=14) already relate the restriction without a winner to the full cube. If $P$ works on that restriction, $`A=\sum_v s_v`$ is the sum of full stars and $P$ costs $m$, then $`A+(1-A)P`$ works everywhere and costs at most $`n+(n+1)m`$. Restricting in the other direction only drops terms. Thus the leading mass exponent also transfers at unrestricted degree, losing at most a linear term in the logarithm. The extension can add $`n-1`$ edges. The same pages report full optimum $`2^n-n`$ through five and 52 at six, and restricted optimum 40 at six. The data at seven concern the restriction.
3. [Zhang, Chicago MS, June 2022](https://doi.org/10.6082/uchicago.3908), Theorem 3 and sections 5.1–5.2, includes an explicit six-label dual and five orbits for the restricted primal. Its §6 item 3 is the analogous problem. The comparison below uses the actual orbits. The dated May mailing-list attachment appeared in search results, but a complete copy could not be retrieved for version comparison.
4. [ICALP, 2 July 2024](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ICALP.2024.117) has only the pigeonhole principle in its title. Theorem 4 and [Appendix C, Definitions 30–31 and Theorem 32](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=18) retain the ordering upper bound. Now the target is §4 **question 2**. Question 3 concerns Sherali–Adams and question 4 asks about other comparisons. A signed equality lower bound does not exclude proofs with nonnegative slack.

### An exact earlier match within the six-label construction

The [unit partition](six.md) and the sharp degree test at `3e4e8ae7e230ea93210275ae82afbaec265ff6cf` use the [thesis §5.1 dual](https://knowledge.uchicago.edu/records/k1sd6-3ej49/files/MS.pdf?download=1#page=15). They imply that 52 is attainable integrally and that degree eight is necessary and sufficient at that mass. At equality the dual forces positive coefficients, each at most one, so 52 also minimizes support among mass optimizers.

After averaging this partition over all 720 permutations, **its entire triangle portion is exactly the restricted primal in [§5.2, p. 16](https://knowledge.uchicago.edu/records/k1sd6-3ej49/files/MS.pdf?download=1#page=16)**. In thesis order the orbit sizes are $`360,120,360,720,360`$ and the coefficients per distinct column are $`1/45,1/15,1/45,1/90,1/45`$. These five contributions of eight are earlier work. They are already optimal on the restriction. Each of the 40 oriented triangles can be put ahead of an ordered tail to be the unique violation, forcing disjoint unit charges as in the thesis. [orbits.py](orbits.py) compares the complete coefficient dictionaries including the two remaining orbits with integer arithmetic at scale 720.

The missing mass twelve has a direct explanation. For each $x$ include its full star with weight $`2/3`$. For each four-set excluding $x$ and each of its four possible winners, intersect that local winning star with the full star at $x$ at weight $`1/15`$. Those are six bare and 120 refined columns. In the partition, a uniform four-set contains the actual winner with probability $`2/3`$. Each particular four-set excluding it occurs with probability $`1/15`$ and produces a star outcome exactly if it has a local winner. This recovers the full symmetric optimum with 2,046 columns. The unsymmetrized split achieves the same mass with 52. Simply adding six bare stars to the earlier restricted list would give only 46 and fails on winner inputs.

## Which other comparisons transfer

* **Formal equations.** [Braulov, Filmus and Smal, v1, Lemma 3.1 and Theorem 3.4](https://arxiv.org/pdf/2612.37676v1#page=10) already give polynomial conversions with twin equations. A polynomial in a quasipolynomial list length can change the leading exponent. [The formal balanced proof](formal.md) at `f48b0e622ba4a8ce648f4e118a4409546c825774` uses at most $`7(C(n)-n)/2`$ additional unit multiples of complement equations, without increasing degree. [Completion for the smaller lists](complete.md) gives at most $`10M`$ for sequential blocks. These are additional upper bounds if one charges such multipliers. Expanding away the twins into ordinary monomials can change the count.
* **Graph variants.** [The formula comparison and reductions](graphs.md) distinguish prior work with all pairs present from source-or-cycle identities with only edges present. The two all-pairs conventions differ by at most a linear mass factor, with a sharp degree shift of one on complete graphs from five labels. The edge-only projection with $r$ distinguished classes yields a lower bound through a factor $`r-2`$ for $`r\ge3`$. A newer independent-cell candidate needs separate evidence for an exponential lower bound. Those results go beyond the two reviewed claims.
* **Resolution.** The papers attribute a cubic Resolution derivation to [Stålmarck, 1996](https://doi.org/10.1007/s002360050044). I did not recover a complete original text for a line count. [Buss and Johannsen, Definition 13 and Theorem 14](https://mathweb.ucsd.edu/~sbuss/ResearchWeb/LinearResolution/linres.pdf#page=8) explicitly give $`O(n^3)`$ linear Resolution inferences on the complementary-pair formula with the order reversed. Inferring a static mass upper from that size would require expanding reuse with bounded total multiplicity.
* **Sum of squares.** [Potechin, v1 in 2018](https://arxiv.org/pdf/1812.01163v1) and [CCC 2020, Theorems 1–2 and Definition 9](https://drops.dagstuhl.de/storage/00lipics/lipics-vol169-ccc2020/LIPIcs.CCC.2020.38/LIPIcs.CCC.2020.38.pdf#page=2) study degree with auxiliary variables for the comparisons counted at each label. The latter has degree upper $`O(\sqrt n\log n)`$ and lower $`\Omega_\epsilon(n^{1/2-\epsilon})`$ for fixed positive $`\epsilon`$. [Potechin and Zhang v1, Definition 18, Theorem 5 and Lemma 7](https://arxiv.org/pdf/2205.03577v1#page=17) instead give a small sum-of-squares proof on comparison literals. Their local expansion already tests the first loss of an inserted label against a block with a known winner. In the final identity the squares need not vanish on valid tournament inputs. They cannot simply be removed or counted as permitted violation columns.

## Evidence search through 26 December 2026 UTC

[Source pins](sources.tsv) record the ordering, graph and citation PDFs. The general conversion paper is pinned in the earlier ledger linked here. The two Potechin–Zhang digests agree with [the earlier source ledger](../ge-synth-attribution/sources.tsv) at `81dc31a6a25935f7d31ea10c7a7e9891fb00930c`. I checked the arXiv version history, institutional copy, proceedings, and citations under both the short and the long titles. The arXiv record showed v1 alone. Search terms in the shared history, academic graph and web included ordering principle, least number, graph tautologies, graph ordering, unary Nullstellensatz, total coefficient size, tournament identities and induced cycles. The history search used lexical and semantic retrieval, with stale vector warnings. I found no earlier primary statement matching the **general** signed upper, real lower or leading asymptotic in the texts inspected.

* S2AG CS v2 dated 10 November 2026 covers CS-to-CS references with citing years from 2020 and abstracts from 2018. Crossref-to-arXiv is dated July 2026. The arXiv metadata window reached 25 December. For `arxiv:2205.03577` and its arXiv DOI the same corpus record has 27 references and one citing work. The [long version of the FOCS 2023 clique paper, PDF p. 10, note 7](https://arxiv.org/pdf/2404.16722v1#page=10) credits related pseudo-measures. It concerns a different formula and proof system.
* The ICALP DOI and the Chicago thesis DOI did not resolve in S2AG. The refreshed OpenAlex proceedings lookup on 26 December returned two citing records, agreeing with [the earlier citation ledger](../../../../../../../../metrics/2026-12-25-circuits/citations.tsv). [The tree-like systems paper, p. 5](https://arxiv.org/pdf/2604.28172v1#page=5) mentions the coefficient lower bound as related methodology. The [other entry](https://doi.org/10.1145/3798129.3800782) was screened by bibliographic scope only. Its full contents remain unchecked.
* The Galesi–Lauria journal identifier had 15 S2AG citing records. The Mikša–Nordström preprint and journal searches returned overlapping lists of 23 S2AG and 25 OpenAlex citations, without S2AG reference coverage or a matched CCC 2015 identifier. The Potechin preprint and CCC 2020 searches had one and eleven S2AG citing records respectively. The lonesum matrix preprint had three Crossref citing hits. Counts across versions or providers cannot be added.

The graph is incomplete and citation language can omit the ordering application. These limits, missing editions and possible uncited work leave priority open. The existing reviews support the mathematical application to question 2 irrespective of priority.

## Verification and next decision

The two parent reviews include finite exact checks and local Lean lemmas. The lower proof still relies on hand arguments about ranks, forgetting multiplicities, placements and uniformity of the functional. The balanced recursion, recovery of a term from its edges and its growth estimate also have hand steps. This attribution work claims no additional independent review.

For these new candidates, [Pairs.lean](Pairs.lean) checks the local changes on directed comparisons and [Blocks.lean](Blocks.lean) checks the guarded sums and finite telescoping inequality. The axiom reports together list only `propext`, `Quot.sound` and `Classical.choice`. The Python checks are exact finite computations, including the computer-assisted tightness table at six. Run from the checkout root with the pinned toolchain and built Mathlib.

```sh
tickets=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets
d="$tickets/ge-synth-ordering"
for script in "$d"/*.py
do
    python3 -B "$script" "$tickets/ge-primal/verify.py" || exit 1
done
cd lean
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
for file in "../$d"/*.lean
do
    ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file" || exit 1
done
```

**Recommended decision.** Keep the attribution for question 2 on the two reviewed proofs. Reopen priority on an earlier primary argument covering all refinements or a cost-preserving translation from a different encoding. For a separate mathematical review, test the sequential list first at inputs with a global winner and a later block lacking a local winner. Verify the terminal multiplicity and the split estimate before crediting the linear saving. The distinct next question is whether a degree $n$ list can achieve the same saving while its star multipliers normalize to constants.
