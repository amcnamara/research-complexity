# How many actual cells expose a false square history?

REALIZE · [realization](../../../../../../OBLIGATIONS.md) · candidate · hand argument with specific Lean checks

**No fixed level suffices.** With the scan details fixed in [the universal proof](universal.md), one fixed blank machine from the published CLOCK construction has rejected sides that pass all joint marginal tests up to a constant times $`s^{1/d}`$. The power $d$ is exactly the exponent of its outer timer. A matching order suffices on every rejected side. No graph or complexity premise is needed for the square result.

Use actual coordinates of the prescribed side $s$, including the cuts at column and row zero. Observe the full indexed history letters. For **all** sets of at most $k$ cells impose exact agreement of probability laws on every common restriction and forbid each local violation on every containing set. Fix maximum rule arity $r$ and require $`k\ge r`$. On a rejected side $`K(s)`$ denotes the least level at which these laws are impossible. An accepted side has point masses from one history at every level.

| Fixed machine | Bound on rejected sides | Reason |
|---|---|---|
| Deterministic blank control | $`K(s)=r`$ | Initial fields and joint instructions propagate at the base level. |
| [Two-mode tape construction](streams.md) | $`K(3N+5)=\Theta(N)`$ for all large $N$ | The other mode accepts exactly sides $`3N+6`$ for positive $N$. For arbitrary machines conditioning on a tag per row costs at most $s$ levels beyond $r$. |
| [Unary universal clock](universal.md) | $`K(s)\le r+1+\lceil s^{1/d}\rceil`$ always, $`K(s)=\Theta(s^{1/d})`$ on an infinite sequence | One conditioning fixes the unary guess. All subsequent branching is charged to selecting inner instructions. The lower bound uses one fixed empty-input rejecting table and all sufficiently large unary deadline fields. |

## Why the gap survives

A bit is written once and read once. Odd total parity at the writers and even total parity at the readers are incompatible. On a bounded number of tapes the two endpoint lists can nevertheless describe an expanding graph, because each colour is an increasing partial matching. The machine never has to construct this graph. Every candidate schedule rejects by parity, and the special schedules are used only to define the probabilities.

For each observed edge set hide one parity failure in the large surviving component. Moving the failure off the observed edges preserves the number of full assignments giving **each** observed pattern. This gives equality of probabilities. Observing a whole star forces its equation. A physical cell, including its full row tag, is a function of boundedly many edge bits, even when the cell is on the far side of a tape from the current heads. This last bound is the substantive implementation condition for the universal test. Read [the block-boundary argument](universal.md#locality-at-a-physical-tick) for how it handles full scans and repeated reads. It is independent of the claimed cost of any method of finding the laws.

This asks about a growing set of observations. With alphabet size $q$, the laws for level $k$ have
```math
\sum_{i=0}^{\min(k,s^2)}\binom{s^2}{i}q^i
```
individual probability entries in full tables. No sampling error is permitted. The [previous inventory obstruction](https://github.com/amcnamara/research-complexity/blob/a2156cbd64a4e30f4641fcef277c51c51894c85f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-relax/result.md) concerned fixed arithmetic conditions on unindexed counts. Neither argument supplies a common integral histogram simultaneously realizing these marginals.

## What this excludes

For [the specified named graph balls](graphs.md) use the exact one-isolate compiler with $`n=2cs^2`$, and at most $`(2R+1)^2`$ cells per observed induced ball of radius $R$. This retains the singleton ballots with fixed winning names by relabelling. It gives false positives through a positive constant times $`n^{1/(2d)}`$ names for the universal family even when each observed set has to extend to one honest graph before checking the missing votes. The graph conclusion uses the particular port geometry and the exact soundness direction at **every** size. A different recoding has a separate conditional corollary. The square upper bound uses its coordinates.

These findings exclude exactness of this family of joint tests. The rejected universal frames themselves can be recognized by their fixed prefix and all-ones suffix. The two-mode spectrum is elementary arithmetic. The result imposes no time lower bound on a size-only inspector and makes no claim about equality of complexity classes, every implementation with the same spectrum, or a gap on each hard reduction image.

**Next decision.** Challenge the transfer at a physical scan tick, especially a skipped record, a comparison at a head, a buffer swap or a holding tick. One unbounded dependency in a claimed letter would break this particular proof. The matching upper and lower bounds and the graph transfer await independent review. The [layout review](https://github.com/amcnamara/research-complexity/blob/3d7716e17bb40eb0935bfe503e2a9d3b9e0b287c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-layout/review.md) and [historical compiler review](https://github.com/amcnamara/research-complexity/blob/fc49d11bdf3fbabbffe70ac59fdcfda44104bbb5/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-squares/review.md) concern earlier premises.

## Comparison and priority

* [Thapper and Živný, section 7 of the general-valued CSP paper, Theorem 7.1 and Lemma 7.4](https://arxiv.org/pdf/1606.02577#page=33) give joint Sherali–Adams laws on torus instances with vertex and edge variables for side greater than twice the level. Their equations (27)–(29) are on the torus. Here the contradiction has to occur in one finite blank machine with specified initial, indexed update and final conditions. [Håstad, FOCS 2017, Lemma 3.2 and its proof](https://ieee-focs.org/FOCS-2017-Papers/3464a097.pdf#page=3) use an unobserved path to move an inconsistency for local extension. Compare [the revisited grid argument, Lemma 2.3](https://arxiv.org/pdf/2209.05839#page=8). We need preservation of all event counts in the passage to the clock.
* [Bourgain and Yehudayoff, Theorem 0 and its discretization](https://arxiv.org/pdf/1108.2555#page=2) give the ordered expansion used for every size. [Dujmović, Sidiropoulos and Wood, Theorem 2](https://arxiv.org/pdf/1501.05020v3#page=2) give an infinite family using three increasing matchings. Thus **four** tapes including the identity tape suffice for the linear control on an unbounded subsequence. For each available $N$ use the least $a$ with $`2^a\ge3N+4`$. Then $`2^a\lt2(3N+4)`$, so the same order follows on an infinite universal subsequence using a four-tape **described** table. The universal physical tapes are a separate count.
* The parity method, ordered expansion and local marginal formalism are prior. The proposed deductions combine a linear stream schedule, the constant dependence bound for the fixed simulator and the upper bound from branching. I found no independent verification of this combination. Priority remains open.

I checked the program and historical search indexes, semantic paper matches, academic titles, references and sampled citing papers. Terms included Tseitin grids, Sherali–Adams local distributions, monotone expanders, Cook–Levin and clock histories. I followed the preprint and publication identifiers for the CSP and two expansion papers, including [the CSP paper](https://doi.org/10.1137/16M1079245), [monotone expansion](https://doi.org/10.1145/2213977.2214073) and [layouts](https://doi.org/10.4086/cjtcs.2016.001), and compared the [FOCS](https://doi.org/10.1109/FOCS.2017.18) and [journal](https://doi.org/10.1145/3425606) identifiers for Håstad. Locators in the claims refer to the linked PDFs. The local FOCS lookup missed, and the monotone expansion record lacked forward edges. A broad abstract search exhausted its temporary database budget, so I used the title, identifiers and direct source checks. Coverage includes the November 10, 2026 CS snapshot with citing years from 2020 and abstracts from 2018, Crossref links from July 2026 and arXiv release 316 with updates through December 25. The historical index was stale. Edition coverage and citation search are incomplete.

## Verification and replay

[Transport.lean](Transport.lean) works over bits modulo two. It proves the event-count bijection along a path, the observation budget, equal numerators and denominators for every small output pattern under nested observations, and the star equation when the defect has a surviving incident edge. The hand inputs include connectedness, a nonempty fibre, nested large components and the locality of the output letters. [Budget.lean](Budget.lean) checks the move counts and residues, floor deadline including equality, suffix and branch bounds, the cut arithmetic for expansion at least $`1/Q`$, and the tail and isolate accounting. Neither file formalizes the machine, expander existence, compiler or full theorem.

For replay from the repository root use Lean 4.19.0, build `6caaee842e94`, and the local Mathlib build at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. All printed axiom lists are subsets of `propext`, `Classical.choice` and `Quot.sound`.

```sh
D=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals
node graph/github_math.cjs "$D"/*.md
(
  cd lean || exit
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  for file in Budget Transport
  do
    "$HOME/.elan/bin/lean" --trust=0 -j1 -DwarningAsError=true --stdin < "../$D/$file.lean" || exit
  done
)
```
