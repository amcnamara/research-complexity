# A version at the reviewed NOT budget

The [direct obstruction](transport.md) uses one physical separator throughout. Here are two independent scale checks on that mechanism. Each check fixes its own **single** implementation before every transport. No intervals or tests are combined across implementations. The estimates use [the same host, gates, residual and original three lower inputs](activation.md#physical-comparison). They do not assume that the older reviewed circuit itself has the new property.

## All sufficiently large orders and the reviewed subsequence

Use the [width-seven decision](../l3-review-windows/review.md#application-with-the-graph-fixed) at `1f42985a23d9f3b842688c7f2759ab1c7040c197`, with $u=7$ ranks per window. Separately use its width-eight version at $u=8$. Let $`D_0`$ be the crossing incidence bound, let $R$ be the old rank including zero for an empty list and take

```math
  p_0=\lfloor R/u\rfloor,\qquad
  b=\lfloor(|x|+b_1)/B\rfloor,\qquad p'=p_0+b,\qquad B=2^{32}.
                                                                  \qquad (18)
```

Here $`b_1`$ is the [pair perturbation](order.md#different-comparisons-at-every-shift), or simply zero. Fix the choice once. For this scale test we use only the facts that the summands have bounded scopes, the total is increasing and $`|x|+b_1\le4P`$. Rounding can suppress small reversals.

Use the actual binary search for $p'$ on positive thresholds computed with $`O(P^2)`$ gates. At the active leaf $z$ compare $`p_0\ge i`$ and $`b\ge z-i`$ over all $i$. Only the true pair passes. Combine the guarded comparisons across leaves into one flag per $i$, and feed those flags to the original [shared positive circuit](../l3-review-windows/review.md#recounting-the-shared-gates). This uses $`O(P^2)`$ extra gates even with the full lookup. There is one evaluation of the old positive network and no old physical selector. Thus the decision on both full closures is unchanged, the size is $`O(P^{u-1})`$, and the actual word is $p'$.

The small additive count fits both original upper comparisons, even at the last integer of the subsequence. Retain the strict margin in [the 64-cycle estimate](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-split/review.md#the-two-budgets) at `de55634e3846fbf18b511be095f06b05d4f2645f`,

```math
            \frac{D_0+1}{v}
                 \le\frac{6540854429}{7864320000000}
                 =\frac1{1200}-\frac{12745571}{7864320000000}.
```

Since $`64u/B\lt 12745571/7864320000000`$, the number of levels is at most

```math
      \lceil(D_0+1)/u\rceil+\lfloor4P/B\rfloor
              \le \lceil v/(1200u)\rceil .
```

So $u=7$ uses at most $`\lceil\ell\rceil-17`$ NOTs on all sufficiently large orders. For $`2^{j-1}\lt v\le (75/128)2^j`$, $u=8$ uses at most $`\lceil\ell\rceil-18`$. These prices fit eight, and respectively any fixed exponent above six or seven. The strict constant is used only to check that charging raw variation at linear scale preserves these budgets.

On the [two representatives](transport.md#one-parity-cube-two-representatives-of-each-point), (17) forces an increase of at least $`\lfloor d/B\rfloor=\Omega(P)`$ in (18). Suppose $`h-l\le\lfloor d/B\rfloor-2`$. On every even upper representative $`p'\ge h+2`$. On every odd upper representative $`p'\le h`$. Use the **single** threshold

```math
                B R+u(|x|+b_1)\ge uB(h+2).
```

The unfloored sum in (18) is at least $p'$ and strictly less than $p'+2$. Thus this threshold would compute parity. Its support graph has $O(P)$ edges after fixing all gate-fed inputs, giving the same contradiction by (14). Consequently $`h-l\ge\lfloor d/B\rfloor-1`$. Only $O(1)$ disjoint direct moves are possible even at the two stated NOT allowances.

## What if a growing saving is found?

For a separate check assume any full decision with $s$ gates and $`k=O(\ell)`$ NOTs. Fix the constants of the [direct obstruction](transport.md#every-permission-must-be-read) uniformly over all free blocks, so $`d\ge\epsilon P`$ in (17). Choose $`0\lt\eta\lt\min(\epsilon/2,1/16)`$ and set $`a_0=\lfloor\eta P\rfloor`$. Put the true binary digits of

```math
                          t=\lfloor |x|/a_0\rfloor
```

first by flagged search. This costs $`O(P^2)`$ total gates and a fixed number of NOTs bounded independently of $P$ and of the proposed saving. Enable every old NOT input by the OR of the nonzero leaf flags and AND the old output with that enable. All old NOTs follow the prefix in the physical DAG. If $t=0$ there cannot be a positive since a row uses $v=P/16$ ports. Otherwise the source runs intact. Thus the circuit has $k+O(1)$ NOTs and $`s+O(P^2+k)`$ gates. This is a test of a class of possible implementations. The enable could be simplified under further redesign.

Take all cuts just before a new prefix of the integer NOT word, a bounded set. For any interval missing the cuts, its endpoints have the same prefix $c$. On a transported positive at the lower representative, $`t\ge c`$. On the upper representative the weight has increased by at least $d$ so $`t\ge c+1`$. On a negative at the upper representative $`t\le c`$. Once again parity would be decided, here just by raw weight at the single threshold $`(c+1)a_0`$ after the wire restriction. This is impossible independently of every suffix computation.

Thus any hypothetical unbounded NOT saving, including either upper target, can coexist with the exclusion of **all** these direct moves up to additive constants in NOTs. The comparison remains literal at $`P^8`$ given enough additive gate slack, in particular if $`s=o(P^8)`$. At saturation this implication gives every degree above eight. Apply the same rule for any fixed exponent above two, and independently on qualifying subsequences. Nothing here produces the hypothetical saving. An argument using an optimizer with separately justified irredundancy or entirely different restricted hard sources has different hypotheses.
