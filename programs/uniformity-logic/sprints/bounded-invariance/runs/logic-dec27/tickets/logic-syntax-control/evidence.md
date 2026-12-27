# Control size and logarithmic separation

**Candidate under the syntax obligation.** Let $f(q)$ be the infimum
of the limiting lower excess over unbounded deterministic binary
one-way two-head machines of at most $q$ states, counting distance on
all words through rejection and halting. For $`q\ge11`$ the results give

```math
2^{-2^{52q}}\ \le\ f(q)\ \le\space
\frac{r}{\log_2(2^r-1)}-1\ \le\ \frac{4}{r2^r},
\qquad r=\lfloor(q+1)/6\rfloor.
```

The estimates leave a gap between double and single exponential decay.
No sharp asymptotic or priority claim is made.

- [Lower estimate](lower.md). Take a minimum image on the subset
  automaton. Compare a word of idempotent relation with a longer word of
  the same relation using random lengths. Select a fixed block length
  only after the probability estimate. In particular, avoid conditioning
  on bit offsets or on the total length when counting independent choices.
- [Upper estimate](upper.md). One aligned marker among $`2^r`$ blocks
  leaves $`2^r-1`$ counter digits. The machine has $6r-1$ states. The proof
  includes the first possible length at every partial growth step.
- [Onset](onset.md). A computable procedure proposes an onset for the
  state-dependent margin and changes it at most $`24q^2`$ times under
  unboundedness. A terminating test finds a whole prescribed stretch
  of successful distances.
- [Caps and costs](caps.md). At any given start, one of $`24q^2+1`$
  computable test lengths violates the specified small cap on every
  unbounded machine. This gives decidable compliance. An unknown
  allowance or unknown start gives undecidable finite synchronization.
  A fixed larger coefficient independent of $q$ admits no computable
  onset bound by size even for eventually linear growth.
- [Limit of that inference](profiles.md). A margin and even one
  exceptional interval need not give a computable last exception for
  abstract profiles. A terminating bound on the final onset promised
  only for actual unbounded machines at the small state-dependent
  margin remains open here. The first missing step is a uniform bound
  on the delay before useful exit from a component at almost fixed gap,
  or a machine that realizes a sufficiently late delay.

The calculation is structural. It supplies no polynomial-time bounded
inspector from the global promise and no decision procedure for which
components have unbounded reachable gaps.

## Small controls

The lower estimate applies already at $`q=1`$. With just one state,
unboundedness forces linear growth on some extensions. Just before first
reaching distance two, the leader leaves a bit while the trailer stays.
Supply that same leader bit repeatedly. Thus $`f(1)=+\infty`$ with the
empty-infimum convention.

For a smaller finite upper bound on the state **requirement** there is a
six-state example with excess one. Use rows of $n$ little-endian binary
digits coded by a tag one followed by the bit, then a single zero marker.
Count through $`2^n`$ copies and increase $n$ by one, starting at zero.
Use states `A` and `B` for tag and bit with carry, `C` and `D` for
tag and bit without carry, and `Z2` and `Z1` for two or one leader-only
zeros still due. Start in `Z1` and on two left markers move both and
stay in `Z1`. On any other unspecified pair repeat the configuration
for rejection. Use no accepting states.

- `Z2` and `Z1` require a zero leader bit and advance only the leader,
  going to `Z1` and `A` respectively.
- `A` requires new bit one, moving to `B` on old tag one and to `Z2`
  on old marker zero. `B` requires complementary data bits, moving to
  `A` on old bit one and `C` on old bit zero.
- `C` requires equal bits, going to `D` on tag one and `A` on marker
  zero. `D` requires equal bits and returns to `C`. All four lettered
  comparison states advance both heads once on success.

At overflow the old marker is paired with the new digit tag and the two
leader-only zeros are its bit and the new marker. Hence every expansion
follows a full verified count, including on truncated inputs.
The length through width $n$ is $`\sum_{j=0}^n(2j+1)2^j`$ and its
gap is $2n+1$. As in the main construction, consecutive such lengths
squeeze the limiting ratio to two. Thus $`f(q)\le1`$ for $`q\ge6`$ with
the stated repeated-configuration rule. This argument does not classify
the smallest intermediate state counts.

## Checks

Run from the repository root.

```sh
ticket=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-syntax-control
python3 -B "$ticket/counter.py"
node graph/github_math.cjs "$ticket"/*.md
(cd lean && ~/.elan/bin/lake env lean "../$ticket/Digit.lean")
(cd lean && ~/.elan/bin/lake env lean "../$ticket/Bands.lean")
```

[The executable](counter.py) constructs original bit instructions,
tests all digit pairs in both modes through width eight starting at two,
and checks short complete and malformed strings and changes to growth
prefixes. Counts are in the [upper estimate](upper.md#finite-checks).
The six-state variant is a separate hand construction.

| File under pinned Lean 4.19.0 | Scope | Report from `#print axioms` |
| --- | --- | --- |
| [Digit.lean](Digit.lean) | `suffix_correct` and `digit_correct` verify the paired block rules against natural-number values on equal-length input lists, with positive length for a whole digit | `propext`, `Classical.choice`, `Quot.sound` |
| [Bands.lean](Bands.lean) | `upper` and `different` verify the interval and the jump past it | `propext`, `Quot.sound` |
| [Bands.lean](Bands.lean) | `revisions` bounds how many separated failures can be covered by a given finite list of heights | `propext`, `Classical.choice`, `Quot.sound` |

Neither file checks equivalence to the Python source. The graph
normalization, the variable-length count, existence of the covering
heights, full row induction and reductions remain paper arguments.
Independent review should first test the conditional distribution of the
hidden slots, the last-tie choice at a finite target and the treatment
of partial growth before verifying the conclusions about caps.

## Prior work and limits of the search

The two internal dependencies are the earlier [fixed-control proof](../logic-syntax-rate/rate.md)
and [row comparison](../logic-syntax/comparison.md). Their source paths
and revisions are pinned in [lower.md](lower.md) and [caps.md](caps.md).
The present return treats their statements as candidates and makes no
claim about their separate reviews.

- Ibarra and Tran, [On synchronized multi-tape and multi-head automata](https://doi.org/10.1016/j.tcs.2012.04.006),
  [author text](https://www.researchgate.net/publication/267077351_On_synchronized_multi-tape_and_multi-head_automata),
  section 7.1, Theorems 14 and 16, separate existence of a constant
  from testing a supplied constant. The estimates here track a growing
  bound in the binary alphabet and charge control states.
- Steinberg, [A Theory of Transformation Monoids](https://arxiv.org/pdf/1004.2982v1#page=15),
  Theorem 3.7 and Proposition 3.11(1), gives the minimum-image
  permutation mechanism. Kari, Ryzhikov and Varonka,
  [Words of Minimum Rank in Deterministic Finite Automata](https://doi.org/10.1007/978-3-030-24886-4_5),
  introduction and Theorems 1 and 2, study word lengths and special
  automata. Our elementary pair-merger argument is on at most $`2^{4q}`$
  subset states.
- Kiefer and Ryzhikov, [STACS 2025, page 6](https://drops.dagstuhl.de/storage/00lipics/lipics-vol327-stacs2025/LIPIcs.STACS.2025.61/LIPIcs.STACS.2025.61.pdf#page=6),
  require ordinary products to stay zero-one, corresponding to
  unambiguous paths. The projected graph here forgets leader bits.
  For example a simultaneous advance ignoring both bits for two steps
  allows the first new leader bit to vary with the same trailer labels
  and identical endpoint bits. Thus even a deterministic source can
  have two paths between the same endpoints on the projected word.
  A short program describing a product would also require a bound on
  its expanded length for the sampling estimate.

Program, academic and semantic searches covered head synchronization,
lag, minimum-rank words, mortal words and Boolean relations. The local
indices used arXiv 316 updated through 2026-12-25, S2AG CS v2 dated
2026-11-10 and the July 2026 Crossref to arXiv links. Some local
vectors were stale. Citation and reference queries used both Steinberg
identifiers, the synchronization and rank-word publication identifiers,
and the STACS DOI found among later papers. The S2AG slice returned
one later work for the synchronization seed and five for the rank-word
seed, with no outbound references for either. Coverage of older sources,
alternate editions and corrections is incomplete. The inspected
results do not settle priority for this quantitative question.
