# Cycles with repeated queries to the same position

SYNTH · [family](../../../../../../OBLIGATIONS.md) · candidate. An order can still work when each clause reads **every** other region. There is also a quantitative test for the effect of repeated positions. Use [the law and hypotheses in the cut comparison](cuts.md) with no change of split.

## A later bit charged to several earlier regions

Fix a total order of regions and a total order of positions within each. Batch all mixed clauses at each predicate region $H$. For a position $v$ let $`s_v`$ count the **distinct earlier predicate regions** with a raw part reading $v$. For every fixed $s$,
```math
 \max_v s_v\le s
 \quad\Longrightarrow\quad \log_2 M(F)=O_A(\sqrt{(1+s)NL}). \qquad (20)
```
There is no bound on the number of uses in each such region, or on uses by later regions. In particular, take $g$ regions with many clauses at every region. For each ordered pair of distinct regions $`H,J`$, reserve one bit in $J$ for the clauses at $H$. Give every clause at $H$ a literal on each of its reserved bits, allowing signs and other tests on additional private positions to vary. Then $`s_v\le1`$, while both the number of orders in [the earlier-region test](order.md#when-the-raw-regions-can-all-be-earlier) and the number of directed cuts required to capture all clauses are at least $g$. Both counts refer to the written supports. The literal occurrences and positions fit the price for $`g=\Theta(\ell^5)`$ comparable regions and $`N\le L\ell^{3/2}`$. This support example can have density close to one by using positive literals on the reserved bits. On the product law the union bound is $`N(1-\beta)^{g-1}=o(1)`$. For the actual law one can also use the following direct argument. To avoid division by the success probability for a short clause, **choose** the reserved bits by averaging over uniform injections within their respective regions. All regions have density at least $`1/64`$ except on mass $`2^{-\omega(L)}`$ by the [small-support comparison and binomial tail](cuts.md). Thus averaging the union bound $`N(63/64)^{g-1}`$ over these inputs gives the assertion. This is an example separating the support conditions only.

Here is a stronger version of (20). Before choosing the order one may branch on individual input bits with at most $`2^b`$ terminal transcripts. Use $b$ here for **bits of transcript description**. The bound becomes
```math
 \log_2 M(F)\le b+O_A(\sqrt{(1+s)NL}) . \qquad (21)
```
At a leaf simplify the clauses, settling known raw successes and empty raw parts, then take any order, possibly depending on the transcript. For a realized input $x$ let $`s_v(x)`$ count only earlier regions whose batch **actually queries** $v$ to determine its raw failure vector. Given the bits strictly before $H$, do this in the fixed order of later positions, skipping unnecessary bits. In particular, skip settled disjunctions. A query decision at $v$ may use only those initial bits and the earlier query answers of the batch. It suffices that $`s_v(x)\le s`$ on all the mixed passers targeted in that leaf. One may omit a total of $`2^{-D}`$ product mass, $`D=\lceil(2A+8)L\rceil`$, across the tree before applying this condition. Failure of such a query bound need not be observable from the reports.

## Proof with an entropy budget for each position

Fix a leaf. Work on an arbitrary remaining subset of the targeted mixed passers with conditional product measure at least $`2^{-D}`$ there. Let $Q$ be that product measure conditioned further on the subset. The original free bits after the transcript have law $`Z=\Pr_\beta`$. For the successive free positions put
```math
 h_v(x)=D_{\mathrm{KL}}\big(Q(X_v\mid X_{\lt v}=x_{\lt v})\ \Vert\space
                 Z(X_v)\big),\qquad
 \sum_v\mathbb E_Q h_v=D_{\mathrm{KL}}(Q\Vert Z)\le D.
```
The first argument denotes the conditional law. Write $`P_H,R_H`$ for regional and raw failures of the batch. Let $`W_H`$ be all the free input strictly before $H$, $`U_H`$ the free input in $H$, and $`T_H`$ the answers to the later queries of that batch. Under the hypothesis the raw vector is determined by $`W_H,T_H`$, since the disjunctions exclude $H$. Use the procedure that queries just the needed later bits of the raw parts without consulting $`U_H`$. More generally the querying procedure is allowed to depend on $`W_H`$ and earlier query answers only. We require this for both the reconstruction and the comparison below.

By the chain rule and data processing,
```math
 I_Q(P_H;R_H)
 \le I_Q(U_H;W_H)+I_Q(U_H;T_H\mid W_H)
 \le \sum_{v\in H}\mathbb E_Q h_v+
 \sum_{v\text{ later}}\mathbb E_Q[1_{\{H\text{ queries }v\}}h_v]. \qquad (22)
```
For the first charge drop the divergence of the marginal of $`U_H`$ from its product law. For the second, record a blank at every skipped position. Whether the next entry is a blank is known from $`W_H`$ and the earlier entries. At a query the conditional mutual information is bounded by the mean divergence of the next answer given $`U_H,W_H`$ and the earlier entries from a fresh bit of bias $`\beta`$. This drops the divergence without $`U_H`$. Supplying the rest of the true prefix can only increase the mean divergence by convexity. The query indicator is already determined. This proves (22) without charging the later bits of settled clauses.

Summing over regions gives the sufficient budget
```math
 \sum_H I_Q(P_H;R_H)\le
 \sum_v\mathbb E_Q[(1+s_v(X)) h_v(X)] . \qquad (23)
```
It is enough to bound the right side by $`(1+s)D`$ for every such remainder. The uniform query condition implies precisely this. Apply [conditional copies (15)](order.md#a-union-of-conditional-copies) and Cauchy–Schwarz. The greedy removal argument of (18) there gives a list in each leaf of log size $`O(\sqrt{(1+s)ND})`$. Unite leaf lists, restoring original raw indices and the known choices for settled clauses. Conditional missed mass is averaged over leaves. Under the independent law the event of passing all mixed clauses and failing every choice of original sides has mass at most $`2^{1-D}`$. Apply [comparison (1)](law.md) to that event alone. It needs no access to the leaf or exceptional query count. This proves (21), hence (20).

The statement also holds with one weight $`w_H\in(0,1]`$ per nonempty batch if the sum of weights of earlier querying batches at each $v$ is at most one. The log bound after the transcript charge becomes
```math
 O_A\!\left(\sqrt{L\sum_H j_H/w_H}\right),\qquad j_H=\text{number of labels at }H. \qquad (24)
```
Indeed $`\sum_H w_H I_Q(P_H;R_H)\le2D`$ by (22), and (15) uses the square roots. Use the worst such estimate over the leaves. No payment for a weight as a function of the unobserved input is allowed in this argument. Choose weights for a whole remainder.

## Where the accounting alone stops

A bound on total probes via short-circuit evaluation does not directly control (23). The divergence can be concentrated on positions queried by many batches. Even charging every reached position only once per batch leaves this problem. In the parity system of [the information comparison](order.md#why-the-sum-in-one-batch-per-region-can-be-expensive) the last bit is needed by every earlier batch to identify its one failing raw clause. Under uniform parity its conditional divergence is one and all earlier divergences are zero. The right side of (23) is exactly the number of regions. For fixed bias in the strip the last divergence is still bounded below by a positive constant, since the last bit is forced. The redundancy can be inexpensive to describe, as that example illustrates. This explains why (23) is a sufficient test and where a proof by the unweighted sum alone would need another step.

## An obstruction to making the query bound uniform

There are dense terms in the question for which that maximum query count is necessarily large even after a transcript of the target length. We give an explicit scale comparison to avoid inferring a lower bound on lists from this problem with the method.

Let $`t=\sqrt{N/L}\to\infty`$, $`\sigma=p/m`$ and
```math
 d=1+\left\lceil\frac{\log_2(32t)}{-\log_2(1-\sigma)}\right\rceil,\qquad
 q=(1-\sigma)^{d-1},\qquad B=\lfloor N/d\rfloor.
```
Thus $`d=\Theta(\log t)`$, $`1/(64t)\le q\le1/(32t)`$, $`B\gg N/t`$ and $`B/t\gg L`$. Choose $d$ regions of comparable maximum size in the prescribed partition, possible by total size and count. Make $B$ rows with disjoint positions. In each row use one bit $`z_i`$ in region $i$ and $`d-1`$ further private bits there for a predicate $`p_i`$, the OR of those further bits. The $d$ clauses in the row are
```math
 \left(\bigvee_{j\ne i} z_j\right)\lor p_i,\qquad 1\le i\le d. \qquad (25)
```
All literals are positive. A unit-weight sum and membership suffices for each local predicate, even with all data charged separately. The occurrence and wiring cost is polynomial in $m$. The raw parts avoid their own regions, all positions in a row have a fixed interpretation, and no coordinate occurs twice in a clause.

**Density.** Uniformly inject the positions within each of the chosen regions. Except on winner mass $`2^{-\omega(L)}`$ every such region has fraction of ones within $`1/\ell`$ of $`\sigma`$, by the [regional concentration used in the lower bound](cuts.md). At a fixed typical input expose all injections row by row. After any earlier rows, each next specified zero has conditional probability at most $`1-\sigma+1/\ell+O(N/b_0)`$, where $`b_0=\Theta(L^2/\ell^2)`$ is the minimum chosen region size. As $`d(1/\ell+N/b_0)=o(1)`$, each clause fails with conditional probability at most $`2q^2`$. The probability all rows pass is at least
```math
 (1-2d q^2)^B\ge 2^{-L/16}.
```
For the inequality use $`d q^2=o(1)`$ and $`Bd q^2\le L/1024`$. Average and fix an injection of winner mass at least $`2^{-L/8}`$. The same product estimate applies directly at bias $`\beta`$ since $`d|\sigma-\beta|=o(1)`$. On independent bits every such fixed injection has passing probability at least $`2^{-L/16}`$.

**Short lists nevertheless.** Under independent bits, the number of failed sides per row is at most $d$ on each side, with mean at most $`2dq`$ on that side. Let $Z$ be the total number of failed sides in all rows. By independence between rows and the chord $`2^x\le 1+x`$ on $`[0,1]`$,
```math
 \mathbb E 2^{Z/(2d)}\le \exp(2B q),\qquad
 \Pr[Z\gt N/t]\le 2^{-\Omega(B/t)} .
```
This error is $`2^{-\omega(L)}`$ and transfers by (1). A uniform independent orientation of the indices works at each accepting point with $`Z\le N/t`$ with probability at least $`2^{-N/t}`$. Sampling $`\lceil 2^{N/t+1}\rceil`$ choices gives a deterministic list covering more than half the accepting mass by averaging. Thus the desired $`O(\sqrt{NL})`$ logarithm holds for (25).

**Large query counts.** Consider any initial bit tree of at most $`2^{C N/t}`$ leaves for fixed $C$, followed by any order at each leaf. In (21) apply the raw vector procedure to the original batches after simplification by that transcript. Almost surely on the product law up to error $`2^{-\omega(L)}`$, at least $`B/2`$ rows have not been touched at all. Indeed a leaf fixing $`B/2`$ distinct bits has mass at most $`(63/64)^{B/2}`$. Sum over the leaves, using $`N/t=o(B)`$. At each remaining leaf let $v$ be the last of the $d$ chosen regions. In an untouched row in which all $`z_j`$ for $`j\ne v`$ vanish, every earlier predicate batch needs to query $`z_v`$ in the row to determine its raw vector on the full subcube. Holding all other bits fixed and flipping this bit changes its raw answer. This applies even to procedures that skip all irrelevant tests. The qualifying row exists except on conditional product mass
```math
 \left(1-(1-\beta)^{d-1}\right)^{B/2}
 \le \exp(-\Omega(B/t))=2^{-\omega(L)}.
```
The untouched rows are still independent after conditioning on a leaf. There is **no** union charge over leaves in this last estimate. Even when allowing a procedure correct only on the targeted passers, one can insist that all predicates in the row pass, which preserves both choices of $`z_v`$ and still has row probability $`\Omega(1/t)`$ when combined with the zero conditions. Select the first qualifying row without reading any of the $`z_v`$ bits of the untouched rows. Toggling its $`z_v`$ is an involution preserving the leaf and passage of all clauses, with likelihood ratio bounded by $64$. Discarding $`2^{-D}`$ product mass can destroy at most $`65\cdot2^{-D}`$ mass of such pairs. On any surviving pair a correct query procedure must distinguish both inputs in every earlier batch.

Consequently one cannot make the pointwise bound $s$ in (21) smaller than $`d-1`$ at this transcript cost. For a leaf with such a pair the sum of the weights of all $`d-1`$ earlier batches in (24) is at most one, and each batch has at least $`B/2`$ surviving clauses. Hence $`\sum_H j_H/w_H\ge (B/2)(d-1)^2=\Omega(N\log t)`$ for these fixed batches and weights valid on that leaf. A directed cut, or a single order requiring all raw regions earlier, can take only one pivot from these rows. Neither repeated literals nor very long disjunctions account for this example. This rules out the simple bounded-query shortcut. It leaves open a different batching, a bound via the divergence-weighted cost in (23), or a different list construction.

**The target order is attained in this cyclic example.** One can also lower-bound its true list cost. For any one identifier, even an arbitrary predicate, let $I$ denote within the current row all the indices whose raw parts it implies on the **whole slice**. At an input covered by this identifier all those raw parts must hold, and all predicates outside $I$ must hold. Under the independent reference, each exact singleton pattern of the $z$ bits has probability $`\beta(1-\beta)^{d-1}`$. A singleton at any index of $I$ violates the raw requirement there, and these singleton events are mutually exclusive. The other predicates use disjoint private positions. With $`q'=(1-\beta)^{d-1}=(1+o(1))q`$, the probability of the necessary tests in the row is at most
```math
 (1-|I|\beta q')(1-q')^{d-|I|}\le\exp(-d\beta q').
```
Multiply over rows, then take a union bound over a list. For $`\log_2 M\le c_0 N/t`$ with sufficiently small absolute $`c_0\gt0`$, that union has product mass $`2^{-\Omega(N/t)}`$. It is an event of the original regional reports even though the identifiers themselves need not be. By (1) it has actual mass $`2^{-\omega(L)}`$, far below half of the stated density. Thus (25) has
```math
 \log_2 M(F)=\Theta(\sqrt{NL}). \qquad (26)
```
In this example each raw position occurs across $`d-1`$ different predicate regions. The extra factor $`\sqrt d`$ from the uniform query bound does not appear in the answer. No rejection promise was used.
