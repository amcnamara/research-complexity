# The span bounds the number of moving flags

Fix a legal partial pair on at most $`2k`$ nodes and use the [coupled words](coupling.md#random-words). From its own word and independent private randomness each side produces a Boolean vector of child values, $X$ on the first side and $Y$ on the second. Suppose a common gate accepts every $X$ and rejects every $Y$. Its bottom and top layers are $`a_0`$ and $`a_0+d`$. Count repetitions in its weights. Assume the following implication for each signal separately.

* On $`X_i=1`$ there is a probe set $U$ of size at most $k$ determined on the first side. On $`Y_i=0`$ there is a probe set $V$ of size at most $k$ determined on the second side.
* Whenever both occur, it is impossible to complete the first symbols on $U$ and the second symbols on $V$ to a pair on $`U\cup V`$ with legal colors. In this test the old partial pair may be forgotten.

We will get this from the absence of an earlier separating gate. The probes need not be chosen independently of the flags.

## One coordinate

Write $`p=\Pr[X_i=1]`$, $`q=\Pr[Y_i=1]`$, $`j=\Pr[X_i=1,Y_i=0]`$. If the held colors together with the sampled colors on $U$ are legal, forget the old coordinates outside $U$. Extend these colors legally to $`U\cup V`$. On $`U\cap V`$ the prescribed symbols already give these colors. Elsewhere choose the missing symbol on each side by (5). This would be a forbidden completion. Thus an inversion requires failure of the probe on $U$ **alone**. Exchanging sides gives the corresponding assertion for $V$. The [exceptional-set bound](coupling.md#keeping-additional-answers-legal) yields

```math
100j\le \min(p,1-q). \qquad (7)
```

In particular there was no claim that the combined adaptive probe $`U\cup V`$ is independent of the unmatched pigeon.

Let $`m_i=\min(p+q,2-p-q)`$. By (6), and twice the geometric mean being at most the sum,

```math
\begin{aligned}
\Pr[X_i\ne Y_i]
&=(p-q)^2+p(1-p)+q(1-q)-2\mathrm{Cov}(X_i,Y_i)\\[0pt]
&\ge \tfrac14 \big(p(1-q)+q(1-p)\big)
 \ge m_i/8 .
\end{aligned}
```

For the last inequality use $`4pq\le(p+q)^2`$ when $`p+q\le1`$ and complement both bits otherwise. Since $`j\le m_i/100`$, we obtain

```math
q-p=\Pr[X_i\ne Y_i]-2j\ \ge m_i/10 . \qquad (8)
```

## All coordinates

Choose $`c_i`$ to minimize $`\Pr[X_i\ne c_i]+\Pr[Y_i\ne c_i]`$. This minimum equals $`m_i`$. Give repeated occurrences the same center bit. Sum (8) over positions. Acceptance forces weight at least $`a_0`$ and rejection weight at most $`a_0+d`$. The expected total difference is at most $d$. Each position contributes nonnegatively. Dropping repetitions therefore gives

```math
\mathbb E\,\mathrm{dist}(X,c)+\mathbb E\,\mathrm{dist}(Y,c)\le 10d
\qquad (9)
```

on **distinct** signals. Constants can be retained with zero contribution. Neither the number of signals nor the sizes of the multiplicities enter the right hand side.

Take $`u=1000(d+1)`$. Each marginal gives probability at most $`1/100`$ to being outside that ball. If the private draw is uniform among eligible witnesses in a cell, on each side at most a $`1/50`$ fraction of words can have less than half those witnesses in the ball. This is the point at which the span controls a gate that could be operating very far from both extreme layers.

[Slack.lean](Slack.lean) clears a common finite denominator and verifies the inequalities from the decorrelation and two probe bounds to (9). [coupling.py](coupling.py) checks the set increment used in the exceptional-set proof and the two types of squared correlation on a matched pair.
