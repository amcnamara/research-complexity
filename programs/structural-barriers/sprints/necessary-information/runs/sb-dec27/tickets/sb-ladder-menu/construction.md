# A ladder needs only one first vote per interior rung

Here is a procedure matching [the converse](converse.md) up to bounded additive error per site. Read both horizontal rows at equal rates. A rung inside the ladder helps to distinguish two possible positions of a horizontal mistake. The farther apart they are, the more rung evidence is available.

## The two lists

Use the [model](prediction.md) and the notation of [the score bounds](scale.md). On each ladder, number columns from $1$ to $B$. Write $`r_j`$ for the parity on the rung at column $j$ and $`x_i,y_i`$ for the top and bottom parities crossing from $i$ to $`i+1`$. The parity constraints are

```math
r_{i+1}=r_i\oplus x_i\oplus y_i . \qquad (10)
```

A left corner bit and edge labels satisfying (10) determine a word by integration along the rows.

For an absolute constant $`C\gt0`$ to be fixed, use

```math
t=\lceil(K+C)/2\rceil,\qquad
g=\lceil4L/c\rceil,\qquad
D=\lceil2L/c\rceil .
```

A strong vote uses the majority of $g$ fresh replies. Break ties by a fixed rule. The first list on each ladder takes a strong vote at the upper left bit and both end rungs. It takes one vote at every interior rung and $t$ replies on each horizontal edge. Fit all parities subject to (10) and the strong decisions, minimizing total disagreements with the individual horizontal and interior rung replies. This is always feasible. For example, fix the rung values and top horizontals and compute the bottom horizontals by (10). Ties use a public fixed order.

For two distinct horizontal edges $`e,f`$ at crossings $`i\le j`$, the **pair move** toggles both edges and rungs $`i+1,\ldots,j`$. Its span is $`j-i`$, possibly zero. This preserves (10) and both end rungs. At the fitted labeling let $`D(e,f)\ge0`$ be the resulting increase in disagreement count.

* For every pair with span at most $D$ and $`D(e,f)\le h`$, request both horizontal edges.
* Pad the union of the requests by the fixed menu below. On the second list take a strong vote for each distinct horizontal edge in the padded set.
* Substitute these votes for the corresponding fitted horizontal values. Reconstruct each row using its horizontal values and the strong decisions at the left corner and left rung. Discard the other fitted rung values. No further fit or observation is needed.

We shall charge the event of any wrong strong vote on a given ladder, including preassigned but unused copies. Each strong error has probability at most $`3^{-cg}\le\eta^4`$, so this charge is at most $`(2B+1)\eta^4=o(\eta)`$. All bounds on the other events below use unconditional probabilities.

## Pairing the fitted errors

Suppose the strong votes on a ladder are correct. List all fitted horizontal mistakes by increasing crossing, ordering ties arbitrarily. Their number is even by (10) and correctness of the two end rungs. Pair consecutive entries, first with second, third with fourth and so on. Every involved pair move consists entirely of mistakes. Indeed the error of rung $j$ is the parity of the number of horizontal mistakes strictly to its left. The rung is wrong exactly when it lies in the interval between the two members of one of these pairs. Those intervals are disjoint, including when two successive pairs meet at the same crossing. There are no other rung mistakes.

For any fixed pair write $`S(e,f)`$ for the sum of the original correctness signs on its two edges and intervening rungs. With span $`d'`$ it has distribution $`S_{2t+d'}`$. For a pair from the mistake decomposition we have

```math
0\le D(e,f)=-S(e,f). \qquad (11)
```

For a move consisting entirely of correct labels the gap instead equals $`S(e,f)`$. A mixed move need obey neither formula. We allow all moves in the request rule, even those overlapping other moves.

There are at most four partners at any given span for a fixed horizontal edge. For an interior rung at most $`4j`$ pairs of span $`j\ge1`$ use it, by choosing a starting crossing and the two rows. Thus on correct strong votes any particular weak label can be wrong only on events of total probability at most

```math
4\sum_{j\ge0}(j+1)3^{-c(2t+j)}=O(3^{-2ct}), \qquad (12)
```

by (11) and the fixed-sum tail bound. The pairs used in this sum are specified before testing their scores.

## Requests and misses

Consider a fixed horizontal edge. Every move examined for it uses only labels within $D$ crossings, a total of $`O(D+1)`$ labels. If any is wrong in the fit, use (12). Otherwise a request implies some partner has $`S(e,f)\le h`$. By (3), summing over the possible spans yields

```math
\Pr(\text{request})
\le \frac{4A\rho^C}{1-\rho}\frac{R}{\ln L}
    +O\big((D+1)3^{-2ct}+B\eta^4\big). \qquad (13)
```

The remainder is $`o(R/\ln L)`$ since $`2ct/L\to ac\gt1`$.

Suppose the final horizontal value is wrong on correct strong votes with no abort. It must have been a fitted mistake that was never requested. Take its actual mate in the decomposition. If the span was at most $D$, then (11) forces $`S(e,f)\lt-h`$. If the span was larger, use $`S(e,f)\le0`$. The total probability for that edge, including only the indicated paths, is at most

```math
\frac{4A\rho^C}{1-\rho}\eta^2+
4\sum_{j\gt D}3^{-c(2t+j)}
=\frac{4A\rho^C}{1-\rho}\eta^2+o(\eta^2). \qquad (14)
```

This is where the absence of a second fit is useful. Replacing a mistaken horizontal label cannot create another horizontal error on correct strong votes. Every surviving mistake still has its original mate as a witness, even if that mate has since been fixed. Correcting just one member can move errors in the reconstructed word. The bound charges every residual wrong horizontal on the row, so it covers that possibility too.

## Charging the entire menu

Use the [square grouping rule](https://github.com/amcnamara/research-complexity/blob/0257b263b3d20640402f86dcdaf5fa6d5c2a42c7/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-grid-menu/construction.md#one-list-covers-many-request-sets) on the horizontal edges in a public order. Let

```math
u=\left\lfloor\frac{\ln L}{RL}\right\rfloor,\qquad
N=\left\lceil\frac{2n(B-1)}{u}\right\rceil,\qquad
H=\left\lfloor\frac{mR}{8\ln L}\right\rfloor .
```

Use $N$ groups of at most $u$ edges. Buy every edge of every group hit. If more than $H$ groups would be needed, take the empty list and use a fixed valid report. The observer knows from the first replies whether this was an abort. For large $L$ and then large $n$, $`1\le H\le N/2`$ and $`N/H\le40L`$. Including the empty list, the menu fits since

```math
\ln\sum_{j=0}^H\binom Nj
\le H\ln(eN/H)
\le\frac{mR}{8\ln L}\ln(40eL)
\le\lfloor mR\rfloor\ln2.
```

For the first inequality multiply each term by $`(H/N)^j`$, bound the full weighted sum by $`e^H`$ and divide by $`(H/N)^H`$. Multiple different requests can have the same hit groups. The worst total on any path satisfies

```math
\frac{T}{m}
\le \frac{2(B-1)t+B-2+3g}{2B}+\frac{guH}{m}
\le K/2+O(1), \qquad (15)
```

using $`uH\le m/(8L)`$.

Choose $C$ so that $`4A\rho^C/(1-\rho)\lt1/1024`$. Then for all sufficiently large $L$ the mean number of requested edges is at most $`mR/(32\ln L)`$. The hit group count cannot exceed that random edge count. Before padding, different ladders have independent request counts for each fixed word, bounded by $`2B`$ each. At fixed slack Chebyshev gives abort probability at most $`\eta/32`$ uniformly over words for all sufficiently large $n$. On nonabort paths the total probability charged for a wrong answer at acquisition at any fixed site is at most $`\eta/32`$ by (14) summed over the row, $`B\eta\le21/20`$ and the strong vote bound. This last bound is on the intersection with no abort.

## Delivering one report

Set $`p=1/3-\eta/4`$, $`j=\lfloor mp\rfloor`$. A fixed Hamming cover of radius $j$ exists with at most $`\lceil(m+1)2^m/\binom mj\rceil`$ centers. With that many independent uniform centers a fixed word is missed with probability at most $`e^{-(m+1)}`$ and a union bound suffices. Its fixed index costs at most $`m(1-H_2(p))+O(\log m)`$ bits by Stirling. Since $`H_2'`$ is at most two between $p$ and $`1/3`$, this fits the report floor for all sufficiently large $n$.

After reconstruction use an independent public uniform cyclic shift and uniform XOR mask on the estimate and send only the padded index of its first covering center. Undo the transformations for the requested site. Conditional on the estimate the shifted question is uniform independently of the masked word. This costs at most $p$ extra error at each fixed site. An approximate shift within $`\eta/16`$ in total variation also works. Neither the menu index nor an abort flag is sent. The total pointwise error is at most $`p+\eta/16+2\eta/32\lt1/3`$.

For every fixed allowed slack, enough fixed votes on a spanning tree and the upper left corner followed by the same report give feasibility for all large $n$. Concatenating the respective first lists and then the selected second lists on disjoint ladders multiplies menu sizes and adds report lengths within both floors. The worst totals are subadditive. Tile by any feasible count of ladders and leave a bounded remainder in a range of feasible counts. This proves existence of the inner limit and identifies it with the infimum of feasible costs per site. Equations (5) and (15) give $`K/2+O(1)`$ for that limit as $`\eta\downarrow0`$.
