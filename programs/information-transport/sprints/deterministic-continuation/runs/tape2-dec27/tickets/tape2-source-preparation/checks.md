# Fast preparation and the probability of a common replay

**SOURCE · candidate evidence for [source](../../../../../../OBLIGATIONS.md).** Eight fixed exact readers can finish the controlling observations in $`o(BQ)`$ **steps from blank on every input of the target lengths**. Under the original planted marginal, the probability that any nearby opposite verdict can preserve the observations on all eight is

```math
2^{-\Theta_\mu(q^3/m)},\qquad
q=\lfloor(\log_2 Z)/2\rfloor-8,\quad Q=2^q,\quad m=\lfloor\log_2 q\rfloor .
```

This gives a fast obstruction to any high-success joint replay law. The exception is real. These eight readers do not exclude every change on every reference. A shared lower bound on actual decision time with different histories remains open.

## Decision

Use binary logs and the [unchanged source and machine](cost.md#parameters-and-observations) with $`N=2^n`$, $B=N/2$, $`F=0^B`$, fixed rational $`0\lt\mu\lt1/8`$, $`S=\lfloor N^\mu\rfloor`$, $`Z=S\lceil\log_2 S\rceil`$. Each reader has a common history on the two words through advancing off $F$. Compare the departure tile of each suffix advance and the ordered rightward marker crossings in two dedicated states at each work tile boundary. Keep the radius $33Z$ throughout. The descriptions precede arbitrary fixed $`c_i\gt0`$ and $`w_i\ge1`$. On all sufficiently large even $n$, the reports finish before each reader's own $`c_i BQ`$ step budget. Within a pair use the same partition per reader into intervals of at most $`w_iQ^2`$ cells.

| Experiment | Nearby genuine NOs |
|---|---|
| [Through marker arrival](controls.md#a-common-change-until-arrival), all eight | At least $`2^{16Z}-2^{8Z}`$ on every planted reference |
| [Through the horizon](controls.md#one-reader-through-its-full-stop), separately per reader | At least $`2^{16Z}-2^{8Z}`$ each outside a common mass $`2^{-\Omega_\mu(Q^2)}`$ |
| [Through the reports](uniform.md), all eight together | None outside mass $`2^{-\Omega_\mu(q^3/m)}`$, even with unrestricted replacements |
| [The adverse subtable](exceptions.md#an-exception-with-genuine-nearby-nos) | On mass $`2^{-\Theta_\mu(q^3/m)}`$ at least $`2^{30Z}-2^{8Z}`$ match all eight, even at individual work edges |

The first two controls use suitable grids and allow separate planted donors. The last two rows concern just the two specified observations. For any pre-machine pairing with the prescribed marginal and opposite labels, the sum of the eight replay failure probabilities is at least one minus the displayed exceptional upper bound. A growing list containing these readers cannot have vanishing failure probability on each fixed reader. In particular no exceptional seed allowance exponentially small in $Q$ per reader suffices to give such a law.

## What changed

The [earlier construction](https://github.com/amcnamara/research-complexity/blob/e9e397f574b6a8619ce056768e677591fc1ca4a2/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-coupled/checks.md) solved the every-reference comparison after separately charging an exponential setup. The following changes remove that cost for the distributional obstruction.

1. [Raw-bit moments](cost.md#exposing-two-kinds-of-checks) at the marker require many changed letters per affected site. A moving arithmetic array keeps the aggregate cost below the budget. [Arbitrary cyclic shifts](shifts.md) still fail, regardless of the work spent choosing them.
2. [Two assignments of rows](uniform.md#two-ways-of-grouping-the-same-rows) make each pair of copies intersect in exactly one row. This multiplies a row lower bound in the first assignment by the bit lower bound on disjoint copies in the second. A graph test up to $`2^{\lfloor9q/16\rfloor}`$ sites now suffices.
3. [Short polynomial descriptions](table.md) meet that test with high probability. The first $`o(Q)`$ input letters of the suffix supply a uniform description. A dedicated reporting gap forces agreement on those letters under the same two observations. The machine uses no external coins or advice. [Local generation](uniform.md#generating-and-placing-every-instruction) counts every repeated copy, hold, displacement, installation and earlier length prediction. Short descriptions that fail the test use the same time bound.
4. [Discarding failed levels in the proof](exceptions.md#discarding-a-failed-level) yields an upper bound matching the exponent from a small explicit pattern of shifts. The physical graph is unchanged. In particular the exceptional-set lower bound concerns genuine accepted and rejected inputs, beyond failure of a combinatorial sufficient condition.

**Remaining test.** For pointwise exclusion a sufficient condition is to produce one successful short description on the single tape in $`O(Q^{16}\mathrm{poly}(n))`$ steps per prediction, or the [corresponding local masks](uniform.md#what-remains). No such deterministic choice has been established here. For a time lower bound the next decision is whether a charge survives allowing honest changes to the advance assignments and marker signals. The [separate motion result for a restricted layout](https://github.com/amcnamara/research-complexity/blob/89772603867c01d1f7b72777ef8f41945cdb37b4/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-pool/result.md) tests later actions under additional structure. Even a full record mismatch does not imply an inexpensive verdict. These readers retain the input for one exact fallback. The only upper bound we use through halt is $`2^{O_\mu(Z)}\mathrm{poly}_\mu(N)`$. No fast outcome on either label follows.

## Prior comparison and verification status

* [Sipser and Spielman, 1996, Lemma 15](https://cs-www.cs.yale.edu/homes/spielman/PAPERS/expandersIT.pdf#page=6) use edge differences and incident constraints to prove distance. The ordered lifts here use two different sizes of local checks and count changed bits and changed rows separately. [Dujmović, Sidiropoulos and Wood, v3, Theorem 2](https://arxiv.org/pdf/1501.05020v3#page=2) construct bipartite expanders with three monotone matchings. [Hsieh, Lubotzky, Mohanty, Reiner and Zhang, v1, Theorem 1](https://arxiv.org/pdf/2504.15087v1#page=3) give explicit constant-degree lossless expanders. Neither statement gives this growing-degree local density test with the required ordered access and tape costs.
* The commuting-offset estimate is [Cavaleri, v2, Definition 1 and Lemma 3](https://arxiv.org/pdf/1606.04293v2#page=5), with [published identifier](https://doi.org/10.1142/S0218196717500382). The conversion to a common family of input differences uses the two particular reports. Polynomial independence is standard, as in [Vadhan, Construction 3.32 and Proposition 3.33](https://people.seas.harvard.edu/~salil/pseudorandomness/basic.pdf#page=23). Compare [Schmidt, Siegel and Srinivasan](https://doi.org/10.1137/S089548019223872X) on tail bounds. The needed factorial-moment inequality is derived in (6). No external graph construction or concentration estimate is assumed.
* The endpoint comparison remains [Cheraghchi, Hirahara, Myrisiotis and Yoshida, STACS 2021, Theorems 1–2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol187-stacs2021/LIPIcs.STACS.2021.23/LIPIcs.STACS.2021.23.pdf#page=3) with the [program calibration](../../../../../../STATE.md). This deterministic obstruction uses agreement of histories. It gives no new lower bound on the fastest exact decision and makes no claim about all guessed paths.

Searches covered ordered matchings, monotone and lossless expanders, small-set density, limited independence and commuting translations. The program and historical indexes, semantic paper search, academic graph and primary texts were consulted. Historical semantic vectors were stale. The offline coverage included the partial S2AG CS release of 2026-11-10, arXiv 316 with updates through 2026-12-25 and July 2026 Crossref to arXiv links. For example the preprint and journal identifiers for Cavaleri gave three incoming S2AG records and no outgoing records. The layout preprint had one incoming Crossref record and no S2AG references. The [1996 DOI](https://doi.org/10.1109/18.556667) was unresolved in that local citation query. These gaps leave priority open. No independent confirmation is claimed.

## Reproduction

Use Lean 4.19.0 and the sibling Mathlib checkout at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. From the repository root run

```sh
r=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27
d="$r/tickets/tape2-source-preparation"
python3 -B "$d/replay.py"
for f in "$PWD/$d/Boxes.lean" "$PWD/$d/Cross.lean" \
         "$PWD/$r/tickets/tape2-source-balance/Rows.lean" \
         "$PWD/$r/tickets/tape2-source-coupled/Sparse.lean"
do
  (cd ../math && export LEAN_PATH=$(printf "%s:" .lake/packages/*/.lake/build/lib/lean) &&
    "$HOME/.elan/bin/lean" -j 2 -t 0 -DwarningAsError=true "$f") || exit 1
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

[Boxes.lean](Boxes.lean) proves the disjoint-run boundary bound for the set of distinct sums, including coincident representations. [Cross.lean](Cross.lean) proves the tag injection, the endpoint double counts and (7) given the stated support bounds. It checks one-step, path and aggregate rank charges with discarded levels and the factor $15$ contradiction under the arithmetic inequalities. In `charge` take $L$ to be the ceiling log of the selected edge count. Rounding adds at most two to the coefficient estimate and fits its strict asymptotic margin. The [row implication](https://github.com/amcnamara/research-complexity/blob/b415faa927c32b52cf0daea514b0f783e55312d8/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-balance/Rows.lean) and [matching layers and path budgets](https://github.com/amcnamara/research-complexity/blob/e9e397f574b6a8619ce056768e677591fc1ca4a2/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-coupled/Sparse.lean) were replayed at their pins. All printed dependencies are contained in `propext`, `Classical.choice` and `Quot.sound`. Graph existence and probability, transfer of the hypotheses to the machines, asymptotics, actual placement and movement, donor and verdict arguments remain hand proofs.

[replay.py](replay.py) enumerates 512 small polynomial descriptions and verifies all distinct triples of evaluations, the factorial inequalities, and 64 descriptions with zero low bits at three names. The four sweep orders match on 65,536 rows. Omitting the outer rotation leaves only 16,384 different tag pairs. The test also checks 320 unused right slots across traversals, 16 protected read cases and nine integer parameter cases. A nonconstant adverse polynomial example uses 16 rows on 8, 12, 12 and 14 sites respectively. The last pair of coordinates share the same traversal, excluding two corners of the possible square. These are finite tests of separate steps. They do not run the asymptotic machines or compute MCSP labels.
