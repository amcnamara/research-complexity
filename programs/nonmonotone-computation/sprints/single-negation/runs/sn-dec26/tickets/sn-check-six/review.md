# Five tested edges and the six-pair comparison

**Confirmed** for the two assigned claims in [the boundary argument](https://github.com/amcnamara/research-complexity/blob/21e4134853ff220859d9bb89e6c5089adfaff0f1/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-bipartite/boundary.md). The comparisons hold at every setting of the other positions. Each test uses two outputs of a single positive vector on the original word and updates the two coordinates together. There is no input specifying which pair will be tested.

| Scope | Finding |
| --- | --- |
| Any simple graph of at most five edges on the raw positions | The minimum joint positive size is at most $`m(4h+3)`$ for $m$ nonisolated vertices. |
| All six pairs on four fresh bits in the specified lift | The new answer is increasing everywhere. The source needs at most $`2B+14`$ binary gates and one unary NOT. The minima satisfy $`Q_6\le P\le4Q_6+19`$. |

The model is exact nonuniform DAGs computing one increasing output on the full cube. The guard $G$ and continuation $H$ are positive. The original circuit has $B$ physical binary AND and OR gates counted jointly and one NOT. The continuation has $h$ binary gates with the complemented signal treated as a leaf. Constants, raw bits, wires, fan-out and depth are free. The vector may be redesigned and its gates are charged once jointly. Its purpose is to preserve this supplied guard at all pivots. Write $P$ for the minimum positive size agreeing with $f$ on the original pivots and $`Q_6`$ for the minimum vector cost on the lifted pivots.

**Decision for reuse.** A cheap vector on the lifted six pairs would give a cheap positive circuit on the original pivot set. The five-edge result explains why omitting even one of those tests permits a uniform construction from the continuation. The comparison supplies no upper bound on $P$ in terms of $B$ alone and establishes no separation. The cost of general last-NOT deletion remains open. I give no verdict on the general graph criterion, other tag constructions, updating more than one pair at a time, or priority.

## Scope and exposure

The first test and prior knowledge were frozen on 26 December 2026 at 23:54:11 UTC. The [supervisor's record](https://github.com/amcnamara/research-complexity/blob/f0cbf3a5c45107988ef624078fa4fb7ba1c38236/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/reports/2026-12-27-001346-sources.md) specifies `21e4134853ff220859d9bb89e6c5089adfaff0f1`. The default pin at 00:18:01 UTC on 27 December includes nine source files and the [parent result](https://github.com/amcnamara/research-complexity/blob/21e4134853ff220859d9bb89e6c5089adfaff0f1/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/results/sn-bipartite.json). I read the proof and ran its relevant checks with `git show` at that revision.

This was a **background-exposed** review. The session previously reviewed pairs, adjacent budgets, signed lists, three blocks, one exterior pair and threshold cells. I knew pivot agreement, cofactor and support arguments, positive restrictions and the gate conventions. I had seen related ticket titles and summaries. I recorded that I did not recall seeing this proof. After the freeze I learned the parent identity. The [independent derivation](independent.md), finite checks and three companion Lean files were developed before opening the parent proof. The earlier ten-pair and shared-wire records and supervisor summaries were also consulted after the freeze. [Pinned.lean](Pinned.lean) was written after disclosure.

## Checking the parent proof

### Five edges

Let $`A=H(x,0),D=H(x,1)`$ and $`W=\{A=0,D=1\}`$. Write $`A_J=A(x\cup J)`$ and $`D_J=D(x\setminus J)`$ for sets of coordinates $J$. At a pivot, a singleton replacement with $`A_i\le T_i\le D_i`$ cannot insert a bit that makes $A$ true or delete one that makes $D$ false. With both positions absent one must also prevent two insertions if $`A_{ij}=1`$. With both present one must prevent two deletions if $`D_{ij}=0`$. These checks keep both the union and the intersection of the image with the old word in $W$. Comparable pivots agree on $G$, since both $G$ and $`f=\neg G`$ there are increasing along comparable pivots. Positivity therefore forces the image to have the same guard value even for a mixed insertion and deletion.

The [distinct representative rule (4)](https://github.com/amcnamara/research-complexity/blob/21e4134853ff220859d9bb89e6c5089adfaff0f1/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-bipartite/colors.md#distinct-representatives-for-edges) gives the assigned endpoint $i$ the value $`A_i\lor D_{ij}`$. An unassigned endpoint may use $`A_i`$. The rule is within its singleton bounds on $W$. Both absent forces $`D_{ij}=1`$. Both present forces $`A_i=0`$, so deletion at $i$ requires $`D_{ij}=1`$. This spends at most $`2h+1`$ per active vertex, even with no cross-output sharing.

A component with more edges than vertices must have at least four vertices. With five edges available this leaves only the complete four-vertex graph minus one edge. The [direct formulas](https://github.com/amcnamara/research-complexity/blob/21e4134853ff220859d9bb89e6c5089adfaff0f1/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-bipartite/boundary.md#at-most-five-pairs-all-pins) handle this graph with centers $0,1$ and two other vertices $j$.

* At center $1$ the assigned rule covers the central edge. At center $0$ the additional term $`D_0\land x_1`$ respects the singleton upper bound. At $j$ the term beyond $`A_j`$ requires $`D_{1j}`$, hence $`D_j`$.
* On edge $`\{1,j\}`$, two absences give $`D_{1j}=1`$. If $`A_{1j}=1`$ the formula gives $`T_j=1`$. Two presences make $`A_j=0`$, so deleting both requires $`D_{1j}=1`$.
* On edge $`\{0,j\}`$, two absences with $`x_1=1`$ force $`T_0=1`$. With $`x_1=0`$ both double-deletion cofactors are one, forcing $`T_j=1`$. With both endpoints present, deletion of both requires $`x_1=1`$ through $`T_0`$. Now $`A_{1j}=0`$, so $`T_j=1`$ requires $`D_{0j}=1`$.

Every formula uses at most four positive copies of the continuation and three gates. Isolates remain available as raw inputs to those copies. No choice changes with the pinned data.

The independently found endpoint and tip formulas are the **order duals** of these formulas after renaming the centers $`u=1,v=0`$. Exchanging AND with OR and $`A_J`$ with $`D_J`$ leaves raw positive literals unchanged. For example, the assigned rule becomes $`D_i\land A_{ij}`$. This overlap matters when assessing independence. The separate Hall proof and the direct formal check of the published rules cover different steps.

### Six pairs

In [(11)–(13)](https://github.com/amcnamara/research-complexity/blob/21e4134853ff220859d9bb89e6c5089adfaff0f1/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-bipartite/boundary.md#a-direct-price-comparison) the fresh thresholds are $`K=[|t|\ge3]`$ and $`L=[|t|\ge1]`$. The answer on fresh weights zero through four is respectively $`A,f,f,1,1`$. Equivalently it is $`A\lor K\lor(L\land f)`$. This proves monotonicity across both sets of inputs. The new pivots are precisely $`W\times\{t:1\le |t|\le2\}`$. Keeping the original guard in one of two frozen source copies accommodates all shared gates. The two pair ORs and two pair ANDs cost four gates, the weight-three test and the nonempty test together cost another four, and combining guard and continuation uses two and four more gates respectively. This gives the claimed binary price plus one NOT.

A circuit of cost $P$ agreeing with $f$ on $W$ drives all four outputs for free beyond that cost. Its updates only lower the word when the guard is zero and only raise it when the guard is one. Conversely each singleton setting yields a row of three signals indexed by the three other positions. Any two zeros there on a low pivot would raise the fresh weight to three. On a high pivot, two opposite entries equal to one would remain one at the corresponding doubleton, allowing the pair to be deleted and the guard to fall. Four accepting rows need at least eight entries equal to one. The high case allows at most six. Hence four restrictions of the **whole joint circuit**, four three-bit majorities and three ANDs suffice. This is $`4Q_6+19`$ binary gates. Neither direction requires the vector to ignore the original data or agree away from the new pivots.

## Evidence and formal limits

The [independent replay record](verification.md) gives commands, axiom reports and test scope. The simultaneous-update tests covered 571,684 increasing four-bit source triples and 9,372,400 pivot-edge checks on the exceptional graph. For the six-pair lift the 4,096 off-diagonal tables give 256 low and 729 high cases with empty intersection. The independent checker also realizes each permitted table at fixed data by a monotone extension on four bits. The counts and the row argument overlap with the parent. The tests include controls for separate updates and for dropping positivity.

I replayed [Pairs.lean](https://github.com/amcnamara/research-complexity/blob/21e4134853ff220859d9bb89e6c5089adfaff0f1/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-bipartite/Pairs.lean), [Six.lean](https://github.com/amcnamara/research-complexity/blob/21e4134853ff220859d9bb89e6c5089adfaff0f1/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-bipartite/Six.lean) and [check.py](https://github.com/amcnamara/research-complexity/blob/21e4134853ff220859d9bb89e6c5089adfaff0f1/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-bipartite/check.py) directly from the pin.

```sh
set -eo pipefail
r=21e4134853ff220859d9bb89e6c5089adfaff0f1
p=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-bipartite
for f in Pairs.lean Six.lean; do
  git show "$r:$p/$f" | (cd lean && "$HOME/.elan/bin/lean" -t0 -DwarningAsError=true --stdin)
done
git show "$r:$p/check.py" | python3 -B -Werror -
```

The parent replay reports 212, 67,264 and 86,226,080 comparisons in dimensions two through four across its vector choices. It also checks the 96 local lift states and the off-diagonal counts. `PairSignals.between` uses pivotal upper and lower bounds. The other pair results cover the bipartite and conditional graph rules. `SixPairs` checks the answer identity, monotonicity given increasing $A$ and $f$, the pivot set, positivity of the projection and extraction at fixed data. Its conflict proof uses two forced row entries directly. The printed axioms are subsets of `propext`, `Classical.choice` and `Quot.sound`.

The additional [post-disclosure check](Pinned.lean) instantiates the local conditions with the parent formulas. `SixPinned.assigned` is axiom-free. `SixPinned.book` uses only `propext`, `Classical.choice` and `Quot.sound`. The added hypotheses on downward pins follow from positivity of $D$. Replay from the repository root with the same Lean 4.19.0 toolchain.

```sh
python3 -B - <<'PY'
from pathlib import Path
import os, subprocess, tempfile
d = Path("programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-check-six").resolve()
lean = Path.home()/".elan/bin/lean"
with tempfile.TemporaryDirectory() as build:
    cmd = [lean, "-t0", "-DwarningAsError=true", "--root", d]
    subprocess.run(cmd+["-o", Path(build)/"Edges.olean", d/"Edges.lean"],
                   cwd="lean", check=True)
    subprocess.run(cmd+[d/"Pinned.lean"], cwd="lean", check=True,
                   env=dict(os.environ, LEAN_PATH=build))
PY
```

The costs, sharing of physical gates, specialization to actual DAGs and passage to minima are hand arguments. The checks do not constitute an end-to-end mechanization.

## Dependencies and attribution

The [earlier pin convention (8)](https://github.com/amcnamara/research-complexity/blob/82b470f13ff888e15c822ac121649225d9c97688/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-directions/pairs.md#convention) fixes the values outside each edge and evaluates the same signals on the original word. The [ten-pair construction (9), (12)–(13)](https://github.com/amcnamara/research-complexity/blob/82b470f13ff888e15c822ac121649225d9c97688/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-directions/guard.md) already used two thresholds, a single guard and restricted copies of a joint vector. Here four fresh bits suffice for the six specified tests. The [shared-wire rule (1)](https://github.com/amcnamara/research-complexity/blob/3fbb560106a30db5990720d68f526938f4c76ab6/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-shared-wire/pivots.md#one-output-and-one-wire) supplies the one-coordinate bounds. The comparison above uses no lower-bound premise from those records.

For orientation, [Blumenstock and Fischer, v4, Appendix C, Theorem 18](https://arxiv.org/pdf/1811.06803v4#page=22) give the conversion between pseudoforest partitions and bounded orientations. At one part this provides distinct endpoints. The cofactor rules still require a separate argument. [Jukna, Lemma 1, citing Dunne](https://web.vu.lt/mif/s.jukna/boolean/ceilings.html) concerns replacing a complemented input in a circuit for a fixed function. [Valiant's slice theorem](https://doi.org/10.1137/0215037) and [Karakostas, Kinne and van Melkebeek, Lemma 1](https://pages.cs.wisc.edu/`dieter/Papers/r-monotone.pdf#page=6) address a single fixed Hamming layer. Here the fresh inputs range over two live weights and all original data words remain available.

Program and local searches used tested pairs, pivot guards, direction vectors and shared replacements. Public searches included slice functions, negation and pseudoforest orientation. The academic index covered S2AG CS v2 dated 10 November 2026 with citing years from 2020, Crossref to arXiv through July and arXiv metadata through 25 December. Some vectors were stale. I checked incoming and outgoing records for the orientation preprint and conference identifiers, Dunne's chapter and the two slice references. The local graph lacked outgoing edges for those identifiers. I used the direct orientation statement, the published slice abstract and the later lemma. Dunne's original proof was not independently checked. These comparisons make no priority determination.
