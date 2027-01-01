# A quadratic contact bound with no requirement on the background

DENSE · [faces](../../../../../../OBLIGATIONS.md) · author result. Use the [direct triple laws and pattern count](order.md#1-prices-and-contacts). Fix any partition of the physical labels into two sides $L$ and $R$. Write $Q$ for the edge body here to leave $R$ for the second side.

**Theorem.** One body for this split costs $`O(N^2)`$ inequalities. At **any** point of the body, at most $`O(N^2)`$ distinct signed patterns can have usable laws sharing that winner, provided the following holds for the one labeling used.

> All pairs of opposite labels form a partial matching across the split.

The matching can be unknown and arbitrarily chosen. It need not cover the labels. Each bit represented on both signs occurs just once per sign, on different sides. An unopposed bit may have any number of copies on either or both sides. The same opposite-pair rule applies to constants. Unused labels and bits are permitted. The result covers arbitrary and independently chosen tight backgrounds, zero tight mass, splitting a pattern over its copies and both reversals, ties and arbitrarily small positive pattern masses. No law near a selected center is required.

This bound has the right order on balanced splits. It also has a sharp limitation. Even if all opposite pairs still cross the split, **two** copies of each sign give $`\Theta(N^3)`$ common patterns for this same body. So can one copy per sign without the split condition. These claims concern the contact count only. No joint width upper bound follows.

## 1. A capacity matrix and its actual prices

Let $`c=1/8`$. The lift has signed variables $`z_i`$ on labels and nonnegative $`X_{ij}`$ on edges across the split. Treat $X$ as symmetric, zero on the other edges. Require

```math
  \sum_{i\in L}|z_i|\le c,\qquad
  \sum_{i\in R}|z_i|\le c,\qquad
  \sum_j X_{ij}\le 1+2z_i \quad\text{for every }i.
```

One upper variable for each absolute value gives a bounded linear lift. Project it by

```math
 q_{ij}=
 \begin{cases}
 z_i+z_j & i,j\text{ on one side},\\[0pt]
 X_{ij}-z_i-z_j & i,j\text{ on different sides}.
 \end{cases}                                                         \qquad (1)
```

At a pure triple $e$ the reading $`q(e)`$ is the sum of the three edge entries. For a homogeneous triple (all labels on one side) it is $`2\sum_{i\in e}z_i\le2c`$. For a mixed triple, with $i,j$ on one side and $k$ on the other, it is

```math
                      X_{ik}+X_{jk}-2z_k\le1 .                       \qquad (2)
```

Call $k$ the minority label. These are the only price tests needed. For the partial matching $P$ in the theorem take equal $z$ on mates, set $`X_{ij}=1+2z_i`$ on each matched pair and initially put zero elsewhere. Every tight triple has value **one**, since it contains a matched pair, and the minority label must be an endpoint of that pair. This holds for every such choice of $z$. Extra entries between unpaired labels leave these equalities unchanged when feasible.

## 2. The contribution a pattern must obtain

Let $q$ be one point, and fix any preimage $`(z,X)`$ once and for all. Give each occurring bit $a$ a size $`t_a`$ equal to the number of labels on it, and define

```math
 Z_a=\sum_{i\text{ on }a}|z_i|,\qquad
 X_{ab}^*=\sum_{i\text{ on }a,\ j\text{ on }b} X_{ij}\quad(a\ne b).
```

Take a usable law on a pattern on bits $`S=\{a,b,d\}`$ sharing this winner. Normalize its positive pattern part to a probability law $`\nu`$. Use $`w_{ij}`$ for its pair frequencies. Write $`h_i`$ for its homogeneous mass incident to label $i$, $`m_i`$ for the mass with $i$ in the minority and $`\sigma_i=h_i-m_i`$. Then

```math
      q(\nu)=2\sum_i z_i\sigma_i+
          \sum_{i\in L,\ j\in R} X_{ij}w_{ij}.                       \qquad (3)
```

Let $M$ be the largest of all $`|\sigma_i|`$ and all $`w_{ij}`$ across the split with **both** labels unpaired. Include zero in this maximum.

First, for each mate pair used by the pattern, the two coefficients $`\sigma_i`$ on the pair cannot have opposite strict signs. If any bit in $S$ is unopposed, its only available sign fixes the global reversal, so only one mate can occur. Otherwise every bit has one copy per sign and reversing all three just exchanges the two sides. Homogeneity and the identity of the minority bit stay fixed.

Second, for any cross pair $i,j$ on distinct bits $a,b$ of the pattern,

```math
                          w_{ij}\le (2+t_d)M.                         \qquad (4)
```

For two unpaired labels this holds by definition. Otherwise orient the names so $i$ is paired. If all three bits are paired then $M$ is at least $`1/2`$, by considering either a homogeneous bit or the minority bit and the two reversals. In the other cases the representative of the paired bit is fixed, say on the left. Write $H_0$ for the total homogeneous probability. A copy of bit $d$ on the left cannot be in the minority because a different bit has this fixed left representative. All homogeneous triples use one such copy, so $`H_0\le t_d M`$. On any triple containing $i,j$ one of them is in the minority. Therefore

```math
         w_{ij}\le m_i+m_j\le 2M+h_i+h_j\le 2M+H_0 .
```

The final inequality uses opposite sides. This proves (4) including when $`w_{ij}=0`$. In particular $`M\gt0`$. Otherwise every mixed probability vanishes by (4), while a wholly homogeneous law has a positive $`h_i=\sigma_i`$.

There is a competitor saturating all tight triples with reading at least $`2cM`$ on $`\nu`$. If the maximum is attained by $`|\sigma_i|`$, use $`z_i=\pm c`$ with its sign and give the mate the same value if present. Set all other $z$ to zero and use the matched entries of section 1. The mate cannot hurt by the sign argument. If the maximum comes from two unpaired labels instead, set $`z=0`$, use the matched entries and put one unit on that unpaired edge.

The common winner has value at most one on the tight part by (2). It must thus obtain at least the competitor's reading on the normalized pattern part, **whatever the positive mass** of that part. Inserting (4) into (3) and dividing by $M$ gives

```math
 2c\le 2\sum_{a\in S} Z_a+
             \sum_{\{a,b\}\subset S}(2+t_{S\setminus\{a,b\}})X_{ab}^*.  \qquad (5)
```

Here the size indexed by a singleton set means the size of its sole bit. The competitor can change with the entire law. The quantities on the right use the same preimage throughout.

## 3. Count and sharpness

Let $m$ count the occurring bits and $B$ the number of distinct patterns at the point. For $`m\ge3`$, summing (5) once per pattern gives

```math
 2cB\le 8\binom{m-1}{2}\sum_a Z_a+
             4(2m+N)\sum_{a\lt b}X_{ab}^*
       \le 16c\binom{m-1}{2}+4(2m+N)(N+2c).
```

Indeed there are at most four sign choices per bit triple, $`\sum_a t_a\le N`$ and the cross entries together use at most the capacity of the left side. This proves the bound even with arbitrary fractional preimages.

For sharpness let $`N=2m`$, with one opposite pair across the split for each bit. At a positive average of **all** matched triples the maximizing face requires equality on each triple. On a matched pair $i,j$, testing every third label on the side of $i$ forces all other entries at $j$ to vanish and the capacity at $j$ to be attained, by (2). There are at least two choices of that third label when $`m\ge3`$. Exchanging sides forces the same at $i$. Thus the face is exactly the image with only matched entries, saturated and with equal $z$ on mates.

Fix one minority label $k$. Every triple using $k$ and any two labels of different other bits on the other side has value $`-2z_k`$ on that face. Choose $`z_k=-c`$, the same value on its mate and zeros elsewhere. This point maximizes all those readings on the face. It remains a common winner after adding sufficiently small positive mass of each triple separately to the average. Indeed all vertices off the face have a strictly positive gap at the average and there are finitely many vertices and triples. This gives $`\binom{m-1}{2}`$ different patterns.

A sum of a fixed number of these bodies at different splits keeps quadratic cost and the conclusion whenever **one** split works. For $`O(\log N)`$ splits the cost is $`O(N^2\log N)`$. Use any fixed decomposition at the common point, since each summand maximizes separately. This observation alone cannot cover all matchings. Each split accommodates at most $`m!`$ perfect matchings on $`2m`$ labels, out of $`(2m)!/(2^m m!)`$.

## 4. Repeated copies defeat the bound even across the split

Take $`N=4m`$ and two matched pairs across the split per bit, positives on the left and negatives on the right. Call these particular pairs $P$. All opposite pairs cross the split, including the additional pairs between different copies. For any law $W$ write $`u_i`$ for its minority incidence and $`v_i`$ for its homogeneous incidence. For each pair $`e=ij`$ of $P$ define

```math
       d_e=W_{ij}+(v_i-u_i)+(v_j-u_j),\qquad
       \alpha_i=u_i-v_i+d_e/2,\quad
       \alpha_j=u_j-v_j+d_e/2 .
```

Then $`\alpha_i+\alpha_j=W_{ij}`$. Suppose every $`\alpha_i`$ is positive and every other cross entry is strictly below its two endpoint values added together. If $`|d_e|`$ has a unique maximum, attained on $`e_0`$ with negative sign, the same point always wins. In fact, for every preimage, (3) and the capacities give the bound

```math
 q(W)\le \sum_i\alpha_i+
       \sum_{ij\in P}d_{ij}(z_i+z_j)
       \le\sum_i\alpha_i+2c|d_{e_0}|.
```

Take $`z=-c`$ on the endpoints of $`e_0`$, zero elsewhere, and put the entire capacities on $P$. All inequalities are equalities. This controls every fractional choice in the lift.

At the uniform law on triples containing a pair of $P$, every $`d_e`$ is zero. Each such triple has as minority exactly one endpoint of its unique matched pair. Each $`\alpha_i=1/N`$, and every off-matching cross entry is $`4/(N(N-2))\lt 2/N`$. Add a small positive mass of one tight triple with minority endpoint of $`e_0`$, the opposite copy on the other pair of its bit, and a third label of a different bit on the majority side. Renormalize. This decreases $`d_{e_0}`$ strictly while leaving all other $`d_e`$ zero, and preserves the strict endpoint tests. A further tiny perturbation toward the whole tight list is allowed.

Now perform the [four-atom displacement](order.md#5-two-copies-suffice-to-restore-a-cubic-count) separately for every signed pattern using mates in $P$. The three background triples changed by each displacement are matched, and the two decrements are available. A common small positive step preserves the strict tests, every singleton and feasibility. Thus all $`4\binom m3`$ patterns share the displayed optimum. These examples can be as close as desired to the original matched average.

Finally place an entire matching of literals on just one side, leaving the other side unused. Use its uniform matched average and the same four-atom changes there. Equation (1) on that side uses just singleton readings, which the changes preserve. Every winner on the average remains a winner. Even without repetitions this gives cubic count on balanced splits by using half of the physical labels, up to rounding.

The improvement over [the grouping test](groups.md) is uniformity over **all** backgrounds for its specified partial matchings. The failure with copies occurs inside one known split and with an open strict certificate. The existence of a differently designed body with small contact count under arbitrary labeling remains open.
