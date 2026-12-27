# Independent verification record

These checks were designed from the question before reading the source proof. The [derivation](independent.md) gives the hypotheses and cost model. All replacement tests change two positions **simultaneously** with outputs evaluated on the old word.

## Formal coverage

| File | What the kernel checks |
| --- | --- |
| [Edges.lean](Edges.lean) | `SixEdge.safe` preserves the guard on an arbitrary two-bit square under the two singleton conditions and the edge conditions. It assumes increasing guard and answer and the given answer identities. `oneLink`, `spare` and `fan` discharge the local conditions for the three kinds of rules, including both edges at a tip with fixed center rules. |
| [Graph.lean](Graph.lean) | `SixGraph.classify` gives a separate proof of the assignment step by Hall's theorem. Edge indices have distinct two-element sets of endpoints. If no injective choice exists, a subfamily of $k$ edges on $n$ vertices satisfies $`n\lt k\le5`$ and $`k\le\binom n2`$. This forces $`n=4,k=5`$, so the subfamily is the entire graph and exactly one pair is missing. |
| [Four.lean](Four.lean) | `SixLift.thresholds` and `layers` check the shared threshold formulas, the new pivot predicate and the answer identity. `common` proves the replicated agreement bit passes every live pair test. `read` proves extraction using the guard and substitution definitions for an arbitrary monotone vector on the four-bit cube at fixed original input. |

The physical DAG constructions, the substitution of cofactor circuits into these lemmas, the monotonicity of the original answer as a premise, and the numerical size and minimum arguments are outside this formalization. In particular the kernel does not infer a DAG price from a Boolean expression.

The Lean 4.19.0 runs used trust zero, warnings as errors and `#print axioms`. In `Edges.lean`, `oneLink` and `spare` are axiom-free. The other displayed edge lemmas and both graph lemmas use only `propext`, `Classical.choice` and `Quot.sound`. In `Four.lean` the printed statements use `propext`, with `Quot.sound` also used for `read`. The graph proof imports the [finite Hall theorem](https://github.com/leanprover-community/mathlib4/blob/c44e0c8ee63ca166450922a373c7409c5d26b00b/Mathlib/Combinatorics/Hall/Finite.lean#L249) from Mathlib. The written argument by removing leaves and cycling around the remaining components is independent of that import.

## Adverse finite tests

[tests.py](tests.py) uses bit sets for supports, truth tables and groups of guard choices. No random sampling is used.

* Starting with one edge, attach one new vertex by an edge or add a previously missing edge. Every connected component has a labeling obtained this way by starting with a spanning tree. The numbers of distinct labeled edge sets retained at sizes one through five are $`1,2,7,33,197`$. These are growth counts with label choices fixed by the procedure. All but five accept an injective assignment by direct enumeration. The five exceptions are four-vertex graphs with one missing edge.
* Enumerate the 168 increasing truth tables on four bits. The 7,581 ordered cofactor pairs $`A\le D`$ together with all increasing guards give 571,684 triples whose answer is increasing, including 28,224 with no pivots. Test the five-edge construction on every pivot. Of 9,372,400 simultaneous tests, 2,330,498 change the word. None change the guard. The outputs are increasing on the entire cube. The one-edge rule also passes with either value of the opposite output allowed by its singleton conditions.
* The lift is checked on 96 combinations of local cofactor values, guard and four-bit word. The replicated output passes all 120 live pair tests.
* The four singleton restrictions have twelve off-diagonal entries. All 4,096 tables are tested. Exactly 256 tables admit a low original guard at an original pivot. Exactly 729 admit a high one. They are disjoint. Necessity follows from the two implications in the [extraction](independent.md#recovering-the-old-answer-on-the-old-pivots). To check sufficiency at fixed data, set singleton diagonal entries to zero. For a low guard, put all outputs high starting at weight two. For a high guard, take the union of the included singleton rows. The checker verifies monotonicity and evaluates every live pair in both cases. This finite check supplies no global vector across different data words.
* Replacing separate coordinates can miss a failure. With low guard at a singleton, setting either of two absent bits high individually keeps the weight below three, while setting both high changes the guard. Dropping positivity would allow the vector of bitwise complements to leave every input unchanged for either guard value. That vector decreases between a singleton and a doubleton.

## Replay

Run from the repository root with Python 3.12 or newer and the pinned Lean toolchain.

```sh
set -eo pipefail
d=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-check-six
for f in Edges.lean Four.lean; do
  (cd lean && "$HOME/.elan/bin/lean" -t0 -DwarningAsError=true "../$d/$f")
done
python3 -B -Werror "$d/tests.py"
```

The separate graph check uses the built sibling math checkout. Run from the same root.

```sh
set -eo pipefail
d=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-check-six
base=$PWD
export PATH="$HOME/.elan/bin:$PATH"
cd ../math
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean -t0 -DwarningAsError=true -j 2 --root="$base/$d" "$base/$d/Graph.lean"
```
