# Affine acceptance forces a large error on one fixed outside word

**SOURCE · [source obligation](../../../../../../OBLIGATIONS.md).** Yes. At $`S=2^{21}n^3`$ some fixed word outside the entire circuit catalogue is accepted with probability at least $`1/2-O(n/N)`$. This holds for all sufficiently large dyadic $n$. Across the full December window the bound is at least $`1/2-4\sqrt{n/N}-2^{-H}`$, above $`1/3`$ even at $`n=64`$. The leading constant is optimal. The guarantee depends on the acceptance set for the whole schedule.

Keep $`N=2^n`$, $`d=n-\log_2 n`$, $`M=N/n`$ and the [December order, transformed field donors, gates and catalogue bound](span.md). The schedule law is fixed before the word and gives acceptance by a common deadline at least $`1/2`$ on **each** donor. Each schedule has one binary affine acceptance set or the empty set on length-$`N`$ words. No restrictions on the rank of its equations or the amount of advice are needed.

| Evidence | What it gives |
|---|---|
| [Span](span.md) | At $`t=\lfloor\log_2 K\rfloor`$ the span over the binary field is the whole multilinear family $`V_t`$. All degrees through $t$ occur independently in the span. Its size exceeds the catalogue. |
| [Affine transfer](affine.md) | One scalar and a hidden basis already give small bias relative to $`V_t`$ for a suitable $t$. A common distribution on outside words works for every schedule law. The fixed witness can depend on the law. |
| [Rank argument](rank.md) and [finite limits](finite.md) | Independent lines give $`2^{-O(H/n)}`$. Whole translated spaces give $`2^{-O(H/(nK))}`$ by odd sums. There is a finite exception to the larger rank constant at $`n=64`$. |
| [Verification](verification.md) and [attribution](literature.md) | Lean proves the finite transfer on field rows under the displayed assumptions. The model identifications, gate substitution, rank argument and extensions below are hand deductions, with integer checks for the finite rank cutoffs. Independent review and priority remain open. |

## Which tape methods this excludes

Fix all randomness, including future random choices, before the word. The hypothesis holds when the schedule accepts by the deadline exactly those inputs satisfying one simultaneous system of affine equations. This includes tests of global binary linear measurements against a fixed answer vector and intersections of arbitrarily many such tests on overlapping parts of the input. A field-linear equality gives binary equations in a fixed basis. The schedule may perform arbitrary computation to realize that preimage.

For a tape statement the deadline includes input stalls, every work-head move, computations and the single answer. The proof concerns the resulting event even if the computation of that event is granted for free. It needs no sequence of intermediate answers and makes no deduction that visiting a cell forces a particular equation. Linear updates alone do not imply the hypothesis. For instance, the final answer may depend nonlinearly on many accumulated bits, or finishing in time may depend on the word. The event includes both the outcome and meeting the deadline.

Two controls locate the role of the source.

* **Known transformation.** At one fixed basis all field donors form a single linear subspace $`W_v\subseteq Y`$. That event by itself would have perfect coverage on these words and zero outside acceptance. A law selected after being told the basis has different quantifiers.
* **Only low degrees.** The identity and every transformed cubic lie in $`V_2\subseteq Y`$ at the minimum threshold. Accepting exactly $`V_2`$ is itself an affine event. The [previous charged history](../tape-source-degree/tape.md) at `62684ab7a3b914058b252b1cddf9aba94dc51227` realizes this event with the December state budget. The transformed scalar family from $`1+X^7`$ suffices asymptotically for the new bound. At the other extreme, mere linear span does not imply small bias. In binary dimension $m$, the origin and the coordinate vectors span the whole space. A uniform draw from these points has first bit one with probability only $`1/(m+1)`$.

These controls differ from the [free-position width comparison](../tape-source-carry/scope.md) at `62f51111af668bba28de96e2ac912706b2d21ded`, which only required the identity orbit. The [local score obstruction](../tape-source-orbit/trade.md) at `1d7b9ceaeadb3200f067cf95050aed8131ea33c1` restricts observations and one threshold. Here a single equation can depend on every bit. A nonlocal equation can forbid a local exchange while retaining the small discrepancy proved here.

## Branches and the record of a successful choice

Let $D$ be [the sampled positive word](affine.md#one-distribution-of-positive-inputs), independent of the schedule $`\omega`$, and let $`U_t`$ denote the uniform law on $`V_t`$. Write $`\delta=\delta_t`$ and $`\eta=\eta_t`$ from (1) there. Now allow an arbitrary event $`E_\omega`$, and define

```math
p_\omega=\Pr[D\in E_\omega],\qquad
q_\omega=U_t(E_\omega),\qquad
P=\mathbb E p_\omega\ge\alpha,\qquad
\rho=\max_{x\notin Y}\Pr_\omega[x\in E_\omega].
```

As before, $`\mathbb E q_\omega\le\rho+\eta`$. A branch label certifies success if it names a fixed affine set $`C_{\omega,b}\subseteq E_\omega`$ containing that word. The label may be selected **after** observing the word. For each fixed schedule and label,

```math
\Pr[D\in C_{\omega,b}]\le q_\omega+\delta.
\qquad (1)
```

* If at most $B$ labels cover the accepted donors on each schedule, then $`p_\omega\le B(q_\omega+\delta)`$. Even for overlapping certificates this gives $`\rho\ge\alpha/B-\delta-\eta`$.
* If the certificates can be taken disjoint on $`V_t`$, summing their uniform masses once gives $`p_\omega\le q_\omega+B\delta`$, hence $`\rho\ge\alpha-B\delta-\eta`$. This applies to accepting leaves of a parity decision tree because a full transcript fixes both the questions along its path and their answers. A tree of height $h$ has $`B\le2^h`$. At the minimum threshold, a fixed gap between $`\alpha`$ and $`\rho`$ forces $`\Omega(N/n)`$ such leaves in the worst case and $`h\ge n-\log_2 n-O(1)`$.

For a more general label $Z$, condition on acceptance $E$ of the positive draw. The label may use additional randomness. On a fixed schedule with $`p_\omega\gt0`$, its posterior on inputs given $`Z=b`$ is supported on $`C_{\omega,b}`$. Under the input law conditioned only on that schedule and acceptance, this set has probability at most $`(q_\omega+\delta)/p_\omega`$ by (1). The relative entropy of any distribution supported there against this conditional input law is at least $`\log_2(p_\omega/(q_\omega+\delta))`$, by further conditioning the reference law on that support and using nonnegativity. Averaging over labels and then over schedules weighted by $`p_\omega/P`$ gives

```math
I(D;Z\mid\omega,E=1)
\ \ge\ \frac{1}{P}\mathbb E_\omega\left[p_\omega\log_2\frac{p_\omega}{q_\omega+\delta}\right]
\ \ge\ \log_2\frac{P}{\mathbb E q_\omega+\delta}
\ \ge\ \log_2\frac{\alpha}{\rho+\eta+\delta}.
```

The middle step is the log-sum inequality. Schedules of zero acceptance contribute zero. One may use the certified flat itself as a finite label. Any fuller record determining it given the schedule carries at least this much information. The [earlier label calculation](../tape-source-orbit/identification.md) at `588410c75c771a3e4ae759f7a56ac6cfff50f2fd` concerns locally certified score branches and a different donor law. The new bound allows globally affine certificates. It does not require a final machine configuration to retain the label or to move that many cells.

## Unrestricted branching and the remaining gap

With unrestricted unions, $`\bigcup_v W_v`$ contains all required donors and is contained in $Y$. One can even describe $Y$ itself as a union of singleton affine events. Allowing a separate event chosen arbitrarily from the observed word has the same issue. These are set-theoretic controls with no claim about their charged recognition time. An early nondeterministic circuit guess can similarly use a separate equality branch for each guess. Coverage by some branch is different from a common schedule succeeding with probability at least one half.

## A common list and the order of the quantifiers

A list of $`1024m`$ NO words for $`m=nB(d,t)`$ suffices to witness probability above $`2/5`$ against **every** law with the required coverage and one affine acceptance set per schedule. Repetitions are allowed in the list. Choose $t$ as in [the affine proof](affine.md#the-bound), so $`m\ge2H`$ and $`\delta_t\le4/\sqrt M`$ for the half-dimension cutoff. At the minimum threshold $`t=3`$ also works eventually and gives list size $`O(n^4)`$.

For existence, draw $`1024m`$ independent uniform points in $`V_t`$. The chance any lies in $Y$ is at most $`1024m\,2^{-H}`$, below $`1/4`$ since $`m\le N`$ and $`H\ge2S`$. On a fixed nonconstant parity the signs are independent fair signs. The chance their mean has magnitude above $`1/16`$ is at most $`2\exp(-2m)`$ by exponential Markov with parameter $`1/16`$ on either tail, using $`\cosh z\le\exp(z^2/2)`$ by the power series. Even summing over all $`2^m-1`$ parities costs less than $`1/4`$ for these $m$. Fix a list avoiding both failures. The conjunction argument following (3) in the affine proof bounds its discrepancy on each flat from uniform by $`1/16`$. Thus every law gives mean list acceptance at least $`1/2-\delta_t-1/16\gt2/5`$. No efficient way of finding or certifying the list follows.

No **single** witness works against every abstract law. Given a particular NO word, draw a uniform nonzero binary functional and accept on the level opposite its value on that NO. The selected NO is never accepted. Each donor differs from it and therefore passes with probability at least one half. This is consistent with the common distributional guarantee in (1) of [the affine proof](affine.md#the-bound).

**Decision.** Retain the restriction on fast acceptance sets and the branch information bound. The first missing implication for general tape time is a reason that fast histories admit sufficiently few such certificates, or that reusing information across those branches costs motion on one actual run. The proof supplies no general circuit decision lower bound, efficient refuter or threshold-independent gain.
