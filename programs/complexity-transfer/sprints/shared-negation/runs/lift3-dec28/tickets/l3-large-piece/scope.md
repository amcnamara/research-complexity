# Residual decision, checks and open width

**Candidate for the circuit obligation.** With the original all-owner direct map on the [fixed labelled host](../../../../SPRINT.md), correctness just where every regional feasibility test passes and at least one vertex has no response gives the following lower bounds. Both use decision on the physical input, including unrestricted access to all raw ports. The lower arguments continue to apply when further correctness is required.

| Required inputs | Lower comparison | Evidence |
|---|---|---|
| Residual direct images, one installation | $`\log_2(2s+1)=\Omega(\ell+P/2^k)`$ | [Large block](large.md) at `2a57189b3bc9e38cb0d47acfc32dd726abadf04b` |
| Same, restricted to any interval spanning $`W\ge C\ell`$ steps in the positive physical weight range | $`\log_2(2s+1)=\Omega(\ell+W/2^k)`$ | [Placement](intervals.md) at `e6eed51c90a6c4e76c4ee1f491e540d25c377726` |
| A full face of independently variable permissions contained in the residual images | Monotone size $`2^{\Omega(P)}`$ with $`\Theta(P)`$ free ports | [Activation](face.md) at `b6c967996f8e5dcee57ae8e75c5613cd22981789` |

Here $s$ counts all physical gates, $k$ counts their NOT gates and $C$ is sufficiently large and fixed. The first two claims use the [crossed-column consequence](crossed.md) at `09a90ce00ebd9c3eb3afab5e1eef6829705369d2` with McGuire's original parameter and the same packing and degree inputs. The last claim instead uses the stated change to the row sampler for a smaller active alphabet. All three proofs are conditional on their indicated source lemmas. The crossing and sampler arguments inspect the external proof beyond its final statement, so a review that assumes only the unrestricted Index conclusion should leave those steps outstanding.

The [remaining decision](../../reports/2026-12-29-000129-remaining.md) at `650a92ed60cd5d5a827a8dcf55d6049786919779` concerns both complete closures restricted to $Z$. Our hard images are contained in these restricted closures. We do not take the upward or downward closure of the images **inside** $Z$ without rechecking membership. In particular, deleting enough permissions can make a local check fail. No word in these tests gets its answer from either projected side of [the earlier union](../l3-projected-budget/budget.md) at `496ffd047fbec9d7ef5a71c5f7fc8cc7779cf20f`. This demonstrates that the residual problem itself can incur the known counting cost. The bound for full separators at the eighth power remains unchanged.

## Earlier tests, failure and comparison

All Lift2 links in this section use `c060812c806717c8acbca153a2de1d39121b3dfc`.

1. **Unrestricted logical columns.** The first failed premise was automatic local feasibility. Flat zero tables at the charged socket obstruct it already on one unit tree. Fixing the first bit of every table makes the defect movable, but exposes two complementary signals for each prescribed socket parity. Parity alone is then easy with positive gates on those signals. The actual lower comparison uses *independent* crossed tables and the full product of coherent rows against them. The additional signed freedom in the physical input is absent, since all variable positions in the map are single positive wires and changed permissions can be essential even on comparable words.
2. **Paying for a spare label.** A preliminary approach covers all full-alphabet rows on $e$ edges by products of subsets of size $`q-1`$. A random product omitting an independent uniform address at each edge covers any fixed row with probability $`(1-1/q)^e`$. Thus $`\lceil(1+e\ln q)(q/(q-1))^e\rceil`$ products suffice by a union bound. Per product restrict the left rows to those addresses and the tables to their entries. A smaller-alphabet DAG would give the corresponding partial root. Join the roots by a binary tree of unions of the row sets times the full table side, paying one copy per product and one fewer new nodes. This loses $`e\log_2(q/(q-1))+O(\log(2+e))`$ in the exponent for fixed $q$. With arbitrarily small allowed expansion the pinned middle-boundary guarantee need not dominate that term. No numerical choice of a stronger graph is made here.
3. **Prior constructions.** [Joint cost](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-joint-cost/host.md#where-these-tests-fail) already makes proper regional tests fail on full-host parity examples. [Coupled groups](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-coupled-groups/joint.md#what-implication-this-excludes) separates the idea of many simultaneous projection tests from correctness on the remaining words. [Hidden layouts](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-hidden-layout/messages.md) includes preprocessing and stronger interface checks. Our result uses precisely the raw regions of the specified two outputs. It does not assert survival of arbitrary preprocessing or of all the interface checks. [Remote](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-remote/flag.md#the-map-on-all-words) already transmits a bit from a distant forced site to enable a whole source face. In the new application one route enters one socket. The active marginal sum carries that bit through the remaining connected graph, with no distribution tree attached at every vertex. The original anchor and all label positions are fixed. The [halving rule](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/independent.md#eliminate-one-shared-not-on-half-the-blocks) is reused with the checked gate cost.
4. **Scope of comparison.** The previous [PREFIX test](../l3-prefix/prefix.md) at `77502b1a38b160fc759a7eb50fb447cf271af927` concerns universal claims about minimizing transcripts. No such concentration is used here. The present lower bound remains compatible with a growing saving. Hardness of deciding all weights does not prevent an inexpensive monotone continuation on each of several much narrower intervals.

## Verification

Using the pinned Lean 4.19.0 toolchain and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, [Active.lean](Active.lean) at `ab95cd3fa8a72ca13796479195e4004e59a4dd6d` checks the following at trust zero with warnings fatal.

| Declaration | Axioms reported |
|---|---|
| `LargePiece.active_part` | `propext`, `Quot.sound` |
| `LargePiece.active_everywhere` | `propext`, `Classical.choice`, `Quot.sound` |
| `LargePiece.both_values` | `propext` |
| `LargePiece.sampler_miss` | `propext`, `Classical.choice`, `Quot.sound` |

The formal propagation assumes the forced root sum, matching cells and paths in the connected graph. The numerical lemma verifies the new probability bound. I read the relevant declarations in the [external release](https://github.com/shmcg/lifting/tree/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG), including the sampled sections, per-request step, assembly, thinning and row sampler. I did not build the separate Lean 4.29 release or formalize the modified sampling or restricted-column simulations. These applications, embedding, placement, circuit accounting and asymptotics are hand proofs. Independent review is outstanding.

[Finite checks](finite.py) at `e6eed51c90a6c4e76c4ee1f491e540d25c377726` use a triangle. For two-bit strings the 16 crossed tables have 4, 8 or 12 ones out of 16. All 4,096 triples give the three single defects and the triple defect. With two active labels and a separate inactive label, direct enumeration gives identical supported coefficient sets on both sides of the activation construction. There are 64 supports and 2,553 accepted words out of 4,096, of which 156 have no coherent logical row. All twelve free positions are essential. All seven proper observations of three path interiors admit a change outside that observation. The exterior count check covers 33,649 choices up to nineteen positions. These are finite controls only.

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-large-piece
python3 -B "$d/finite.py"
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Active.lean")
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

## Discovery coverage and next decision

I searched the published program index, older local records and vectors for crossed Index, nonconstant tables, movable defects, activation and overlap. The history index was stale. I checked the public proof and searched academic titles for polynomial calculus lifting and Tseitin lifting. The index did not identify a separate preprint or publication identifier for the fixed-parameter release. For graph and width controls I checked both citation directions including `1812.11562`, `1901.09349` and `10.1109/CCC.2003.1214424`. The local snapshot reported S2AG CS v2 dated 10 November 2026, Crossref to arXiv through July 2026 and arXiv metadata through 25 December 2026. Historical references and edition matches were incomplete. Priority is open. The crossed gadget, sampling argument, depth-first search method and moving defect all have the cited predecessors.

**Proposed next test.** Require one polynomial degree on all middle intervals of width $`w\to\infty`$ with $`w=o(\ell)`$ on the free permission cube, already for its connected inner graphs. The literal rank translation makes each such test necessary for the corresponding physical weight scheme. The large-window proof spends order $`\ell`$ positions to make one block hard beyond the cap. A smaller-window obstruction must address this cost or find a way to use additional free variables within the same window.
