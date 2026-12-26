# One rank class works for every gate

**Confirmed for the two finite claims.** I checked [equation (1) and the simultaneous restriction](https://github.com/amcnamara/research-complexity/blob/7a7e8e5d49ffd31b54e1ba1c74800eaf74ac492c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-linear/ranks.md) of `lb-copy-linear` at `7a7e8e5d49ffd31b54e1ba1c74800eaf74ac492c`. Fix $`M\ge1`$ independent inputs and a finite positive DAG with $s$ binary AND or OR gates. Wires, constants and arbitrary fan-out are free. Count a shared gate once. Depth and the number of outputs are unrestricted. Set

```math
K=2^{1+\lceil8s/M\rceil}.
```

Each input independently receives a uniform integer rank from $1$ through $K$. Give zero and one ranks $0$ and $`K+1`$. AND selects the smaller rank, OR the larger, and each gate uses a fixed first child on ties. Carry the selected original source along with its rank. Mark both inputs in every equal-rank comparison of distinct input sources. For the marked set $T$,

```math
\Pr[2|T|\ge M]\le 2^{2s}K^{-M/4}\le 2^{-M/4}.
\qquad (1)
```

One partial assignment leaves at least $`M/(2K)`$ independent inputs free. On that entire cube every gate is constant or equals a single free input chosen in advance.

## The adverse case for adaptive comparisons

A naive conditional estimate fails. Compute the minima of two disjoint pairs of input ranks, then their minimum. Condition on each of the first two gates selecting its first child. For a selected rank $a$ there are $`K+1-a`$ possible ranks of its mate. Thus the conditional probability that the last gate sees a tie is

```math
p=\frac{\sum_{j=1}^K j^2}{\left(\sum_{j=1}^K j\right)^2}
 =\frac{2(2K+1)}{3K(K+1)}\gt\frac1K.
```

Conditioning also on the final gate choosing its first child raises this to $`2p/(1+p)`$, by symmetry off the diagonal. This is a counterexample to charging $`1/K`$ per tie **after** the winner record has been imposed.

The pin avoids this conditioning. Given one bit per gate, replay the choices in topological order to obtain all compared source pairs. A second bit per gate can designate an arbitrary subset of these pairs. If the actual tie graph touches $`t\ge M/2`$ inputs, a spanning forest on the nontrivial components uses at least $`t/2`$ edges, since each component has at least two vertices. Choose one witnessing gate per forest edge, discarding repetitions. For any fixed record and subset that specify such a forest with $q$ edges, the event of realizing them is contained in the bare equality event for those fixed endpoints. The bare equality event's probability is $`K^{-q}`$, by keeping one unrestricted rank per component. Cycles cost no additional factor. The union is over at most $`2^{2s}`$ choices even with shared subgraphs.

## Independent count by equal columns

My check uses **all** comparisons, avoiding any choice of spanning trees. Record two bits at each gate, indicating whether the second child won and whether the two ranks were equal. For a nonempty class $X$ of rank assignments with one record, make a matrix with rows the assignments in $X$ and one column per input. Equality of winner bits inductively fixes the source labels on both children at each gate across $X$. Consequently each input marked in any one row has a distinct partner with the **identical column** throughout $X$. The equality bit at the witnessing gate forces this, regardless of comparisons elsewhere.

Let $d$ be the number of distinct columns. In a column class of multiplicity $a$ let $b$ count members marked in a chosen bad row. If $`a=1`$, then $`b=0`$. Otherwise $`b\le a\le 2(a-1)`$. Summation gives

```math
2d+|T|\le 2M,\qquad d\le M-\lceil M/4\rceil.
```

One entry per distinct column determines a whole row. Thus a record containing a bad row accounts for at most $`K^{M-\lceil M/4\rceil}`$ assignments. Divide the sum of these bounds by $`K^M`$ to give the first inequality of (1). For the second,

```math
2s-\frac M4\log_2 K
=2s-\frac M4(1+\lceil8s/M\rceil)
\le -M/4.
```

The calculation includes odd $M$ and $`s=0`$. The right side of (1) is strictly below one.

## A single restriction, including every internal wire

Choose a coloring with $`2|T|\lt M`$. Some rank $r$ contains at least $`M/(2K)`$ unmarked inputs. Keep exactly those inputs free, set every other input of rank at most $r$ to zero and set higher ranks to one. All free assignments are allowed. Fix the selected source of each gate from the rank evaluation once.

Induct over the gates for an arbitrary completion. For two unequal child ranks the smaller is below $r$ or the larger is above $r$. In the first case the lower source is zero and in the second the higher source is one. Thus Boolean values preserve weak order, even if the comparison becomes a Boolean tie. For equal ranks the same source agrees with itself. A tied constant can meet only that same constant. Two distinct tied inputs are both marked and receive the same pin. In every case the Boolean gate therefore outputs the value of its preselected source.

In particular a distinct source hidden behind an earlier tied winner cannot change that gate on a different completion. A later loss of the winning label or a second path to the same wire leaves the earlier equality intact. The induction keeps every existing signal and adds the next one. It works without selecting outputs or spending anything per use.

## Verification boundary

[Transcript.lean](Transcript.lean) models a topological list of gates with two ordered input addresses and a choice of AND or OR. Initially each address names a raw input or constant. Each gate prepends its output to the wire array, shifting all old addresses by one. To encode an ordinary DAG, number the initial wires, take any topological order, and at each step use the current addresses of the two predecessors with the preferred child first. Reusing a predecessor costs no extra gate. This representation retains even disconnected and unused gates. This translation from the mathematical DAG convention is by hand.

* `replay` and `partner` derive equal columns from the computed trace. `columns` and `badCount` count assignments to the actual input ranks. Writing $B$ for the bad-assignment count, `fourthPowers` checks the two inequalities of (1) with denominators cleared and fourth powers taken.

```math
 B^4 K^M\le 2^{8s}(K^M)^4,\qquad 2^{8s}2^M\le K^M.
```

* `strictBudget`, `lightRecord` and `largeClass` verify the integer existence and pigeonhole steps. `agree` handles the tied inputs. `oneStep` and `simulate` give the Boolean induction. `simultaneous` quantifies the free set, pins and source array before the universal completion and equates the entire final array. The separate interpretation of the uniform probability as $`B/K^M`$ uses independence.
* I replayed [Ranks.lean](https://github.com/amcnamara/research-complexity/blob/7a7e8e5d49ffd31b54e1ba1c74800eaf74ac492c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-linear/Ranks.lean), which assumes the component data for counting, and [Controls.lean](https://github.com/amcnamara/research-complexity/blob/7a7e8e5d49ffd31b54e1ba1c74800eaf74ac492c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-linear/Controls.lean), whose `choose` treats the local order step. The checkout default lacks the lemma spelling used in `Ranks.lean`. The unchanged file passed with the [specified dependency set](https://github.com/amcnamara/research-complexity/blob/7a7e8e5d49ffd31b54e1ba1c74800eaf74ac492c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-linear/verification.md#commands-from-the-repository-root), Lean 4.38.0-rc2 and Mathlib `3b556f815b813d7d43e156c4ffc2c07abb413ce0`. `Controls.lean` and the independent proof passed with Lean 4.19.0, using Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` for the latter. All checks used trust zero and fatal warnings. All printed axioms were among `propext`, `Classical.choice` and `Quot.sound`.

### Exact small cases

[orders.py](orders.py) enumerates weak orders, assigning each order with $d$ occupied levels exactly $`\binom Kd`$ distinct realizations. It checks that masses sum to $`K^M`$. Winner decisions and ties depend only on the weak order. It also checks the entire truth table of every wire at each occupied rank and every possible gap between or beyond occupied ranks. The table counts below use one representative per order and cut. The probabilities use the full assignment masses.

* Two disjoint comparisons on six inputs mark at least half exactly when both tie, giving $`1/256`$ at $`K=16`$. One-input and six-input zero-gate cases have no marks.
* The three minima on five inputs give $`K=64`$. The conditional tie probabilities above are $`43/2080`$ and $`86/2123`$, both above $`1/64`$.
* A twelve-gate DAG on six inputs uses constants, repeated wires, reconvergent paths and a cycle of equalities. On the all-equal input the first winner is compared again and loses a later tie. Both the given order and the reversal of every child pair passed. Each orientation has 4,683 weak orders, 549 records and 71,171 tested completions at $`K=131072`$.
* The pinned [three-color control](https://github.com/amcnamara/research-complexity/blob/7a7e8e5d49ffd31b54e1ba1c74800eaf74ac492c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-linear/controls.py) independently passed on 97,200 ranked DAGs with 14,040 distinct-source tie cases and 635,472 completions.

Run from the checkout root using the local Mathlib build and the pinned replay cache described above.

```sh
set -eo pipefail
python3 -B programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-ranks/orders.py
export LEAN_PATH="$(python3 -c 'import os; from pathlib import Path;print(":".join(str(d.resolve()) for d in Path("../math/.lake/packages").glob("*/.lake/build/lib/lean") if d.is_dir()))')"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -t0 -DwarningAsError=true ../programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-ranks/Transcript.lean)
src=7a7e8e5d49ffd31b54e1ba1c74800eaf74ac492c:programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-linear
git show "$src/controls.py" | python3 -B -c '
import sys
env = {"__name__": "pinned"}
exec(compile(sys.stdin.read(), "controls.py", "exec"), env)
env["check_ranks"]()'
git show "$src/Ranks.lean" | (
  export ELAN_HOME="$PWD/.research-cache/neg-dec25-host/elan"
  cd .research-cache/neg-dec25-host/frontier
  python3 -B -c '
import hashlib, json, subprocess
from pathlib import Path
manifest = Path("lake-manifest.json").read_bytes()
assert hashlib.sha256(manifest).hexdigest() == "a649063e2b16b1def409bc6ba879b455cbf6312c29f8539ac26d3864930b0d55"
for pkg in json.loads(manifest)["packages"]:
    folder = Path(".lake/packages")/pkg["name"]
    rev = subprocess.check_output(["git","rev-parse","HEAD"],cwd=folder,text=True).strip()
    assert rev == pkg["rev"]
    subprocess.run(["git","diff","--quiet","HEAD","--"],check=True,cwd=folder)
    if pkg["name"] == "mathlib":
        print("mathlib",rev)
'
  export LEAN_PATH="$(python3 -c 'from pathlib import Path;print(":".join(str(p.resolve()) for p in Path(".lake/packages").glob("*/.lake/build/lib/lean") if p.is_dir()))')"
  "$HOME/.elan/bin/lean" --version
  "$HOME/.elan/bin/lean" --trust=0 -t0 -DwarningAsError=true --stdin
)
git show "$src/Controls.lean" | (cd lean && LEAN_PATH='' "$HOME/.elan/bin/lean" --trust=0 -t0 -DwarningAsError=true --stdin)
```

## Prior exposure and comparisons

**Exposure.** I returned from earlier CHECK reviews of K3, matching, signed restrictions, width, density, expansion, distance, signed covers and joins. This session had exposure to related rank arguments and shared DAGs. I recorded the [adverse test and exposure](../../results/lb-check-ranks.json) before source disclosure, deferred reading and broader searches.

**Prior work.** The min/max interpretation with binary gates and unrestricted fan-out is classical. See [Miltersen, Paterson and Tarui, section 2.1](https://www.academia.edu/116075442/The_asymptotic_complexity_of_merging_networks) and the [publication record](https://doi.org/10.1145/227595.227693). [Dobrokhotova-Maikova, Kozachinskiy and Podolskii, v1, Lemma 3](https://arxiv.org/pdf/2310.12270v1#page=6) give the zero-one principle for sorting. A common threshold merges all equal ranks. Here the question is whether many independent bits **at** that rank can vary, preserving a fixed source at each gate. [Cavalar and Lu, ITCS 2022, page 34:6](https://drops.dagstuhl.de/storage/00lipics/lipics-vol215-itcs2022/LIPIcs.ITCS.2022.34/LIPIcs.ITCS.2022.34.pdf#page=6) discuss restricting comparator circuits to shorten the description of the surviving function. The present assertion describes every original signal of a positive DAG on the same cube. No external theorem enters the proof.

**Priority open.** I searched program, historical and public indexes under ranks, comparisons, monotone circuit restrictions, merging and sorting. Some local vectors were stale. I sampled references and citing papers under preprint and publication identifiers, including the [sorting paper](https://doi.org/10.4230/LIPIcs.APPROX/RANDOM.2024.50) and the [comparator paper](https://doi.org/10.1007/s00453-022-01091-y). The CS snapshot of 10 November 2026 covers citing years from 2020 and abstracts from 2018, with Crossref through July 2026 and local arXiv metadata through 25 December. Some proceedings identifiers and older reference lists were unresolved. The search does not settle novelty.

**Decision.** Record (1) and the simultaneous restriction for the specified fixed DAG only. Applications and tradeoffs across different sections are outside this verdict.
