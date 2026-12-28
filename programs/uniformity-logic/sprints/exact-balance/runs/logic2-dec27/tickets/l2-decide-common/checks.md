# Evidence and scope

DECIDE · [Common errors](positions.md) · [CLOCK transfer](clock.md) · [Loader](loader.md) · [Syntax count](width.md) · [Behavior count](behavior.md) · [Controls](controls.py)

## Status of the decision claim

* The supervisor proposed the simultaneous packing in (6). It works at both sides of $`2\gamma+\sigma=1`$ and on the boundary. The crucial distance in (2) subtracts cells **before** counting distinct positions. It is exact for the interval guarantee. It suffices for the disjunction construction, and comparing adjacent supports supplies the slightly weaker version used for the converse on exact disjunctions. This gives the order in (1) for the specified observations, with a strict exponent gain over [separate budgets](https://github.com/amcnamara/research-complexity/blob/df9a3a629d0599c210267f694bbf71a2f27dc686/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-collections/attain.md). The cell bound (3) has a stronger known antecedent below.
* Under [the simultaneous shell hypothesis](https://github.com/amcnamara/research-complexity/blob/fe49b77c93c24cb32c90f7ce7ee544ca8d4f69b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-shell/forward.md#objects-and-quantifiers), (19) suffices to attain that exponent for every short source satisfying (20) and its cap. This uses the [previous count comparison](https://github.com/amcnamara/research-complexity/blob/e3d8d2959628d43d981375fce23feaca89a7e561/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-batch/walk.md#a-count-bound-under-dependence) and [sequential histories](https://github.com/amcnamara/research-complexity/blob/e3d8d2959628d43d981375fce23feaca89a7e561/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-batch/table.md#the-event-at-one-length). The fixed multiplier may depend on the unknown error coefficient at $`2\gamma+\sigma\le1`$. The procedure uses a smaller deadline exponent, a common onset and no per-source advice.
* Equations (9), (15) and (25) give different costs for storing bits, counting syntax and distinguishing observations. The strict condition (17) is necessary for lossless delivery of all source and index pairs with $`o(\log K)`$ ordinary tapes at literal width $K$ and any number of always-blank auxiliary tapes. A sufficiently large fixed number of ordinary tapes suffices below the threshold. The necessity for this interface does not impose lossless delivery on a pooling algorithm.
* The [decision obligation](../../../../../../OBLIGATIONS.md) stays open. None of these arguments establishes the simultaneous hypothesis, transfers the finite adverse supports to actual short sources, treats arbitrary monotone rows with only exact replies, or assigns a cost to unrestricted decision of the balanced spectrum. In particular the [arithmetic controls](clock.md#deterministic-cost-and-controls) admit direct decisions. All new claims await independent review.

## Prior results and the flat converse

The [Ngo and Rudra course notes, Error-correcting group testing matrices, Proposition 1.14, equation (9), pages 6–7](https://studylib.net/doc/10555109/cse-709--compressed-sensing-and-group-testing.-part-i) give a stronger **cell** inequality. I checked the December 19, 2011 text via this mirror. The original Buffalo PDF link was unavailable. Flatten the positions, retaining all $`V=mW`$ tests. Each required witness at a distinct position gives a distinct cell. With their competitor count $`d-1\ge1`$ and required multiplicity $`t=2E+1`$, the result gives

```math
 V\ \ge\ \min\!\left\{d t+\frac{d(d-1)}2+t-1,\ tN\right\}.
```

For clarity, with one competitor count the ordered separations of distinct columns. At least $`tN(N-1)`$ separations are needed. One cell contributes at most $`\lfloor N^2/4\rfloor`$, yielding at least $`\min(3t,tN)`$ cells. With $`h\ge2`$ competitors either every column has at least $t$ private cells, or one column has weight at least $`h+t`$, since otherwise $h$ competitors could leave fewer than $t$ cells. Delete that column and its incident cells. Adding the deleted column to any $`h-1`$ competitors gives the inherited multiplicity guarantee. Induction gives the displayed bound. Under the room condition in (3) and $`d\ge2`$ the second entry exceeds $V$, giving (3) immediately. For $`d=1`$ use the single-column requirement. Thus (3) is a consequence of earlier work. The [direct proof](positions.md#two-necessary-charges-together) and formal verification offer an alternative derivation. A converse for flattened cells alone cannot establish that the required separating cells can be packed at **different** lengths for a given label.

## Other source comparisons

* [Macula, 1997, abstract](https://www.sciencedirect.com/science/article/pii/S0166218X97800029) uses multiple separating rows for a designated column. I used the indexed abstract and checked the [DOI](https://doi.org/10.1016/S0166-218X(97)80002-9). Our parameter $`2E+1`$ follows by splitting two possible sets of erroneous positions. We do not import an error convention from the abstract.
* [Aldridge, Johnson and Scarlett, Theorem 1.5](https://arxiv.org/pdf/1902.06002v4#page=24) state the classical noiseless Bassalygo bound, whose minimum includes the number of columns. Here the ratio $`V/t=o(N)`$ supplies the required room even when $`V\gt N`$. [Barg and Mazumdar, II.B, Proposition 2 and the following construction](https://arxiv.org/pdf/1510.02873v2#page=5) describe the Kautz–Singleton expansion and the use of a pair overlap bound. We use that part, with complete repeated sweeps and a division into $m$ simultaneous cells per length.
* [Shannon, section 1, page 3](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf#page=3) gives the recurrence and capacity principle for letters of unequal duration. The extra requirement for the CLOCK loader is to retrieve the string by legal transitions at the same leading rate. Equal area in (10) enforces agreement using the left boundary. [Atmaca and Oruc, introduction](https://arxiv.org/pdf/1705.01800v1#page=1) describe the classical row and column permutation problem for binary matrices. In (27) the cost is variable and the unobserved columns can first be reduced using the semantics of the one-sided tapes.

**Search limits.** Searched the program and academic indexes, historical results and external sources under error-correcting disjunct matrices, cover-free and superimposed codes, local and grouped errors, unequal letter costs, enumeration of Turing machines and permutations of arrays. Some semantic shards had stale vectors and used lexical matches. The [offline graph](../../../../../../../../graph/knowledge/README.md#coverage-and-attribution) had S2AG CS v2 dated November 10, 2026, citing years from 2020, arXiv 316 through December 25, 2026, and Crossref-to-arXiv links from July 2026. Checked incoming and outgoing records for Macula, Barg–Mazumdar by [preprint](https://arxiv.org/abs/1510.02873) and [DOI](https://doi.org/10.1109/TIT.2017.2746564), and the unequal-cost prefix code [preprint](https://arxiv.org/abs/cs/0205049) and [DOI](https://doi.org/10.1137/S0097539794268388). The S2AG lookups showed 9, 14 and 1 citing records respectively, sampled for leads, and no outgoing references. The [Shannon DOI](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x) and the Atmaca–Oruc preprint had no resolved S2AG identifier here. Coverage of alternate editions, corrections and forward citations is incomplete. Priority remains open.

## Formal and numerical coverage

All 23 declarations passed at trust zero with warnings as errors, Lean 4.19.0 and Mathlib revision `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The `#print axioms` output uses only `propext`, `Classical.choice` and `Quot.sound`. The following list records the coverage.

* [Distance.lean](Distance.lean) checks the split and readout, disjoint counting, the increment and sum in (3), packing, weight and inverse coordinate arithmetic. The last two declarations omit choice.
* [Reports.lean](Reports.lean) checks recovery of coordinates, the single charge for a common error and the strict majorities in (23) given the collision and forcing bounds. `inverse` uses only `propext`.
* [Motion.lean](Motion.lean) checks the head update, equality from domination and area, legality of the honest guess and the other heads, reset, dispatch and the exponential lower recurrence. `honest` and `reset` omit choice.
* [Orbits.lean](Orbits.lean) checks the separate permutation injections, their counting consequence for one length given invariance and distinct rows and columns, and a simultaneous symmetry. `separateRows` and `separateTapes` use only `Quot.sound`, and `matched` omits choice. The other declarations in all four files use all three axioms.

The high-level model equivalences, the use of [prior prime and polynomial lemmas](https://github.com/amcnamara/research-complexity/blob/e3d8d2959628d43d981375fce23feaca89a7e561/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-batch/Pools.lean), syntax counts, semantic reduction of repeated tapes, asymptotics, literal construction and time analysis remain hand arguments. The finite controls use only small sets, arithmetic, and motion or field data. They implement no CLOCK acceptance search.

**Replayed controls.**

* For two labels and $`(m,W,E)=(2,3,1)`$, permute positions away and enumerate all multisets of three pairs of monotone Boolean functions, including constants. Among 16,872 layouts with caps, eight admit interval recovery and 52 more allow exact recovery only. Explicitly filling the free replies and overwriting one position gives the same interval test as (2). One diagonal incidence pattern resists the common budget and fails under separate budgets.
* Five affine evaluation layouts over fields of orders five and seven passed 131,244 two-rival tests including partial groups, repeated sweeps and tails. Three specified rivals violated separation at each of 173 labels. Fifteen scale tests used actual primes from 97 through 16,411. For $`\gamma=1/4`$ and $`\sigma=1/8,1/2`$ the chosen multiplier gave $`w\ge4E`$ at each tested size. With $`\sigma=5/8`$ and only the packing multiplier, this failed at **all five** early sizes despite completed sweeps. With the same multiplier at $`n=112`$ the worst endpoint of Bertrand's interval already suffices. The eventual qualifier in (22) matters.
* Matched exhaustive counts against a recurrence and checked all 45,105 ordered pairs of ternary words through length seven with equal length, cost and area. The selected head rejected every wrong proposal and the buffered head always returned. Dropping area allowed a wrong proposal. The selector check used widths one through six. Direct parsing found 1,131 relaxed listings through 16 bits, matching the count from the field formula. The rational brackets check the three roots and the small-header estimate of (15).
* Of 17,112 ternary arrays with distinct rows and columns of dimensions two or three, the 599 permutation classes included 103 with nontrivial stabilizers. The residue control in (25) passed for all payloads at $`(W,P,E)=(64,7,4),(128,11,5)`$, charging all changes to the tested bit. The deadline checks on 16,384 exponent and length pairs included 29 exact powers. The arithmetic square control agreed on 196,608 inputs.

## Replay

From the checkout root with the shared built Mathlib available, run

```sh
set -eo pipefail
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-common
python3 -B "$here/controls.py"
(
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  "$HOME/.elan/bin/lean" --version
  for file in Distance Motion Reports Orbits; do
    "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 "../$here/$file.lean"
  done
)
node graph/github_math.cjs "$here"/*.md
node --test graph/test_markdown_math.cjs
```

**Next test.** Seek independent checks of the common-position projection, the legal use of auxiliary heads during dispatch, and the counting argument at equality in (25). A separate follow-up could ask whether logarithmically many ordinary tapes at width $K$ improve the leading rate $\nu$. In (27) their row fields begin to compete with the factorial at precisely this scale. A positive example must expose its payload by legal transitions and pay for all variable read and write fields. This question leaves open procedures that use semantic shortcuts.
