# Receiving decision on paired placement

**RETAIN**, conditional on the stated input estimates of SYNTH. This is a receiving decision, with no independent review of the sending proof.

The first precision premise is an absolute bound on the **normalized joint law** for every specified parent and every specified additional centre. Include the whole observed order in TV. Retain exact legality on positive answers. At output level $`t=C(j+1)`$ for sufficiently large $j$ the bound $`2^{-n^{40}}`$ suffices by [the prescribed-vote result](fixed.md). No conditional relative bound or exact restriction is needed. The [lift](lift.md) takes the entire negative event over a fixed parent, even on a designated null branch. The [two ranks](history.md#two-decreasing-ranks) then use exact projections with separately paid erasures. A bound on re-averaging alone does not give this hypothesis.

## Applying the proposed estimates

Start with the **exactly consistent** one-isolate input laws at level $K$. Average over permutations fixing the isolate if necessary. This preserves all structural conditions and both vote expressions. Let $`g=n-2L[B]`$, $`Q=L[(n-2B)^2]`$. Take $`b_0=3\cdot2^R-2`$ for radius $R$ and the logarithmic allowance $h$ in the [mean ceiling](https://github.com/amcnamara/research-complexity/blob/d49ad9d0221f07e53aa8f09d2bb105d67c82a987/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/mean_vote.md). Require $`b_0t+h+2\le K\le n`$. This uses a larger fixed input multiplier. Eventually $`b_0t\le n/4`$. For earlier sizes use the full input directly, increasing the input multiplier over the finite initial segment.

Under that ceiling the [opposite draws](https://github.com/amcnamara/research-complexity/blob/398c93ede0b6c78982e19b7c207b5a67ef6403bc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-placement/pairs.md#a-weight-that-balances-every-list-of-centres) use the nonnegative deficit measure $`\Delta(E)=L[{\bf1}_E(n-2B)]`$. For $a$ winning and $l$ losing nonisolate centres, multiply their pattern indicator by

```math
 \frac{(T-a)_l(U-l)_a}{(H-a)_l(J-l)_a},
 \qquad T=B-1,\quad U=n-1-T,\quad H=n/2-1,\quad J=n/2.
```

These are falling factorials. The auxiliary noncentres are distinct but may coincide with visible rim names, whose votes must then agree. The balanced comparison on $`4(a+l)`$ draws and the two cases of [placement](https://github.com/amcnamara/research-complexity/blob/a18a5677f33c0c58eef9ef947fcd2368e85aa447/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-placement/transfer.md#result-and-metric) supply the needed **per deletion** statement. A visible new centre pays for the weight change, a fresh one also for placement. For $`\chi={\bf1}_{b_0t\gt n/4}`$ the normalized TV is at most $`(30/n+4\chi)g`$ if $`(10t/n+2\chi)g\le1/2`$. The larger range uses the stated test for adjacent degree-three vertices. The fallback bound is $6g$ in general under the same level and size hypotheses. The separate re-averaging estimate $`(10r/n+2\chi)g`$ for $r$ nonisolate centres is unused.

Consequently on large rejected schedules with $`\tau=2^{-n^{40}}`$ the small-range transfer gives

```math
 g\gt n\tau/30 .
```

Indeed a smaller or equal deficit meets the normalization premise and gives TV at most $`\tau`$. The [square variant](https://github.com/amcnamara/research-complexity/blob/c77de6a39c31172f4e1021c8e61175897569d33b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-placement/precision.md#the-square-alone-also-bounds-absolute-errors) uses domination by twice the residual square in place of the mean ceiling. Under its own premises the same calculation gives $`Q\gt n\tau/60`$ for exact input laws. The more general fallback would give $`g\gt\tau/6`$ or $`Q\gt\tau/12`$. Neither variant by itself handles a noisy **input** to the scalar test. Positivity of the conditional deficit or the corresponding domination was proved using exact restriction. That distinction motivates a direct noisy scalar proof.

## Testing the loss in the opposite direction

Use the [sparse rejected family](https://github.com/amcnamara/research-complexity/blob/8f2db019633118424c4834f8e81ee9377820cde0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-defect/result.md) at the **larger** fixed input multiplier $C'$ above. The construction has exact projection and $`0\lt Q\le2^{-\gamma_{C'}(\log_2 n)^2}`$. In fact $`2cs\,g\le Q`$ there by the [path in the correction](https://github.com/amcnamara/research-complexity/blob/5f91cedb0dbcab58defffded0b2f141f24a4c0e6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-bits/result.md#comparison-with-the-two-earlier-error-scales). With the proposed mean transfer, for every fixed sufficiently large output multiplier and all sufficiently long suffixes the resulting prescribed-winner tables on these rejected schedules have maximal deletion error $`\epsilon_{\max}`$ satisfying

```math
 2^{-n^{40}}\lt\epsilon_{\max}
 \le \frac{30g}{n}
 \le \frac{15}{csn}\,2^{-\gamma_{C'}(\log_2 n)^2}.
```

Even the square variant would give the superpolynomial decay, with upper bound $`60Q/n`$. The lower inequality uses the new prescribed-winner implication. After placement the designated square is **exactly zero**, since every designated singleton and pair has its deterministic votes. Thus, conditional on these sending and sparse arguments, **both** tests admit false positives at any inverse-polynomial deletion tolerance. This comparison only uses the outgoing placement bounds and the new receiving implication. The conclusion about prescribed winners requires no translation back by re-averaging.
