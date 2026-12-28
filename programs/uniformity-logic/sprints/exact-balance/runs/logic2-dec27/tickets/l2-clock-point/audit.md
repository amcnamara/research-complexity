# Evidence and limits of the transfer

CLOCK · [Result and waiting control](point.md) · [Every horizon](batch.md) · [Common bit](residue.md)

**Status.** Candidate derivations for the decision obligation under the exact fixed layout. The quantifiers are over one deterministic machine for each existence statement. The exponential bound on word-length queries and the polynomial bound on unary batches include listing, every call, all reads, arithmetic and output. Every promise has common constants and a common onset. The implied batch controls mean absolute error over positions **separately** at each sufficiently large power of two. Its answers need not agree across horizons.

## Shared evidence and changed conclusions

* [The original CLOCK test](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#transfer-to-one-graph-size) and [the layout check](https://github.com/amcnamara/research-complexity/blob/3d7716e17bb40eb0935bfe503e2a9d3b9e0b287c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-layout/review.md) fix the index, invalid codes and exact polynomial position. The graph image is an assumption of the batch comparisons. No new graph compilation or claim of priority for that image is involved.
* [The prefix windows and right-edge placement](https://github.com/amcnamara/research-complexity/blob/7a8ec2e40dd724bdea53082bfa275ed605f4f07a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/census.md), [DECIDE's power-rate proof](https://github.com/amcnamara/research-complexity/blob/ddd15b13c4e46fdd42beb96066d3bc0491b0c94a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-rate/rates.md) and [its review](https://github.com/amcnamara/research-complexity/blob/e101a50bc3747b7523f231976cd149f8dc987b3f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-rate/review.md) supply extraction, exact short histories, clipping and placement. In those implications a positive power saving can absorb polynomial factors in the logarithm. Here we retain the literal price $`2^{-k}`$ in the fraction errors, use a precision depending on $k$ and sum with room to bound a first moment. A semantic count would lose distinct prefixes of the index band. A count of all binary strings would destroy the convergent tail.
* [The bit test](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/bit.md) and [its review](https://github.com/amcnamara/research-complexity/blob/6e6b2b3e948abc3e4789691e9284bd4769541ae2/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-bit/review.md) give the population argument and the existential test of a specified number of successes. [The shell comparison](https://github.com/amcnamara/research-complexity/blob/fe49b77c93c24cb32c90f7ce7ee544ca8d4f69b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-shell/shell.md) and [its review](https://github.com/amcnamara/research-complexity/blob/6ccfbedc43d44179fba6ece521f7cf8bd3cf1933/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-shell/review.md) use a sum over horizon exponents, with [explicit copies](https://github.com/amcnamara/research-complexity/blob/fe49b77c93c24cb32c90f7ce7ee544ca8d4f69b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-shell/lengths.md#moving-the-test-within-the-allowed-unary-length) for certain moves between lengths. [The critical estimate](https://github.com/amcnamara/research-complexity/blob/d3071c7f6fefe476c6b5a1b960767eb9b6caca3c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-deficit/critical.md) already gives a pointwise **fraction** estimate. The gain proved here is for every **prefix batch horizon**. The [shorter loading proof](point.md#a-simpler-loading-bound-suffices) needs only [the individual probes](https://github.com/amcnamara/research-complexity/blob/242f9edc38ab63f11f1f432c670230e6501ef736/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-payload/capacity.md) with a different block size. The bit restriction on a known initial symbol uses [the earlier split](https://github.com/amcnamara/research-complexity/blob/242f9edc38ab63f11f1f432c670230e6501ef736/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-payload/shell.md#keeping-the-promises-when-only-half-the-words-load).
* Compare [PRIOR's one-table, two-length proof](https://github.com/amcnamara/research-complexity/blob/69ae7622a47c0fd22e3cd7c13768db5643584959/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-rates/mixed.md#pay-for-the-description-and-subtract) and [the two-delay proof](https://github.com/amcnamara/research-complexity/blob/ddd15b13c4e46fdd42beb96066d3bc0491b0c94a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-rate/gate.md). The congruence in [equation (12)](residue.md#separating-lengths-before-taking-a-difference) makes shorter inputs negligible and excludes longer ones entirely. It costs only logarithmically many bits in the exponent of the deadline, handles immediate and final-tick success, and does not require exact physical waiting. The optional difference shifts by the full modulus. It is unnecessary for the stated error. With the common padded width, **one** batch contains enough information for all requested tables and all requested deadlines at length $r$.

Independent review should check the uniform grid size in (3), the literal first moment in (5), the last partial bin, the one-sided joint history check, the new width after padding, and the use of the entire error budget in (13). No previous verdict is a review of these deductions. A stronger reverse would have to handle widths and extra deadline bits proportional to $`\log_2 R`$ or find a way to exploit the permitted exceptional lengths at that width. At this scale the direct window factor $`2^{3K}`$ alone can exceed the entire prefix saving. This calculation is a limitation of this estimate.

## Closest external statements

* [Goldsmith, Ogihara and Rothe, *Tally NP Sets and Easy Census Functions*, Information and Computation 158 (2000), pp. 38–39, Theorems 3.4 and 3.5(1)](https://www.cs.uky.edu/~goldsmit/papers/tallysets.pdf#page=10) characterize exact polynomial-time length censuses for every P language by $`\#\mathrm P_1\subseteq\mathrm{FP}`$ and for every NP language by $`\mathrm{spanP}_1\subseteq\mathrm{FP}`$. Here the observable is one ordered image with additive error, and a word counts once even with many histories. A transformed table is charged for its actual bit length at each input.
* [Gurevich and Shelah, *Nearly Linear Time* (1989), section 3, Theorem 2, p. 113](https://shelah.logic.at/files/130101/277.pdf#page=6) identify the nondeterministic nearly linear random access and multitape language models. The [earlier comparison](https://github.com/amcnamara/research-complexity/blob/69ae7622a47c0fd22e3cd7c13768db5643584959/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-rates/comparison.md) explains the use of a fixed verifier. We use an explicit shared row list with a near-linear sweep bound, plus separate charges for syntax, initialization and inclusive deadlines. Language simulation alone does not give the common width here.
* [Dixon, Pavan and Vinodchandran, *Promise Problems Meet Pseudodeterminism*, March 2021 version, Theorem 3.1, pp. 5–7](https://arxiv.org/pdf/2103.08589v1#page=5) relate solving probabilistic promise problems in BPP and pseudodeterministic approximation of acceptance probabilities of Boolean circuits. Compare their use of threshold queries. Here evaluation at a sampled word means existence of a legal history, and the estimator must be deterministic, with no supplied randomness. The sample is an entire population of words with an explicitly proved pairwise law.

I searched the shared program and historical indexes and the academic graph for prefix errors, sparse exceptions, tally and census functions, rate transfers, simulations and sampling, and checked primary statements online. Searches included title variants and samples of references and forward citations, including the [census preprint](https://arxiv.org/abs/cs/9809002) and [journal entry](https://doi.org/10.1006/inco.1999.2810), [nearly linear time](https://doi.org/10.1007/3-540-51237-3_10), the promise preprint and [two-point sampling](https://doi.org/10.1016/0885-064X%2889%2990015-0). Snapshots were S2AG CS v2 of 10 November 2026, Crossref links of July 2026 and arXiv release 316 with metadata through 25 December 2026. Some historical vectors were stale, citing work in the CS slice starts in 2020, and some identifiers had no lists. I could not verify the full sampling article via its publisher here or a distinct journal version of the promise preprint. The [sampling calculation](batch.md#a-joint-budget-for-source-bits-and-precision) uses its own proof. No unchanged implication was located in these checks. Priority remains open.


## Reproduction

Use standard-library Python and the pinned Lean 4.19.0 from the repository root. The Lean path below uses the local Mathlib build.

```sh
set -e
t=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets
for f in clock-point/tail clock-point/residue clock-payload/payload clock-payload/shell decide-bit/controls decide-shell/controls clock-deficit/bank clock-deficit/tag check-rate/positions
do
  python3 -B "$t/l2-$f.py"
done
(cd lean
 export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
 for f in clock-point/Tail clock-point/Filter clock-payload/Guard decide-bit/Projection clock-deficit/Bank check-rate/Window
 do
   "$HOME/.elan/bin/lean" --trust=0 -j1 -DwarningAsError=true "../$t/l2-$f.lean"
 done)
```

Use the [original payload code](https://github.com/amcnamara/research-complexity/blob/242f9edc38ab63f11f1f432c670230e6501ef736/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-payload/payload.py) for this extra check at eight cube sizes. The counts price the payload fields alone. They check rank endpoints and cost comparisons. They exclude the full controller overhead, which is bounded by hand.

```sh
python3 -B - <<'PY'
import runpy
from fractions import Fraction as F
f=runpy.run_path("programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-payload/payload.py")
print("B,K0,J,p,w,payload row bits,first and last assignments")
for k in [2,3,4,8,12,16,24,32]:
    B=k**3
    cap=B.bit_length()
    p,w,counts,atoms=f["code"](k, cap)
    assert 3*k <= w <= (5+2*cap)*k
    assert F(53,100)**(cap+1)*2*k < F(1,2)
    assert all((n.bit_length()-1)*w <= s*p for s,n in counts[-1].items())
    for rank in (0,2**p-1):
        cells = f["encode"](rank,k,cap)
        assert f["decode"](cells,cap)==rank
        assert sum(map(f["atom_cost"],cells)) == w
    print(B,k,cap,p,w,((B+p-1)//p)*w, "ok")
PY
```

| Evidence | Checked scope |
|---|---|
| [Tail.lean](Tail.lean) | Strict grammar constants, adaptive price and finite weighted sum, floor margins |
| [Filter.lean](Filter.lean) | Residue separation, exact shifted sum, shorter population bound, rational root bracket and integer part of the exponent margin |
| [tail.py](tail.py) | 80,611,093,802,451 ordered valid spellings counted by coefficients through 64 bits, 81 budgets, 11,718 subsets, 39 equality cutoffs, 7,575 placements with 3,030 cuts strictly inside the delay |
| [residue.py](residue.py) | 72,000 supplied mixed counts, 58,500 exact subtractions, 23,490 wrong one-step subtractions and 23,490 misses from a one-bit width change at fixed band. Also 36 bins, 12,285 invalid first-quarter tails, 288 sharp single-position errors and 46 waiting comparisons with four larger spike checks |
| Earlier replays | Payload guard and rank, seed population, history projection, shell positions, bank guards and masks, tagged thresholds and disjoint windows. These included 4,926 small ranks, 10,454 readouts including 1,650 nonmonotone patterns, 112,336 recovered slots and 4,428 windows. The eight extra cube sizes all passed. |

The earlier replay directories matched the revisions linked above. Lean reports only `propext`, `Classical.choice` and `Quot.sound` across the cited checks. The scripts use finite coefficients, specified counts, traces and arithmetic. They never seek accepting histories. The complete compiler, interpreter, limiting estimates, uniform total costs and both transfers are hand arguments. The statements do not depend on a finite experiment for their asymptotic validity.
