# One chain for all successful substitutions

**REDESIGN · compare · candidate.** In a single decision circuit, consider any list of separately successful constant substitutions into distinct NOT inputs. On a common long chain in the residual, at most $`2^k`$ incidences of **changed transcripts** are available per polarity, summed over all points and all these trials. This holds even with arbitrary shared producers. The argument needs no distributional assumption.

## Experiment and direct uses

Use the [fixed comparison](../../../../SPRINT.md#one-fixed-comparison) and [Lift2 host](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds) at `c060812c806717c8acbca153a2de1d39121b3dfc`. Freeze the labelled four-regular ordered split host, link trees, constants, requests, matching and singleton charge at the first core vertex before the circuit. On $P=16v$ raw ports, accept all supersets $U$ of coherent binary edge-address rows and reject all subsets $V$ of words allowed by common two-entry edge tables with the prescribed parity. Other answers are free. The decision is deterministic and nonuniform with zero error. Charge each physical binary AND or OR and unary NOT once, including input complements and shared gates. Wires, inputs, constants, fan-out and depth are free. There are $k$ physical NOTs and total size $s\le P^8$. Here $`\ell=\log_2 P`$ and $`L=\log_2\ell`$.

In one topological order let $p$ be the word of actual NOT **inputs**, earliest most significant. Cut at every NOT output. For guessed word $w$, let $`B_j(x,w)`$ be the ordinary positive input of NOT $j$ when all NOT outputs are supplied by $`1-w`$ bitwise. It depends only on the raw ports and supplies earlier than $j$. This definition preserves every forward bypass, including uses of the input of an earlier NOT.

A trial at $i\lt j$ sets just supply $i$ to a constant $c$ **in this cone for $j$**. It changes all such paths with no intermediate NOT. All other producer functions and the final positive output function remain identical. Subsequent evaluation uses actual outputs in the modified circuit. In particular no alternate decoder, sign, rank or site is supplied at run time. A missing direct path passes either trial trivially. We even allow $c$ to be chosen separately for each pair, once for every input. A successful trial need only be correct on $`X=U\cap Z,\ Y=V\cap Z`$ for the original regional disagreement $`Z=\{F_-=0,F_+=1\}`$. Thus success on both full closures suffices.

If shared gates require isolating a use, copy the positive cone into the affected input, stopping at raw inputs, constants and actual NOT outputs. At most $s-k$ binary gates are copied in one trial. A simultaneous realization for $r$ distinct targets costs at most $`s+r(s-k)`$ with unchanged NOT count. No such realization is presumed correct. The proof charges copies even when unnecessary. The tested circuit itself is always at the literal cap.

## Positive guards make every trial descend

Write $`p^0=p`$ and $`p^e`$ for a trial word. Take the honest decision and any $r$ separately successful trials with distinct targets, so $r\le k$. Every word is weakly increasing on raw chains by its first difference. All can have unrelated behavior off the residual.

Use the simultaneous hard placement inside the residual in [the hour-seven argument](../../reports/2026-12-29-063129-hour-seven.md#lower-direction-with-the-original-alphabet) at `c68d8b7635d8257066d6dc50971722673a08d8cd` with the [core path](../../reports/2026-12-29-003129-core.md#a-common-path-to-many-unit-trees) at `570dc500ef509dfb9874f879449eeaba8e9ff428`. Assume all three lower inputs, induced simultaneous packing, full Index lifting at the fixed alphabet $`2^{32784}`$ and connected rational Tseitin degree. In one fixed interior interval of linear length, take independent tasks of order a sufficiently large constant times $`\ell`$, each with positive cost strictly above

```math
                   B=(r+1)2s+r+P^8+1.
```

This is a fixed polynomial price even if $k=s$, since $`B=O(P^{16})`$. For any other fixed size exponent choose the analogous fixed polynomial. The placement by wires and constants gives $`m=\Omega(P/\ell)`$ tasks with top a success in each. The decision agrees with their conjunction throughout the placement, including on failures. The proof uses the larger price only to select harder individual tasks.

Start at all tops. At each step vary one new task with earlier successes saved and later tasks at top. For each of the $r+1$ versions, guess its **own current top word**. Use the [positive guard](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-shallow/accounting.md#a-guard-for-all-later-branches) at this word. After cutting the NOTs, fold the respective producers into the output in reverse order, OR at a guessed zero and AND at a guessed one. The first disagreement forces the comparison, and agreement gives the actual answer. No version exceeds its top word on this task. Each guard costs at most $2s$ binary gates, including the fold and any cone copy.

Their OR costs at most $`(r+1)2s+r`$. It rejects every failure because every version rejects in a tie. If some version tied on each success this OR would decide the task. Hence **one success strictly decreases every word**. Save it. This argument does not assume that separate minimizing inputs coincide.

This gives $`m+1`$ nested positive inputs in $X$ with pairwise distinct words within each version. Reverse the list to use increasing order. The separate hard interval count at the original price is given below.

## At most one effective incidence per word and polarity

At a selected point call a trial effective if the word changes. Its first difference is at the target $j$. With $`w=p^e(x)`$, all the other exposed inputs still agree with the realized word. The ordinary input at $j$ sees the honest prefix. Positivity in the modified supply gives

```math
 B_t(x,w)=w_t\quad(t\ne j),\qquad
 B_j(x,w)=1-c,\qquad w_j=c.                      \qquad (1)
```

Indeed substitution by zero can only lower this digit and substitution by one can only raise it. This includes trials where arbitrarily many later digits change.

If the same $w$ came from two effective incidences of one polarity at distinct targets, the two vectors $B$ in (1) would be incomparable in the coordinate order. Yet fixing $w$ makes every coordinate increasing in the raw ports, and all selected points lie on one chain. The same target can only come from a single trial, which has no repeated words there. Thus

```math
       \sum_x \#\{e:c_e=c,\ p^e(x)\ne p(x)\}\ \le\ 2^k
       \qquad(c=0,1).                            \qquad (2)
```

[Arc.lean](Arc.lean) proves the coordinate collision and injection count with explicit hypotheses. The common choice of successes is essential to the injection.

## The original hard intervals

An additional choice gives hard intervals on this **same** chain. For the current task let $h$ be the maximum honest failure word. Among successes missed by the OR of top guards choose one minimizing the honest word $u$. If $u\ge h$, add the honest guard at $h$ to the OR. It covers the missed successes and rejects all failures. Its extra cost including the OR gate is at most $s+1$. If $u\lt h$ and a positive separator of $`X_{p\ge u},Y_{p\le h}`$ costs at most $P^8$, use that separator as the extra term instead. Both lead to contradictions with an extra gate of slack in $B$. Thus $`(u,h]`$ is nonempty and hard at the literal comparison price. The next maximum is at most $u$, so these intervals are disjoint. They belong to the actual honest word. The gain sought here will come from what one circuit can realize at each step, with no inference of more than $`m=\Omega(P/\ell)`$ steps.
