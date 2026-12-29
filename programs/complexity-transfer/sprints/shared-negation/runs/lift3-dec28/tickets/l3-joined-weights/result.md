# One decision with a doubly logarithmic saving in NOT gates

**WINDOW · circuit · candidate.** On the [fixed comparison](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/shared-negation/SPRINT.md#one-fixed-comparison), set $`P=16v`$, $`\ell=\log_2 P`$, $`L=\log_2\ell`$. For every sufficiently large order the proposed circuit on the original ports gives
```math
                     K_8(P)\le \ell-L+O(1).
```
The construction is nonuniform. A probability argument fixes one set of constants for all inputs at each order. It uses no lower-bound hypothesis. On the same family, with the three original lower premises, the combined candidate conclusion is
```math
                   K_a(P)=\ell-L+O_a(1)
                  \quad\text{for every fixed }a\gt 5.
```
Here $`K_a`$ counts the least number of NOTs under the literal size cap $`P^a`$. This would exclude an unrestricted lower midpoint $`\ell-L/2-O(1)`$ and the stronger $`\ell-O(1)`$ lower proposal at eight. The argument and its transfer await independent scrutiny.

## The missing positive circuit

Take [exactly (1)](https://github.com/amcnamara/research-complexity/blob/1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-044629-masks.md#the-sufficient-statement), $`M=16P`$, $`h=g`$, $`m=M+2g`$, $`16\le g\le\ell`$. Fix the augmented binary matrix $`[B\mid t]`$ with $m$ rows and $`2M`$ ordinary columns, full row rank, nonzero row combinations and dependences of weight above $`M/32`$, and subset ranks at least $`\min(m,|J|)-P-3g-\lceil3\sqrt M\rceil`$ for each $J$. On the ordinary mask alone decide
```math
 [t\in\mathrm{span}(B_T)]\quad\text{for}\quad
 M\le |T|\lt M+g,\qquad g\le |T|-\mathrm{rank}(B_T)\le 7g.
```
The [basic circuit](supplier.md) costs at most $`M^5 2^{37g+O(\sqrt{\log_2 M})}`$ binary AND and OR gates. With [sharing by count residue](packing.md#one-table-per-live-residue) the cost is at most
```math
                        s=M^4 2^{37g+O(\sqrt{\log_2 M})}.
```
Each circuit is exact on all required masks of either sign. In fact only the weight interval and the upper nullity are needed. The matrix determines the circuit, and no input supplies a layer, rank, list, witness, complementary flag or success signal.

**Why a wrong guess is safe.** On a failure at the largest weight, a lower guess can set every apparent zero flag to one, even at enabled positions. The [adverse family](stress.md) shows this simultaneously for all smaller weights and all common contractions on a valid matrix. Instead keep a table of possible vectors at each prefix and count. Two positive count guards leave at most $`g-1`$ extra enabled positions. Limit the number of equations tested at the prefix to the guessed count by a common random row map. Bounded nullity then makes the actual vector fibers small. Auxiliary columns from one of several lists fill any missing image dimensions. Their identities can change at each update.

A short linear label on a vector lets us add terms two at a time. Each individual flag is bounded above by the true set of possibilities on the **actual** prefix. For a map injective on the relevant kernel, all flags in a complete row describe the same true vector. We can therefore impose zero on the old auxiliary variables, install new values, test one more equation, and send to every new label map. Take a bitwise majority over the old maps separately for each old list, then OR over lists. On the exact layer some old list permits every true vector to be formed. On a higher failure all old lists obey the upper bound after the votes. Finally require a complete vector with zero auxiliary part and test **every original equation**. A single choice of circuit constants works at every mask by repetition of whole decisions.

## Full cost and scaling

The [transfer proof](transfer.md) uses the labelled ordered split graph with its trees, requests, matching, constants and first-core singleton fixed before circuit choice. The binary port span test accepts every superset of a coherent address row and rejects every subset of a covering table word. The calculation prices one decision for this entire span bit, including the whole residual promise. It needs no regional outputs, separate NOT budgets or promise flags.

With $`D=1+\lfloor P/g\rfloor`$, one weight selector uses at most $`\lceil\log_2D\rceil=\ell-\log_2 g+O(1)`$ NOTs. Binary AND, OR and unary NOT are counted once per physical gate, including any input complements. Constants, wires, fan-out, inputs and depth are free. [Dualized complementary tests and the target tests](transfer.md#amplify-dualize-and-select-once) give deterministic zero error, with total size $`O(D^2(s+1)+D^3+P^2)`$ for an exact supplier of size $s$. This pays all guards, threshold tables, repetitions, sharing and final selection.

| Implementation | Upper bound on total size including selection | One choice reaching the endpoint at eight |
|---|---|---|
| Exact supplier, separate counts | $`P^7 2^{37g+O(\sqrt{\ell})}/g^2+O(P^3)`$ | $`g=\lfloor\ell/128\rfloor`$ |
| Exact supplier, shared counts | $`P^6 2^{37g+O(\sqrt{\ell})}/g^2+O(P^3)`$ | $`g=\lfloor\ell/32\rfloor`$ |
| Shared counts and [joint amplification](packing.md#one-amplification-after-composition) | $`P^5 2^{37g+O(\sqrt{\ell})}/g^2+O(P^3)`$ | $`g=\lfloor\ell/16\rfloor`$ |

* **At eight.** Even the first row has $`s\le P^{5+37/128+o(1)}=o(P^6 g^2)`$ at its displayed width. In the second row $`s\le P^{5+5/32+o(1)}`$ and the total is $`o(P^8)`$. Either reaches the endpoint directly by (2). The third row merges only the two outer repetitions. Its individual trials have no standalone exactness guarantee.
* **Midpoint and slower growth.** At $`g=\lfloor\sqrt\ell\rfloor`$ the NOT bound is $`\ell-L/2+O(1)`$. Any slower divergent $g$ saves $`\log_2 g-O(1)`$, including $`\log_2 L-O(1)`$ at $`g=\lfloor L\rfloor`$. The third row costs $`P^{5+o(1)}`$ throughout these cases.
* **Other fixed degrees.** For row number one, two or three let $b$ be seven, six or five respectively. For any fixed $`a\gt b`$ choose $`0\lt c\le1`$ with $`37c\lt a-b`$, then $`g=\lfloor c\ell\rfloor`$. The size is $`o(P^a)`$ and the saving is $`L-O_a(1)`$. At unscaled $`g=\lfloor\ell\rfloor`$ the third estimate suffices for $`a\gt42`$. The proof does not place that exact width at eight or settle degree five.
* **Orders and restrictions.** No subsequence or further promise restriction is needed. Separately, constant padding on a fixed weight interval gives a [positive circuit without a nullity promise](scope.md#removing-the-nullity-promise-on-a-fixed-interval) for binary span with one column per permission, and a bounded-multiplicity extension. There is no general simulation of arbitrary increasing circuits here.

Under the [Lift2 comparison](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing), induced packing, fixed-alphabet Index lifting at $`2^{32784}`$ and connected rational Tseitin degree give $`2^k\ge c_0 v/(a\ell+2)`$ at the same cap for a constant $`c_0\gt0`$. Taking logarithms yields the matching lower term. Nothing in this calculation separates complexity classes.

## Verification and handback

[Replay and scope of checks](checks.md) records 27 local Lean lemmas, a collision fixture with both signs, a test that loses real vectors with fixed auxiliary lists, and exhaustive small routing checks. The proof of the full circuit theorem is by hand. [Comparison with prior work](scope.md#previous-work-and-the-change-in-resource) separates the older fixed-width and lower results from this candidate. Priority is open.

The first verification target is the **unshared** construction through the literal cap. A decisive adverse test would be a live underestimated prefix where the stated injectivity holds yet a retained complete row can fail the old equations, or an exact-layer vector that an onto old list cannot restore. Check the full dual grid including its indeterminate zone and the actual repetition price on that simpler version. Sharing by residue and joint amplification can then be assessed separately. No independent verdict is claimed.
