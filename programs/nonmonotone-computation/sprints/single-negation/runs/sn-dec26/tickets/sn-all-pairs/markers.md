# A transfer at the leading coefficient of the balanced law

In the [model of the question](transfer.md), let $`b_N=1/2+\lfloor N^2/4\rfloor/(N(N-1))`$. The balanced law guarantees $`b_N`$ at polynomial maximum price. The converse implication below uses only a polynomial **mean** price and pointwise success, with no bound on support or restriction to the supplied gates.

**Claim.** Fix $`a\gt0`$ and $`0\lt\eta\le1`$. If every sufficiently long $N$-input source admits a common vector at polynomial mean price in $`N+B'+1`$ and success at least

```math
b_N+\frac{a}{N^{2-\eta}}
\qquad (17)
```

on every pivot and pair, polynomial exact last-NOT deletion follows. In particular, $`3/4+c/N`$ suffices for every $`c\gt1/4`$, since $`b_N=3/4+1/(4N)+O(N^{-2})`$. The [linear-size construction](linear.md) has a weaker coefficient and gives a separate implication for gains depending on the full source size.

## A short encoding of the tests

Take $m$ positions $R$ and $`\ell=\lceil1024\ln m\rceil`$ as in [the coverage bound](score.md). Use a family of rows $`F_r\subseteq R`$ such that for every pair $e$ and every disjoint $`\ell`$-set $X$, there is a row containing $e$ and avoiding $X$. These are the rows of a [cover-free family, Definition 1](https://arxiv.org/pdf/1507.07368#page=2). The row property also holds for smaller forbidden sets by extending them.

For large $m$ it suffices to take

```math
t=\lceil 8\ell^2(\ell+2)\ln m\rceil=O(\log^4 m)
```

rows. Include each position independently with probability $`1/\ell`$ per row. Each requirement succeeds with probability $`\ell^{-2}(1-1/\ell)^\ell\ge1/(4\ell^2)`$ on each independent trial. The chance of missing even one requirement is at most $`m^{\ell+2}\exp(-t/(4\ell^2))\lt1`$. Fix good rows as part of the nonuniform wiring.

Use $m$ active bits $v$ and two groups of $t$ marker bits $p,q$. Write $`E_e=\{r:e\subseteq F_r\}`$ and $`I_X=\{r:F_r\cap X\ne\varnothing\}`$. With all pairs $`e=\{i,j\}`$ use the positive gates

```math
K=\bigvee_e\left(v_i\land v_j\land\bigwedge_{r\in E_e}p_r\right),\qquad
L=\bigwedge_e\left(v_i\lor v_j\lor\bigvee_{r\in E_e}q_r\right).
\qquad (18)
```

Inserting (18) into [the single-guard identity (3)](transfer.md#a-transfer-against-arbitrary-laws) gives an increasing answer on all inputs, with

```math
N=n+m+2t,\qquad B'\le 2B+2\binom m2(t+2)+6
\qquad (19)
```

and one NOT. For each of $K,L$, forming a term costs at most $`t+1`$ binary gates and combining them costs fewer than the number of pairs. The old guard and the two cofactor copies count as in (3). None of the labels needs its own gates.

Use sets for the one bits of each group. For a positive request $`(e,X)`$ and a negative request $`(d,C)`$ take respectively

```math
\begin{aligned}
\lambda(e,X)&=(X,\ E_e,\ \overline{I_X}),\\[0pt]
\mu(d,C)&=(R\setminus C,\ I_C,\ \overline{E_d}),
\end{aligned}
\qquad (20)
```

where bars denote complement in the row index set.

* At $`\lambda`$, every pair contained in $X$ has a row containing it and avoiding $e$, hence a zero marker in its AND. This gives $`K=0`$. Every pair disjoint from $X$ has a row avoiding $X$ that supplies a one in its OR, giving $`L=1`$. Inserting both endpoints of $e$ forces $`K=1`$.
* At $`\mu`$, every pair outside $C$ has a row containing it and avoiding $C$, giving $`K=0`$. Every pair contained in $C$ has a row containing it and avoiding $d$, giving $`L=1`$. Deleting both endpoints of $d$ forces $`L=0`$, and $K$ remains zero by positivity.

Thus both settings give pivots above every data pivot, with the original guard value. For every [conflict](score.md), $`X\cap C=\varnothing`$ gives the order on the vertex bits. Also $`e\cap C\ne\varnothing`$ gives $`E_e\subseteq I_C`$, and $`d\cap X\ne\varnothing`$ gives $`E_d\subseteq I_X`$. Hence

```math
\lambda(e,X)\subseteq\mu(d,C)
\qquad (21)
```

on all three groups. In particular the cost in added coordinates of coding the pair markers is $`o(m)`$. The [earlier construction](https://github.com/amcnamara/research-complexity/blob/21e4134853ff220859d9bb89e6c5089adfaff0f1/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-bipartite/criterion.md#if-the-graph-fails) used two extra coordinates per tested edge.


## Prediction

Fix the data $x$ and one arbitrary draw of the redesigned positive vector. Mark a positive endpoint $i$ when $`T_i(x,\lambda)=1`$ at its request and a negative endpoint when $`T_i(x,\mu)=0`$ at its request. By (21) and positivity, every conflict is forbidden. Consequently (13) holds at this $x$ in each draw.

At a low data pivot ($`G=0`$), an uncovered positive request makes both endpoints insert, so (18) forces the guard to change. At a high data pivot ($`G=1`$), an uncovered negative request makes both delete, also changing the guard. Thus if the law guarantees success at least $P$ on each test, then at low pivots $`\mathbb E R_+\ge P`$ and at high pivots $`\mathbb E R_-\ge P`$. The unused sign at each pivot is controlled by the same-draw sum in (13).

Independently sample a sign fairly, a pair uniformly, a label uniformly for that pair and a vector from the given law. For the positive sign output the OR of the two endpoint signals with the settings $`\lambda`$ fixed. For the negative sign output their AND with $`\mu`$ fixed. This positive bit adds at most one gate to the price, in mean or maximum. It has probability of being one

```math
\frac{1+\mathbb E R_+-\mathbb E R_-}{2}.
```

At a low pivot the desired answer is one and at a high pivot it is zero. The advantage is the relevant expected coverage minus $`\mathbb E[(R_++R_-)/2]`$. By (13) it is at least

```math
\gamma=P-b_m-\frac{1}{m^2(m-1)}
\qquad (22)
```

over a fair guess at each data pivot. In particular no exact choice of endpoints on all tests is presumed. There is no pair input, support-size term or sum over prices of different frozen settings in this prediction.

## Quantifiers

Given the original $n$ data inputs and $B$ binary gates, choose

```math
m=\left\lceil (n+B+1)^{2/\eta}\right\rceil + m_0
```

for a sufficiently large constant $`m_0`$. Since $`N=m+n+2t`$, $`n\le m^{\eta/2}`$ and $`t=O(\log^4 m)`$, we have $`N/m\to1`$. From [the parity formula (1)](transfer.md),

```math
b_m-b_N\le\frac{1}{4(m-1)}-\frac{1}{4N}
=\frac{n+2t+1}{4(m-1)N}=o(N^{-2+\eta}).
```

This estimate and the extra loss in (22) are uniform as $m$ grows under these constraints. Increasing $`m_0`$ if needed, (17) gives $`\gamma\ge a/(2N^{2-\eta})`$. For mean vector cost $u$, use [the independent list (5)](transfer.md#exact-extraction-at-vanishing-excess) with

```math
J=\left\lceil 4(n+1)N^{4-2\eta}/a^2\right\rceil,\qquad
S_0(f)\le h+2J(u+1)+D(J).
```

For a maximum budget $V$ replace $`2J(u+1)`$ by $`J(V+1)`$. By (19) the full lifted size is polynomial in the old size for fixed $`a,\eta`$. This proves the claim. Conversely polynomial exact deletion gives perfect agreement by broadcast. The argument leaves open the effect of an improvement of order $`N^{-2}`$ or less above $`b_N`$. Unrestricted deletion remains open.
