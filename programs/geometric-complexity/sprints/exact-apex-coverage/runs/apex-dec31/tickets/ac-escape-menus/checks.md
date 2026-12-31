# Evidence boundaries and replay

The initial adverse test was recorded before reading the supplied argument. It asked if a common exposed face of many pyramids could lose every allowed direction at once, despite cancellation among the individual directions. The example uses triangularly overlapping coordinate sets and Vandermonde weights. The selection of an exposed face depends on the listed subspaces. The graph itself is fixed first.

| Result | Revision | Scope |
|---|---|---|
| [One supplied hull](menus.md) | `1d2737df4eeb501afcb78c0a02b91c9883586931` | Whole wire, either of two children, or contact inside the given gate. The children have no common nonpoint summand. |
| [Combinatorial proof](Menus.lean) | `8a3deba0cc0064038a5211fa33b6cfd2798586e1` | Projected row formula to simultaneous avoidance, plus a conditional count of entries. |
| [Alternative hulls](redesign.md) | `a4e4bc78f54f45dfc9579d2cecb1d1bd53bbebda` | Two distinct tests. Keep a comparison's tie set near a full wall, or keep the covered patches and open gaps of a partial wall. |
| [Common face](Contacts.lean) | Included in the handback | Attainment in both directions, equality of exposed faces, persistence on the intervening segment and intersection with a child. |

The [endpoint estimate](../ac-subtract/endpoints.md) at `21151cba05f95f008499c20face36bd64f084dd7` motivates the question. The estimate assumes the existence of affordable entries serving dense contacts. This counterexample challenges one way of obtaining them from actual wires. There is no independent review of that estimate here. The [supervisor's application](../../reports/caps.md) at `11fa69ab0458436259158c623309e465b5cb05c0` transfers the first simultaneous-face argument to a presentation of a supplied graph. Its additional claims are separate from these proofs.

## Formal scope

Run from the repository root in the checkout with the sibling Mathlib installation. The check used the pinned Lean 4.19.0 toolchain and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
d=programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/tickets/ac-escape-menus
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Menus Contacts
  do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean" || exit 1
  done
)
node graph/github_math.cjs "$d/menus.md" "$d/redesign.md" "$d/checks.md"
node --test graph/test_markdown_math.cjs
```

All thirteen `#print axioms` reports used `propext`, `Classical.choice` and `Quot.sound`. The check uses no numerical sampling.

* In `Menus.lean`, `all_masks_singular` replaces the selected rows by their differences using determinant linearity. `not_shattered` uses the Vandermonde determinant. `weighted_count` and `conditional_count` apply Mathlib's finite shattering bound and verify the numerical estimate. `one_space` handles each conditioning, and `simultaneous` bounds the union and excludes the all-zero mask.
* `defect_of_kernel` and `avoid` combine these results from a column dependence of projected rows for every bad mask. The hypotheses give an injective split into the remaining bits and $`16r`$ selected bits for each space and the product cardinality of the full mask set. Each space may choose its own split. The row offsets may be arbitrary real functions of the remaining bits. `count_entries` deduces $`2^r\le H`$ once every sector is served and each entry serves at most one sector.
* In `Contacts.lean`, `exchange` starts with two maximizing points of one set. The differences of their values at the two prices equal a common coefficient times two positive numbers, supplied by the projection and the signs of the two gaps. For the case without a gap direction set the coefficient to zero and use unit factors. `common` uses the constancy of either price on the other's exposed face, supplied by genericity. `between` treats any strict convex combination of prices and `child` identifies the child face at an attained tie.

The physical graph constructions, the independent tail axes in the quotient, the projection of their actual columns, normal cones, generic perturbations, the incidence of edges with real subpolytopes, directional derivatives and costs remain mathematical arguments outside Lean. These are author checks. They give no independent verdict on the complete counterexample.

## Comparisons and priority

* The set-family estimate is classical. See Sauer, [On the density of families of sets](https://doi.org/10.1016/0097-3165%2872%2990019-2), 1972, pages 145–147, and the [pinned Mathlib proof](https://github.com/leanprover-community/mathlib4/blob/c44e0c8ee63ca166450922a373c7409c5d26b00b/Mathlib/Combinatorics/SetFamily/Shatter.lean#L109-L197). The first proof also gives the short induction. There is no priority claim for the shattering or determinant inequalities.
* The avoidance principle is related to Guruswami and Kopparty, [Explicit Subspace Designs](https://doi.org/10.1007/s00493-014-3169-1), 2016, [author version, introduction and Section 1.1](https://www.math.utoronto.ca/swastik/subspace-designs.pdf). They discuss families of subspaces with few nontrivial intersections and the moment curve over finite fields. Here the spaces are realized as directions of exposed parallelotopes of one real wire polytope. The proof needs the bound for arbitrary real offsets after taking a quotient. It invokes no finite-field construction.
* Mohamed, [The price of subtraction for the assignment problem](https://doi.org/10.5281/zenodo.25543329), Theorem 7.6 and Corollary 7.7 on pages 12–13 and the discussion on page 14, counts edge directions of an added polytope under a circuit hypothesis for a Birkhoff sum. The issue here is what happens after splitting into arbitrary inscribed pieces and allowing directions in a union of subspaces. The indexed preprint was used for comparison only.
* The [one-wall proof](menus.md) takes the shared cube-pyramid test from the assigned endpoint note as its starting comparison. The [fold](../ac-escape/chambers.md#why-earlier-maxima-stay-silent) from `d0f517154fe37b6bfc9234ad774eb2a1b815800c` is reused only for the first restricted redesign test. Passing from supplied to arbitrary hulls required specifying which observations survive.

The search included the published sprint index, semantic public search on Minkowski sums and edge directions, the local academic graph and the primary texts indicated above. Snapshots were the CS subset of S2AG dated 10 November 2026, arXiv through 29 December 2026 and the July 2026 Crossref-to-arXiv index. Citation checks on the two journal identifiers sampled incoming records. The CS subset returned no outgoing matches for either, and no matching corpus identifier for the Zenodo version. The live Zenodo record and the original Sauer scan were unavailable in the external lookup. The former was read in the indexed PDF and the latter inequality checked directly and in Mathlib. Later versions, alternate terminology and citation coverage remain incomplete. Priority is open.

## Decision

The supplier test fails even at $`\exp(o(\sqrt{k}))`$ budgets for each fixed positive fractional dimension deficit. The missing operation for unrestricted coverage is a way to choose affordable paid hulls while permitting extra contacts and changes to comparison ties. A clean test of a successor proposal is whether it can discard all the variation in these controls while retaining the required incidences across many different labels. Nothing here excludes polynomial cost for $`L(k)`$.
