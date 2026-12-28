# Replay, attribution and limits

The [application](cover.md) and [gate ledger](gates.md) are hand derivations. They use the [cube reconstruction](merge.md) for the generic price. The common rank circuit also works directly. No independent verdict on this application is claimed.

## Reproduce from the checkout root

```sh
ticket=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-merge
python3 -B "$ticket/replay.py"
python3 -B "$ticket/cover.py"
(
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  cd lean || exit 1
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$ticket/Alternation.lean"
)
node graph/github_math.cjs "$ticket"/*.md
```

[Alternation.lean](Alternation.lean) passed with Lean 4.19.0 and Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Given prefix monotonicity for the producer bits, `lex` gives the ordered codes. In `necessary` the Boolean parameters say which coordinates are required. Agreement of the NOT inputs is forbidden on any step with a required falling bit. The conclusion pays $m$ transitions per required coordinate on the $2m$ steps. In `overlap` an unchanged word requires double rejection at that source. The conclusion bounds the total number of steps by the code range and these exemptions. The axiom reports for both use `propext` and `Quot.sound`. The rounding lemmas `extra` and `splitCap` additionally use `Classical.choice`. The circuit interpretation, graph, chain construction, physical prices and asymptotic absorption are outside Lean.

[replay.py](replay.py) tested 365 circuit pairs with the exact-total implementation. [cover.py](cover.py) passed the following checks.

* All 4,096 list inputs on a triangle of groups, starting at list membership bits. Each group has two boundary coordinates. The three blocks start at zero, one and three. The test executes the signed insertion gates and width-two recursion with all masks packed in parallel. A separate enumeration of all crossing assignments checks the result on the affine hulls. The selector is simulated separately on all ranks and applied to the packed inputs. Including the AND, separate layouts cost 246,033 gates and the direct pair costs 124,472. These numbers exclude any original port-to-list builder.
* A chain of 15 live negatives on the complete graph of order five. Three groups give $D=16$. A single nonconstant table at a crossing incident to the charge suffices. Each actual port word is checked against the column. Each list is enumerated and checked to be a subcube of the predicted dimension.
* All 255 even $D$ from 6 through 514, covering 16,767 blocks. The checks include the physical selector, gates between NOTs, guarded answers, sample joins and cost comparisons on a cycle of groups. On all even $D$ from 14 through 130 the refined test checks every permitted number of joins, 1,107 cases, including the exact fall count on block representatives.

None of the small hosts is used as the fixed asymptotic graph.

## Source comparison

* The full-cube price and the AND rule already appear in Lift2's [two-stream construction](https://github.com/amcnamara/research-complexity/blob/376173076427d400927457c27e42f0d2fa67efbf/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-two-streams/comparison.md) and [cap calculation](https://github.com/amcnamara/research-complexity/blob/8c8d126e2a26f4c9be561edd6614db2169bf385a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-two-streams/price.md). The [second presentation](https://github.com/amcnamara/research-complexity/blob/b3e594d4b29af8a2a47a259eec48e72aee1f860a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-pair-credit/compose.md) supplies the exact-total variant. Count this once. The additional arithmetic here isolates the repeated gates and prices a specific cover. The old parity example already shows the extra NOT can matter on arbitrary outputs.
* [Fischer, Lectures on Network Complexity, June 1974, revised April 1977 and April 1996, Theorems 4.1 and 4.3](https://engineering.yale.edu/application/files/8117/3688/9867/tr1104.pdf#page=16) gives Markov's system formula and a separate size estimate at the full input inversion allowance. The system formula already explains the falling-step obstruction without controlling size. The [Beals, Nishino and Tanaka journal abstract](https://epubs.siam.org/doi/10.1137/S0097539794275136) prices full inversion. With $`P=2^H`$, that strategy takes $H+1$ NOTs. Neither reference by itself supplies the smaller physical allowance in the cover. The proof here needs neither result as a premise.
* [Kardeş, arXiv v1, submitted 30 November 2026, Lemma 5.1 and Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) handles clipped Hamming weight intervals by a width-dependent estimate and gives fixed savings in polynomial size. [Lift2's rank calculation](https://github.com/amcnamara/research-complexity/blob/0a2da9124592e0ddc1f568b36a2af4256162a328/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-170342-rank-budget.md) and [split review](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-split/review.md) already provide the rank recursion and the sixteen-saving bound. The alternating assignment, live negative chain, paired price and double-rejection test address a more specific question about sharing.

I queried the program and cumulative indexes, including semantic search, for serial pairs, inversion complexity, shared negations and alternating negatives. I checked academic titles and both citation directions for `10.1145/320941.320945`, `10.1007/3-540-07407-4_9`, `10.1109/T-C.1972.223425`, `arXiv:2612.00464` and `10.48550/arXiv.2612.00464`. The first three returned 11, 4 and zero S2AG citations and no outgoing references there. The last two resolved to one preprint with five selected OpenAlex citations and no S2AG match. The snapshot includes S2AG CS v2 of 10 November 2026 with citing years from 2020, Crossref to arXiv from July 2026, arXiv metadata through 25 December and a 26 December OpenAlex update. The local historical index and DOI vectors reported staleness. I checked the Yale and arXiv primary statements online. I did not resolve the original and translated Markov editions, the 1972 network paper or the Springer proceedings version against the lectures. The ECCC TR26-361 download returned a maintenance page. Priority remains open.

**Next discriminating test.** On the original coarse partition, try to realize the first sufficient number $`B-2^k`$ of double rejections at $`P^8`$ without a width-eight computation per join. A proof from the lower bound alone cannot do this. Even such a result would concern a constrained pair. The sign itself may dispense with the two outputs.
