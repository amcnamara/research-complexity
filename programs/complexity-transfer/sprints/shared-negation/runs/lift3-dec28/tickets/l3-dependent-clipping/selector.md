# One selector with a coarser comparison on failure

On the [two-bank subcube](closed.md) a decision with $`M=2^k`$ settings needs $`\Omega(h^2/M)`$ distinct settings on many failed early rows. Here is a matching construction. It also gives **one actual full answer** at the current linear number of levels, with both regional wires and a fallback. Without that fallback the logarithmic saving holds on the installed family and certain additional inputs. This distinction concerns coverage.

## A selector with two resolutions

Let $r,t$ be nonnegative integer coordinates with maxima bounded by $a,b$. Suppose the unary thresholds of $r,2r+E,t$ are available by positive gates, where $E$ is a bit. No separate positive test for $E$ is assumed. For any integer $`D\ge1`$ put

```math
 S=Dr+D\lfloor t/D\rfloor+E(t\bmod D),\qquad
 N=1+Da+b,\qquad K=\lceil\log_2 N\rceil . \qquad (1)
```

For all $`0\le i\le a`$, $`0\le j\le b`$ produce two terms.

| Positive term | Value proposed when true |
|---|---|
| $`[r\ge i]\land[t\ge j]`$ | $`Di+D\lfloor j/D\rfloor`$ |
| $`[2r+E\ge2i+1]\land[t\ge j]`$ | $Di+j$ |

Take an OR at each value and suffix ORs, giving the unary cuts of the largest proposal. The first row attains the coarse score. At $i=r$ the second row needs $E=1$. At $`i\lt r`$ its proposal is strictly below the coarse score since the remainder is less than $D$. Thus the maximum is exactly $S$.

Select $S$ by the [regional binary tree](https://github.com/amcnamara/research-complexity/blob/812d6c58bf954295bbc902deddfc45780f44b82a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-projected-budget/budget.md#physical-circuit-cost) padded to $`2^K`$. At a depth with $m$ parent flags, AND each flag with its midpoint cut, OR the $m$ results, complement once, and AND each parent with the two branch bits. This uses $4m$ gates. In total there are $`4(2^K-1)`$ gates including exactly $K$ physical NOTs, with input word the digits of $S$. Gate each second-row term by the selected flag for its proposal. When $E=1$ exactly the true $(r,t)$ survives. When $E=0$ no term survives. We can therefore return zero on suppression with **no other comparison bit**.

If $t$ is a sum of a constant number of coordinates with positive cuts, decode two summands at a time. At a selected sum $s$, requiring both lower bounds $i,j$ with $i+j=s$ selects precisely their actual values. When no sum is selected all the decoded flags are zero. All unary sums, splits and proposed values take $`O((a+1)(b+1)+b^2+N)`$ gates, using pairs of values and suffix ORs for each sum. There is no need to expand a product of all the coordinate ranges.

## Apply it to the actual residual

Use the fixed graph, charges, promises and two banks $u,z$ of [the obstruction](closed.md#installation-and-one-block-input). In the full raw input let $J$ be the OR of the ports pinned to zero in the installation, and $I$ the AND of those pinned to one. Put

```math
 E=A(u)\lor J,\quad y=E z,\quad
 r=\lfloor |u|/w\rfloor,\quad s=\lfloor |z|/w\rfloor
```

with $`w=\lfloor c\ell\rfloor`$ for a sufficiently small fixed $`c\gt 0`$. On the installation, $E=A(u)$. On **every** input with $E=0$, setting all missing pinned ones to one yields a failed installation word above it. Thus $E=0$ implies membership in $V$. Similarly $`I\land A(u)\land B(z)`$ implies membership in $U$, by discarding the extra ports. No test for membership in either closure is supplied.

By [clipping after positive preprocessing](https://github.com/amcnamara/research-complexity/blob/286ea4a5045cc5bb4b229b3f4002f02ecc89fc5b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-014629-two-laws.md#consequences-and-an-explicit-escape-on-this-law), produce each early task on every bin of $r$. In detail, for a task $f$ on $`l\le C'\ell`$ bits, clear sets of at most $w$ inputs in the signed circuit to produce the cuts of local weight plus $wf$. The [guarded recursion](https://github.com/amcnamara/research-complexity/blob/812d6c58bf954295bbc902deddfc45780f44b82a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-projected-budget/budget.md#physical-circuit-cost) costs

```math
 O\left((l+w+1)(l^2+1+\text{signed size})\sum_{i=0}^{w}\binom li\right)
```

binary gates. Choose $c$ so the sum is below $`P^{1/2}`$ eventually, using the upper support bound. Append all outside bank bits and count again at $`O(P^2)`$ positive cost per task. Cut $(i+1)w$ now gives the task on bin $i$. For the early conjunction $`A_i`$ on this bin the odd cut of $2r+E$ at $2i+1$ is

```math
 [r\ge i+1]\lor([r\ge i]\land(A_i\lor J)).
```

Even cuts come from $r$. The late tasks can use the raw bank $z$ because only $E=1$ survives and then $y=z$. This is an actual change of inputs to the comparison. At fixed failed $u$ the propagated bank is constant zero, but the raw late count continues to move. On opening, one bin of $s$ works simultaneously for all the late tasks. The propagation can equally well use a chain of partial conjunctions with the final value broadcast to all late inputs.

Let $`R_0=\lfloor |x|/w_0\rfloor`$, $`m_0=1+\lfloor P/w_0\rfloor`$, $`k_0=\lceil\log_2 m_0\rceil`$ be the rank, level count and NOT count of the [reviewed pair](https://github.com/amcnamara/research-complexity/blob/e19221cea2f5b9a84a12e56f9555f32cd008740c/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-projections/review.md), $`w_0=\Theta(\ell)`$. Take $`t=s+R_0`$ for now. Use the decoded flags to supply the local cuts on their selected bins. This includes all regional local answers. Values with no live flag are immaterial. AND the OR of all live flags with

```math
 F_-\lor\big(F_+\land(I\land A(u)\land B(y))\big). \qquad (2)
```

Thus false late permissions on closed inputs cannot cause an erroneous acceptance. This is sound on all of $V$. It accepts every positive above a successful installation word and every positive already accepted by $`F_-`$. On the installation it is exact. In general $`F_-=0`$ and $`F_+=1`$ can still leave uncovered positives.

## A full decision and a quantitative match

Let $G$ be any available residual decision on a domain of interest with $g$ physical gates, $`k_G`$ NOTs and $`Q=2^{k_G}`$. Write $p$ for its NOT-input word. To extend to both full closures, $G$ need only handle residual words with $E=1$ **outside** the installation. Use the following additional coordinate $`b_G`$ in $`t=s+R_0+b_G`$.

```math
 b_G=
 \begin{cases}
 p & J=0,\ I=0,\\[0pt]
 Q & J=0,\ I=1,\\[0pt]
 Q+1+p & J=1 .
 \end{cases} \qquad (3)
```

Its cuts through $Q$ are $`J\lor I\lor[p\ge j]`$ at threshold $j$. Higher cuts are $`J\land[p\ge j-Q-1]`$. By the [backward comparison](closed.md#two-traversals-of-the-same-decision), all nonconstant cuts of $p$ cost at most $(Q-1)g$ positive gates together. These copies share no unpaid signed gates. At the recovered coordinate $Q$ use $`I\land A(u)\land B(y)`$ in (2). At all other recovered values decode $p$, supply every complemented digit by OR of the flags for its zero values, and run the cut output of $G$ once with these substituted NOT outputs. Gate the branches by the appropriate flags. No physical NOT is added. On $U$ the first stage is live and $`F_+=1`$. On $V$ either suppression rejects, $`F_+`$ rejects, or $`F_-=0`$ and the residual answer rejects. Thus this gives the full decision whenever $G$ has the stated coverage.

Write $`a=\lfloor |u|_{\max}/w\rfloor`$, $`s_*=\lfloor |z|_{\max}/w\rfloor`$, using bank lengths as maximum weights. With fallback the precise level count used in (1) is

```math
 N=Da+s_*+m_0+2Q\le Da+s_*+2^{k_0}+2Q . \qquad (4)
```

Drop $2Q$ and the costs of $G$ when omitting the fallback. Let $`B_0=O(P^{7/2})`$ be the price of all regional work except the old selector, $`B_1=O(P^3)`$ the price of both local banks with their count tables, pin tests, propagation and reading selected outputs. A sufficient literal cap check is

```math
 B_0+B_1+(Q-1)g+(g-k_G)+4(2^K-1)+C_1(P^2+Q^2+N)\le P^8 . \qquad (5)
```

Here one absolute construction constant $`C_1`$ covers the fixed number of unary sums and splits, (3), proposal and recovery gates, $`O(Q(1+k_G))`$ gates for digit recovery and the final Boolean choices. Bin widths are eventually at least one. Only the new selector uses NOTs. The cost for $G$ is a sufficient replay price. A cheaper positive realization of its cuts can replace the corresponding term.

For **an actual full circuit**, take the [reviewed all-order WINDOW decision](https://github.com/amcnamara/research-complexity/blob/1f42985a23d9f3b842688c7f2759ab1c7040c197/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-windows/review.md) on the full host, from the [four original files](https://github.com/amcnamara/research-complexity/tree/eeb35dde75116c6810c5b5b0054146a5b5e6c319/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-window). Then $`g=O(P^6)`$ and $Q=O(P)$. For $`\lceil\ell\rceil\le D\le h`$, (5) is $`O(P^7)`$ and hence within $`P^8`$ eventually. On the installed subcube $`b_G=Q`$ is constant. For each fixed failed $u$, $r$ is fixed and $t$ varies over a range of length $O(h)$, since $`s_*,m_0=O(h)`$. Thus the number of distinct NOT-input words on that row is $O(1+h/D)$. The selector uses $`2^K=\Theta(Dh)`$ levels up to padding, so the product is $`O(h^2)`$. This matches [the necessity](closed.md) in order. In particular $`D=\lceil\ell\rceil`$ gives $`\Theta(P)`$ levels with just $`O(P/\ell^2)`$ settings per closed row. The comparison depends on suppressed raw bits even on inputs where the answer is already forced. The price here gives no improved constant for the full host.

Without the fallback, the same match holds on the installation for **every** $`1\le D\le h`$. For $`D=\Theta(\sqrt\ell)`$ the count is $`\ell-L/2+O(1)`$ NOTs and $`O(P/\ell^{3/2})`$ closed settings. For $D=1$ it is $`\ell-L+O(1)`$ NOTs and $`O(P/\ell)`$ closed settings. Generally $`D=o(\ell)`$ gives a saving $`\log_2(\ell/D)+O(1)`$. The same full-host conclusions would follow with a covering fallback of $`Q=O(DP/\ell)`$ and (5), for instance $`g=O(P^6)`$. This is a conditional statement. The reviewed fallback supplies only the linear bound on $Q$. All comparisons are for growing orders at fixed degree, with no preferred subsequence.

[Selector.lean](Selector.lean) checks the scalar comparison identity, exact recovery and pin-coordinate cuts. [selector.py](selector.py) exercises the positive proposals, padded selector, active and suppressed decodes, and path counts. These checks concern the new arithmetic. Review of earlier circuits does not extend to this combination.
