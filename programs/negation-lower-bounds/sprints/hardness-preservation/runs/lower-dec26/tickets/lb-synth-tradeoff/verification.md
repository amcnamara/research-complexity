# What is checked in the size transfer

Take the [selector notation and hypotheses](selector.md). The two modules using CSLib Frontier (CF) have an end-to-end **finite** statement, `Tradeoff.tradeoff` in [Support.lean](Support.lean). Use charged gate count $a$ for the input circuit in this statement.

For some integer $`c\gt0`$ and every sufficiently large integer $m$, take **any** integers $`v,k,q,n,a`$ with

```math
8m\le v,\quad k\in\{\lfloor v/2\rfloor,\lceil v/2\rceil\},\quad
192m\,2^q\le N=\binom v2,\quad n\le32N.
```

Supply any Boolean function on $n$ bits whose substitution by constants and positive wires equals the $k$-clique predicate on $N$ unordered pairs everywhere. Give a finite mixture of charged, one-output Boolean circuits with at most $a$ gates and $q$ NOTs per outcome, succeeding with probability at least $`2/3`$ on every input. Then

```math
N\le3(a+3),\qquad 2^{\lfloor m/c\rfloor}\lt(a+3)^{74}.
\qquad (4)
```

This uses the **actual matching seed** in CF. The projection of the ambient function to the clique predicate remains an input hypothesis. Native HC uses identity wires. For K3 this is the fixed opposite-children wiring. An exact circuit supplies a point mass. For free constants take $a=s+2$. The power 74 is a convenient overestimate.

## Derivation and trust boundary

1. [Selector.lean](Selector.lean) uses `import all` to apply revision-specific internal declarations. Its `packs` and `capacity` use `certificate` and `clique_slots`, with a row group and a selector as independent indices. The on/off condition for a slot at a selector is its self-compatibility and one input bit. No unique-chosen-partner assertion is assumed. The CF certificate proves the equivalence with a perfect matching. The two-rounding capacity proof accounts for all vertices. `compose` preserves `Packs`, so `vote` applies `matchingSeed_hard` and `not_bound_of_packed` at $n$. The conclusion is (3) of the [selector proof](selector.md#two-extractions) with charged size $a$.
2. In [Support.lean](Support.lean), `oneEdge` compares the mass of the two correct answers with the mass of circuits reading a sensitive coordinate. `support` interchanges the finite sums and applies [the fan-in bound](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/FanIn.lean#L200-L225). `projected` uses [edge essentiality](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/Clique/Essential.lean#L172-L178) and pays two gates for substitution before counting support. This accounts for the slack in the first bound of (4). The vote still uses the unmodified ambient circuit.
3. `cost` uses $`2^q\le N\le3(a+3)`$ to bound $`P\le2^{19}(a+3)^2`$ and the full vote cost by $`2^{68}(a+3)^6\le(a+3)^{74}`$. `tradeoff` combines the results. The nine printed axiom lists use subsets of `propext`, `Classical.choice` and `Quot.sound`.
4. [Clone.lean](Clone.lean) checks `amplify` for arbitrary core adjacency and neighborhood tests, given no center-free clique of the required size. The clique is indexed in arbitrary order. `panels` proves $`D^2\le Cv`$ from the separate-panel charges in the comparison. Both use only subsets of the same three axioms. The local confirmation of the old integer claim and the subsequent review of the earlier cutoff are separate. Neither is an independent review of (4).

The graph with no repeated wires, K3 substitution, interpretation of free constants, rounding $m$ to the displayed minimum, logarithms, asymptotics, comparisons with prior work and triangle removal are hand arguments. The stronger deterministic finite factor 32 uses Cruz directly. The formal factor for the common randomized conclusion is 192. The argument does not require an efficient uniform host generator.

## Replay from the repository root

Use elan on PATH and the [pinned upstream recipe](https://github.com/amcnamara/research-complexity/blob/ffae9cd401d69024dd71ee27d32d163ac8db9d04/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/replay.py). The external pin is `377e003c2f0a2316cacab66131eab604dc40ad76` with Lean 4.38.0-rc2. The project toolchain is Lean 4.19.0. The local check reused the earlier build, added `Essential` (2,446 Lake jobs including dependencies) and checked each new module with warnings as errors. I rechecked the package pins, manifest and matching import fingerprint with the recipe. All 26,663 Lean files in the cached source archive matched the corresponding files on disk. The check reused compiled upstream dependencies.

```sh
set -e
ticket="$PWD/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-tradeoff"
python3 -B "$ticket/regimes.py"
python3 -B "$ticket/fixtures.py"
(cd lean && lean --trust=0 -DwarningAsError=true "$ticket/Clone.lean")
(cd lean && lean --trust=0 -DwarningAsError=true "$ticket/Routing.lean")
scratch=$(mktemp -d)
objects=$(mktemp -d)
python3 -B programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/replay.py "$scratch"
(
  export ELAN_HOME="$scratch/elan" LAKE_CACHE_DIR="$scratch/lakecache"
  export MATHLIB_CACHE_DIR="$scratch/mathcache" LEAN_NUM_THREADS=3
  cd "$scratch/frontier"
  lake build CslibFrontier.Computability.Circuit.Monotone.Clique.Essential
  lake env lean -R "$ticket" --trust=0 -DwarningAsError=true -o "$objects/Selector.olean" "$ticket/Selector.lean"
  LEAN_PATH="$objects" lake env lean -R "$ticket" --trust=0 -DwarningAsError=true "$ticket/Support.lean"
)
```

[regimes.py](regimes.py) checks 3,510 small length choices, 11,832 scale cases on native and extreme K3 lengths, 1,245 vote estimates and eight pairs of failed transfers. On every graph on three ordinary vertices with two copies of the remaining graph and two independent centers, the test compares witness supports for all three possible positive leaf counts. Sixteen cases obeyed the cap, eight admitted a center-free clique at all zeros. These calculations check examples, with no inference of a seed onset.
