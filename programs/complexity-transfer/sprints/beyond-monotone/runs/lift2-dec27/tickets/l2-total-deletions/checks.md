# Verification and comparisons for total deletions

**Finding for the circuit obligation.** The [one-NOT construction](deletions.md) costs $`O(v^5 2^{2K})`$ with $`K=\min(3v,\lfloor 3b/7\rfloor)`$. It handles every connected simple four-regular graph with $P=16v$ and any odd charge. Acceptance covers every superset of one coherent Alice word. Rejection covers deletions of at most $b$ ports in total from one Bob table word. This is an unconditional deterministic nonuniform upper bound, counting all physical binary AND, binary OR and unary NOT gates with free fan-out, constants, input wires and depth. Correctness on both promises is exact. No lower bound on redesigned circuits follows.

The [simulation lemma](histories.md) uses the number of histories possible on one fixed input at each step. Its [explicit list](histories.md#a-specified-list-without-the-probabilistic-method) gives the alternative bound $`O(v^7 2^{4K})`$. A single guard limits the total dimension deficit. Neither the locations of ambiguous rows nor the number of deletions used by the witness are supplied. Small budgets, including zero, use the same logic.

The [component refinement](components.md) can replace the total penalty by the maximum over connected components of possible active edges. With one exceptional site per clique in a four-clique replacement, every covering word can need at least $v$ deletions while the component parameter stays one. The one-NOT guarantee for **all** deletion patterns remains (1) of the main proof.

## The failed shortcut

A coloring isolating all rows with at least two nonidle choices does not by itself give positive access to the other polarity of this event. For example, try one guessed nonidle label per color. Remove competing labels at a vertex when **every other vertex of that color** has at most one nonidle option. This condition is increasing in the removal flags. In a color with one ambiguity it confines the restriction to the right row. In a color with no ambiguity it acts at every row.

Take $`K_5`$, all slopes one, offsets zero and one charge. Each raw row forces its own nonidle choice if it is used. Any nonempty active set must be the whole connected graph. If a color includes both the charged vertex and an uncharged vertex, no common label retains both right sides. The coloring isolates every ambiguous position vacuously. For instance, this issue arises with one color at a four-deletion allowance even when no deletion was made. This counterexample is only to the stated shortcut. The successful construction tests individual label availability in a forced order and takes an AND of simulations, each preserving every true history.

## Replay

From the repository root with Python 3.14.0, the pinned Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` in the existing build, run the following.

```sh
d=programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-total-deletions
python3 -B "$d/gates.py"
python3 -B "$d/paths.py"
python3 -B "$d/components.py"
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
for file in Histories Width Isolation
do
  (cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/$file.lean") || exit 1
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

### One complete slice with gate costs

[The gate replay](gates.py) evaluates 65,536 input words in parallel on $`K_5`$. Fix all but row zero to the even parity half, with the sole charge at zero. Vary row zero over **all** subsets of its sixteen ports. A positive is exactly a row containing an even tuple. Necessity follows by adding the other four parity equations. Sufficiency follows by filling the six edges on the connected remaining four vertices with the even-total demands left by that tuple. A nonempty row containing only odd tuples lies under the all-slope-one negative with zero offsets and uses exactly eight minus the row size in deletions. Any covering row has at least eight ports, so this price is minimal. Empty rows fail nonemptiness independently of budget.

Use two copies for each of the ten starting edges. The first collapses all histories. The second uses the five-bit running exclusive OR of the label codes as its bucket index. Codes are twice the mask plus the right side, with zero for padding. Only the varying row can branch. For a fixed start, the query order before that row is forced, if it is reached. After a choice there, the only possible further nonidle label is code 30. All four other vertices must be reached before padding, because they form a clique and a nonidle label at zero has a nonempty support. Every completed history therefore has five writes. Distinct choices remain distinct after the same later shifts. These two fixed copies suffice for this slice. The list size in the general lemma is an existence upper bound.

The code uses the physically dualized gates for the removal inputs, state bits, occupancy, frontier, merges and terminal tests. Before the guard, the colliding copy alone lost **539** positives. The pair gave the correct continuation on every row set. The shared part uses 7,491,059 binary gates in this intentionally unoptimized implementation. The gate count includes operations whose values happen to be constant on the tested slice.

| Total allowance $b$ | Required nonempty negatives | Positives | All gates including the sole NOT |
|---|---:|---:|---:|
| 0 | 1 | 65,280 | 7,534,776 |
| 1 | 9 | 65,280 | 7,534,776 |
| 2 | 37 | 65,280 | 7,534,776 |
| 3 | 93 | 65,280 | 7,534,746 |
| 4 | 163 | 65,280 | 7,534,746 |
| 5 | 219 | 65,280 | 7,534,716 |
| 6 | 247 | 65,280 | 7,534,716 |
| 7 | 255 | 65,280 | 7,534,686 |

All outputs required at each allowance passed, including inputs from all smaller allowances. The replay tests the whole slice against its elementary characterization. It makes no claim about this small list on other words.

### Many separated ambiguities

[The separate prefix enumeration](paths.py) checks all 65,535 nonempty four-coordinate rows. The counts at dimension penalties $0,1,2,3$ are 64,699, 700, 120 and 16. It computes the affine span from tuple differences, lists the valid equations, checks every possible required incidence and compares the price to the smallest covering row.

Here is a stress family in which even preliminary support pruning leaves every alternate label. Make two cycles with the same $`k\ge2`$ distinguished vertices in cyclic order and paths of length $`g\ge3`$ between successive distinguished vertices. Use private internal vertices for every path. The order is $`v=k(2g-1)`$. Complete degree four at private vertices by alternating the two equal sets of private vertices in one more cycle. The graph is simple. Use slope one on both original cycles and zero on the extra edges. Take zero offsets and one charge at a private vertex of the first cycle. At every shared vertex restrict the eight tuples of even total parity to those of even first-cycle parity as well. This spends exactly $4k$ deletions.

At a shared vertex the nonzero masks are the first pair, the second pair and their union. The private vertices on each arc have the unique mask continuing that arc. Every required incidence has support at its neighbor, so [the earlier pruning](https://github.com/amcnamara/research-complexity/blob/79d997fc471f24135a695d148b0d44f9291dbf96/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-escape/bob.md#the-producer-of-the-single-negation) changes nothing. Order first-cycle edges ahead of the others and start on that cycle. Each shared vertex has two choices, both continuing on the first cycle. All $`2^k`$ prefixes reach the end of the first cycle before checking the other long arcs. A mixture of choices can fail only later. Restoring one removed tuple per shared vertex raises each of those affine dimensions to three and leaves one nonidle label. This is an example of width for this simulation. The degree completion is for a structural test and no expansion estimate is used.

For the positive companion, prescribe a global address assignment, set each row's right side to the induced value and impose the corresponding first-pair equation at each shared site. Every tested starting edge of either sign gave the expected result. Four fixed sampled wirings were tested for each instance, with at least one separating all true layers per start. The replay enumerates the actual prefixes for this check. It does not infer the general hash bound from sampling.

| Shared vertices | Arc length | Order | Maximum live histories | After restoration |
|---|---:|---:|---:|---:|
| 3 | 5 | 27 | 8 | 1 |
| 5 | 7 | 65 | 32 | 1 |
| 2 | 32 | 126 | 4 | 1 |

A separate cycle-square test uses a cycle mask with an optional extra chord at each edited site. Orders 12, 36, 65 and 128 give peaks 4, 16, 32 and 4, at spacings 6, 9, 13 and 64. Those alternatives can be pruned earlier. The two-cycle test addresses this limitation.

**Idle witness.** On the square of a 16-cycle use two disjoint active triangles, only the first of odd charge. In a raw idle row outside them retain a hyperplane, costing eight. In the other triangle impose an extra equation, costing four. Only the three starting edges of the odd triangle gave acceptance in the witness test. The given cover costs 12 deletions. Keeping only its odd component gives a cover costing 36. The latter is sufficient for the continuation. Applying the original budget again after trimming would spoil completeness of the witness argument.

## Formal scope and independent review

* [Histories.lean](Histories.lean) formalizes a fixed input with arbitrary wire sets. `preserves` proves containment for every wiring. `explained` proves that every true wire has a real prefix in a separating copy. `and_copies` proves the final equivalence given a separating member. The interface requires monotone sends, silence on empty buckets, correct singleton sends and the analogous terminal behavior.
* [Width.lean](Width.lean) proves `price_one` and `total_price` assuming a nonempty raw row has at least eight ports and a retained row of dimension $d$ has at most $`2^d`$. `children` and `width` prove the prefix bound given the branching cap, fresh queries and padding. The accounting uses integer weight $`2^{\sum_{w\ \mathrm{unwritten}}k_w}`$.
* [Isolation.lean](Isolation.lean) proves the polynomial recurrence, injectivity on equal lengths and `isolates`. In a finite field with more than $`r^2W^2`$ elements and distinct action codes, some point separates all $r$ layers of width at most $W$ simultaneously.
* With trust zero and warnings as errors, `price_one` prints `propext` and `Quot.sound`. All other printed results use `propext`, `Classical.choice` and `Quot.sound`. The formal statements are separate. The affine cover characterization, component traversal, transition implementation, probabilistic list bound, dualization and physical prices remain hand arguments. This is author verification. A useful independent challenge is to look for a first spurious transition in the allegedly separating copy, especially when one real history dies and another pads.

## Comparison and scope of the search

The [earlier Bob argument](https://github.com/amcnamara/research-complexity/blob/79d997fc471f24135a695d148b0d44f9291dbf96/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-escape/bob.md) supplies the affine labels and odd-component criterion. The [total additions argument](https://github.com/amcnamara/research-complexity/blob/944e6796e851ff6e7956bae02ae1c7670a737e08/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-total-edits/upper.md) uses fixed colors on edges. Its edge excess is an upper parameter. [Four-clique replacement](https://github.com/amcnamara/research-complexity/blob/a01538b742c79b837962af7cd5c149b1ff773014/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/cliques.md) permits linear excess even on an easy addition family. Here a small **number of histories per input** suffices, with no sparsity assumption on the host.

* [Carter and Wegman, Proposition 9, page 151](https://bpb-us-w2.wpmucdn.com/u.osu.edu/dist/7/36891/files/2020/10/CarterWegmanJrCompSci1979UniversalHashClasses.pdf#page=9) give the linear family used here on strings with one position per layer and action. [Andreev and Jukna, preliminary Theorem 2.2](https://drops.dagstuhl.de/storage/16dagstuhl-seminar-proceedings/dsp-vol06111/DagSemProc.06111.22/DagSemProc.06111.22.pdf#page=3) use perfect hashing for a monotone large-clique formula. The [earlier panel argument](https://github.com/amcnamara/research-complexity/blob/24aeb4c45a1ffbcd58e01c83ceb2460e78ba97a6/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-converse/panels.md#why-all-colorings-may-be-required) takes an AND of positive tests and needs one coloring injective on the whole eligible population. Here the population is generated layer by layer. One must rule out spurious earlier merges invalidating a later test.
* [SparseWindow at the pinned release](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/SparseWindow.lean#L763-L810) uses a coloring injective on present bits and recursion by clearing colors. [The local extension](https://github.com/amcnamara/research-complexity/blob/8606f12bff613c6f268d48384bcc45fb7fce2e10/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-shift/near.md#paying-for-both-groups) handles sparse changes around a fixed center. Here even unedited masks can supply a linear number of present labels and the witnessing Bob word is unknown. [Das and Delkos, Section 3 and Proposition 3.9](https://arxiv.org/pdf/2102.06673#page=9) discuss positive branching programs and the read-once closure result. The width used here counts paths per fixed input in a succinct state transition, with no bound on the total number of states across inputs.
* I compared history and the shared index on 27 December 2026, starting at `24aeb4c45a1ffbcd58e01c83ceb2460e78ba97a6`. Lexical and semantic searches included monotone simulations, sparse exceptions, reachable states, positive branching, live histories, color coding and perfect hashing. The offline academic snapshot used S2AG CS v2 of 10 November 2026 with CS citing records from 2020, July 2026 Crossref links and arXiv through 25 December. Citation probes included arXiv 0905.3757 and 2102.06673, DOIs 10.1016/0022-0000(79)90044-8, 10.46298/lmcs-21(1:23)2025, `10.1007/978-3-031-08740-0_7` and 10.4230/DagSemProc.06111.22. Some local vectors were stale. The Dagstuhl citation record did not resolve locally, a broad author query needed narrowing to titles, and I checked the SparseWindow source directly when its associated PDF was unavailable. Priority remains open.
* A follow-up test would replace the prefix count by the number of **distinct reachable states** after merging equal states. That would require a wiring for the next bucket from a coded state and an analysis of its physical cost. The present total deletion upper bound needs no such strengthening. It leaves the sharp lower exponent to separate work.
