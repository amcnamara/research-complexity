# What survives every ordering of the same gates

**Candidate for reuse.** A dense chain gives one set of all but boundedly many physical NOTs with witnessed dependencies in **every** legal gate order. Each pair in this set admits linearly many disjoint comparisons on the chain, chosen once for the pair independently of gate order. Changing the chain is a different quantifier. The next construction separates those questions.

## Setting and quantifiers

Use [the shared-negation comparison](../../../../SPRINT.md#one-fixed-comparison) at `c060812c806717c8acbca153a2de1d39121b3dfc`. For $P=16v$ ports set $\ell=\log_2 P$, $L=\log_2\ell$. Use the fixed labelled Lift2 ordered split graph, matching, request order, trees and first-core singleton charge. Accept the full upward closure $U$ of coherent binary edge-address rows and reject the full downward closure $V$ of common two-entry edge-table columns, with zero error. Charge each binary AND or OR and unary NOT gate, including input complements and shared gates, once. Inputs, constants, wires, fan-out and depth are free. No advice about an order of restrictions is an input. Write $X=U\cap Z,Y=V\cap Z$ for [the original disagreement](../l3-review-projections/review.md) $`Z=\{F_-=0,F_+=1\}`$. Keep [induced packing, fixed-alphabet Index lifting and connected rational Tseitin degree](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing) for the existence and length of the hard chains. The word arguments require none of these.

Fix a physical decision, including its $k$ NOT gates. Choose a legal topological order and write $p$ for their **inputs**, read as an integer with the earliest digit most significant. On a raw increasing chain take the set $S$ of distinct words and write $`\delta=|S|/2^k`$. Retain one point per word. The first differing NOT input can only increase, so the same retained points are ordered by their words in every legal gate order. Distinctness is independent of that order.

For $i\lt j$ a witness is two points in increasing order such that digit $j$ drops and the only gain among the digits **before** $j$ is at $i$. Earlier losses are allowed. Tracing the drop backwards through positive gates finds a path from the output of NOT $i$ to the input of NOT $j$ without any intermediate NOT. Indeed every dropped positive gate has a dropped predecessor, no raw input drops, and only that earlier NOT output drops. The path may have no intermediate gates. This also exhibits an essential dependence of the input of $j$ on the output of $i$ in the positive circuit obtained by treating the earlier NOT outputs as independent inputs. Starting with the lower point, first decrease just that input. The result is bounded above by the value at the higher point, hence it already falls. This implication concerns actual producers. It does not by itself make the path indispensable to the final answer under arbitrary redesign.

## A common ordered subset

Here is the counting argument used below, following the supervisor's proposed safe erasures. Identify words with their sets of ones. At $i\in x\in S$ call the erasure safe if no member of $S$ is obtained by clearing $i$ and turning on any subset, possibly empty, of **later** zeros. For an unwitnessed pair $i\lt j$ with both bits one in $x$, at least one erasure is safe. Otherwise take the two alternatives, first the one erasing $i$, then the one erasing $j$. They agree up to $i$, excluding $i$ itself. The first may have extra ones between $i$ and $j$ but the second cannot. This gives the forbidden witness.

All safe erasures have **different** images outside $S$. With the same erased index reconstruction is unique. If different indices $i\lt j$ produced the same word, the source of the second erasure would be an allowed alternative to the first. For a matching of $r$ unwitnessed pairs let $X_r$ count its double ones on a uniform word. Then

```math
 \mathbb E[1_S X_r]\le1-\delta,\qquad
 \mathbb E X_r=r/4,\qquad \mathrm{Var}(X_r)=3r/16 .
```

The indicators on disjoint pairs are independent. By the covariance bound,

```math
 \delta r \le 4(1-\delta)+\sqrt{3r\delta(1-\delta)} .
```

In particular $\delta r\le 10(1-\delta)$, by squaring when $\delta r\gt4(1-\delta)$ and solving the quadratic. Delete endpoints of a maximal matching. At most $20/\delta$ gates were deleted. Every remaining pair has a witness and thus a directed physical path. Denote the remaining gates by $R$. The order **on this set** must be identical in every legal ordering of the DAG.

## Robust witnesses, simultaneous in gate order

Call a comparison stable for a pair in $R$ if its words agree off $R$ and witness that pair in the order restricted to $R$. It is then the **same witness in every legal ordering**. Gains outside $R$ would invalidate that inference in general.

Set $r_0=\lceil 21/\delta\rceil$. For each pair in $R$ consider maximum matchings of stable comparisons, now on the **retained points**, so no point may be used twice for that pair. Call a pair weak if that maximum is less than $`|S|/(4r_0)`$. Suppose $r_0$ disjoint weak pairs of gates exist. For each take endpoints of a maximal matching of its stable comparisons. In total this removes less than half the retained points and kills every stable comparison of these pairs.

Partition the rest by the exact values outside $R$. Some fibre, projected to $R$, has density at least $\delta/2$ in its cube by averaging. No projected words are duplicated in this fibre. Its missing pairs include the chosen matching of $r_0$ gates, contrary to the erasure bound. Therefore deleting fewer than $2r_0$ more gates, by a maximal matching of weak pairs, suffices. We have proved

```math
 \begin{aligned}
 &\text{at most }20/\delta+2\lceil21/\delta\rceil
       \text{ exceptional physical gates},\\[0pt]
 &\text{at least }|S|/(4\lceil21/\delta\rceil)
       \text{ disjoint stable comparisons for each other pair}.
 \end{aligned}                                                     \qquad (1)
```

Comparisons may be shared between different pairs. Witness status in (1) uses the full list of earlier digits in the original circuit even after selecting the good set. Deletion here means omitting vertices from the conclusion, with no change to the measured circuit.

## Which simultaneous conclusions follow

At the reviewed endpoint $k\le\ell-L+O(1)$ a chain with $\Omega(P/\ell)$ distinct words has $\delta=\Omega(1)$. Thus (1) gives a constant exceptional set on that chain with $\Omega(P/\ell)$ comparisons per remaining pair. One chain alone gives a **structural** set of all but $O(1)$ gates joined in order by positive paths in the fixed physical DAG, independent of all placements and orders of restoration. Other chains need not activate those paths in the same way.

With a common density lower bound one may take the union of the exceptions over any bounded number of chains. More generally fix any probability law on eligible chains, including any choices of successful points depending on traversal. Write $b$ for the uniform bound on exceptions in (1). Delete gates with probability more than $\epsilon/2$ of being exceptional. There are at most $2b/\epsilon$ such gates. Every remaining **pair** then has the stable conclusion with probability at least $1-\epsilon$. The event can depend on the pair. Neither conclusion justifies interchanging the choices of chain and exceptional set for an unbounded family.

## Checks

[Orders.lean](Orders.lean) proves the erasure dichotomy, injectivity, exclusion from the family and the comparison under reordering on a fibre. [orders.py](orders.py) checks all 65,535 nonempty families of four-bit words with 346,240 safe erasures and 162,304 double hits. It verifies 631 reorderings of witnesses with fixed outside values and finds 123 losses without that hypothesis on abstract orders preserving the two-word orientation. Those permutations need not be orders of a single circuit. The counting, matching extraction, physical interpretation and scale are hand arguments.
