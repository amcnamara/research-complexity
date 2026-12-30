# Numerical compatibility on a cycle of scalar winners

**GLUE · candidate for [faces and signed circuits](../../../../../../OBLIGATIONS.md).** A unit change of the final coordinate transports the entire winning face at positive support. Closed walks through the projected section chambers force paired changes of independent comparisons. Yet one fixed cycle of actual winners of a binary matching projection forces exponentially many silent section edges in every graph within the stated budget, while the optimal graph uses just $D$ maxima. This rules out charging a new maximum for every required silent edge, even in distinct winner regions. It leaves the unrestricted correlation bound above order $`D\log D`$ open.

## What survives a change of representation

Take the [reviewed strict model](../check-triangular/review.md) at `51bd3f021dbd662e7dede1b4febe4adab645cb2a` for a polytope $P$ containing zero. Fix the final coordinate at $`s=0,1,2`$ and call the images $`S_s`$. A single real signed graph for all prices, with arbitrary affine operations and fan-out, gives this model with one extra final row. Charge every physical binary maximum once. With bounded absolute error on the whole real domain the geometry refers to the exact homogeneous limit.

| Observation | Consequence and boundary |
|---|---|
| [Whole exposed sections](sections.md) | The two successive differences of supports equal the same signed function $z$. The target support is $`\max(0,z)`$. At a positive tie, $`F_s=F_0+sF_P`$. At zero see the convex hull in (3). Neighbors of a common wall fix both endpoint velocities. Even tracking one tied corner word can give a velocity outside the target face. |
| [A closed walk](cycles.md) | If crossed section edge vectors have rank $r$, there are $r$ distinct first changing comparisons with opposite steps paired so either choice per pair gives a basis. A silent step means the section chamber changes and the scalar winner stays fixed. A full rank correlation cycle of $`D+1`$ nonzero winners needs $`D-1`$ or more silent steps. One matching simplex attains the analogous crossing bound in every cyclic order. |
| [A simple cycle with pairwise nonparallel changes](extremal.md) | For positive exposed edges the length satisfies $`L\le 2^G-1`$. A weighted matching projection attains this with $`G=D`$. All optimum graphs must have reflected Gray order after cutting the one silent return. Binary targets satisfy $`L\le3\cdot2^{G-2}-1`$ for $`L\ge4`$. |
| [Binary control under redesign](binary.md) | In dimension $`D=2r+1`$ one cycle on a coordinate projection of perfect matchings forces at least $`\Omega(2^{r/5}/r)`$ distinct winner regions with silent steps in every graph of at most $`D+\lfloor r/5\rfloor`$ maxima. The minimum is $D$. At that minimum $`\Omega(2^r)`$ regions are forced, so some physical comparison is first on $`\Omega(2^r/r)`$ such steps. |

A traversal crosses facets of the common fan, with simultaneous flips allowed. The walk assertions do not count an arbitrary ordering of infinitesimal events at a higher-codimension passage. All exposed-face identities include all ties. Any competing signed graph supplies its own fan and has to meet the same tests. The matching orders are for scalar winners, without auxiliary outputs or optimizer permutations. The binary existence proof chooses one order **before** the graph, using random permutations only in the proof. The graph and tests are deterministic once chosen.

## Proximity to earlier work

* [Black et al., Hexagon v1, Proposition 10.2 and (35)](https://hexagonmath.org/pdf/2612.00451v1#page=23) already give a common projection with shifted right sides for bias-free rational networks. The local review above supplies the specific strict triangular model. [Brandenburg, Grillo and Hertrich, Theorem 3.9 and Sections 3.3–3.4](https://arxiv.org/pdf/2410.04907v2#page=11) and [the journal text](https://doi.org/10.1007/s00454-026-00875-1) explain the support and signed weight calculus. The fixed-coordinate calculation identifies exactly where the positive part enters.
* [Masden, v1, Theorem 14 and Lemma 16](https://arxiv.org/pdf/2207.07696v1#page=4) studies sign records. [The local adjacency proof](../merged-fan/adjacency.md) at `17bc72a9e0d8286f4cb675324ae07df50a6c9c53` already prices a first changing row. Its per-prefix direction count gives the inequality in (6) directly. Here the walk retains opposite changes modulo every earlier span, and equality forces all bit words and single flips. [Kliem, v2, Lemma 2.10](https://arxiv.org/pdf/2110.07286v2#page=5) already gives the ensuing uniqueness from the transition counts.
* [Gärtner et al., v1, Section 4.3 and Lemma 12](https://arxiv.org/pdf/1308.2495v1#page=8) expose all corners of a deformed cube in a two-dimensional shadow. Our weighted control collapses one edge, uses a polynomial-size matching graph and forces an extremal sequence in every minimum signed representation. We make no planar shadow claim.
* [The binary join](../merged-fan/join.md) at `22cc23392be8a8e262e0ec59a5f2b373c78cb35a` already forces many visible cross directions onto one gate at minimum size. [Fixed choices](../gradient-fibers/fibers.md#rank-with-dependencies) at `358b4370d8d081932f363181945bc82311a326cb` also use substitution. The extra test in (12) forces **silent** steps in different winners along one cycle with a linear allowance of additional gates. [The earlier label test](../tied-cycle/result.md) at `43b064e961961484e723609a553fa33f488f383a` permits redesign to discard the labels. All the cycles here use scalar edges.

The comparison used program records, historical and semantic retrieval, local full text, the academic index and the linked primary statements. Search terms included deformation cones, virtual polytopes, signed edge lengths, comparison adjacency, projected cubes and Gray transition counts. Coverage included arXiv 316 through 29 December 2026, S2AG CS v2 of 10 November, July Crossref links and selected refreshes. The CS coverage is partial, with citing years from 2020. I sampled citations and references under `arxiv:2410.04907` and `arxiv:2207.07696` and checked the corresponding journal identifiers. [Masden's journal DOI](https://doi.org/10.1137/24M1646996) returned incoming records but incomplete references. The comparison uses the arXiv theorem numbers. The journal lookup for Brandenburg et al. and the preprint lookups for Kliem and Gärtner et al. had incomplete local links. Requests for the latter two PDFs and missing citation records were outstanding at writing. No separate journal editions of the latter two were verified. Priority remains open.

## Verification and next decision

The arguments are author proofs. [Walk.lean](Walk.lean) verifies the paired step outside a subspace, the two spanning colors and the length bound from local slope and bit conditions. [Blocks.lean](Blocks.lean) verifies the finite moment and tail estimate given a lower bound by count fiber. At Lean 4.19.0 trust zero the printed declarations use only `propext`, `Classical.choice` and `Quot.sound`. The geometric reductions, common order, equality characterization and cost claims have no independent verdict here.

[The finite tests](checks.py) include all ternary patterns in the weighted example through dimension six, every cycle wall through nine, and all cyclic simplex orders through seven nonzero winners. At dimension nine there are 511 visible steps with 256 at the last comparison, and one silent step. [The separate rank certificate](hyperplanes.py) checks six groups of $`2^{21}`$ selections for one binary cycle of length 126 at dimension 13. Each group forces a distinct silent prefix change in every optimum.

```sh
set -e
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/cap-sections
python3 -B "$d/checks.py"
python3 -B "$d/hyperplanes.py"
node graph/github_math.cjs "$d"/*.md
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Walk Blocks
  do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean"
  done
)
```

**First gap.** The step count and the distinct winner requirement permit repeated use of the same physical row. Even at the information-theoretic limit of (6) that reuse is necessary in every optimum. To reopen a super-counting charge, a correlation-specific argument would have to bound the number of eligible first changes on the **same** row across many traversals, allowing every prefix and every section refinement to vary with the design. The matching control tests any such proposed bound. No lower bound for an arbitrary pair of extended formulations follows from these restrictions on triangular sections.
