# One common draw suffices for all the one-edge joins

**Confirmed.** I checked the finite assertion in [switch.md, especially (4)](https://github.com/amcnamara/research-complexity/blob/2122ce227e275ee5dab013b1817a2fdf25ddee52/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-middle/switch.md#many-slots-in-the-same-graph) with the [directed gap in wires.md](https://github.com/amcnamara/research-complexity/blob/2122ce227e275ee5dab013b1817a2fdf25ddee52/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-middle/wires.md) for `lb-native-middle` at `2122ce227e275ee5dab013b1817a2fdf25ddee52`. For every allowed $v$ and $K$, one coupling realizes the required projections, forward gaps and exact one-edge inclusions. The two numerical conclusions are

```math
K_{\max}\ge\frac{N}{32(m+1)},\qquad
\mathbb E|Q_K|-\mathbb E|P_1|=K\delta+K-1.
```

Here $`\delta=\mathbb E|Z|-\mathbb E|Y|`$ can have either sign. Each join has increment one. The forward pairs need no order or fixed weights.

## Counting all coordinates and excluding mixed cliques

The simple bipartite host has $`h\ge1`$ vertices on each shore, degree at most three, $m$ essential edge flags and a perfect matching. Thus $`h\le m`$. Write $g$ for existence of a selected perfect matching. For $`v\ge8(m+1)`$ use $`N=\binom v2`$ labelled undirected edge positions. Let $H$ test for a clique of order $`k=\lceil v/2\rceil`$. Put

```math
d=m+1,\qquad A=\lfloor v/4\rfloor,\qquad
T=\lfloor v/(4d)\rfloor,\qquad b=k-h-2.
```

We have $`b\ge0`$ and $`A+Td\le\lfloor v/2\rfloor`$. Use $A$ mutually nonadjacent selectors, $T$ panels of $d$ vertices each and $b$ fillers. The fillers form a clique joined to all selectors and panels. Isolate the remaining vertices. Each panel contains a vertex $u$ joined to all its leaves, one leaf per host edge. Within the panel join two leaves exactly for disjoint host edges. Leave all cross-panel pairs absent.

Each selector-panel pair is one slot. Its edges go to that panel's $u$ for the control and to the leaves for the flags. Given any of these unordered native pairs, its selector endpoint identifies the row and its other endpoint identifies both the panel and the position within it. Thus $`ATd`$ positions are distinct even when the slots share vertices. Choose any ordered list of $`1\le K\le AT`$ distinct slots, setting all others to zero. With $r$ disjoint unordered pairs of host edges, the exact allocation is

```math
C=\binom b2+b(A+Td)+T(m+r),\qquad
N=C+Kd+(N-C-Kd).
```

The terms on the right count fixed ones, the chosen control and data positions, and fixed zeros. All coordinates of each actual graph, including preloaded future ones, count toward its weight.

An isolate cannot participate since $`k\ge8`$. Classify the other vertices of a clique as fillers, selectors, panel vertices of type $u$, and leaves. Their respective caps are $b$, one, one and $h$. Indeed all panel vertices in the clique lie in one panel and the leaf labels have distinct left endpoints. The caps sum to $k$, so all four must be tight. The leaves also have distinct right endpoints, giving a perfect matching. The unique selector must see those leaves **and** the compulsory $u$ of the very same panel. This rules out using a control from a different slot even for $`h=1`$. Conversely these enabled leaves, their selector, their $u$ and all fillers suffice. For every simultaneous setting of the chosen controls $`c_j`$ and words $`x_j`$,

```math
H=\bigvee_{j=1}^{K}(c_j\land g(x_j)).
```

Finally $`v/4`$ and $`v/(4d)`$ are at least two. Each floor retains at least half its argument. Hence $`K_{\max}=AT\ge v^2/(64d)\ge N/(32d)`$. The argument includes both parities and the lower endpoint.

## The same background on both signs

Take all $`2K`$ draws $`Y_j,Z_j`$ independently with the stipulated yes and no laws. Form every graph from this one array. At index $i$ set $`c_j=1`$ exactly for $`j\le i`$. For a variable word $x$ put

```math
D_i(x)_j=
\begin{cases}
 Z_j & j\lt i,\\[0pt]
 x & j=i,\\[0pt]
 Y_j & j\gt i.
\end{cases}
```

Write $`B_i`$ for the tuple of earlier no words and later yes words. For any realized $`B_i=\beta`$ let $`\pi_{i,\beta}(x)`$ be the graph just described. Earlier slots fail, later controls are zero, and the current control is one. Thus $`H\circ\pi_{i,\beta}=g`$ on the whole source cube. Each source bit appears exactly once, and every other position is constant once $`i,\beta`$ are fixed.

Use $`P_i=\pi_{i,B_i}(Y_i)`$ and $`Q_i=\pi_{i,B_i}(Z_i)`$, using the same symbols for random graphs and laws. The factorization

```math
\Pr[B_i=\beta,Y_i=y,Z_i=z]
=\Pr[B_i=\beta]\Pr[Y=y]\Pr[Z=z]
```

shows that the components have exactly the source laws with identical mixing weights on the two signs. The background includes no current data. Conditioning on the whole path would reveal such data and is unnecessary.

For each $`i\lt K`$ there is a pointwise identity

```math
D_i(Z_i)=(Z_1,\ldots,Z_i,Y_{i+1},\ldots,Y_K)=D_{i+1}(Y_{i+1}).
```

If $`e_j`$ is the control edge of slot $j$, the only changed native position is $`e_{i+1}`$, which rises from zero to one. Thus $`P_{i+1}=Q_i\cup\{e_{i+1}\}`$ on every draw. This uses the very same interior random graphs as their forward comparisons. The backgrounds at distinct times may be dependent.

Subtracting the actual endpoint weights before averaging gives

```math
|Q_K|-|P_1|
=\left(C+K+\sum_j|Z_j|\right)-\left(C+1+\sum_j|Y_j|\right)
=K-1+\sum_j(|Z_j|-|Y_j|).
```

Taking expectations gives (4), even when $`K=1`$. No assumption on the sign of the difference enters.

## The price is the absolute gate count

At every integer $`s\ge0`$, $`\Delta_s(U,V)`$ maximizes $`\mathbb E_U F-\mathbb E_V F`$ over nonuniform binary AND/OR DAGs with at most $s$ gates. Inputs, constants, wires and fan-out are free. There is no depth bound. For a fixed component, replace each native input of a test by its label, a constant or the corresponding source input. Keep all gate nodes and references in their original order. Conversely, replace each source input of any test by its single designated native edge. Substituting back recovers the source test pointwise on every word. Neither map duplicates any gate, including when an earlier value is used many times. Both work for a single wire or a constant.

The two maps give equality of the component gap with $`\Delta_s(Y,Z)`$. For a fixed native test, average its component differences with the common mixing weights. Each is at most the source gap, so maximizing **after** averaging gives $`\Delta_s(P_i,Q_i)\le\Delta_s(Y,Z)`$. The same construction works for all prices. Sampling the laws adds no circuit primitive. No small-gap hypothesis or external matching hardness premise is used.

## Adverse test and coverage

I tried to force a many-edge join, a mixed clique, or different conditional data on the two signs. [audit.py](audit.py) uses the labelled pair index $`\binom{j}{2}+i`$ for $`0\le i\lt j\lt v`$. It puts all control and data positions high, enumerates every possible residual vertex set of size $`k-b`$ outside the fillers and isolates, and records exactly which variable edges each clique needs. The multiset must equal one control plus a perfect matching for each slot and matching. Every threshold clique contains such a residual set, and every residual clique can be completed with the fillers. This checks the projected Boolean function on all simultaneous assignments for these instances.

* For the complete three-by-three host take a diagonal matching as the yes word and remove one whole row from the full host for the no word. These differ on five flags. The no word has maximum possible size six because each removed flag hits just two of the six perfect matchings. At $`v=80`$, the minimum allowed size, there are 3,160 native pairs, 40 slots and 240 distinct residual requirements among $`\binom{40}{5}=658008`$ candidate sets. All 39 joins add one edge each and the endpoint change is $159$. The one-edge host at $`v=16,K=8`$ gives seven joins with total endpoint change $`-1`$.
* At $`v=81`$ use weights $`1:4`$ on the diagonal and the full host, and $`2:5`$ on the row deletion and the graph where two rows see only the first column and the last row is unrestricted. Both no words violate Hall's condition. Now $`\delta=-88/35`$. The control tests $`K=1`$ and a three-slot list that shares a panel across the first join and a selector across the second. Across all 64 joint draws at $`K=3`$ the 128 joins pass and the endpoint expectation changes by $`-194/35`$.
* The code checks product factorization by exact integer masses, all source words in each observed component and every distinct output column at prices zero and one. In the skew case the two gaps are $`4/5`$ and $1$ on the source and on each tested forward pair. Redrawing the next word from full to diagonal would change seven edges, six downward. Leaving its data blank until the join would require four additions for the diagonal. Neither failure occurs with the shared future data.

[OneEdge.lean](OneEdge.lean) checks the following statements at arbitrary list length with indices starting at zero.

* `active` proves the full-cube identity given the enabled OR and rejecting past words. `sameData` and `oneEdge` prove the pointwise join for a labelling with a unique next control.
* `evalRename`, `pull` and `push` give both test maps at exactly the original number of gates. After a binary gate its output and every prior wire remain available. The reverse map uses a representative native position for each source flag.
* `packing` proves the integer fit and capacity inequalities with $`d=m+1`$.

The pinned [Middle.lean](https://github.com/amcnamara/research-complexity/blob/2122ce227e275ee5dab013b1817a2fdf25ddee52/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-middle/Middle.lean) covers the abstract two-slot special case, including `bothCubes` and `four`. Its `switchWeight` uses a common nonnegative increment. The signed arbitrary-law identity above follows directly by subtraction. I replayed the relevant [graphs.py](https://github.com/amcnamara/research-complexity/blob/2122ce227e275ee5dab013b1817a2fdf25ddee52/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-middle/graphs.py) controls with 1,024, 1,024 and 256 assignments respectively and 3,969 four-graph paths. With Lean 4.19.0, trust zero and warnings fatal, the printed axioms of the new file are subsets of `propext`, `Classical.choice` and `Quot.sound`. The general native graph realization, probability arguments and passage from the test maps to extrema are hand proofs.

Run from the repository root

```sh
set -eo pipefail
python3 -B programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-joins/audit.py
(cd lean && LEAN_PATH='' "$HOME/.elan/bin/lean" --trust=0 -t0 -DwarningAsError=true ../programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-joins/OneEdge.lean)
src=2122ce227e275ee5dab013b1817a2fdf25ddee52:programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-middle
git show "$src/graphs.py" | python3 -B -c '
import sys
env = {"__name__": "pinned"}
exec(compile(sys.stdin.read(), "graphs.py", "exec"), env)
tables = [env["enabled"](*arg) for arg in [(2,2,1), (2,1,2), (1,2,2)]]
print([len(t) for t in tables], env["paths"](tables[0]))'
git show "$src/Middle.lean" | (cd lean && LEAN_PATH='' "$HOME/.elan/bin/lean" --trust=0 -t0 -DwarningAsError=true --stdin)
```

## Exposure and related work

**Prior exposure.** This reused CHECK session includes the [earlier native selector review](https://github.com/amcnamara/research-complexity/blob/a41fa83254bc5a9965294b5462e5204320a6b954/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-density/review.md#finite-projection), K3, matching, signed restrictions and other projection and size checks. I knew related clique encodings, coupled laws and projection costs. The [frozen record](../../results/lb-check-joins.json) precedes this ticket's source disclosure and deferred reading. The earlier selector review had no compulsory control vertex.

**Comparison.** [Sheshadri v2, Theorem 17, proof on page 30](https://arxiv.org/pdf/2608.07611v2#page=30) uses independent copies, a common random prefix and a zero suffix. The [earlier native list after (14)](https://github.com/amcnamara/research-complexity/blob/e80f7138002213b24dae4296ec371d2fa3d5e5b9/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-laws/native.md#packing-and-the-first-list) likewise turns on the next word. Here the future yes words are present from the start, and a separate native edge enables each one. [Bodlaender, Jansen and Kratsch, Theorem 7, construction on pages 13–14](https://arxiv.org/pdf/1206.5941#page=14) use an instance vertex in a clique composition with different connections for edges and nonedges. That comparison supplies context for selection, without the positive one-position-per-flag or joint law guarantees used here. None of these results is a premise.

**Priority open.** I checked program, history and public indexes for clique selectors, cross-composition, matching and monotone distribution comparisons, then consulted the primary texts. Some vectors were stale. I sampled citation and reference data under arXiv and DOI identifiers, including the [cross-composition publication](https://doi.org/10.1137/120880240). The CS snapshot of 10 November 2026 has citing coverage from 2020 and abstracts from 2018, with Crossref through July 2026 and local arXiv metadata through 25 December. The citation index also associated Sheshadri's identifier with an unrelated quintic forms paper. I discarded those edges and used the [16 December revision](https://arxiv.org/abs/2608.07611v2). A supplementary title search was incomplete. These limits affect novelty coverage.

**Scope.** Record this finite construction under `native`. It uses $`K(m+1)`$ distinct native positions and preserves the supplied comparison at the given absolute gate count. A lower bound application still needs sufficiently small source gaps at the desired native prices. No such source guarantee, negation budget or other parent claim is decided here.
