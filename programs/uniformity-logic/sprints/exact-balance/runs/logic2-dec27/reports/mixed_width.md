# How many positions can disagree with the specified mixed cells?

Supervisor · 28 December 2026 · [Decision](../../../../../OBLIGATIONS.md) · conditional hand proof

**Retain the width separation.** In fact [DECIDE's parameters (15)–(17)](https://github.com/amcnamara/research-complexity/blob/caae6c9ee0b47149ca62e8b84e94abfc18f8e792/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-pairs/maps.md) already force the extra inequality in [the lower bound](https://github.com/amcnamara/research-complexity/blob/caae6c9ee0b47149ca62e8b84e94abfc18f8e792/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-pairs/width.md). The separation survives a larger allowance of errors.

Use [the original pools and (12)](https://github.com/amcnamara/research-complexity/blob/caae6c9ee0b47149ca62e8b84e94abfc18f8e792/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-pairs/protocol.md). For every exact support of size at most $d$, a cell must say one if its pool meets the colliding labels of all $h$ maps, and zero if it meets those of at most $`h/4`$ maps. Other replies are free. Each positive Boolean reply must have a subset of at most $k$ present labels forcing that reply on every allowed superset. On each support separately exempt any

```math
 E_*=\left\lfloor\frac{q}{4Dh}\right\rfloor
```

positions, where $q$ is the pool prime, $D$ the fixed number of base-$q$ digits and $r$ the fixed number of map digits. Then the minimum width obeys

```math
 \left(\frac{1}{4(r-1)}-o(1)\right)h
 \ \le\ k_{\min}\ \le\ 2(\lfloor h/4\rfloor+1).
```

For the upper bound choose one exactly above the quarter threshold. Listing one pair per witnessing map suffices. This upper bound concerns only the two implications of (12). The half threshold in the parent also handles a stronger population requirement.

## Exponent check

For $`\chi=(1+\sigma)/2`$, expand

```math
 \kappa+\kappa/L-a-(1-\gamma+a)
 =(1+1/L)(\kappa-\chi)
 +(\sigma+\gamma-(L+1)a)+(L-1)(a-\chi/L).
```

The first two terms are positive and the third nonnegative. Thus $`v\gt1-\gamma+a`$ throughout the range. In particular $`E_*`$ dominates any fixed multiple of $`N^{1-\gamma}`$ eventually. Also $`q=o(d)`$ since $`v\lt\chi\lt\kappa`$, and $`hB=o(N)`$ since $`(L+1)a\lt\sigma+\gamma\lt1`$. The number of trials is $`w=qR`$ with $`R\ge1`$. A given label uses distinct positions in those trials.

## Choosing the centers

Fix any $`0<\epsilon<1/4`$. Suppose $`k(r-1)\le(1/4-\epsilon)h`$, so $`k\le h`$. Change the heavy bucket cutoff to $`F=N/\sqrt{dq}`$. Thus $`qF=o(N)`$ and $`N/F=o(d)`$. Partition the universe into chunks of at most $d$ labels. By the map bound (20) and the lone-label charge in (32), the number of incidences with buckets of size above $F$ is at most

```math
 2\Delta N+h(N/F)\lceil N/d\rceil=o(hN).
```

Hence only $`o(N)`$ centers have more than $`\epsilon h/2`$ heavy incidences.

At step $`0\le j\le E_*`$ let $U$ be the union of the earlier certificates. Forbid the preceding pools, $U$ and every light bucket through an earlier center. This removes at most $`j\lceil N/q\rceil+jk+jhF=o(N)`$ labels. Exclude centers with too many heavy incidences and centers whose light buckets meet $U$ on more than $`\epsilon h/2`$ maps. The latter remove at most $`2|U|F/\epsilon=o(N)`$ by counting incidences. Over the remaining labels, at most $hB$ are singletons somewhere. Choose a center that is never a singleton and one other remaining partner in its bucket for each map.

On this star all incident pools of the center force one. To keep earlier witnesses and the star partners out of its chosen pool, discard at most

```math
 D(jk+h)R\le w/4+DhR=(1/4+o(1))w
```

trials by the residual polynomial agreement bound. Prior positions and erroneous positions on the star together cost at most $`j+E_*=o(w)`$ further trials. Record one remaining pool and a certificate of its actual positive answer.

The final union of the $`E_*+1`$ certificates has size at most $`(E_*+1)h=O(q)=o(d)`$. At each recorded pool only its own center can belong to that union. Even if present, the center can have partners on at most $`\epsilon h`$ maps from heavy or earlier contacts, plus at most $`k(r-1)`$ from its own certificate. Future labels avoid its light buckets. This forces zero at every recorded pool. All their answers are one by certificate inclusion, violating the budget on this single support. Taking arbitrary fixed positive $\epsilon$ proves the lower bound.

**Scope.** This prices direct reproduction of the specified cell replies on arbitrary exact supports. [Fixing maps before any replies](pair_schedule.md) asks different questions and pays extra address bits. That layout aims at final support recovery. There is no conclusion here against other fixed layouts or arbitrary machine decisions.

I replayed [controls.py](../tickets/l2-decide-pairs/controls.py) including 4,096 witness unions and the five trust-zero [Width.lean](../tickets/l2-decide-pairs/Width.lean) declarations. They concern the parent. The altered threshold and asymptotic charges above await independent review.
