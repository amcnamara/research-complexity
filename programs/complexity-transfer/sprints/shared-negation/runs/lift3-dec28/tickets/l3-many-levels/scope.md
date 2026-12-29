# How far a scalar can move the seven-rank grid

**SPREAD · reuse · candidate.** The proposed local extension count cannot remove a constant fraction of the levels. More broadly there is a **constant loss per change** bound at the requested height for a scalar whose change on the specified switches admits shallow Boolean tests, even when computing its thresholds involves deep shared gates. There is also an unconditional constant **total** loss bound for sparse local counts. For an arbitrary polynomial-size producer the fractional-loss question remains open.

Keep the [full experiment and order](paths.md#fixed-comparison) of the [brief](../../../../SPRINT.md) at `c060812c806717c8acbca153a2de1d39121b3dfc`. There are $P=16v$ physical ports and $`D=\Theta(P)`$ crossing incidences. Both closures on the ordered split graph with its singleton charge have zero error. Count physical binary AND and OR and unary NOT once each. For $`\ell=\log_2 P`$, write $H$ for the maximum number of distinct scalar values on a nested chain of positive words. Its full-cube thresholds come from one monotone circuit. Allow a monotone side observation determined by the scalar and exact rank $R$, including the scalar alone. For $`p=\lfloor R/7\rfloor`$ the original count is $`F_0=\lceil(D-1)/7\rceil`$. With the side observation it is $F$. The arbitrary decoder given just the corresponding unary codes needs $`\lceil\log_2 F\rceil`$ NOTs even with unlimited binary gates. Supplying these codes is charged separately.

## Findings for reuse

| Class or hypothesis | Conclusion |
|---|---|
| [Local extension on logarithmic sets](controls.md#local-extension-alone-has-height-one) | Every positive passes every test. The bare count has $H=1$. A single path misses at most $O(\ell)$ levels, even for the labelled extension flags and exact rank. |
| [Counts of arbitrary monotone flags](paths.md) with total vertex support $O(P)$ and maximum support $o(P)$ | $`F_0-F=O(1)`$ regardless of overlap. This is sharp. Under a bound $`P^{2-\epsilon}`$ on the sum of squared supports the loss is $`O(\ell^2)`$. |
| [Extension and activation counts](controls.md#a-sharp-count-at-nonconstant-height) at $`H=\Theta(P/\ell)`$ | There are examples losing $`\Theta(1)`$ and $`\Theta(\ell)`$ levels in total with the full decision in $`O(P^7)`$. [Both message cuts](controls.md#the-two-cut-test-can-fail-on-this-class) can have exponentially many rows even in the sparse class. |
| [Shallow change event](switches.md) on the moving and fixed switch tests, including positive weighted counts of any polynomial number of logarithmic tests | Under induced packing, the routed installation and bounded independence, $`F_0-F=O(H+\ell^K)`$ for a fixed $K$. At the requested height this is $`O(P/\ell)`$. All tested scales use two positive chains in total. |
| Fractional loss with $H=o(P)$ | [Linear approximate degree](switches.md#the-change-event-and-the-necessary-discrepancy) of the joint change predicate at some constant error on $`\Omega(P^2)`$ port and rank pairs, using packing and installation. [A preselected schedule](fixed.md) admits maximal discrepancy with $`H=\Theta(P/\ell)`$ and $F=F_0$, within the literal cap. |
| Fractional loss with $`H=O(P/\ell)`$ | [One simultaneous decision](sampling.md) on each eligible collection of induced pieces, even a single piece of small linear order. The bound is $`\log_2\min\{M,H(V+1)\}+O(1)`$ NOTs at fixed polynomial size for full range $M$ and maximum horizontal falls $V$. A constant-distance list of $O(H)$ readings on short rank intervals needs neither extra bound. |

The first two rows use the fixed host without lifting. The short-chain estimate from [the parent](../l3-grid-order/height.md) at `934dd225d1e0fa548b0d57d28b1e67cc22f5c192` charges one hard piece of logarithmic order per change, conditional on three lower inputs. At $`H=\Theta(P/\ell)`$ that accounting can use the whole host. The new switch proof requires a condition on **one event for the joint scalar**. It allows all sharing, counts no producer repeatedly and uses neither fixed-alphabet lifting nor the degree premise for rational Tseitin. Its approximation consequence concerns ordinary real polynomials for a change of the observer.

## Why an unrestricted negative answer would strengthen the lower bound

Suppose an actual full separator with $u$ binary gates and $k$ NOTs achieves $`N=2^k=O(P/\ell)`$. This is a conditional comparison. The separator is not supplied. Use its actual NOT-input word $t$ and output $C$ from the [ordered scalar construction](../l3-grid-order/scalar.md#put-a-redesign-into-one-scalar) at `e9c4e3a6bb7b548d62e651b4ce9a44e35429b736`. Put

```math
 j=\left\lfloor R/\lceil\ell\rceil\right\rfloor,\qquad
 B=2t+C+2j,\qquad J=\left\lfloor D/\lceil\ell\rceil\right\rfloor .
```

The first differing digit proves $2t+C$ is monotone on the full cube. Addition preserves monotonicity and the required parity. Consequently $`M\le 2(N+J)`$ and $`F(B)\le N+J`$ by the charged-step parity bound. The positive sweep releasing all crossing pins visits every $j$ and the first summand never decreases, so $`J+1\le H\le M`$. This forces precisely $`H=\Theta(P/\ell)`$ even for a source with shorter positive chains. The side coordinate here is just $B$.

For all thresholds of $2t+C$ together use at most $`(2N-1)(u+4(k+1))`$ gates by cutting at proposed transcripts. Rank thresholds cost $`O(P^2)`$ together. Add the two unary lists by prefix counting with $`O((N+J)^2)`$ further gates. The [grid decoder price](../l3-grid-order/scalar.md#pay-for-the-supplied-code) adds $`O(P^7+P(N+J))`$ gates including the NOTs. Thus even at $`u+k\le P^8`$ the **proved sufficient** total is only $`O(P^9/\ell)=o(P^9)`$. It fits $P^8$ if $`u=O(P^7)`$. A $P^8$ source on its own guarantees no such slack in this calculation.

Hence ruling out a fractional loss at this height even for $P^9$ producers on all sufficiently large orders, including against subsequences, would give

```math
 K_8(P)-(\ell-\log_2\ell)\longrightarrow+\infty .
```

Otherwise the construction applies on an infinite subsequence with one fixed implied constant. This explains the strength of the missing unrestricted result. A growing saving smaller than the assumed scale need not give the height bound here. The earlier [wider windows](../l3-grid-order/scalar.md#an-exact-contrast-on-the-original-selector) have linear height. The [width-four obstruction to short prefixes](../l3-prefix/prefix.md) at `77502b1a38b160fc759a7eb50fb447cf271af927` concerns fresh minimizations. This argument uses the certified words of a hypothetical separator and changes the scalar, with its own production charge.

## First failures and next decision

1. A small physical producer and small height do not force low discrepancy on a prescribed schedule. Knowing just the pieces, switch sites, variable incidences and active nonswitch weights allows [one clipped projection flag per piece](fixed.md). The same flags work for every independent translation. They leave an unused crossing conflict that pairs **all** selector values. This example does not address an adversarial placement chosen after the scalar.
2. Small height does not force small $M$ or small $V$ either. [The incomparable markers](markers.md) have $`M=\Theta(P^2/\ell)`$ and at least $P-1$ forced horizontal falls per rank through $D-2$ at the requested height. They too retain every level. Even when $`M=O(P/\ell)`$ or $V=O(1)$, excluding the induced decision of [the sampling bound](sampling.md#what-would-obstruct-this-transfer) requires a stronger lower bound on an eligible linear piece. The [logarithmic product calculation](../l3-projected-budget/budget.md) through `812d6c58bf954295bbc902deddfc45780f44b82a` cautions against inferring it from small products alone.

A concrete next decision is whether, **after** the producer is fixed, switch sites and active nonswitch weights can be varied inside each of the same pieces so that the summed positive discrepancies in (14) are $o(P)$ for some schedule. Retain the coupled starting rows and uniform translations. Any counterexample to this route must defeat all such choices with one circuit. The argument does not require low complexity of every change on every placement.

## Pins, comparison and priority

| Evidence in this directory | Revision |
|---|---|
| [Paths](paths.md) | `63d04fc3ff90d90fc7966788c47d083e2dd41245` |
| [Controls](controls.md) | `0cc561f04cf1ba5c3ea3bb289b768a2563f3c978` |
| [Sampling](sampling.md) | `d88dcfce1ead87f2a75bb1e864f09623f7651761` |
| [Markers](markers.md) | `ad20ec8fbdb09985e8801550f34bc1b6a86130bc` |
| [Switches](switches.md) | `6019a442661ab3bfafdf0c42a2b4e06ecddbceee` |
| [Fixed layout](fixed.md) | `0af05d21e09a119396d1f5d0770c8e9510e2c4b9` |

* The [earlier grid](../l3-grid-order/scope.md) through `ee1dd1b7326d3e9f296134541460c62a5101cc01` gives the exact decoder interpretation and the original rank interval test. Its literature record covers [Fischer, Theorem 4.1](https://engineering.yale.edu/application/files/8117/3688/9867/tr1104.pdf#page=16), [Mande, Sanyal and Sherif, page 49:9](https://drops.dagstuhl.de/storage/00lipics/lipics-vol219-stacs2022/LIPIcs.STACS.2022.49/LIPIcs.STACS.2022.49.pdf#page=9) and [Kardeş v1, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10). The [long equality paths](../l3-shared-columns/paths.md) at `ed3c70a5f11bd4b7c567d74d11e2e8179a16e9fc` use the same propagation operation. Here the chosen endpoints avoid test supports and a single match survives the whole padding sweep.
* The [concurrent sufficient-observation work](../l3-observation-height/result.md) through `128979c9f3766ebd265e26e2909f9d77a3f79d3b` supplies the switches, moving and fixed laws and the projection idea. These are candidate inputs, without an independent verdict here. That investigation forces many changes when the observation must suffice on its own. We instead count levels lost from an existing rank selector. The joint extension uses evolving exterior groups, geometric scales, translated rows and two concatenated chains. The [fixed-layout control](fixed.md) gives a short scalar at the cost of fixing more data in advance. Count the common ingredients once.
* [Hoory, Linial and Wigderson, Theorem 2.4](https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/HLW06/hlw06.pdf#page=16) gives the spectral estimate used for the short walks. [Harsha and Srinivasan v2, Corollary 14](https://arxiv.org/pdf/1604.08121v2#page=8) gives the bounded independence estimate for shallow events. No new external lifting or circuit fooling theorem is asserted.

Program and historical searches covered monotone intervals, transcript and rank padding, support and endpoint restrictions. Semantic results and local matches were checked against the Git sources, with a stale history index warning. The academic index used S2AG CS v2 dated November 10, 2026 with citing years from 2020 and abstracts from 2018, July 2026 Crossref links and arXiv metadata through December 25. Expander and bounded independence searches included both citation directions. DOI `10.1090/S0273-0979-06-01126-8` had 487 S2AG citations and no outgoing references, and the separate draft record `86435362` had neither. Both arXiv `1604.08121` and DOI `10.1002/rsa.20786` returned 13 S2AG citations and one Crossref citation, without outgoing references. This coverage is partial. Priority is open.

## Reproduction and formal scope

Use Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Run from the repository root.

```sh
set -e
ticket=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-many-levels
for f in paths controls sample markers bridge fixed; do python3 -B "$ticket/$f.py"; done
(
 export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
 cd lean || exit 1
 "$HOME/.elan/bin/lean" --version
 for f in Paths Sample Bridge; do "$HOME/.elan/bin/lean" --trust=0 -j 2 -DwarningAsError=true "../$ticket/$f.lean"; done
)
node graph/github_math.cjs "$ticket"/*.md
node --test graph/test_markdown_math.cjs
```

[Paths](paths.py) checks 2,993 paired ranks per test and [controls](controls.py) checks 16,384 columns. [Sampling](sample.py) checks 2,495 trajectories and [markers](markers.py) checks 14,108 cube edges. [Bridge](bridge.py) checks 71,680 sweeps and [fixed](fixed.py) checks 549,920 cube edges. The proof notes give additional counts and limits. These are finite controls.

[Paths.lean](Paths.lean), [Sample.lean](Sample.lean) and [Bridge.lean](Bridge.lean) cover the collision and ordering steps, the score tables and comparison arithmetic, and parts of the coupling and charge. Axiom reports give `Quot.sound` alone for `mixed`, `propext` alone for `accept`, and both for `ordered`, `table`, `gap`, `decode` and `bridge`. All other printed declarations use those two plus `Classical.choice`. The graph, physical gate realizations, probability arguments, supplied hypotheses and asymptotic comparisons remain hand arguments. This is a candidate for review, with no change to the unrestricted bounds of the brief.
