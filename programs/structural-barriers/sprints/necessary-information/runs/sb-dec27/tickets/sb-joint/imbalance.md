# Common weights force an uneven distribution outside a tied group

**Candidate necessary condition for arbitrary outside families.** Work with a single simultaneous profile on 32 labels in four dimensions. On the first axis let $C$ be a group of $c$ tight labels agreeing throughout the optimal face, where $6\le c\le9$. Use $O$ for the other $n=32-c$ labels. Suppose the four axes admit distributions with label loads at most $\lambda\lt15/31$, with the first axis at its binding optimum. Every allowed choice of one type per axis must have a common label, including types with zero limiting mass.

A minimum type has 15 labels. Let $\mathcal A$ consist of the outside parts of **all** allowed minimum types containing $C$ and let $\mathcal B$ consist of the minimum types disjoint from $C$. The members have sizes $15-c$ and 15 respectively. The [parent slice argument](../sb-faces/arcs.md#removing-the-group-together) shows that both families have positive-mass representatives. Indeed the probability of size above 15 is at most $32\lambda-15\lt\lambda$, while the two cases have masses $\lambda$ and $1-\lambda$ on the optimal face.

Take **any** probability distribution on the row family in the table and let $p_i$ be the inclusion probabilities on $O$. Write $u$ for the uniform value, the row size divided by $n$. Sort the $p_i$ in decreasing order for $P_m=\sum_{i=1}^m p_{(i)}$ and let $V=\sum_{i\in O}(p_i-u)_+$. Thus $V$ is half the sum of the absolute deviations from $u$. Both inequalities below are necessary.

```math
P_m\ge mu+\delta,\qquad
V\ \ge\ \delta\max\left(1,\frac{D-b\lambda}{\lambda}\right).
\qquad (1)
```

| $c$ | Row family | $u$ | $m$ | $mu+\delta$ | $\delta$ | $D$ | $b$ |
|---:|---|---|---:|---:|---:|---:|---:|
| 6 | $\mathcal B$ | $15/26$ | 12 | 7 | $1/13$ | 13 | 26 |
| 7 | $\mathcal A$ | $8/25$ | 12 | 4 | $4/25$ | 19 | 39 |
| 8 | $\mathcal B$ | $15/24$ | 11 | 7 | $1/8$ | 12 | 24 |
| 9 | $\mathcal A$ | $6/23$ | 11 | 3 | $3/23$ | 16 | 32 |

In particular a uniform average in the stated family is impossible. For nine labels even attaining $V=3/23$ is impossible since $16-32\lambda\gt\lambda$. The obstruction is to the joint use of the permitted minima. No adjacency or order on the outside labels is assumed.

## Simultaneous pricing

For any type on a different axis write $T$ for its outside part, $x$ for its outside size and $a$ for its inside size. By slicing with the same two remaining axes,

```math
x+a\ge15,\qquad x\ge11,\qquad
|T\cap B|\ge7\quad(B\in\mathcal B),\qquad
a+|T\cap A|\ge7\quad(A\in\mathcal A).
\qquad (2)
```

For instance, on a fixed pair of types the intersection labels must cover two coordinates at width below one half, hence number at least seven by two rounds of integral averaging. For the outside bound, any triple in the three remaining axes must leave at least two outside labels because they must cover the first-axis mass $1-\lambda\gt\lambda$ missing $C$. Unfixing two types gives five then eleven by rounding.

In particular, one choice of $T$ must pass **every** constraint in (2). We can average the applicable column of constraints against our chosen distribution. Put $p(T)=\sum_{i\in T}p_i$. This gives $p(T)\ge7$ for the even cases and $p(T)\ge7-a$ for the odd ones.

Define $f$ to be $x$ for the even cases, $x+2a$ for seven labels and $x+a$ for nine. Then $\mathbb E f\le b\lambda\lt D$ on any other axis. So there exists a type with $f\lt D$. More precisely, for **every** such type,

```math
p(T)-ux\ge \delta(D-f),\qquad P_m\ge mu+\delta . \qquad (3)
```

* For even $c$, $x\le m=D-1$ so $P_m\ge p(T)\ge7$. The first inequality follows from $7-ux=\delta+u(m-x)$ and $u\ge\delta$.
* For $c=9$, $x+a=15$ and $x\ge11$. Hence $p(T)\ge x-8$, giving deviation at least $11-8-66/23=3/23$. The top eleven average at least $(x-8)/x\ge3/11$.
* For $c=7$, the two inequalities $x+2a\le18$ and $x+a\ge15$ give $a\le3$ and $x\ge12$. We have $25(7-a)-8x\ge4(19-x-2a)$ since $4x+17a\le99$. Also $3(7-a)\ge x$ since $x+2a\le18$ and $a\le3$. The top twelve therefore sum to at least four.

This proves the first part of (1) and $V\ge\delta$. For a second bound let $g(T)=\sum_{i\in T}(p_i-u)_+$. For all types, $g(T)\ge\delta(D-f)$ by (3) or nonnegativity. Average this **same** price function on one other axis. We obtain

```math
\delta(D-b\lambda)\le\mathbb E g(T)
=\sum_{i\in O}(p_i-u)_+\Pr(i\in T)
\le\lambda V.
```

One cannot choose the masses on this axis separately for different minima. Each of the other axes must meet this bound against the same family of prices.

## Requiring one outside price vector for the full family

There is a dual form that needs only one vector, even when the family is large. For the row family $\mathcal H$ in the table, there must be prices $0\le z_i\le1$ of sum $m$ such that

```math
\sum_{i\in S} z_i\ge mu+\delta \quad\text{for every } S\in\mathcal H .
```

Indeed the maximum of $\sum z_i p_i$ over the indicated prices is $P_m$, attained by taking the top $m$ positions. Minimize over row distributions and apply finite minimax. Likewise, minimizing $V$ over distributions and using $V=\max_{0\le z_i\le1}\sum_i z_i(p_i-u)$ gives a possibly different vector with no sum constraint certifying the second bound of (1) on every row, after subtracting $u\sum_i z_i$. This tests a family by a common supporting inequality. The converse to **joint extendibility** is not asserted.

[Imbalance.lean](Imbalance.lean) checks the four integer implications and weighted averaging. The reduction from a profile, ordering of probabilities and minimax step are hand deductions.
