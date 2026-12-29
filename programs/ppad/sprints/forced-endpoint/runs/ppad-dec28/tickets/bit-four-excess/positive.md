# Positive OR and AND force a polynomial bound

Consider the remaining positive pair from [the two-signal reduction](tracks.md). Thus $`A_t=B_{t+p}\lor B_{t+q}`$ and $`B_t=A_{t+r}\land A_{t+s}`$, with $p\lt q$ and $r\lt s$. Write

```math
 Y=B,\quad i=p+r,\quad d=q-p,\quad e=s-r,\quad
 j=i+d,\quad k=i+e,\quad l=i+d+e,\quad S=i+l=j+k.
```

All four leads are positive and at most $2M$. At time $t$ put $`x_u=Y_{t+u}`$, including $`x_0=Y_t`$. The rule on the interior of the path is

```math
 \begin{pmatrix}a&b\\ c&f\end{pmatrix}
 =\begin{pmatrix}x_i&x_j\\ x_k&x_l\end{pmatrix},\qquad
 x_0=(a\lor b)\land(c\lor f). \qquad (1)
```

We will compare $`x_0`$ with $`x_S`$. An ordinary threshold comparison leaves a tie at two ones. Two further sums restrict the positions of the ones in that tie. The restrictions will let us exchange the order of two successive steps. All calculations are on the finite trajectory. No bound on the time to a periodic orbit is assumed.

## Sums with bounded boundary terms

Let $`\delta=x_0-x_S`$ as an integer. On any interval within the range of the comparisons, the sum of $`\delta W`$ has absolute value at most $4S$ for any of these expressions $W$.

* The constant one.
* $`x_u+x_{S-u}`$ for $`0\lt u\lt S`$.
* For $`0\lt u\lt v\lt S`$, the three terms
```math
 C(u,v)=x_u x_v+x_{v-u}x_{S-u}+x_{S-v}x_{S-v+u}.
```

Indeed, a sum of a zero-one product changes by at most the shift magnitude under translation of the interval. Multiplying by $`x_0`$ or $`x_S`$ gives the same collection of products up to translations by at most $S$. In the last case the gaps of the three successive observation times are the first two entries in a cyclic ordering of $`(u,v-u,S-v)`$. Moving the endpoint permutes the three gap pairs.

Take the interval $`[4N,L-4N]`$ of [tracks.md](tracks.md), where $`N=100(M+1)`$ and $`L\ge N^{16}`$. First use

```math
 W_0=a+b+c+f-2 .
```

The product $`\delta W_0`$ is nonnegative by (1). Its sum is at most $16S$. Except at at most $16S$ times, a change thus has exactly two ones in the matrix. Call a change from one to zero a loss and a change from zero to one a gain. A gain requires a full row and an empty row. A loss requires a one in each row.

For the next two comparisons put

```math
\begin{aligned}
 H &= C(i,j)+C(k,l)-x_d-x_{S-d}\\[0pt]
   &= ab+cf+x_d(b+f-1)+x_{S-d}(a+c-1),\\[0pt]
 V &= C(i,k)+C(j,l)-x_e-x_{S-e}\\[0pt]
   &= ac+bf+x_e(c+f-1)+x_{S-e}(a+b-1).
\end{aligned}
```

The sums of $`\delta(1-H)`$ and $`\delta(V-1)`$ each have absolute value at most $16S$.

* At a gain with two ones, $H=1$. At a loss with two ones, $`H\le1`$, with equality only for a full column and an empty column, and with $`(x_d,x_{S-d})`$ fixed as in the table below. Thus $`\delta(1-H)\ge0`$ away from the first exceptions.
* After these tests, losses have $V=1$. At a gain with two ones, $`V\le1`$, and equality prescribes $`(x_e,x_{S-e})`$. Thus $`\delta(V-1)\ge0`$ away from the preceding exceptions.

Each summand has absolute value at most five. If there were $E$ exceptions already, each new test leaves at most $`6E+16S`$ exceptions in total, by integrality. Hence fewer than $1000S$ times fail any test. On the remaining times, all changes have one of the following types. The matrix is written in row order.

| Type | $`(x_0,x_S)`$ | $`(a,b,c,f)`$ | Forced bits | Two steps $u,v$ | Offset $w$ to the other row or column |
|---|---|---|---|---|---:|
| Loss on the right | $`(1,0)`$ | $`(0,1,0,1)`$ | $`(x_d,x_{S-d})=(1,0)`$ | $j,l$ | $-d$ |
| Loss on the left | $`(1,0)`$ | $`(1,0,1,0)`$ | $`(x_d,x_{S-d})=(0,1)`$ | $i,k$ | $d$ |
| Gain on top | $`(0,1)`$ | $`(0,0,1,1)`$ | $`(x_e,x_{S-e})=(1,0)`$ | $i,j$ | $e$ |
| Gain on bottom | $`(0,1)`$ | $`(1,1,0,0)`$ | $`(x_e,x_{S-e})=(0,1)`$ | $k,l$ | $-e$ |

Choose a consecutive interval of at least $`N^{12}`$ good positions with an extra margin of $4N$ good positions on each side. This fits by the exception count, $S\lt N$ and $`N\ge200`$. The argument allows $j=k$ and any other coincidences among positions.

## Consequences of the four types

At a change, write $`m=x_0`$ and $`n=x_S=1-m`$. At each of $u,v$ the old bit is $m$, and at $u+w,v+w$ it is $n$. Also $`u+v=S-w`$. We need the following two neighbor identities for the change itself.

```math
 x_w=x_{S+w}=n. \qquad (2)
```

For a loss on the right the table gives $`x_{S-d}=0`$. If $`x_{-d}=1`$, this is a loss at $t-d$ with right column zero, since that column is the old left column at $t$. A loss on the left there would force $`x_0=0`$, a contradiction. For a loss on the left, $`x_d=0`$. A gain at $t+d$ is impossible because its left column is zero. For a gain on top, $`x_e=1`$ and a loss at $t+e$ is impossible because its top row is full. For a gain on bottom, $`x_{S-e}=1`$. If $`x_{-e}=0`$, the gain at $t-e$ has full bottom row and would force $`x_0=1`$. This proves (2).

Fix one type and denote by $E(t)$ its occurrence at $t$. At a position $t+u$ or $t+v$ the old bit is $m$ with the neighbor at offset $w$ equal to $n$. Any change there must be of this same type. To see this, the opposite loss or gain orientation has the neighbor at this offset equal to $m$. For the positive offset this follows from the table. For the negative offset, the full left column of a loss on the left forces a one at $-d$ by (1), and the empty top row of a gain on top forces a zero at $-e$ by (1).

We now have two implications throughout the good interval whenever the indicated times lie there.

```math
\begin{aligned}
 E(t)&\ \Longrightarrow\ E(t+u)\ \lor\ E(t+v),\\[0pt]
 E(t)\land E(t+u+v)&\ \Longrightarrow\ E(t+u)\ \land\ E(t+v).
\end{aligned}
```

For the first, the output changes at $t$ under shift $S$. At a loss at least one old one must disappear, and at a gain at least one old zero must turn on. These old positions are precisely $u,v$.

For the second, $`x_{S+u+v}=n`$ by the change at $t+u+v$. At that change (2) also gives $`x_{2S}=n`$ since $`u+v+w=S`$. Thus at $t+S+u$ the two inputs at offsets $v,v+w$ are both $n$. They form a row of zeros for a loss and a column of ones for a gain. Either forces output $n$. Interchanging $u,v$ gives the same conclusion at $t+S+v$. Both changes are of the required type.

## Reordering the steps

Starting at any occurrence with room for $u+v$ steps, follow the first implication. Each step adds $u$ or $v$. An adjacent pair of different steps can be exchanged by the second implication, keeping all the visited times within the same endpoints. If at least $v$ steps have size $u$, move $v$ of them to the front. Otherwise there are at least $u$ steps of size $v$, which can likewise be moved to the front. Either way $E(t+uv)$ holds.

Let $Q=ijkl$. Each of the four products $uv$ divides $Q$. Therefore every change forces another change of the same type $Q$ later, after discarding $`Q+2N^2`$ positions at the right for the last reordering. This works by repeated application of the product step. The indicator of a change, $`D_t=Y_t\oplus Y_{t+S}`$, is nondecreasing along each residue of $Q$. There are at most $Q$ strict increases. Since $`Q\lt N^4`$, we obtain an interval of at least $`N^7`$ consecutive comparisons with $`D_t=D_{t+Q}`$.

Thus $Y$ satisfies the monic linear recurrence $`(1+z^S)(1+z^Q)Y=0`$ over $`\mathbb F_2`$, with $z$ forward translation. Equivalently $2SQ$ is a period there, by summing $2Q$ successive changes at stride $S$ in equal pairs. Both $Y$ and $A$ and all their depth copies then repeat together well within this interval, contrary to the simplicity of the source path.

This excludes the last possibility with two nonaffine binary rows of $G$.

## Checks on the tie case

The control $`(i,d,e)=(4,1,3)`$ with the periodic word `10001001` satisfies (1). Shifting by $S=12$ changes two of the eight positions. Thus the initial threshold test cannot simply declare $S$ to be a period. This control concerns a scalar cycle and supplies neither a source nor a terminal failure.

[positive.py](positive.py) checks the sums under cyclic translation on 4,088 word and parameter combinations, the two local forcing conditions, and the propagation and reordering conclusions on three cycles with changes. [Stripes.lean](Stripes.lean) checks the three local score tests. [Diamonds.lean](Diamonds.lean) proves the product step on a finite interval from the two implications. It proves a rectangle of occurrences by induction, which permits the same reorderings.
