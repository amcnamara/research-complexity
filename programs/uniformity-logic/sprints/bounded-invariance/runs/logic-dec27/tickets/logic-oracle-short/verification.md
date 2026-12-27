# Checks, scope and replay

The starting revision was `fbc9567621a0235acbf5a324fdf031fac45f57eb`. From the repository root, with the Lean 4.19.0 toolchain selected by `lean/lean-toolchain`, run

```sh
set -eo pipefail
d=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-short
(
  cd lean
  "$HOME/.elan/bin/lean" -DwarningAsError=true "../$d/Splice.lean"
  "$HOME/.elan/bin/lean" -DwarningAsError=true "../$d/Stability.lean"
)
python3 -B "$d/checks.py"
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

## Machine-checked statements

Both Lean files import only `Std.Tactic`. The reported dependencies of the final theorems are `propext`, `Classical.choice` and `Quot.sound`. Both files pass with warnings treated as errors.

* [Splice.lean](Splice.lean) proves `Short.splice` by the [avoidance proof](avoid.md). The theorem uses the subcube count for the family of tuples and a recursive description of path languages obtained by splitting at a middle state. It derives a signed accepting path with a coloring using fewer than $k$ colors. The first [cyclic pairing proof](splice.md) is a separate hand deduction.
* [Stability.lean](Stability.lean) proves `ShortStability.stable` for arbitrary finite lists of questions evaluated on histories, with an arbitrary observation function. It uses local positive certificates, enough candidates avoiding the observations at a fixed history, and a per-question counting bound for negative answers. The conclusion gives one legal background and one target with equal histories and equal observations under their **actual** histories.

The following is the interpretation of the second theorem. It spells out the hypotheses that still need arguments outside Lean.

1. A question takes the list of earlier summary bits, newest first, and the current block graph. It evaluates the source with those bits as constants. On a list of the wrong size, truncate or supply default bits for missing entries. Use the same convention for a fixed-history deterministic experiment with the direct oracle probes. A legal graph has a $`(k-1)`$-coloring. A target contains a transversal clique.
2. A condition $P$ of cost at most $n$ specifies graphs extending an assignment to at most $n$ literals with at least one legal extension. The all-graphs condition costs zero. `payable` holds because a working path on a legal extension fixes at most $T$ block literals, even for an arbitrarily supplied history. A short unrestricted question is constant once that history is supplied. `lockAll` constructs a final condition and the recorded branch of the history computation.
3. For `pool` use the positive edges of that condition as the background. The observation can be the entire vector of deterministic capped transcripts. For any supplied history run these trials and omit all vertices of their direct probes and of the condition's assignment, as in [the construction](short.md#add-direct-probes-then-change-an-entire-graph). Every remaining tuple gives a target extending $P$ with the same fixed-history observation. There is no requirement to choose the same pools for different hypothetical histories.
4. For every question and history giving no on all legal extensions of $P$, the hardwired program rejects every colorable graph on the pools. The [path lemma](avoid.md#interface-of-the-lean-theorem) therefore bounds the number of tuples making that question true by a fraction at most $1/B$. This supplies `rare` for the actual application. `replay` bounds the number of changed histories by summing these charges along the recorded history alone. There are fewer than $`T\lt B`$ questions.

The machine representation, interpretation of the product count, correspondence between the two Lean interfaces, existence and effective choice of fresh labels, eventual stage growth, diagonal recursion, controls and workspace refinements are proved in prose. The files do not formalize an entire oracle Turing machine or establish an unrelativized class separation.

## Finite traces

[checks.py](checks.py) uses only Python's standard library, with assertions enabled. Its output is

```text
Step and grouped runs compared 167961
Bisection, coloring and budget cases 20072
Spliced signed paths and transitions 131 8384
Last-choice avoidance cases 40
Stable and excluded tuples in nested example 62 2
Virtual table indices and charged gaps 2047 1712
```

The traces compare individual steps with intervals between replies. They include empty queries, first acceptance on a reply and a terminal unfinished word. In particular a 26-bit pending word at time 26 is too long even if the inspector receives 31. The same prefix followed by enough idle steps can qualify at time 31. A test with ordinary head movements prevents resetting the visited-cell count at a reply.

The cyclic example uses four parts, a fixed vertex and 131 tuples. Each path checks all six positive pairs four times and has negative probes deliberately conflicting with the next tuple's positives. A naive crossed pair fails. The test pairs paths recursively, verifies disjoint external positive supports, compares both signs and checks the transition multiset at every position. The avoidance example forces all but the last of $2u+1$ candidate paths to clash with negative probes of the other half.

The scaled nested example has one fixed two-colorable background, two exceptional triangles capable of changing summary answers, and a deterministic adaptive observation. It checks both the exclusions and the unchanged paths. The finite computations test specific invariants. They do not enumerate the graphs of the asymptotic construction.
