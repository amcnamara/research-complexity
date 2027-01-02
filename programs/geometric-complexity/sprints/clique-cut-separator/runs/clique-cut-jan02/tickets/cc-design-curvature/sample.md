# How often a low-rank table can cancel a diagonal interaction

DESIGN · [pin](../../../../../../OBLIGATIONS.md) · author candidate · [Lean inequalities](Cross.lean) · [replay](cross.py)

Here is the finite estimate used on [simultaneous outside flips](rank.md). There is **no bound on the real factors or the off-test entries**. Sampling discovers coordinates on which the needed bounds follow from the near ties themselves.

## Statement

On two independent uniform binary words of length $m$ let

```math
     f(x,y)=D(x,y)+P(x,y),\qquad
     D(x,y)=\sum_{i=1}^m d_i x_i y_i,\quad
     d_i\ge 1,\quad \sum_i d_i\le H.
```

Let the real rank of $P$ be at most $`R\ge1`$. Take any set $E$ of pairs where $`0\le f\le 1/8`$. Require safety of the two crosses $`f(x,y'),f(x',y)\ge0`$ whenever $`(x,y),(x',y')\in E`$ have $x-y=x'-y'$ over the integers. In particular a globally nonnegative $f$ qualifies. With $`\delta=|E|/4^m`$, $t=2R$ and $`B=1+\lceil 8t(H+1)\rceil`$, we have

```math
             \delta^{t+1}/2\le B^t(3/4)^m.                        \qquad (1)
```

Only the specified pairs and crosses have to obey any bound on $f$. The argument applies to arbitrary entries of $P$ that admit such a rank completion.

## Capture by a sample

Write $`P(x,y)=u_x\cdot v_y`$ in dimension $R$. Sample $t$ independent uniform words $`y_1,\ldots,y_t`$, allowing repetitions. A column $y$ is captured when $`v_y`$ is a linear combination of these sample vectors with all coefficients in $[-1,1]$. Count a pair $(x,y)$ if

1. the pair and every $`(x,y_j)`$ belong to $E$, and
2. $y$ is captured.

The expected fraction of counted pairs is at least $`\delta^{t+1}/2`$. Indeed for a fixed $x$ the first event on $t+1$ uniform columns has probability $`p_x^{t+1}`$, where $`p_x`$ is its row density. If positive it leaves an exchangeable sample. In any realized list of $t+1$ vectors, choose a basis of their span among list positions with maximum absolute determinant in fixed coordinates of that span. The zero span uses the empty basis. Every other position is a combination of the basis with coefficients of magnitude at most one, by replacing one basis column in the determinant. At least $t+1-R$ positions are therefore captured by the other positions. Exchangeability gives the claim for the last column with probability at least $1/2$. This uses only the count, with no symmetry needed of the selected basis. Average over $x$ and apply convexity.

## Why few pairs are counted

Fix the sample. On rows satisfying the sample memberships every value $`P(x,y_j)`$ belongs to $[-H,1/8]$. Partition this interval into at most $B$ bins of diameter at most $1/(8t)$, and group the rows by their $t$ bin indices. In one group, two rows differ by at most $1/8$ on $P$ at **every** captured column, by applying the same coefficients to their sampled readings.

Two distinct counted pairs in this group cannot have the same integer difference pattern. Indeed such a pattern would give

```math
 \begin{aligned}
 D(x,y)+D(x',y')-D(x,y')-D(x',y)
       &=\sum_i d_i (x_i-x'_i)(y_i-y'_i)\\[0pt]
       &=\sum_i d_i (x_i-x'_i)^2\ge1 .
 \end{aligned}
```

The same rectangle difference of $P$ has magnitude at most $1/4$ by the two captured columns. That of $f$ is at most $1/4$ by the two light readings and safety of the crosses. This is impossible. There are just $`3^m`$ difference patterns. The fixed sample therefore counts at most $`B^t3^m`$ pairs. Comparing with the expectation proves (1).

The argument also tolerates errors at the four entries. If $f$ differs from $D+P$ by at most $1/16$ there and on the sampled light pairs, the same bins suffice since $P$ then lies in $[-H-1/16,3/16]$ on $E$. The additional rectangle error is at most $1/4$, still leaving a contradiction. In particular the rank assumption can be an approximation in this **absolute** norm on all required positions.

## Checks and sources

[Cross.lean](Cross.lean) proves the omitted-index mass estimate, the sampled difference bound, the diagonal identity with a changed coordinate and the exact collision implication. The maximum-determinant step, probabilistic averaging and counting are hand arguments. [cross.py](cross.py) checks the sampling calculation on a rank-two table with an entry scale over $`2^{500}`$. There are 54 light pairs and 62,278 counted incidences over the ordered samples, including their final column. A separate 7,776 lists check omission with dependent vectors and full two-dimensional spans.

The basis fact is classical. Compare [Awerbuch and Kleinberg, STOC 2004, Proposition 2.2](https://www.cs.jhu.edu/~baruch/RESEARCH/Research_areas/Collaboration%2BLearning/STOC%202004/p20-awerbuch.pdf#page=4) and its use for a different tight collection in [the digit argument](../cc-adversary/slots.md) at `9cd78648e89e0183a125fb7d30eaf6f0ab508d8a`. For contrast [Hunter, Milojević, Sudakov and Tomon, Theorem 1.12](https://people.math.ethz.ch/~sudakovb/disjoint-pairs-set-sytems-log-rank.pdf#page=6) seek zero submatrices of nonnegative matrices with a gap and a mean bound. Here the low-rank summand can have either sign. Its bounded readings at the sampled test pairs allow us to compare **rows** on many further columns. No large all-zero rectangle in the given test set is assumed or asserted.
