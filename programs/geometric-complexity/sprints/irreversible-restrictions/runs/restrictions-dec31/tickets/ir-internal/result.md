# What does one internal repair actually cost?

**RESTRICT · [signed](../../../../../../OBLIGATIONS.md) · author candidate · unrestricted rates Open**
[Brief](../../../../SPRINT.md) · [Preceding handback](../ir-minority/result.md) at `8be8fb880225435466488cd68ab1913381ec0090` · starting main `6b7f44b394a031097f2f9ab7556214ca2c382f9d`

## Decision

One missing input to a comparison can require $`\Theta(m^2)`$ new nonlinear readings relative to the proposed surviving signals, even on an actual all-price support graph of size $`(1+o(1))G(m)`$. Reassigning existing slots can supply new readings. The necessary number of **extra gates** at a true minimum remains open.

There is an explicit internal correction rule. Its next test at a minimum is whether a block of comparisons can recover enough independent desired readings for each new direction outside their span. Failure at a record requires a single partial graph where every extension has poor yield. This changes the test from counting the number of signals requested to proving that the signals can be generated from earlier ones. It does not establish the required yield.

## Construction and net price

Use the homogeneous limit of the unrestricted graph on real prices for all singles and pairs. Allow arbitrary signs, skips, depth, fan-out and complete redesign. Keep one spanning list of weighted completions, one selected sublist and one child input space with $`n=m-k`$ and $`k=\lceil2\log_2(m+1)\rceil`$. At a physical gate strict $t$ times and strictly positive $s$ times the proposed operation on its current input $v$ is $`(1-t)[v]_++sv`$. The [preceding calculation](../ir-minority/mixture.md) gives $`Q=\Omega(m^2/\log m)`$ positions with $`t=1`$ for one sublist before charging corrections.

[Internal (1)–(5)](internal.md) at `ab0afd75df93e8a63ed03f87f74486982b46e725` sums all the errors through the linear paths. Supply only the resulting inputs of proposed comparisons and the final scalar, allowing altered branches and omitted comparisons. A more flexible version stops as soon as the scalar is available. Its cost for one graph is

```math
 M'=b_0+d+\rho-\ell+e .
```

Here $`b_0`$ pays for common preprocessing. The proposed hinge values have dimension $d$ over the available inputs, the transmitted demands add $`\rho`$ dimensions and $`\ell`$ dimensions of that joint space remain unused. The term $e$ pays for independent directions outside it. Every comparison takes an available linear combination and creates one positive part. The proof gives a construction in generation order. It never awards a saving just for a linear dependence on a function that still needs to be computed.

Compare $`M'`$ with the original $`M=G(m)`$ even if a preliminary redesign changes the count to $P$. For $`\Delta=M(1-f(n)/f(m))`$ one needs

```math
 Q+(P-Q-d)+\ell-\rho-e-b_0-(P-M)\ \ge\ \Delta .
```

No branches of the restriction tree are added. At a failed record the displayed inequality must fail for every such child.

## A test that could change the rate

[Progress (6)–(8)](progress.md) at `fd447372d38e17469fd43a50aa2836fba0e89ee4` gives a local sufficient condition. Use the space $W$ of proposed surviving hinges and the scalar over the available input span $L$. Its dimension $`T`$ over $L$ is at most $`P-Q+1`$. Reserve an integer $`B\ge1`$ with $`b_0+T+B\le M-\Delta`$. In a partial graph let $i$ count independent available readings in $W$ modulo $L$ and $e$ the dimensions outside $W$.

If the child fails, **one** generated space with $`Te\le Bi`$ misses the scalar and satisfies $`T\Delta e\gt B\Delta i`$ for every strict enlargement, allowing arbitrary additional comparisons. In particular there is no sequence starting there that uses one outside dimension and recovers $`\lceil T/B\rceil`$ new independent desired readings. Conversely it suffices at each incomplete state in budget to give such a block, a new in-space reading, a favorable larger block or an affordable finish. This pays for every helper once and can change the input to every later comparison.

At $`P=M`$ without extra preprocessing one can use $`B=\lfloor Q/2\rfloor`$ when $`\Delta\le Q/2-1`$. The following conditions are sufficient with that choice. Each requires local progress as just stated.

| Target | Required growth on the same child |
|---|---|
| Near cubic | The known $Q$ suffices at record lows tending to zero. The requested yield per outside direction is $`o(m/\log m)`$. |
| Cubic | With $`Q=\Omega(m^2)`$ the requested yield would be $`o(m)`$ at those records. |
| Every fixed $`A\ge4`$ without bound | With $`Q=\Omega(M/\log m)`$ the yield is at most order $`\log m`$. Then $`AkM/m=o(Q)`$ for each such degree. |
| Fixed fraction | With $`Q=\Omega(M)`$ at every large minimum a constant yield would pay for deleting $`Q/4`$ and permit iteration to half size. |

The first missing implication is a favorable block or affordable finish at the common partial graph for at least one choice of representation, list and proposals at each record. The stronger coverage assumptions also remain open. A concrete reopening test is to use the first unavailable gap in [internal (3)](internal.md#2-sum-the-errors-before-requesting-any-signals), exploit freedom on its nonpositive region, and show how its correction also makes enough independent later hinge values available.

## Strongest failure and escape

Bypassing the [old erasure](../ir-minority/erase.md) restores the first old gap at zero additional cost. A subsequent pair of comparisons can still lose a hinge. [The simplex test](simplex.md) at `26ce98870916f9e00859390e4da3a1092de5822c` makes this happen on a generic pair from a spanning list. One internal signal suffices to correct the last comparison and its direct bypass together at every price. Yet every scalar realization needs at least $`R=\binom{\lfloor n/2\rfloor}{2}-1`$ independent comparison readings outside the proposed space. This is sharp and does not require preserving any inner wires. At a specified partial graph fewer than $R$ new dimensions make zero progress toward the one remaining desired direction.

The construction adds $`6(D_m-D_n)+4D_m+2R+3`$ parent comparisons. Its corrected child as displayed costs **more** than the original minimum. A local identity applied first removes the two hits per tree node. The whole wrapper can also be discarded. This rules out a cheap repair guarantee based only on the rank of the requested signals on supplied graphs. It leaves the scalar price under optimal rewiring, other sublists and true minima undecided.

**Separate verdicts.** For $G$ there is no qualifying rate change beyond the [reviewed baseline](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79`. The two-lift quantity $V$ is also Open. This proof uses sequential positive parts and supplies no corresponding operation on arbitrary real lift fibers. No class conclusion follows.

## Attribution and checks

* [Golovnev, Hirsch, Knop and Kulikov, MFCS 2016, Definition 4 and Theorem 5](https://drops.dagstuhl.de/storage/00lipics/lipics-vol058-mfcs2016/LIPIcs.MFCS.2016.46/LIPIcs.MFCS.2016.46.pdf#page=8) and [ECCC TR16-119, Theorem 2](https://eccc.weizmann.ac.il/report/2016/119/download/#page=8) use disjoint stable Boolean inner blocks. Fixing outside a designated small set can expose one selected input up to negation. The substitution budget counts replaced variables, permitting dependence on all untouched variables. Here the labels are in maximizing words and the circuit inputs are arbitrary real prices including all pairs. There is no corresponding disjoint recovery premise. The common point is to charge every simultaneous repair.
* [Serra, Kumar and Ramalingam, Theorem 1 and Algorithm 1](https://arxiv.org/pdf/2001.00218#page=5) ([CPAIOR 2020](https://doi.org/10.1007/978-3-030-58942-4_27)) remove stable units and use linear dependence among active units on a domain. The present cost is dimension in a causally generated space of functions, allowing new gaps, arbitrary reuse and leaving the space of requested readings. [Fixed-gap rewiring](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/matched-flips/rewiring.md) at `b19db12fbf4c1dcf81ca9c8b118d1376efebbd74` fixes the comparison functions. Here they can all change. The local raw kernel argument is the dimension test of the [brief](../../../../SPRINT.md) applied after eliminating dependencies modulo a space affine near one price.
* Searches on 31 December 2026 covered prior program work on signed rewiring and pruning, public semantic matches on ReLU function spans, and offline titles, references and citations. The academic snapshot reported S2AG CS v2 of 10 November 2026 with citing years from 2020, arXiv 316 through 29 December and Crossref links of July 2026. Samples included `2001.00218`, `2102.07804`, `2612.03236` and the available MFCS, JCSS and CPAIOR identifiers. S2AG had gaps for the new preprint and the journal and conference identifiers. The linked primary statements were checked separately. The local history index was stale. Coverage of editions and older work is incomplete. Priority remains open.

Three Lean files check nine declarations under Lean 4.19.0 with `--trust=0 -DwarningAsError=true`. Reported axioms are `propext`, `Classical.choice` and `Quot.sound`. Two Python files check the arithmetic of the internal rule and the full small supplied example. Each proof gives commands and the hand-proof boundary. These are author checks with no independent verdict.
