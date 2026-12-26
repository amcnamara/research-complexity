# LIFT handback · small fixed-field partitions and linear PPAD cost

**Candidate for independent review.** A full binary Index lift achieves the joint regime with a shared XOR encoding of a sparse prefix formula. For every sufficiently large odd prime $p$, one relation on $`L=\Theta(p\log p)`$ bits has

```math
\mathrm{PPA}^{cc}=\Theta(\log L),\qquad
\mathrm{PPADS}^{cc}=\Theta(\log L),\qquad
\mathrm{PPAD}^{cc}=\Theta(L).
```

For **each fixed field** the algebraic partition count is eventually polynomial, with the same polynomial even over the reals. At prime $p$ every field of characteristic $p$ instead requires at least $`2^{L/18432}`$ summands. Thus each fixed-field cost misses the obstruction at all but possibly one prime. The integer endpoint identity forces a small partition simultaneously in all fields for any cheap PPAD protocol. This discrepancy resolves the requested communication comparison within the stated encoding. The result does not decide ordinary PPAD hardness, P versus NP or unary simulation of binary integer proofs.

**Encoding boundary.** The graph has maximum degree three and side excess $p$. The physical inputs consist of unrestricted addresses and two-bit tables. Each logical edge or prefix bit is a fixed XOR of $`192\lceil\log_2 p\rceil`$ selected physical bits, with overlaps. All failures on this logical word are valid outputs. Every pattern on any $p$ logical coordinates occurs, but the full logical word is globally constrained. Giving each logical bit its own independent constant-size Index input on this same graph instead takes $`\Theta(p^2)`$ input bits and permits $`O(p\log p)`$ ordinary deterministic communication. The direct version on arbitrary sparse graphs remains open.

| Evidence | What to check |
|---|---|
| [Selectors](selectors.md) · [revision](https://github.com/amcnamara/research-complexity/commit/4d241da9b5a3658fec8830dd54a8190ab2bb35e9) | A split star has an affine substitution preserving all low-width tests in the exceptional field. A bisection on the independent input finds a true fault even on inconsistent prefixes. |
| [XOR substitution](condensation.md) · [revision](https://github.com/amcnamara/research-complexity/commit/26d7633511e4f238579dde7820ff0e4f4728fab7) | Reusing seed positions amplifies the degree to a constant fraction of seed length. The preimage margin protects every translated mask in a clause. |
| [Joint bounds](fields.md) · [revision](https://github.com/amcnamara/research-complexity/commit/5bc9b9779e659aaba87e049424b8e22fbc74686d) | The labelled rank test uses the entire failure predicate. Both upper protocols realize every correct answer. The lower bound applies to all PPAD wirings. |

This extends [the original dense calculation](https://github.com/amcnamara/research-complexity/blob/f7ab8a78912dbadd3921825716f27799f513d98a/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-lift/endpoints.md) and uses the [binary rank argument](https://github.com/amcnamara/research-complexity/blob/385decc0f0224d4d8a1fa94df4fa83d17b4a8354/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-lift-alphabet/alphabet.md). The earlier dense result had a cube-root lower bound in the lifted input length. The earlier sparse result was already hard over the reals.

## Comparison requested by the supervisor

The [SYNTH obstruction at the pinned revision](https://github.com/amcnamara/research-complexity/blob/071b364d79e818324e0eba30d8717e785ec8eb23/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-synth-intersection/prefix.md) does **not** carry over by its local embedding. The original uses complete bipartite support for copies and filler pairs and a table of length $64p$ for address packing. On the smaller source in that proof, [GGKS, Theorem 3.1](https://theoryofcomputing.org/articles/v016a013/v016a013.pdf#page=5) is applied at address count $`m_0=N_0^C=\Theta(p^{1/64})`$, since $`N_0=\Theta(p^{1/(64C)})`$. Copying a single source edge already fails here, regardless of the graph placement.

Indeed, after arbitrary separate input maps of Alice and Bob, a physical Index bit in characteristic two is $`b_0+a(b_0+b_1)`$, where $a$ depends only on Alice and both table entries only on Bob. A logical XOR of $kr$ reads therefore has matrix rank at most $kr+1$, by combining the Bob-only terms. Even an arbitrary fixed Boolean function of $j$ such logical coordinates has rank at most $`(kr+2)^j`$. Expand it as a multilinear polynomial over the binary field, use the product bound on rank under entrywise products, then sum over subsets. In contrast an unrestricted source Index bit has rank $`m_0`$ by Bob's unit-vector columns, also after all other source inputs are fixed. Every constant $j$ fails for large $p$. The original validity argument for true prefixes cannot supply this missing communication-free map. This is a test of that specific transfer. It gives no conclusion about acyclicity on the new family.

## If outputs must be physical CNF clauses

This is a separate convention. For each original tag, enumerate the patterns on the union of its at most $3kr$ physical positions making that tag valid. Forbid each pattern by a physical clause carrying that tag and pattern. The clause count is at most $`|\mathcal C|2^{3kr}`$, polynomial in $L$, with logarithmic width. On each input there is exactly one such pattern per valid original tag. Forgetting the pattern gives both rank and protocol lower bounds from (6). To retain fixed outputs in the upper protocols, use two reserved vertices per refined label and a diagnostic cycle per refined label. The public local tests already reveal the requisite positions. The polynomial number of extra vertices still costs logarithmically many bits. Split every upper-bound rectangle further by the values at the tag's physical positions, at most $`2^{3kr}`$ additional pieces since the addresses there have already been fixed. This preserves the field upper bound up to a polynomial. This physical CNF is not asserted to have bounded occurrence or constant width.

## Attribution and verification

* [Braulov, Filmus and Smal, 22 December 2026, v1, §2.5 and Lemmas 5.3–5.5](https://arxiv.org/pdf/2612.37676v1) give the prefix family, the matching recurrence and a degree-to-term comparison under XOR lifting. This is a preprint. The needed logical moment calculation is included in [the first proof](selectors.md). No assertion about unpublished simulations is used. The path splitting and its affine interpretation also follow the [local matching draft, §§3.2–3.3](https://github.com/amcnamara/research-complexity/blob/85d512c6e3b3d84fba48c1e200c0ba73aa1ce186/preprints/CubicMatching.pdf).
* [Razborov, JACM 2016](https://doi.org/10.1145/2858790) and [Berkholz–Nordström, Definition 2.2](https://arxiv.org/pdf/1612.07162v1#page=6) precede the use of shared parity variables. [Kayal, v1, 23 December 2026](https://arxiv.org/abs/2612.38660) concerns coordinate restrictions of Boolean functions. [Mackenzie, v1, September 2026](https://arxiv.org/abs/2609.28691) concerns submatrices for deterministic Boolean communication. The present argument transports field-valued tests by a parity map and proves a lower bound on rank-one summands for a multi-output relation.
* [GKRS, ITCS 2019, Remark 9 and Definitions 15–17](https://doi.org/10.4230/LIPIcs.ITCS.2019.38) supply the communication model. [De Rezende et al., v1, Theorem A.8](https://arxiv.org/pdf/2001.02144v1) give the high-rank comparison. [Hubáček, Khaniki and Thapen, ITCS 2024, Theorem 32, proof item 5](https://doi.org/10.4230/LIPIcs.ITCS.2024.63) already use a field obstruction for a query intersection. Priority of the joint quantitative guarantee remains open.
* Search included the program and historical index, semantic retrieval and academic searches on matching, bijective pigeonholes, XOR substitution and hardness condensation. The graph uses S2AG CS of 10 November 2026, July Crossref links and arXiv metadata through 25 December. Traces included the JACM DOI, both records for the CCC 2026 query paper and the preprint and journal identifiers for the resolution paper. The latter journal DOI did not resolve locally. Historical vectors were stale in some searches. The two December preprints had no S2AG citation linkage. Full texts and primary statements were consulted separately. These checks cannot settle novelty.

## Replay

The proof and code through `5bc9b9779e659aaba87e049424b8e22fbc74686d` were replayed from a Git archive. Run from the root with Lean 4.19.0 and sibling Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-lift-fields
python3 -B "$d/paths.py"
python3 -B "$d/recycle.py"
python3 -B "$d/wiring.py"
.research-cache/venv/bin/ruff format --check "$d"/*.py
.research-cache/venv/bin/ruff check "$d"/*.py
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
(
  export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
  file="$PWD/$d/FieldDesign.lean"
  cd lean
  ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
)
```

* [FieldDesign.lean](FieldDesign.lean) verifies `agree`, `normalized` and `annihilate` from the stated mask hypotheses and source cancellation. The three axiom reports list `propext`, `Classical.choice` and `Quot.sound`. Graph and code existence, original moments, the character basis and degree conversion, rank and protocols remain hand proofs.
* [Paths](paths.py) verifies 599,184 local words, 3,020,388 collision cases, 24,180 singleton orders, and 77 and 32,305 star equations at primes three and five. [Recycling](recycle.py) verifies 28,380 translated tests at eleven plus the failed no-margin control. [Wiring](wiring.py) forces each of the 255 and 1,101 labels at three and five. It checks the signed sum and equality of the two protocols' reportable labels with all valid answers on 1,412 inputs, including two direct logical controls per prime. These finite tests use small illustrative parity maps.

**Recommended decision.** Request fresh independent review of (6) on the shared XOR relation. After freeze, target the cutoff in (4), the passage from (5) to full failure predicates, and the field and length quantifiers. A distinct follow-up could test whether a bounded-degree bipartite family with linearly many vertices in $p$ admits a linear exceptional-field design on independent logical bits. The obstruction here excludes the quadratic path construction for that direct approach. This handback is a candidate, with no independent check claimed.
