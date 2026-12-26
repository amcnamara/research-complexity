# LIFT handback · uniform answers with logarithmic support

**Candidate for review.** The power exponents have supremum one. I do not establish an exactly linear bound. For every fixed positive integer $a$ there is a polynomial-time uniform deterministic family on unrestricted binary products of total length $L$ with the following costs for the **same physical relation**.

```math
 \begin{aligned}
 \mathrm{PPAD}^{cc}&=\Theta_a\!\left(L^{a/(a+1)}(\log L)^{1/(a+1)}\right),\\[0pt]
 \mathrm{PPA}^{cc}&=\mathrm{SoML}^{cc}=\Theta_a(\log L),\\[0pt]
 \sup_{K\ \text{field}}\chi_K&\le L^{O_a(1)} .
 \end{aligned}
```

Every answer names a fixed subcube on $`O_a(\log L)`$ bits. A single polynomial list of integer-weighted labelled rectangles works in every field at every length. For any fixed $`\eta\gt0`$ one can take $a$ large enough to force directed cost at least $`\Omega_\eta(L^{1-\eta})`$. The constants in the locality and polynomial description grow with $a$. No choice growing with length is implicit. Exchanging the inputs gives the upper limit of one on the power for polynomial answer sets.

## Mechanism and limits

The [previous result](../ge-lift-sparse/handoff.md) at `65a6042a454007e52b70f0a897d02b78c4a2b5ce` attained linear directed cost by either uniform interpolation with dense local access or nonuniform masks with sparse access. Here the entire routing description is part of the charged input. There is no trusted advice or random source.

* [Construction](tables.md) and [ledger](ledger.md), `5c83e9d4676439c2df6179a45e976a05852d6a4b`. Use $`N=2^r`$, $m=Nr$ and $k=40r$ Index reads per logical bit. Alice holds routing tables, and three final data arrays are split one to Alice and two to Bob. Input length is $`\Theta_a(N^{1+1/a}r)`$. Any contents define a logical word, even if all positions use the same cells. Refine each logical failure by its full public bit transcript. Each name determines which input bits to test, including repeated addresses. Paths of copies put the selected name at both ends of each old nonroot vertex. This handles fixed labels, all legal outputs, exceptional roots, unvisited vertices and isolated sinks. The cost includes every copy and every probe.
* Only for the lower bound, fix good routing tables whose existence follows by peeling a private coordinate and counting bad neighborhoods. The short projections on the three arrays are then exactly uniform and separate by party. Delete the transcript from each label of any putative cheap sum after restriction. This gives valid original labels and cannot increase mass. The [dense control](../ge-lift-allfields/moments.md) at `2aa4f071a95e742e8a90e30a2b561fbb9d88e469` and the [projection argument](../ge-lift-sparse/compression.md) yield a lower bound of $`2^m/(48N^6)`$ on total maximum-entry mass for arbitrary real labelled rank-one sums. The exact signed charge then costs $`\Omega(m)`$ in any directed endpoint graph. The matching upper cost is at most $`m+O_a(\log L)`$.
* [Obstruction and comparison](limits.md), `aa3f5c2bbdd1933b0d641b94a18627e2400e4f9b`. For this sign estimate, a projection using $q$ whole words of $`\Theta(r)`$ bits per logical position requires storage $`\Omega(Nr(N^2r)^{1/q})`$ for fixed $q$. The bound follows by testing a rectangle fixing every probed cell for a set of positions, then sampling cells. It allows adaptive choices. It leaves open bit-level access with $`\Theta(r)`$ probes and methods that bypass the sign estimate. The raw GUV and multiplicity-code bounds do not certify sufficient expansion at logarithmic degree. A neighbor count without control of odd multiplicity and a per-set additive approximation both have explicit failure tests.

## Prior work

[Christiani, Pagh and Thorup, Theorem 1 and Corollary 1](https://arxiv.org/pdf/1506.03676v1#page=9) already give the recursive tabulation construction and its independence guarantee. The transfer here uses an unrestricted product with routing tables exposed to the players as physical inputs, good tables fixed only when proving hardness, and new transcript answer names for both lower and upper bounds. [Dodis, Lovett and Wichs, Theorem 4.5 and §5.2](https://eprint.iacr.asia/2026/622.pdf#page=9) give the nearby exact-independence expansion implication and the statistical locality result. Our necessary condition starts from rectangle correlation. Their statistical guarantee alone does not supply that correlation. [GKRS, Remark 9 and Definitions 13–17](https://doi.org/10.4230/LIPIcs.ITCS.2019.38) set the graph conventions. The earlier [acyclic wiring](../ge-lift-acyclic/lines.md) at `018a6d196205662a8ba51484f867a991abc176e5` and the two parent results above supply the original graphs and functional. The search remains within communication and combinatorial representation.

The [parameter comparison](limits.md) gives primary statements and locators for GUV, Kalev–Ta-Shma, the two-sided extension, Lu–Oliveira–Zimand and Bauwens–Zimand. The latter authors' [online matching follow-up, §3](https://arxiv.org/pdf/2609.14559v1) concerns dictionaries and matching guarantees. Choosing a matching for a supplied set does not ensure the required parity on every set for a single fixed map.

Search included historical and program records, semantic search, the offline academic graph, references and citing papers, and public papers under unbalanced expansion, lossless condensation, tabulation, local independence and bit probes. Historical vectors were stale. The 10 November 2026 S2AG CS snapshot restricts citing years to 2020 onward. It gave 166 incoming records for the [GUV journal record](https://doi.org/10.1145/1538902.1538904), 21 for [Kalev–Ta-Shma](https://doi.org/10.4230/LIPIcs.APPROX/RANDOM.2022.12), 11 for both identifiers of [Christiani et al.](https://doi.org/10.1145/2746539.2746620) with the same corpus ID, and zero incoming with 24 references for [Dodis et al.](https://doi.org/10.1145/3798129.3800855). The two-sided, Lu et al. and Bauwens–Zimand expander preprints returned four, 28 and one incoming records. The corresponding [two-sided conference](https://doi.org/10.4230/LIPIcs.APPROX/RANDOM.2026.34), [ICALP](https://doi.org/10.4230/LIPIcs.ICALP.2022.92) and [GUV conference](https://doi.org/10.1109/CCC.2007.38) identifiers did not resolve offline. These counts overlap. July Crossref links, missing early citations and arXiv metadata through 25 December leave gaps. **Priority is open.**

## Reproduction

All theorem files and checks are together at `aa3f5c2bbdd1933b0d641b94a18627e2400e4f9b`. With Lean 4.19.0, the sibling Mathlib checkout at `c44e0c8ee63ca166450922a373c7409c5d26b00b` and the parents above, run from the repository root

```sh
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-lift-locality
base="$d/../ge-lift-allfields"
sp="$d/../ge-lift-sparse"
for file in "$base"/counts.py "$base"/controls.py "$base"/wires.py "$sp"/projection.py "$d"/local.py
do
  python3 -B "$file" || exit 1
done
.research-cache/venv/bin/ruff format --check "$d/local.py"
.research-cache/venv/bin/ruff check "$d/local.py"
(
  export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
  for file in "$d"/Peeling.lean "$sp"/Projection.lean "$base"/*.lean "$d/../ge-lift-acyclic/Cascade.lean" "$d/../ge-synth-intersection/Endpoint.lean"
  do
    (cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$file") || exit 1
  done
)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

* [Peeling.lean](Peeling.lean) verifies the appended digit property, realization by removing one argument at a time, surjectivity and the decomposition into a free fiber and tested values. Instantiate the argument type with the tested subset, or its distinct prefixes at the preceding stage, to use the cutoff. The four printed lists use `propext`, `Classical.choice` and `Quot.sound`. All 26 printed lists from the five inherited files use subsets of these. The union estimate, instantiating the projections, mass argument, path replacement and obstruction remain hand proofs.
* [Finite checks](local.py) verify equal fibers on all 254 nonempty proper subsets of an eight-edge cycle and their failure on the full cycle. The path test covers 486 undirected and 270 decreasing cases with selected tags. The data test replays matching-gate transcripts and the integer identity on 72 binary pairs in three small regimes, including all routes identical. Each regime audits all 242,508 vertices of the original SoML graph on one pair. The path replacement is tested separately on small graphs. Dense and projection checks also replayed. These finite controls use separate parameters.
* **Next decision.** Seek independent review of restriction and label refinement in opposite directions. For a distinct further test, ask for a polynomial-time uniform evaluator using $`O(r)`$ single-bit probes of an $`O(Nr)`$-bit input that, for some fixing of its routing bits, specifies masks with the required odd boundaries. Such a map would suffice by the same transcript and path argument. Whole-word routing and the cited statistical guarantees leave this step open.
