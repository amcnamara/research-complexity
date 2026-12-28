# What a cheap first design must reveal

Let $Q$ be the worst total reads of any allowed protocol in the [split experiment](https://github.com/amcnamara/research-complexity/blob/c16948413befcca621a9553acb2f3bc4af04d99c/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-split-pairs/return.md) with the [new bit allocation](prediction.md). Write $`L=\log_3(1/\eta)`$, $`B=\lceil1/\eta\rceil`$, $`m=2Bn`$ and $`a=n/2`$. Use the [known and independent crossing thresholds](https://github.com/amcnamara/research-complexity/blob/193ea2470b0ab15b91404410618a68988a428335/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-partial-pairs/charges.md) $`a_V,a_I`$ and set

```math
v=a_V/2,\qquad i=a_I/2,\qquad
G=i-v\gt0,\qquad C=(i+v)/2 . \qquad (7)
```

Let $A$ be the first label, $Z$ the second, $M$ the matching and $P$ the independent design tape. The first list depends on $`(P,A)`$ only. We will show that some random half closed under $M$ has a membership vector $Y$ that the first list approximates. This half can depend on hidden edges and on both labels. It is a witness in the proof, never an observation available to the real selector.

## Which lower bound survives the new split?

The joint channel has log range in bits at most

```math
s+(T-s)=2\lfloor(n/8)\log_2 n\rfloor
\le\lfloor(n/4)\log_2 n\rfloor . \qquad (8)
```

Apply [the arbitrary-label refinement (1)–(7)](https://github.com/amcnamara/research-complexity/blob/193ea2470b0ab15b91404410618a68988a428335/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-partial-pairs/refinement.md) to the whole pair $`(A,Z)`$ with $`\xi=\eta^2`$. Apply it at fixed independent tape if needed. The uniform prior on $M$ is used **before conditioning on either label**. For all sufficiently large $n$ at fixed slack it yields a refined cell $W$ containing the original labels and naming $K$ true edges with endpoint set $V$. For actual hint flips $F$, write $`R=[n]\setminus V`$ and $`p=\eta^{1/10}/2`$. In nats the guarantees are

```math
\mathbb E(K-n/4)_+\le \xi n,\qquad
\mathbb E D\!\left(\mathcal L(F_R\mid W,P)\,\middle\Vert\,
 {\rm Bern}(p)^{\otimes R}\right)\le \xi n . \qquad (9)
```

The refinement is necessary because a randomized label need not force individual partners. In the cited proof synthetic pair flips, a small independent noise on each copy and a projection estimate turn statistical dependence into bounded lists of possible partners. Sending the synthetic string and true-partner ranks per stage costs only linear additional log range at fixed tolerance. Iteration gives the divergence bound and counting fixed edges gives the excess bound. Synthetic randomness uses no true flips, word bits or paid replies. Within a cell, actual marked pair flips are independent of the residual flips and matching.

The [conditional replay](https://github.com/amcnamara/research-complexity/blob/193ea2470b0ab15b91404410618a68988a428335/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-partial-pairs/refinement.md#using-1-without-changing-the-first-design) is valid even with this early label. Here are the timing and accounting details.

1. For the lower test use a uniform word. Sample the labels and refinement jointly in advance, give $A$ before first design and reveal the rest of $W$ only at selection. Use the original first list. Given $W,P$ this list is fixed. Keep the marked pairs' flips and replace the residual flips by independent ones with the same crossover.
2. [Couple the two first records before coupling flips](https://github.com/amcnamara/research-complexity/blob/9c6e5b058b8c3514369c24f59424483899d0f05a/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-hidden-pairs/transport.md#a-coupling-with-the-right-conditional-marginals). Sample the virtual first records from the auxiliary ones and run the original selector with its original labels. Pay for its entire chosen second list from the tape-only menu. After commitment recover the auxiliary flips from the exact top parities and sample virtual flips with the conditional coupling. Sample the virtual matching from its posterior given the cell, tape and virtual flips. This law can be nonuniform.
3. Keep actual late data on ladders with identical records and flips. Regenerate the other ladders from [their local word posteriors](https://github.com/amcnamara/research-complexity/blob/9c6e5b058b8c3514369c24f59424483899d0f05a/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-hidden-pairs/simulation.md#why-the-observer-can-supply-the-rest-of-the-virtual-data). The expected number changed is at most $`n\sqrt{\xi}`$ by (9) and Cauchy–Schwarz. Each can affect at most $`2B`$ answers. The same virtual report therefore gives mean error at most $`1/3+\eta`$ on the uniform-word test, with no increase in any path cost. The mean is taken over all labels. No pointwise error guarantee conditional on a rare label is presumed.

Now sample a uniform ladder $j$ and one of its $`B-1`$ column cuts uniformly. Write $k$ and $J$ for the numbers of first and second reads across the cut, both rows combined. Put $`d=a_I-a_V=2G`$ and $`\Delta=(a_I L-k)_+`$. The [two-class lower bound (9)](https://github.com/amcnamara/research-complexity/blob/193ea2470b0ab15b91404410618a68988a428335/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-partial-pairs/charges.md) with [its quantitative tolerance](https://github.com/amcnamara/research-complexity/blob/193ea2470b0ab15b91404410618a68988a428335/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-partial-pairs/timing.md#precision-of-the-leading-comparison) gives

```math
\begin{aligned}
D_j(k)&=\begin{cases}
(a_V L-k)_+ & j\in V,\\[0pt]
\Delta+\min(\Delta,dL)& j\notin V,
\end{cases}\\[0pt]
\mathbb E J&\ge\mathbb E D_j(k)-O(\log L).
\end{aligned} \qquad (10)
```

In this application one may grant exact top parities on marked ladders at selection and simulate their shared flips. Conditional on tape and cell, the classes and first counts are fixed before independent words and paid noise. The one report still gives a single error vector with divergence at most $`2m\eta\ln 2`$ from independent errors at rate $`1/3`$. The sum of information about independent first-score hits through the selected list is still bounded by $`m\sqrt\eta\ln2`$ conditional on the design and cell. Thus the global interval and simultaneous hit tests used for (10) apply. The additional minimum on the unmarked row comes from [second scores opposing the first preference](https://github.com/amcnamara/research-complexity/blob/193ea2470b0ab15b91404410618a68988a428335/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-partial-pairs/charges.md#why-the-extra-second-reads-still-leave-uncertainty). Only the charge through (10) is imported. The uniform-incidence calculation after a direct first label in the [parent](https://github.com/amcnamara/research-complexity/blob/c16948413befcca621a9553acb2f3bc4af04d99c/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-split-pairs/converse.md#how-much-of-the-first-list-can-be-protected) would fail for an arbitrary $A$.

## From fractional counts to a closed half

For a cut with first count $k$ define $`z=\min(1,\Delta/(dL))`$. Let $`u_j`$ be the average of these values on ladder $j$, so $`u\in[0,1]^n`$ is determined by $`(A,P)`$. For any vertex set $S$ put $`f_u(S)=\sum_{j=1}^n u_j(2\mathbf 1_{\{j\in S\}}-1)`$. The [clipping calculation (16)](https://github.com/amcnamara/research-complexity/blob/193ea2470b0ab15b91404410618a68988a428335/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-partial-pairs/optimum.md#arbitrary-labels) gives

```math
k+D_j(k)\ge a_I L-dLz(2\mathbf 1_{\{j\in V\}}-1).
\qquad (11)
```

Complete or truncate the marked edge set to exactly $`n/4`$ edges of $M$, breaking ties lexicographically. Let $S$ be their endpoints, $Y$ its indicator. Completion can only increase the score. Truncation loses at most four units per removed edge because both endpoints have weights at most one. Hence

```math
f_u(V)\le f_u(S)+4(K-n/4)_+
=a-\lVert u-Y\rVert_1+4(K-n/4)_+. \qquad (12)
```

This identity charges **both** missing a selected endpoint and spending the cheaper first design outside the selected half. Dropping the extra minimum in (10) would lose the second charge.

Put $`D_*=\mathbb E\lVert u-Y\rVert_1/n`$. Multiply the mean in (10)–(11) by $`n(B-1)`$ cuts. Each paid horizontal read appears once, and the other costs are nonnegative. The original path cap dominates this auxiliary expectation. From (9) and (12),

```math
\frac Q{mL}
\ge \frac{B-1}B\left(i-G(1/2-D_*+4\xi)\right)
   -O\left(\frac{\log L}{L}\right)
\ge C+G D_*-O\left(\frac{\log L}{L}\right).
\qquad (13)
```

The constants are uniform in the allowed protocols and labels. In the last inequality $`1/B+\eta^2=o(1/L)`$. In particular attaining $C$ requires the early vector to approximate the membership of some closed half with vanishing average absolute error.

## The early label has to contain information about the matching

Use bits in this section. At fixed tape, any value $y$ of $Y$ forces $M$ to close the corresponding half. By [equation (1)](cover.md#the-probability-of-closure), only a fraction $`p_0`$ of the $`P_n`$ matchings do so. The prior on $M$ is uniform independently of $P$. Bounding conditional entropy by log support and applying the chain rule,

```math
\begin{aligned}
a-1 &\lt \log_2(1/p_0)\le I(M;Y\mid P)\\[0pt]
&\le I(M;A,Y\mid P)
\le I(M;A\mid P)+H(Y\mid A,P).
\end{aligned} \qquad (14)
```

No deterministic dependence of $Y$ on $M$ is required. For fixed $A,P$ let $`q_j=\Pr(Y_j=1\mid A,P)`$. The conditional expected absolute error is

```math
e_j=(1-u_j)q_j+u_j(1-q_j).
\qquad (15)
```

Binary entropy is symmetric and concave, so $`H_2(q_j)\le H_2(e_j)`$. Subadditivity followed by Jensen over the coordinates and early data now gives $`H(Y\mid A,P)\le nH_2(D_*)`$. Consequently

```math
\frac12-\frac1n-H_2(D_*)\le \frac{I(M;A\mid P)}n
\le \frac{H(A\mid P)}n\le\frac sn\le r . \qquad (16)
```

The argument charges information even if the early values have unequal probabilities, are drawn randomly, or share hidden randomness with the later label. The design can be heterogeneous across cuts and ladders. We never replace it by a deterministic binary choice of a half.

Write $`h^{-1}`$ for the inverse of $`H_2`$ restricted to $`[0,1/2]`$. If $`D_*\gt1/2`$ the following lower bound on it holds automatically. Otherwise it follows from (16). Inserting it in (13) gives

```math
\frac Q{mL}
\ge C+G\, h^{-1}\!\left((1/2-r-1/n)_+\right)
-O\!\left(\frac{\log L}{L}\right). \qquad (17)
```

For every fixed $`r\lt1/2`$, the excess over $C$ in the iterated lower limit is at least $`G h^{-1}(1/2-r)\gt0`$. This is a strict gap, with no claim that it is sharp below threshold. At $`r=1/2`$ a sequence attaining $C$ must have $`I(M;A\mid P)/n\to1/2`$ in the same regime. Thus the early bits must convey almost their full length about the matching, even though the model charges only alphabet sizes.
