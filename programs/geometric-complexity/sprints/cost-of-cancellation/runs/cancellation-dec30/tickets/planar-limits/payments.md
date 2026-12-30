# Using idle selectors to reach a single line of prices

**Author theorem.** In the [fractional model](../dense-mixtures/variation.md) take a split with $t$ selectors and $p,q$ payload labels on the left and right. Write $n=t+p+q$, $D=n(n+1)/2$. One edge weight $`X_{aj}\in[1-\delta,1+\delta]`$ is shared by all selectors, $0\lt\delta\le1/128$. At each selector divide every weight arbitrarily between its two endpoints in nonnegative parts, observing only the totals $`b_{iv}`$ at the payload labels $v$. For selector bits $y$, payload bits $x$ and $`k=\sum_i y_i`$ the score on the singles and products is

```math
 P(1-(k-1)^2)+\sum_{a,j} X_{aj}x_ax_j-\sum_{i,v}y_i b_{iv} x_v ,
 \qquad P\gt pq(1+\delta).
```

The ordinary loss is $P$ minus the score. With exactly one selector active, it is the sum of the payments to selected ends of crossing edges. With any other count it is positive. The price set $W$ is compact convex by projection of the payment inequalities, with a common winner at one selector and empty payload. In its span $U$ write $\lambda$ for the linear scale reading one on $W$ from the penalty coordinates. Center and project the target as in [the extraction](sectors.md).

Assume increasingly fine finite nets have width $r$ with additions at uniformly bounded distance from a plane as there. In the limiting plane $E\subset U$ suppose there is a nonzero vector whose evaluation $\ell$ obeys (5) below. Write this linear functional as a linear combination of $\lambda$, the weights and the totals, with coefficients $`h_{iv}`$ on the totals. Let $\bar b(X)$ come from splitting every edge evenly at every selector. Set

```math
 d_{iaj}=h_{ia}-h_{ij},\quad
 A_i=\tfrac12\sum_{a,j}|d_{iaj}|,\qquad A=\sum_i A_i,\qquad
 M=\max_X|\ell(1,X,\bar b(X))|.
```

The differences do not depend on how the total-sum equations are used. Indeed changing the payment on one edge at one selector tests exactly its difference. The following condition compares variation at the midpoint payments with the guaranteed available changes of payments.

```math
 A\gt0,\qquad M\le \tfrac12(1-\delta)A .                               \qquad (5)
```

Then the full exact width is at most

```math
 9(2r+2)+9pq+t(p+q)+2=O(r+D).                                         \qquad (6)
```

There is no dependence on the number of angular sectors or divergence scales. The hypothesis includes planes containing a payment functional centered at every weight matrix. For instance one can take the total of a label at one selector minus half its incident weight. Two independent midpoint weight evaluations can defeat (5).

## A linear change of prices per block

Call a selector heavy when $`A_i\gt A/5`$. There are at most four. Pack all others into consecutive blocks of total mass at most $A/5$, starting a new block only when the next selector would overflow. There are at most nine blocks. Any two successive blocks have combined mass greater than $A/5$, so ten blocks would already exceed the total.

For a block $G$ keep all weights and all its totals. Write $`B=\sum_{i\in G}A_i`$. At the other selectors first use the even payments. The resulting value of $\ell$ is the linear function

```math
 L_G(w)=\ell(\lambda,X,\bar b(X))+
         \sum_{i\in G,v} h_{iv}(b_{iv}-\bar b_{iv}(X)).
```

For every price in the box,

```math
 |L_G(w)|\le M+(1+\delta)B\le(1-\delta)(A-B).                          \qquad (7)
```

Indeed an edge can depart from the half payment by at most half its weight. For the last bound it suffices that $2B\le(1-\delta)A/2$, true even for $\delta\le1/5$.

At each idle selector $i\notin G$ now pay the left end of edge $aj$ the amount

```math
 \tfrac12 X_{aj}-\frac{L_G(w)}{2(A-B)}\,\mathrm{sign}(d_{iaj}) ,
                                                                         \qquad (8)
```

with sign zero at zero, and the remainder to the right. Both payments are nonnegative by (7). The resulting price $`R_G w`$ depends linearly on the observed price alone. Its evaluation changes by $`-L_G(w)`$ since the sum of the absolute differences on the idle selectors equals $2(A-B)$. Hence $`R_G W\subseteq W\cap\ker\ell`$. For every word with sole active selector in $G$ the loss is unchanged.

## Pullback and one simultaneous column

The projections to $E$ of all prices in $W\cap\ker\ell$ lie on a single line. By [the ray conclusion](sectors.md) there is one witness there with addition $`Q_0`$ and width at most $2r+2$, with all ties included. No net is assumed to hit this line. For block $G$ use its rows at $`R_G w`$, with pulled-back addition $`R_G^\top Q_0`$. Each translated point chooses a fixed preimage in $`Q_0`$. The support at $w$ is $`h_{Q_0}(R_Gw)`$. On a word belonging to $G$ use its column at that preimage, hence the ordinary loss plus the added deficit. On every other word use the reference winner column at the same preimage, hence just the added deficit.

Take the sum of the pulled-back additions. Choose one decomposition per translation. Concatenate the block rows and the specified columns. The ordinary loss is charged exactly once for the light one-selector words, and all added deficits appear on every column. The other ordinary losses use the following extra products with their columns masked to the stated cases.

* For each heavy selector use the $2pq$ payments, choosing any one feasible allocation per row. Multiply by the indicators of the relevant active selector and of crossing to the given selected end. The cost is at most $8pq$.
* When $k\ne1$ use $pq+t(p+q)+2$ products from the nonnegative identity

```math
 \left(P-\sum_{a,j} X_{aj}\right)+P((k-1)^2-1)
 +\sum_{a,j} X_{aj}(1-x_ax_j)+\sum_{i,v}b_{iv}y_i x_v .
```

With no blocks take the singleton zero addition. Finally choose one representative per visible sum whenever several word and translation pairs coincide. Their required entries are identical across all prices. This proves (6) under arbitrary sharing, including the common annihilator slice.

**Scope.** The line is in projected *price* space. No step shrinks the original addition to a line. The new one may have arbitrary shape and negative cost. The bound holds for all fractional assignments of the split and makes no claim about unrelated objectives. The argument does not assume any of the finite construction estimates in [the contraction note](../dense-mixtures/contraction.md).
