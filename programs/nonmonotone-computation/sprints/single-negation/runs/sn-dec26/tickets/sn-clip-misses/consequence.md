# Returning to the guard-zero comparison with the original covers paid

**Receiving verdict.** A fixed-power obstruction survives charging the original witness. We obtain this on new instances. The earlier nearly quadratic example used a [sparse matching premise](https://github.com/amcnamara/research-complexity/blob/05f3ab61e48a1b7f2d13c730c6dfb838bf67d134/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-price/review.md#where-the-exponent-comes-from). We do not infer a bound on the miss costs of those particular weight children.

Assume the [guard-domain transfer, (12)–(13)](https://github.com/amcnamara/research-complexity/blob/c01cf9ae50b63048da90229dfb929cb9d47038e7/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-guard-domain/prices.md#the-second-price-recovers-a-decision), a prior hand argument. Fix $`1\lt\alpha\le\sqrt 2`$ using [the stronger seed](spread.md). One can use $`1\lt\alpha\le 2^{1/5}`$ with [the first seed](transfer.md#a-concrete-unconditional-family) alone. Along unbounded lengths $N$ there are total increasing one-NOT instances with the following properties.

* The source, an exact positive producer of its one cofactor and the total physical rectangle count for its support-only miss rule cost $`O(N\log^4(N+2))`$ **combined**.
* A redesigned positive producer need only agree with the one cofactor where the new guard is zero. Require a support-only language on this producer whose enabled answer is the whole target on every input. For every fixed $`\epsilon\gt0`$, eventually every such redesign with at most $`N^{\alpha-\epsilon}`$ binary gates needs $`2^{\Omega(N)}`$ rectangles at a **single physical node**.
* At $`O(N^\alpha)`$ gates there is a whole realization with at most one rectangle per node.

These bounds still permit polynomial overhead in the full price. The final instances need not have a weight threshold guard. The price refutation for thresholds is on the inputs **before** this final transfer.

## Fixing the scale without losing the rule

Take the power comparison at the chosen split, with $`s\le 2k+O(n^2)`$, $`C\le O(nk)`$, $`n=k^{o(1)}`$, and $`S_0(f)\ge k^{\alpha-o(1)}`$. If $`S_0(f)\gt k^\alpha`$, fix one variable and retain the harder positive restriction. Repeat until first at or below $`k^\alpha`$. The process terminates. At each step the parent is the OR of the zero restriction and the variable AND the one restriction. Thus the retained child has size at least half the parent size minus one. The final function $g$ satisfies

```math
 k^{\alpha-o(1)}\le S_0(g)\le k^\alpha .
```

Let $I$ be the set of old inputs fixed to one. The threshold becomes $`p'=p-|I|`$. It must lie between one and the number of surviving inputs, for otherwise a pinned child itself decides $g$ at cost at most $k$. Each child circuit simply retains the constants at pinned leaves. In particular the upper child is $`g\land H_{p'}`$ and the lower is $`g\lor H_{p'}`$.

Proofs can omit some one pins. To keep support consistency on the remaining labels, test a new support $S$ by asking if $`S\cup I`$ avoids containment in every original negative. Double the pinned lower producer as in (1). At every old hole, the outside support **together with all of** $I$ enables the original lower child via the other invocation, so this enlarged set has at least $d$ labels. It still has at most one possible fit. Against that fit the row must supply a missing label. An accepted support with the pins adjoined satisfies the original lower child and has no fit, and therefore satisfies the parent. Below $`p'`$ any enabled lower proof with all one pins adjoined is already below $p$ and is a lower positive, so it has no fit. This proves soundness, coverage and the same $`O(nk)`$ upper bound on the original price after fixing coordinates. It avoids a potential dependence on *which* one pins were actually read.

## Applying the prior theorem

Use $`G=H_{p'}`$ and continuation $`U\lor(L\land z)`$ on the pinned children. Then the zero and one cofactors are $U$ and $L$, respectively, and the price $`C_{\rm miss}`$ there is $`1+C`$. Apply [the linear input construction](https://github.com/amcnamara/research-complexity/blob/c01cf9ae50b63048da90229dfb929cb9d47038e7/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-guard-domain/linear.md) with prime $`t=\Theta(nk)`$. Its new inputs are native to the new source and remain fixed throughout the redesign comparison. It has $`N=\Theta(t)=k^{1+o(1)}`$ inputs. The source and transported miss witness add at most $`O(t\log^4(t+2))`$ to a constant times the old price. The source has at least linear size since on a fixed accepting old input it tests a bank requiring every one of $`16t`$ positions. A pure codeword passes and removing the selected label at any one position loses occupancy.

Every producer in the second assertion has fewer than $`S_0(g)`$ gates eventually, hence by (13) some node needs at least $`2^{191t-2}`$ rectangles. For the third assertion take a positive decision for $g$ in the explicit formula for the lifted target. It costs at most $`k^\alpha+O(k+t\log^4(t+2))=O(N^\alpha)`$. Accept every proof. This completes the price comparison.

The [earlier calibration](https://github.com/amcnamara/research-complexity/blob/c01cf9ae50b63048da90229dfb929cb9d47038e7/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-guard-domain/prices.md#a-separate-conditional-calibration) gave exponent two for the cap without the initial cover bound. Reaching two here would follow, for example, from a family of the type in [the general condition](transfer.md#a-general-condition-on-the-false-inputs) with polynomial ordinary circuits, maximum negative size $M$, $`\log n=M^{o(1)}`$ and $`\log S_0(F)\ge M^{1-o(1)}`$. In that case the hierarchy needs only $`\log_2 M+O(1)`$ levels and the single-level floor can have logarithm $`M^{o(1)}`$. No such estimate is used here.
