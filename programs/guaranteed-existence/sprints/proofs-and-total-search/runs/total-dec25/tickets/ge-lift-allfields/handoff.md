# LIFT handback · cheap partitions in every field and expensive directed endpoints

**Yes, as a candidate hand proof for independent review.** There is an explicit family of total relations on unrestricted binary strings. On one and the same relation, all labels and all input bits included, the exact GKRS communication costs are

```math
\begin{aligned}
 \mathrm{PPA}^{cc}&=\Theta(\log L),\qquad
 \mathrm{SoML}^{cc}=\Theta(\log L),\\[0pt]
 \mathrm{PPAD}^{cc}&=\Theta((L\log L)^{1/3}),\\[0pt]
 \chi_K&\le L^{O(1)}\qquad\text{for every field at every size}.
\end{aligned}
```

Here $L$ is total input length. One list of rectangles with **binary integer weights** sums to one before specialization. Even the weight descriptions together use polynomially many bits. The quantifiers allow the field, characteristic or modulus to be chosen after seeing the instance size.

The surviving obstruction is the total magnitude of a labelled decomposition. For $`N=2^r\ge32`$, $m=Nr$, $k=40r$ and $F$ labels, let $R$ be the infimum of the sum of the maximum absolute entries of labelled real rank-one terms summing to the all-ones matrix. Let $U$ minimize the number of signed unit rectangles, counting repetitions. We prove

```math
 \frac{2^m}{48N^6}\le R\le U\le 8F\,2^{3k}2^m,\qquad
 \frac{m}{6}-\frac13\lt\mathrm{PPAD}^{cc}\le m+O(\log L).
```

This rules out recovering polylogarithmic PPAD cost solely from cheap integer rank-one partitions, even given logarithmic parity and acyclic protocols. A general conversion from short **signed unit** lists to cheap PPAD graphs remains a separate question.

## Witness and proof dependencies

* [Input and integer identity](balances.md). Alice owns binary addresses, Bob two-entry tables. A logical bit is the parity of $k$ separate selections. These groups are disjoint. The first block tests successive matchings. For the count $`x_i`$ of active sites, the local imbalance is $`N+x_i-2x_{i+1}`$. The endpoints have counts $N+1$ and $N$. Multipliers $`2^i`$ telescope to one. The other two independent blocks test an injection into too few holes and the implications of a pyramid. Return the name of any failed test, including any local inconsistency. One name covers all bad patterns of its gate.
* [Real functional](moments.md). Give the intermediate layers formal counts $`N+2^{-i}`$. In matching moments use distinct ports for capacity and a single activity bit for all its occurrences. Only the final interface has a small discrepancy. Multiplying by a bounded reciprocal on the bad truth table controls each **entire** validity predicate. The proof uses one extra degree internally.
* [Communication lower bound](rectangles.md). Lift the truncated Walsh functional. A sign touching $t$ logical coordinates costs a factor $`2^{-kt/2}`$ in correlation against arbitrary bounded row and column factors. The decay pays for the number and the size of high coefficients. Every labelled term can be multiplied by its validity test, even if it fixes no failing pattern. A PPAD graph with $W$ vertices and local bit cost $q$ yields at most $`2W2^{3q}`$ signed units, including the exceptional root cases. One-sided answer postprocessing costs at most a factor $F$. A public decoder's bits are charged.
* [Matching upper bounds](protocols.md). Give each matching gate six vertices. Exponentially many copies realize the binary weights as directed wires for PPAD. One copy of the first graph suffices for parity. The injection and pyramid supply the partial injection and descent for SoML. Dedicated triangles and extra top positions realize exactly the full legal answer set on every input. All local communication, vertices, levels, missing pointers and isolated sinks are accounted for. The length is $`\Theta(N^3r^2)`$. Padding gives equal lengths at every large size, with constant relations below the first instance.

### Why the previous family needs more than a new field

[The acyclic parent](../ge-lift-acyclic/handoff.md) at `018a6d196205662a8ba51484f867a991abc176e5` attained **linear** PPAD cost, but failed the field upper bound at the prime of each size. It had cheap signed units for the scalar $p$. Our family changes the physical grouping, logical instances and labels. It retains both logarithmic costs and achieves the uniform field bound at a smaller, still polynomial, directed cost.

[The repair test](correction.md) applies to **any** relation retaining that cheap scalar witness, including extensions by new labels. A lifted sum $Y$ correct modulo $p$ gives $`2Y-Y^2`$ correct modulo $`p^2`$. More strongly, factor the integer error through a small inner dimension. A basis modulo $p$ gives a bounded integral factorization of its quotient by $p$. Multiplying this unlabelled quotient by the labelled scalar list restores the target one with polynomial signed unit count if the prime-field partition was polynomial. The same barrier applies to polynomial scalar lists with bounded maximum prime exponents and polynomial partitions over the dividing primes. It only obstructs a lower bound by unit count in this situation. The new family has expensive signed units for every nonzero integer scalar.

## Attribution and external comparison

* [GKRS, ITCS 2019, Remark 9 and Definitions 13–17](https://doi.org/10.4230/LIPIcs.ITCS.2019.38) supply the communication model and the integral charge principle. [Li, Pires and Robere, ITCS 2024, Theorem 39 and Lemma 45](https://doi.org/10.4230/LIPIcs.ITCS.2024.74) give the SOPL and PPA intersection separation from PPAD in the decision-tree model. Their Theorems 22–23 compare modular **degrees**. We prove the communication costs on the explicit product above. No unrestricted query-to-communication lifting theorem is used.
* [UNARY's earlier count chains](../ge-unary-diagonal/core.md) at `604a353e62029a5818e4719f4b43290ac5fbd43d` already contain the shrinking recurrence, duplicated flags, matching moments and uncovered-site calculation. That result predates this assignment. The overlap was identified during final comparison after deriving the communication construction here. Its argument uses cut-based tests and a restriction against literal refinements. Here disjoint Index groups, one test per incidence, a spectral bound for **all** rectangles and the protocol realizations are needed. This is a transfer and does not independently review the proof-only claim.
* [Raghavendra and Weitz, v1, §5.2](https://arxiv.org/pdf/1702.05139v1#page=11) use formal fractional counts in a different coefficient problem. [Potechin and Zhang, Proposition 1 in the preprint](https://arxiv.org/pdf/2205.03577#page=3) give the absolute dual principle for weakenings. [Sherstov, Theorem 4.3](https://arxiv.org/pdf/0906.4291v1#page=17) gives the pattern matrix spectral comparison. [Braulov, Filmus and Smal, v1, Theorem 4.1](https://arxiv.org/pdf/2612.37676v1#page=13) report the proof-only Signed versus Weighted Hitting separation, crediting Cavalar, Göös, Riazanov, Sofronova and Sokolov by personal communication. No private proof or claimed simulation is used here.
* Search covered the program and historical index, semantic search, offline academic references and citing papers, and current primary texts under algebraic partitions, signed rectangles, PPAD, unary Nullstellensatz, coefficient bounds, matching moments and pattern matrices. Historical vectors were partly stale. The 10 November 2026 S2AG CS slice showed 42 citing records for GKRS, ten for Li–Pires–Robere, and 14 versus 11 for the pattern matrix preprint and DOI. The two [Göös et al.](https://doi.org/10.1145/3663758) records each gave 42. The Potechin–Zhang and Raghavendra–Weitz conference identifiers did not resolve in the offline traces. Their preprints did. Crossref links from July and arXiv metadata through 25 December leave gaps, particularly for the December preprint without S2AG linkage. These counts overlap. Priority remains open.

## Reproduction and verification boundaries

All ticket evidence is together at `c0e9c9d5fc81e023b2050c8f7887349749ee466e`. Use the acyclic parent pin above for `instance.py`, `finite.py`, [Cascade.lean](../ge-lift-acyclic/Cascade.lean) and the earlier [Endpoint.lean](../ge-synth-intersection/Endpoint.lean) present at that revision. From the checkout root with the pinned Lean 4.19.0 project and sibling Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`, run

```sh
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-lift-allfields
python3 -B "$d/counts.py"
python3 -B "$d/controls.py"
python3 -B "$d/wires.py"
.research-cache/venv/bin/ruff format --check "$d"/*.py
.research-cache/venv/bin/ruff check "$d"/*.py
(
  export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
  for file in "$d"/*.lean "$d/../ge-lift-acyclic/Cascade.lean" "$d/../ge-synth-intersection/Endpoint.lean"
  do
    (cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$file") || exit 1
  done
)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

* [Layers.lean](Layers.lean) verifies telescoping, the fractional falling-factorial recurrence on sets of flags, the copy count and the residual calculation given the summed opposite moments and covered-site values. [Signs.lean](Signs.lean) verifies the Gram and Cauchy–Schwarz bound, including a sign-reversing involution on the actual binary tables. `indexBound` uses the involved addresses only. Fixing the unused inputs and normalizing the sums are hand steps. The twelve printed axiom lists contain `propext`, `Classical.choice` and `Quot.sound`. The prior six row and three endpoint lemmas replay with subsets of those axioms.
* [Exact arithmetic](counts.py) checks 16,850 products of grouped failures or site discrepancies for two, three and five stages at pool parameter four. Each case has twelve nonzero unshifted gate residuals and weighted sum one. [Controls](controls.py) test prime lifts at two, three and five, threshold expansion of the quotient, all 80 combinations of distinct totals at scalar 360, and sharp correlations at two and four Index reads.
* [Graphs](wires.py) exercise all 16 oriented bit patterns on 198 input pairs at three small sizes. Each label occurs. The full acyclic audit on one pair checks 242,508 vertices, 5,412 sinks including 15 isolates and equality with the 82 legal answers. The examples use separate small parameters and four reads per logical bit. They do not test the asymptotic bound numerically.

**Next decision.** Request an independent review of the moment construction under shared flags, the high-frequency tail after multiplying by the whole gate predicate and the directed balance wiring. The combined theorem, the field and modular comparisons, and the resource accounting remain hand proofs. A distinct follow-up would test whether a sparse conditional matching construction can raise the directed exponent while keeping every field cheap. This result is about nonuniform communication and labelled decompositions. It gives no ordinary computational or circuit hardness conclusion.
