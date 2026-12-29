# Paying for changes in a shared circuit

Use the [change theorem](chains.md) on the fixed central range $`4v,\ldots,12v`$, with $P=16v$, $`\ell=\log_2 P`$ and $`L=\log_2\ell`$. Keep the original two full closures and the [reviewed disagreement](https://github.com/amcnamara/research-complexity/blob/7c471e9bb215ef3b527472987a2d50a081694d65/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-projections/review.md) $Z$. Let $`s\le P^a`$ count all physical gates, for fixed $`a\ge1`$, and let $K$ count the NOTs in **one implementation**. Use coverage $`P^{-b}`$ for fixed $`b\ge0`$ and ordinary read allowance $`1\le R\le(\log_2 n)/256`$ as in the theorem. The averages in this note are total occurrences in joint proofs divided by $Mn$.

## Cost of a weight configuration

Designate $u$ physical NOT outputs determined by weight on the required residual inputs, with the same values for both signs at each weight. They may be interspersed with the remaining NOTs. Choose a most frequent configuration of these $u$ outputs on the central weights. If that configuration occurs on $g+1$ weights then

```math
 g+1\ge(8v+1)2^{-u}.
```

Substitute these outputs and the allowed constant regional observations and checks only as in the theorem. Retain $q$ other physical NOTs accounting for every remaining signed computation used by the continuation or these NOTs. Thus $`K\ge u+q`$. Any omitted internal gates used only for substituted observations are still paid. All raw occurrences in any other uses of positive internal signals count as usual for the joint proofs. Weight thresholds or arbitrary positive signals need justification for being constant if they too are to be substituted at no proof cost.

Suppose the common test at those weights has the stated coverage **uniformly over histories for each covered base**. This can be required for every eligible placement or checked on the one constructed after specifying the allowed checks and $R$. The proof also works with any fixed common configuration with its actual number $g+1$ of selected weights. Let $H$ bound strict changes of the $q$-bit word on any positive enlargement chain in the test. In fact it suffices to bound those starting at a covered base. By (1) of the theorem,

```math
 g+1=O_{a,b}(R^2 2^H),\qquad
 u+H\ge\ell-2\log_2 R-O_{a,b}(1).
 \qquad (3)
```

For $g=0$ these estimates follow directly. If given $J$ outer settings with the same guarantees instead, use $`\log_2 J`$ in place of $u$ in (3). Such a substitution alone implies no physical charge. The bound for physical NOTs in the stated implementation is

```math
 K\ge\ell-2\log_2 R-(H-q)-O_{a,b}(1).
 \qquad (4)
```

In particular a proposed saving $`K\le\ell-S+O(1)`$ needs some $`g+1=\Omega(2^{S+q})`$ in the largest configuration. Here $`2^S`$ is the scale before allocating any of the remaining NOTs to varying observations. It needs $`H\ge q+S-2\log_2 R-O_{a,b}(1)`$ as well. This includes configurations consisting of nonconsecutive weights.

## Bounds on actual changes

Draw a directed edge from one remaining NOT to another if the former feeds the latter through positive gates with no intermediate NOT or substituted signal. Count an edge only once even when there are many such routes.

* **Parallel observations.** With no edges, each recorded bit is antitone under inclusion. Thus $H=q$ is a valid upper bound. No producer read hypothesis is needed for the negative outputs. Any use of a shared positive producer by the main proof still counts. Even a bit depending on an arbitrary subset of ports and changing on the negative splice is allowed. The proved inequality reduces to $`K\ge\ell-2\log_2 R-O_{a,b}(1)`$, for arbitrary $q$.
* **Range.** With dependencies, the word is lexicographically nonincreasing. If it can realize at most $m$ values per coherent chain, take $`H=m-1\le 2^q-1`$ for the actual maximum $m$. A global range bound also suffices. The range refers to all the recorded NOTs. A [visible output report](observations.md) can have far smaller range.
* **Paths.** Write $`p_i=1+\sum_{j\to i}p_j`$, counting all directed paths ending at the $i$-th NOT including the singleton. On a fixed chain, let $`d_i`$ count its drops from one to zero. Between any two successive drops of that bit it must rise. At a rise its input goes from high to low though the raw ports have only increased. At least one immediate predecessor must have dropped on that step. Charge one such drop. Distinct intervening rises of this bit charge distinct steps, so $`d_i\le1+\sum_{j\to i}d_j\le p_i`$ by induction. Each word change includes a drop at the first difference. Thus $`H=\sum_i p_i`$ suffices. In (4) one may pay only the number of paths of positive length for $H-q$. This can remain bounded with $q$ unbounded. A predecessor drop may serve several successors.
* **Layers.** For $`q_1,\ldots,q_t`$ NOTs in ordered layers with every edge going to a later layer, one can also use $`H=\prod_{i=1}^t(q_i+1)-1`$. In each constant interval of the earlier layers the current layer only decreases coordinatewise. Hence it subdivides each such interval into at most $`q_i+1`$ intervals. Equivalently, the path count in the complete layered graph chooses at most one gate per layer and omits the empty path.

The dependency bounds require the stated joint read condition, including proofs of high inputs of upstream NOTs currently outputting zero. The cost is a sum, even if several proofs use the same physical wire. If only separate bounds $`R_0 Mn`$ are available and at most $z$ such upstream zeros need certification, one can take $`R=\lceil(z+1)R_0\rceil`$ in range, with the placement for this budget.

A simple extremal test of the parallel variation count uses $q$ distinct information leaves. At each detect that both of its tuple ports are high by one AND and complement it. These $2q$ gates can exhibit $q$ changes by successively doubling those leaves whenever $`g\ge q`$ and there are enough leaves. At a fixed history size between one and $q-1$ the record can also vary with **which** leaves were doubled. This is a test of the variation estimate only. No correct decision is supplied by these detectors.

## Scales at fixed degree

The following are necessary costs for the specified class. Use the same fixed $a,b$ throughout a sequence, including at the literal cap $a=8$. All constants in (3) and (4) are uniform over the indicated $q,R,g$. In the first four rows assume parallel observations, or only a bounded number of paths of positive length with the joint read guarantee.

| Proposed budget | Implication |
|---|---|
| $R=O(1)$ | $`K\ge\ell-O_{a,b}(1)`$ for a fixed read bound, excluding every unbounded saving, including on a subsequence. |
| $`R=O(\ell^\theta)`$ with $`0\le\theta\lt1/4`$ | $`K\ge\ell-2\theta L-O_{a,b}(1)`$, stronger than the halfway leading coefficient. |
| $`K\le\ell-L/2+O(1)`$ | The untouched scale is $`\sqrt{\ell}`$. The average must reach order at least $`\ell^{1/4}`$ on a suitable test. |
| $`K\le\ell-L+O(1)`$ | The untouched scale is $`\ell`$. The average must reach order at least $`\sqrt{\ell}`$. |
| Arbitrary dependencies, $R=O(1)$ and $`q\le\lfloor\log_2 L\rfloor-1`$ | $`K\ge\ell-L/2+\log_2 L-O_{a,b}(1)`$. |
| Arbitrary dependencies, $R=O(1)$ and $`q\le\lfloor\log_2 L\rfloor`$ | $`K\ge\ell-L+\log_2 L-O_{a,b}(1)`$, a smaller unbounded gain over the original lower scale within this class. |

For the last two rows use $`H-q\le 2^q-1-q`$, nondecreasing for integers $`q\ge0`$, and substitute the maximum allowed $q$. Bounded $q$ at bounded reads still gives the lower endpoint. If $`q=o(\log_2 L)`$ the loss is at most $`L^{o(1)}`$ up to constants. The growing $q$ conclusions use the joint proof condition.

For clarity about necessity, suppose $`K\le\ell-S+O(1)`$ for a growing $S$ and $`H\le q+C`$ for fixed $C$. Take $R$ the smaller of $`\lfloor(\log_2 n)/256\rfloor`$ and $`\lfloor c 2^{S/2}\rfloor`$ for a sufficiently small fixed $`c\gt0`$ depending on the constants. Then (4) is impossible. On the resulting placement all but a fraction less than $`P^{-b}`$ of bases have **some** history at which **every** joint proof has average above $R$, for any chosen fixed $`b\gt0`$. This gives the scale $`\Omega(\min(\ell,2^{S/2}))`$. It does not identify one common expensive history or force expensive proofs at the unextended bases. The test depends on the budget.

## Full implementation and comparison

On a positive the upper answer $`F_+`$ is high, and a low $`F_-`$ places it in $Z$. On a negative $`F_-`$ is low, and a high $`F_+`$ places it in $Z$. Thus a correct raw residual decision $G$ gives the full separator $`F_-\lor(F_+\land G)`$. Conversely, restriction of a full separator to $Z$ is free.

The [pair](https://github.com/amcnamara/research-complexity/blob/7c471e9bb215ef3b527472987a2d50a081694d65/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-projections/review.md) uses $`O(P^{7/2})`$ gates and $`k_0=\ell-L+O(1)`$ NOTs. Under the [reviewed joint implementation hypotheses](https://github.com/amcnamara/research-complexity/blob/7c471e9bb215ef3b527472987a2d50a081694d65/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-residual/review.md), a raw $G$ with $`K\le\lceil\ell\rceil`$ NOTs and size $`s\le P^8`$ gives, for $`h=\max(K,k_0)`$ and $`d=\lceil\log_2(h+1)\rceil`$, a joint computation including both final gates with

```math
 h+3\ \text{NOTs at most},\qquad
 (2d+3)(s-K)+O(P^{7/2})\ \text{total gates at most}.
```

Consequently $`s=o(P^8/L)`$ suffices for the literal cap. Apply the lower test to the raw decision if it has the stated architecture, or to an entire redesigned circuit if **its actual gates** meet the hypotheses. Joint encoding can change those hypotheses. In particular, an extra rank supplied from outside a raw circuit cannot be silently treated as both free and already included among its $u$ bits.

The [reviewed affine construction](https://github.com/amcnamara/research-complexity/blob/7c471e9bb215ef3b527472987a2d50a081694d65/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-windows/review.md) at $`O(P^6)`$ gates and at most $`\lceil\ell\rceil-17`$ NOTs is still available. With the [induced packing, fixed-alphabet Index lifting and rational Tseitin degree premises](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing), retain

```math
 \ell-L-O(1)\le K_8(P)\le\lceil\ell\rceil-17 .
```

The restrictions on joint proofs and actual changes leave the unrestricted interval unchanged. No upper improvement, or lower improvement for arbitrary shared redesign, follows here.
