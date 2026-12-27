# Receiving comparison with the optimized price

[TRANSFER's split](https://github.com/amcnamara/research-complexity/blob/8892fe929933d6a97df9db715919d758261cc9f1/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-misses/transfer.md) optimizes $`C=b+R`$ jointly over producers and support rules. [Our fixed example](https://github.com/amcnamara/research-complexity/blob/673a0d156855b58db1a7f39ce151304c2b2170a7/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-support-overlap/fixed.md#controls) does not lower-bound that optimum. The first mismatch is that the producer can simply drop the arm giving different contexts for the same low supports. Conversely the small optimized witness in TRANSFER doubles a complete lower proof. In the doubled branch, on any missed minimum $M$, both invocations have support exactly $M$. At a hole occupied by the first root, the exterior already contains the second. Thus the overlap there is $`|M|`$. One cannot assume small overlap from a cheap cover.

Here are consequences in the other direction, using only the receiver's **published size inequalities**. They concern its original, exact, single-output weight splits. No graph estimate is independently asserted here. No part of the comparison changes the inputs of an instance.

## Two different splits

Use [the two prices from the same hierarchy](https://github.com/amcnamara/research-complexity/blob/efcf0284350fd62d0c91266fc1a0464ed7916107/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-misses/spread.md#two-prices-from-the-same-hierarchy) and [the edge bound (7)](https://github.com/amcnamara/research-complexity/blob/51597226dc4dbe7db5cc4934343ecc575f7fe720/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-support-overlap/groups.md#data-and-bound). Write $`B=s+C+1`$. Take **any** producer with $`b\le n^{O(1)} B`$ and choose one proof per missed minimum. Write $w$ for the maximum number of distinct crossing sets seen at a physical node on those proofs. Since $`p\le n`$,

```math
 S_0(f)\le s+O(1+p^2bw^2)\le n^{O(1)} B w^2 . \qquad (13)
```

* At the **power** split, $`B\le k^{1+o(1)}`$, $`S_0(f)\ge k^{\sqrt2-o(1)}`$ and $`n=k^{o(1)}`$. Thus $`w\ge k^{(\sqrt2-1)/2-o(1)}`$.
* At the **ratio** split, $`S_0(f)/B\ge2^{\Omega(r/\log r)}`$ and $`n=r^{3+o(1)}`$. Hence $`w\ge2^{\Omega(r/\log r)}`$ after absorbing any polynomial factor in $n$. If all chosen crossings have size at most $d$, listing their labels in increasing order and padding gives $`w\le(n+1)^d`$. Thus $`d=\Omega(r/(\log r)^2)`$, in particular $`d\ge n^{1/3-o(1)}`$.

The second conclusion forces, for each such producer, a missed minimum for which **every** proof has some large cut. Choose a proof minimizing the maximum cut for each minimum to see this. Consequently even changing the producer within this price range cannot make logarithmic overlap available on that split. The two statements can hold at different parents. Neither claims superpolynomial growth in $B$.

## Polynomial prices on all essential inputs

[The receiver's length calibration](https://github.com/amcnamara/research-complexity/blob/17d873e3bf81b516c6cb77f7bae08e9529d07181/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-misses/length.md) gives another comparison. Fix $`A\ge1`$, $`1\lt\alpha\le\sqrt2`$. On its full $N$ inputs the bit is $`h(x,y)=g(x)\lor\bigvee_i y_i`$. All inputs matter and its weight guard counts them all. Use these facts at that pin, including [the restriction step](https://github.com/amcnamara/research-complexity/blob/17d873e3bf81b516c6cb77f7bae08e9529d07181/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-misses/consequence.md#fixing-the-scale-without-losing-the-rule) before the length choice.

* The $x$ block has $m$ inputs with $`p\le m\le n=k^{o(1)}`$, $`N=k^{1/A+o(1)}`$ and $`S_0(g)\ge k^{\alpha-o(1)}`$. Its split has a source of size at most $`k^{1+o(1)}`$.
* The full source plus supplied producer and covers cost $`N^{A+o(1)}`$ or less. Every matrix of this witness admits $`N^{o(1)}`$ rectangles. Its old branch uses the doubled producer.

**All affordable producers.** For any exact full producer of size $`b\le N^{A+o(1)}`$ choose proofs only for missed minima in the $x$ block. They are still missed minima on the full cube. They need no $y$ labels, so they survive setting every $y$ to zero, with identical sets at the same gates. The resulting circuit is exact for the old lower child. Apply (7) on this restriction. It gives

```math
 N^{A\alpha-o(1)}\le S_0(g)\le N^{A+o(1)}w^2,\qquad
 w\ge N^{A(\alpha-1)/2-o(1)} . \qquad (14)
```

Here $w$ already counts only those chosen old proofs. This includes any producer in an optimum pair. Pinning is used solely in the proof. In (14) it matters that $p$ is still at most $m$ and thus subpolynomial in $N$. At least one old missed minimum forces overlap $`\Omega(\log N/\log(n+1))`$ on every proof. With [the fourth-power logarithmic floor](https://github.com/amcnamara/research-complexity/blob/efcf0284350fd62d0c91266fc1a0464ed7916107/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-misses/spread.md#two-prices-from-the-same-hierarchy) this is $`\Omega((\log N)^{3/4})`$, which alone does not exclude $`\lceil\log_2 N\rceil`$.

**One rectangle of the supplied producer.** There is a stronger direct count for the particular doubled branch. If there are $`\mu`$ old missed minima then the old upper child OR the disjunction of their terms gives $`S_0(g)\le k^{1+o(1)}+O(1+p\mu)`$. Thus $`\mu\ge N^{A\alpha-o(1)}`$. For each such minimum, take a proof at the old lower root and a context repeating it on the other wire. All these cells must be accepted under every valid rule and have distinct crossings, exactly the corresponding minima. If $t$ rectangles cover this matrix, at least one contains $`\mu/t`$ of the chosen cells. For the supplied cover this is

```math
 \text{distinct crossing sets in a single accepting rectangle}
 \ \ge\ N^{A\alpha-o(1)} . \qquad (15)
```

Even allowing $`t\le N^{A+o(1)}`$ on that same producer leaves $`N^{A(\alpha-1)-o(1)}`$. These counts do not use a different support rule at different occurrences. They explain why enumeration may be expensive even inside a single rectangle. The conclusion (15) uses the repeated wire. The all-producer conclusion (14) uses the reconstruction inequality and makes no assertion about the number of rectangles at the identified node.

These are deductions from pinned working arguments. In particular the square-root exponent uses the stronger size premise. The first [power comparison](https://github.com/amcnamara/research-complexity/blob/8892fe929933d6a97df9db715919d758261cc9f1/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-misses/transfer.md#a-concrete-unconditional-family) alone allows $`\alpha\le 2^{1/5}`$ in (14)–(15) with the corresponding calibration. This analysis neither verifies the external estimates independently nor establishes the price of the best redesigned producer with the default rule.
