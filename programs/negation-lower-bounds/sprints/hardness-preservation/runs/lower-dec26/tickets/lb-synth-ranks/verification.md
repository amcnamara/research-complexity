# Replay of the finite rank criterion

[Alternating.lean](Alternating.lean) checks both directions of the [alternating-law test](alternation.md) at the **same integer width**. The circuit predicates are concrete. They use [CSLib Frontier's positive tests](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/MonotoneTest.lean). The arity `n` in Lean is the seed length $m$. The joint law in `Detect` is a real point in a finite simplex. Taking marginals and the product coupling to pass between the two formulations is a hand step.

| Declaration in `Ranked` | Coverage |
|---|---|
| `necessary` | All positive score comparisons for one rank of width $u$ give `Detect` at denominator $`2u+1`$. The endpoints and signs are checked for every alternating tuple. |
| `sample` | Finite minimax and uniform approximation of a convex combination give a single list with strictly positive total payoff on every tuple. It uses the pinned `Signed.tail` estimate at arity $`m(t+1)`$, with $`R=64(m(t+1)+1)b^4`$ samples. |
| `thresholdsOfList` | Group the sums by position and minimize the consecutive differences independently. The proof uses real thresholds. Only finitely many counts can arise. |
| `rankOfList` | The first failed comparison has the required parity after subtracting one. Positive votes implement all the prefix predicates, hence the score cuts. |
| `sufficient` | Compose these for integer denominator $`b\ge1`$, price $`s\ge1`$, $`t=2u+1`$ and at least one legal row, automatic for a nonconstant bit. |

The formal price **per cut** is $`P(t,P(R,s))`$ with $`P(l,z)=lz+40(l+1)^3+4`$. Positions outside one link are padded with zero in the first vote and unused prefix tests with one in the second. This uses `Signed.isTest_vote` twice. Constants cost one in the library. With free constants, substitute $s+2$ for $s$ in the necessary bound to cover a shared zero and one, and use the charged sufficient bound unchanged. Copying all $t$ cuts suffices for a polynomial total price. The sharper joint gate count and smaller Hoeffding sample size in the hand argument are separate. No seed-specific width, asymptotics, ordinary circuit hypothesis or priority assertion follows from the formal check alone.

## Replay from the repository root

Use elan on PATH and [this pinned recipe](https://github.com/amcnamara/research-complexity/blob/ffae9cd401d69024dd71ee27d32d163ac8db9d04/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/replay.py) for upstream `377e003c2f0a2316cacab66131eab604dc40ad76`, Lean 4.38.0-rc2. The local run reused built dependencies at that pin. The source check in the [previous replay](https://github.com/amcnamara/research-complexity/blob/db8c172b2c5edaf934468a652a146dfac86157b3/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-tradeoff/verification.md#replay-from-the-repository-root) compared all 26,663 Lean files in the archive.

```sh
set -e
ticket="$PWD/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-ranks"
python3 -B "$ticket/alternation.py"
scratch=$(mktemp -d)
python3 -B programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/replay.py "$scratch"
(
  export ELAN_HOME="$scratch/elan" LAKE_CACHE_DIR="$scratch/lakecache"
  export MATHLIB_CACHE_DIR="$scratch/mathcache" LEAN_NUM_THREADS=3
  cd "$scratch/frontier"
  lake build CslibFrontier.Computability.Circuit.Boolean.SignedMargin
  lake env lean -R "$ticket" --trust=0 -DwarningAsError=true "$ticket/Alternating.lean"
)
```

The file passed with warnings treated as errors. All five axiom reports list exactly `propext`, `Classical.choice` and `Quot.sound`. The `import all` statements expose the private tail estimate and the bodies of metric space lemmas for the axiom audit. The proof uses the declarations locally in this module.
