# One observation on a pair

Write $`P_i`$ for the true XOR of the two top endpoints of ladder $i$. Write $`Y_i`$ for its hint. In the [assigned experiment](prediction.md), for a pair $`i,j`$ with hidden bit $E$,

```math
Y_i=P_i\oplus E,\qquad Y_j=P_j\oplus E,\qquad
Y_i\oplus Y_j=P_i\oplus P_j. \qquad (1)
```

This gives one exact parity **before** choosing the second list. There is no need to guess $E$. The remaining question is whether one such constraint can protect both ladders at the cost for two perfect hints.

## Three experiments in order

Consider the following observation rules on the same fixed pairs with unchanged word, paid reads, menus, reports and late index.

* **Perfect.** Give each top parity with the first replies and each row parity after selection.
* **Shared.** Give the hints and late data of the assignment.
* **Pair only.** Give only the exact XOR on the right of (1) with the first replies. Suppress all late side observations.

For optimal maximum path costs we have, at every size,

```math
T_{\rm perfect}\le T_{\rm shared}\le T_{\rm pair\ only}. \qquad (2)
```

Indeed the perfect observer can sample each hidden flip using coins ignored by the reader and apply the original selector. If only public randomness is used, keep the protocol's first list and menu fixed across that extra randomness. In the other direction compute (1) and discard the remaining information. Both simulations preserve the pointwise error requirement and every length cap. The [lower bound](converse.md) will use the most informative experiment. The [upper bound](construction.md) will use the least informative one.

For comparison let $`T_{\rm ind}`$ denote the same cost with independent flips of probability $`\eta^{1/10}/2`$ on individual hints and the original late data. Merely taking the XOR there would produce crossover $`2\epsilon(1-\epsilon)`$ for $`\epsilon=\eta^{1/10}/2`$. The rule (1) would lose its certainty.

## Two score levels

Use $`L=\log_3(1/\eta)`$, $`R=\sqrt\eta`$, $`N=B-1`$. For a sum of $k$ independent signs, positive with probability $`3/4`$, the score function at $v$ is the [binary divergence used for single hints](https://github.com/amcnamara/research-complexity/blob/d6d6c78e1423a5b60b4fc7868c0fd497917ae8a4/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-early-parity/scale.md#two-levels-on-the-same-scale). With logarithms to base three in $`D_3`$,

```math
\begin{aligned}
F(k,v)&=k D_3\left(\tfrac12+\tfrac{v}{2k}\,\middle\Vert\,\tfrac34\right),\qquad |v|\lt k,\\[0pt]
F(k,-v)&=F(k,v)+v,\qquad c=F(1,0)=\log_3(2/\sqrt3),\\[0pt]
F_k(k,v)&=\tfrac12\log_3(4(1-v^2/k^2)/3),\qquad
F_v(k,v)=\tfrac12\log_3((k+v)/(3(k-v))).
\end{aligned}
\qquad (3)
```

For $`0\le w\le1/4`$ set $`x=3/2-w`$. Take $`a=a(w)\gt2x`$ solving $`F(a,x)=1/2`$. Let $y$ solve $`F(a(y),y)=1`$. For both proofs use the following choices.

| Model | Lower experiment | Upper experiment | $w$ | $x$ |
|---|---|---|---:|---:|
| Shared | Perfect | Pair only | $y$ | $`3/2-y`$ |
| Independent | Independent | Independent, ignoring late side bits | $`1/10`$ | $`7/5`$ |

The solution $`a(w)`$ exists uniquely since the first score increases continuously from zero to infinity on the stated branch. It decreases strictly with $w$ by (3). Thus $`F(a(w),w)`$ decreases strictly as well. The [rational brackets](experiments.md) certify its crossing, giving

```math
\begin{aligned}
0.1495496125&\lt y\lt 0.1495496126,\\[0pt]
4.0996537743&\lt a(y)/2\lt4.0996537744,\\[0pt]
4.1724557697&\lt a(1/10)/2\lt4.1724557698 .
\end{aligned}
\qquad (4)
```

In either row $`8.19\lt a\lt8.35`$, $`x\gt1.35`$, $`F(a,w)\ge1`$ and $`ac\gt1.07`$. The first two levels have different jobs. A block whose fitted displacement can be changed at cost at most $`xL`$ is cheap enough to request again within the menu. An error on a block that costs more to change will need a second event. That event is either a wrong displacement surviving the lower cutoff $`wL`$ in the original fits or a single independent hint error. In the shared case the second event can occur on the other ladder.

## Precision

The proofs below give, for either row, with the $n$ limit over even sizes,

```math
\lim_{n\to\infty}\frac{T}{m}=\frac{a(w)}2 L + O(\log L)
\qquad(\eta\downarrow0). \qquad (5)
```

This suffices to decide the leading coefficient. Both arguments are given here, so the comparison can be checked without accepting the independent-flip author result. The proofs trade some precision below the leading order for a construction with **no interior rung reads** inside each block and a single deficit test in the converse.
