# Adverse instances, replay and attribution

These checks concern the [candidate under symmetry](result.md). They use fixed diagrams and finite permutations. They do not implement a decision procedure for logical input.

## When a cycle has no private edge

In [diagrams.py](diagrams.py), a word denotes its consecutive directed pairs. Give $`a,d`$ one colour and $`b,e`$ a second colour, with the former lower. Use a fresh colour for each other vertex. On the thirteen letters $a$ through $m$ take

| Relation | Components before exchange |
|---|---|
| $`S_1`$ | `abca` and `defghijklm` |
| $`S_2`$ | `abgidefhjcklm` |
| $`S_3`$ | `bcahfdjekgilm` |

The first cycle has $ab$ in the second relation and $`bc,ca`$ in the third. Only $`ab,de`$ can exchange partners, sharing the same directed bundle of the first two relations. After moving the whole bundle to $`ae,db`$, the first relation spans and the second has cycle `bgid`. Both choices fail. Thus local feasibility, including all count and balance tests, can give zero globally valid choices for this profile assignment. This is a test of the assignment, with no assertion about all possible profiles for a sentence.

Now replace the second relation by the reverse of the first. Initially the cycles are `abc` and `acb`. The same partner exchange makes all three span. Exactly one choice survives. In both tests an exact-one witness on the four affected vertices is carried in both directions. An additional ordinary fact can vary at silent entries. It moves together with the rest of each pair diagram.

**Why the colour test includes outgoing witnesses.** On the original instance put an additional witness at $`b\to d`$ and $`e\to c`$. Both are inactive pairs. With only active neighbours separated, the column exchange would take the two outgoing counts at $`b,e`$ from $`(1,1)`$ to $`(0,2)`$. The required test rejects this colouring already at $b$, where the active $a$ and the witness $d$ compete for the same colour.

**Parity.** Take the two triangles `abca` and `defd` and an isolated root $z$ in each of three relations, reversing the second. The exchange merges the triangles in all three. For each subset of $t$ relations marking all six nonroot vertices, the two weights sum to zero for odd $t$ and two for even $t$. The test includes $`t=2`$, where dropping every repeated marked class would give the wrong contribution.

**One common table.** A four-vertex probe uses equality of the first two successors, reversal of the second by the third and an exact-one ordinary relation. Moving only the first successor changes truth. Moving all three together conceals that change. The test also compares the local swap formula with actual adjacent swaps at all positions through size nine, covering 1,740 ordered pairs including diagonals.

## Arithmetic with three simultaneous constraints

[permutations_test.py](permutations_test.py) compares direct enumeration with the [signed calculation](exact.md) on a prescribed family. For width $m$, let one free matching take $`a_i`$ to $`b_{\pi(i)}`$ for indices starting at zero. The three return permutations taking high indices back to low ones are

```math
\rho_1=1,\qquad \rho_2=(0\,1\,2),\qquad \rho_3=(0\,1\,m-1).
```

Cut each return from high index zero and read the entire second traversal backwards. Each traversal spans precisely when $`\rho_j\circ\pi`$ is one cycle. In the defect case replace the third return by $`(0\,1)`$. The first and third tests then ask permutations of opposite signs to be cycles of the same length, which is impossible.

One can realize these fixed returns without identifying different colours or introducing extra free matchings. For each index $i$ add six private vertices $`c_{i,r},d_{i,r}`$ with $r$ modulo three, all of distinct fresh colours. Before the cut and reversal, route the return in relation $j$ from $`b_i`$ through

```math
c_{i,j},c_{i,j+1},c_{i,j+2},d_{i,j+2},d_{i,j+1},d_{i,j}
```

to $`a_{\rho_j(i)}`$. Remove the first edge of this route for $`i=0`$. Each private vertex sees at most one neighbour of either repeated colour. Each fixed edge class contains a singleton colour at one end and has only one matching. Contraction for the arithmetic comparison preserves the number of cycles. The two sides of the cut have their corresponding bit forced off by the path endpoints.

Propagate the high bits through the fixed returns. Balance all three bits jointly at the free matching. For surviving multiplicities compute the sign by inversions of the induced permutations on marked low indices, and multiply by the factorials. For each fixed assignment of the labels the resulting totals agree with direct enumeration of the $`m!`$ choices.

| Width | Regular | Defect |
|---|---:|---:|
| 3 | 1 | 0 |
| 4 | 2 | 0 |
| 5 | 8 | 0 |
| 6 | 40 | 0 |

At width six in the regular case there are 9,088 balanced bit assignments. Of these 4,716 cancel by an odd repeated class and 1,844 surviving assignments have a repeated nonempty even set of marks. This distinguishes the two parity cases well beyond a single partner exchange.

## Replay and limits

From the repository root run

```sh
u=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27
t=$u/tickets/logic-symmetry-many
python3 -B "$t/diagrams.py"
python3 -B "$t/permutations_test.py"
(cd lean && "$HOME/.elan/bin/lean" -t0 -DwarningAsError=true "../$t/Rectangle.lean" &&
  "$HOME/.elan/bin/lean" -t0 -DwarningAsError=true "../$u/tickets/logic-symmetry-next/Swap.lean")
node graph/github_math.cjs "$t"/*.md
```

[Rectangle.lean](Rectangle.lean) uses Lean 4.19.0 and Std. Theorems `quiet`, `row_counts` and `allowed` report no axioms. Theorems `support` and `column_counts` report propositional extensionality. Thresholds use injections of finite index sets. A column test must be supported on the old matching with a common value there. This hypothesis fits successor and witness bits by the complete diagram and silence proof. Arbitrary ordinary facts need not have this property. The earlier [Adjacent.substitution](https://github.com/amcnamara/research-complexity/blob/6aa4f69c10aae28283de9f2ed77721915c438a35/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-next/Swap.lean) also reports propositional extensionality.

The finite checks and Lean lemmas do not formalize the normalization, effective cardinality theorem, whole simultaneous construction, summation or global decision. Independent review should first try to break the [completion lemma](profiles.md#independent-replacement-in-every-class) with a false threshold in a reversed argument and a binary predicate used in both evaluations. It should also check the joint profile projection and the coverage of the original successors in the [extra-order translation](global.md).

## Prior work and status

* [Bednarczyk, Kojelis and Szymański, Observation 4.2](https://arxiv.org/pdf/2610.20937v1#page=9) use adjacent exchanges for invariance with order and successor. We use the earlier local substitution for successor atoms under counting.
* [Charatonik, Guskov, Pratt-Hartmann and Witkowski, LPAR 2018, Lemma 9 and Section 2.6](https://easychair.org/publications/paper/f6fB/download#page=11) use cycle repair in forests. They explicitly identify the split-cycle obstruction for three predicates [on page 13 of the PDF](https://easychair.org/publications/paper/f6fB/download#page=13). The [pinned two-successor control](https://github.com/amcnamara/research-complexity/blob/997cee91b988fc3a8ee34446caa61be7bdcaa3cb/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-spectra/paths.md) supplies the starting witness selection and colouring. No claim for arbitrary branching forests is made here.
* [Kopczyński and Tan, Corollary 9.1 and Section 6](https://arxiv.org/pdf/1304.0829v4#page=29) supply joint unary cardinalities for ordinary two-variable counting logic ([journal version](https://doi.org/10.1137/130943625)). This applies before connectedness is required. Their one-coordinate spectrum statement by itself would be insufficient.
* [Michaliszyn and Witkowski, Theorem 13](https://arxiv.org/pdf/2610.09758v1#page=14) bound total losses of directed adjacencies relative to a reference path. There is no such constraint here.
* [Jeż, Michaliszyn and Witkowski, Theorem 1](https://arxiv.org/pdf/2610.19943v1#page=2) in the October 2026 preprint treat **ordinary** two-variable logic with an input-dependent list of successors. Their [discussion on pages 3–5](https://arxiv.org/pdf/2610.19943v1#page=3) notes the difficulty of retaining prescribed witness multiplicities. Their [Section 4, Lemma 3 and equation (2)](https://arxiv.org/pdf/2610.19943v1#page=10) supply the simultaneous signs and factorials. Those ideas are imported. Only the global conclusion invokes their termination theorem. Its space bound concerns the translated length.

The proposed contribution is free simultaneous matching with counting, using complete diagrams on disjoint rectangles, with an effective restriction on profile counts. This lets the existing cancellation work at exact size and gives a separate same-size translation by reading a regular language on one extra successor. This is a candidate, with no independent verdict yet. The conclusion concerns the specified two-name language. A general inspector need not admit this profile description.

**Search scope.** We compared shared proof records, historical and public search results on two-variable counting, finite spectra, independent successors and simultaneous cycle cancellation, and the primary versions linked above. Historical semantic vectors were stale. The academic index used arXiv snapshot 316 with supplements through December 25, 2026, S2AG CS v2 of November 10, 2026 with citing years from 2020, and July 2026 Crossref-to-arXiv data. The local citation graph gave 31 references and no incoming matches for the Jeż, Michaliszyn and Witkowski preprint. The Kopczyński and Tan preprint and journal identifiers point to the same record with six citing matches. The [forest paper](https://doi.org/10.29007/24fm) has four. Older outgoing lists and coverage of recent preprints are incomplete. No later journal version of the many-successor theorem was used. Priority remains open.

A distinct question after review is whether a stronger description of the final sizes, such as effective ultimate periodicity for three successors, survives cancellation. The regular language on the extra order only checks local counts. A proof would have to control the support of the signed sum after enforcing all paths.
