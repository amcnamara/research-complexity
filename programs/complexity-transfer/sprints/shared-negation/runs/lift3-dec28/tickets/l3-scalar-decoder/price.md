# The cost of thresholds across many orders

Use [the physical erasure test](erasure.md) on $m$ disjoint stars. Fix one of the two matches at each and allow either that match or its original open star. Every port on this cube is constant or one of $m$ positive variables. All $2^m$ points are positive. The negative tests still matter for the following charge. No extra output reporting a witness is required.

Open the stars in any permutation, starting with all matched. At a step, perform the two comparisons (1) of the erasure test between the two matches with this same exterior. A step passing both comparisons with no pure NOT on its query row forces a strict increase of $T$ on opening that star. Indeed the crossed negative is below the open word. The same conclusion holds using the purely monotone front and ordered decoder version, with its stated interfaces. This direction of the path reverses the order of [equation (2)](erasure.md#count-paid-comparisons).

Suppose a fraction $\delta\gt0$ of all orders have at least $h$ such steps. The uniform order is for counting only. The circuit is deterministic, fixed before the order. The bounds also work if other arguments force these increases.

## A common monotone DAG supplying the needed comparisons

Supply a fixed collection of thresholds $[T\ge t]$ with a threshold inside every charged interval on these orders. Let $b$ count its physical binary gates, including all earlier mixed computation used, once each. Then

```math
  2^b\ge \delta\,h! . \qquad (4)
```

This uses neither consecutive transcript values nor a requirement to return every threshold. Any nested family of positive outputs changing on at least $h$ steps of a fraction $\delta$ of the paths works.

Along one path put a name on each signal. Constants have their own names. A bit changing from zero to one gets the name of the variable opened at that step. An AND takes the later name and an OR the earlier, with the constant one first and constant zero last. Record one child choice per binary gate, breaking equalities to the left. This reconstructs all output names from the labelled DAG alone without knowing the order. List the thresholds in increasing order of $t$. Remove constants and collapse equal consecutive names. Because the thresholds are nested, the result is a subsequence of the input permutation containing at least $h$ distinct names. A fixed ordered list of $h$ distinct names occurs in just $m!/h!$ permutations. This proves (4) even if a gate is used at arbitrarily many thresholds or test sites.

On the second [host implementation](selector.md#actual-values), $h=m$ and $\delta=1$. The nested output gates are the unary thresholds of the sum and are used in the actual selector. A monotone circuit supplying any family hitting all those unit gaps must spend at least $\log_2(m!)$ gates on the underlying raw inputs. This is compatible with the construction and far below $P^8$. In this exact example the restricted computation is sorting Boolean inputs. See [Savage, Theorem 9.6.1](https://cs.brown.edu/people/jsavage/book/pdfs/ModelsOfComputation_Chapter9.pdf#page=23) for the classical monotone sorting bound by path elimination. The subsequence count above permits missing comparisons, extra levels and partial coverage of the orders.

## When only the actual NOT inputs are evaluated

A selected comparison can use complemented earlier decisions. Charging (4) to that circuit as though it produced all thresholds positively would skip a premise. The following version keeps the physical DAG.

Write $N=2^k$. For a binary gate $g$, walk backwards, stopping at raw ports, constants and the **first** NOT on each path. Let $J_g$ be the set of stopped NOT indices. Only gates in the similarly cut input cones of the NOTs are relevant. Wires shared by several cones denote the same gate.

For an attained set $Y$ of actual word values along one ascending path, list the elements in increasing order. For each consecutive pair take the digit $i$ at which they first differ. In the cut cone of producer $i$ the pair fixes the values of every earlier NOT used, to the complements of the common digits. For each $g$ in this cone record the restriction of this setting to $J_g$. Let $a_g(Y)$ be the number of **distinct** settings recorded there over the list. In particular $`a_g(Y)\le\min\{|Y|-1,2^{|J_g|}\}`$. A gate upstream of all NOTs costs at most one choice bit in total. Gates outside the cones cost zero.

Let $\mathcal Y$ consist of the sets from the counted orders. Then

```math
 \delta\,h!\ \le\ \sum_{Y\in\mathcal Y}2^{\sum_g a_g(Y)}
 \ \le\ 2^{N+\sum_g 2^{|J_g|}} . \qquad (5)
```

The last sum in the exponent ranges over relevant physical binary gates. The weights bound the number of choice bits in the proof. Only one gate is paid for in the original circuit even when its weight exceeds one.

**Proof.** Fix the attained set. A transition between consecutive words happens on one opening. Earlier NOT outputs agree at both endpoints. Freezing them to these constants turns the corresponding cut producer into a monotone circuit on the entire path. Its input to NOT $i$ goes from zero to one precisely at that opening. Every binary gate in this specialization inherits one child name just as before. If the same physical gate and the same restriction to $J_g$ recur, its two child signals after freezing are identical functions of the raw variables in the two uses. Thus a single choice bit suffices there. Each needed child gate and setting is included by tracing the same cone. A producer that is a raw port needs no choice bit.

From $Y$ and these bits reconstruct in order the names for the successive transitions. They are distinct because one opening makes only one transition of the whole word, even if it skips many integers. There are $`|Y|-1\ge h`$ names. Counting as for (4) proves the first inequality. At most $2^N$ choices of $Y$ give the second. One may instead count only subsets of sizes between $h+1$ and $m+1$.

If $b_0$ physical binary gates lie in the producer cones and $`|J_g|\le d`$ there, (5) implies

```math
 b_0\ \ge\ 2^{-d}\left(\log_2(\delta h!)-2^k\right).
```

For example, with $2^k=O(m)$, constant $d$, a constant fraction of orders and $h=\Omega(m)$, this is $\Omega(m\log m)$. No such bound on $d$ follows from the model. The unrestricted statement is (5). Positive gates used only after selection do not inflate its price.

## Scope for a growing saving

For every order, even one fixed in advance, the number of clean steps passing both comparisons is at most $2^k-1$. At most $k$ further sites on a disjoint pool have a pure NOT on the blanked row. If $2^k=o(P)$ and $m=\Theta(P)$, all but $o(P)$ steps must therefore distinguish the two matches at the observation or distinguish them on the blank. This applies separately on **every** order. It does not force the same exceptional set on different orders. In particular the cheap first implementation already distinguishes the blanked pair throughout the test while keeping a constant word there.

Equations (4) and (5) price changes of a scalar used by the decision. A short label or a long record of mixed signals without the two comparisons would give neither premise. The [grid-order calculation](../l3-grid-order/scalar.md#selected-comparisons-at-eight) at `e9c4e3a6bb7b548d62e651b4ce9a44e35429b736` gives upper costs for simultaneous and selected comparisons. Its implicit comparison reuses gates independent of NOTs. Formula (5) instead records the distinct earlier settings needed to name forced changes on a common order.

## Pricing row-local exceptions against the hard product

Only this paragraph uses the [three Lift2 lower premises](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing). Use the [physical product installation](../l3-product/product.md#the-map-and-constants) at `e9c4e3a6bb7b548d62e651b4ce9a44e35429b736` with $M=\Omega(P/\log_2 P)$ blocks individually hard above $P^8$. Each varying physical row belongs to at most one block. Suppose $q$ NOTs have pure inputs. Fix every block touching their rows to the all-ones positive of that block. This fixes at most $q$ blocks, makes the $q$ gates constant and leaves all promised completions of a product on at least $M-q$ blocks. No support or depth bound is imposed on the remaining NOTs. More generally the same deletion works for any $q$ NOTs whose entire raw ancestry meets only $r$ varying blocks, with $r$ in place of $q$ on the right below.

```math
 2^{k-q}\ge M-q+1 .
```

Indeed on each remaining fresh block take a minimum-word positive with the earlier choices saved and later blocks high. Some negative must have higher word. Otherwise the [positive comparison with a sign on a tie](erasure.md#count-paid-comparisons) at the minimum separates within the block budget. The negative word cannot exceed that at the preceding positive, so each step drops the word. This uses only one active circuit at a time.

In particular for $k\le\lceil\log_2 P\rceil$ we have $`k\ge\log_2 P-\log_2\log_2 P+q-O(1)`$. Thus at most $`\log_2\log_2 P+O(1)`$ distinct query rows can use the pure-NOT exception in any such design. In a stable context the first matched equality and the blank equality at a site force that exception. This discounts local masks even if all later gates are shared. No argument here forces many masks in an optimal circuit.

[orders.py](orders.py) checks 6,408 threshold subsequences and reconstructs the changes on all 9,600 paths in 80 fixed-seed small circuits. Sixty of the paths use at least one gate in different settings. An explicit two-NOT control has second producer $`(\neg a\land b)\lor c`$. When opening $b,a,c$ in that order, the same OR has to select different children in the two specializations. The counting bounds, restricted product and application to the full host are hand proofs.
