# When the restart protocol spends the whole input length

Consider exactly the [protocol of (5)](paths.md#the-protocol-for-any-number-of-paths). Use ordinary midpoint halving of the ordinal interval, fixed-width fields, and a fresh public catalogue at every start. The catalogue counts all syntactically legal successor descriptions **before** the source restriction. Each row has arity zero, one or two, ordered distinct live names, an arbitrary table on those names and zero padding. A named variable may be inessential. The drop threshold is $`2^m`$. Keep the option of switching to whole-description transmission at $`N/2`$ bits.

**Claim.** For arbitrarily large $m$ this protocol costs $`\Omega(N)`$ on locality-two inputs with $`q=\Theta(\log m/\log\log m)`$ sinks. In particular the range of sink counts giving a uniform sublinear bound in (5) is sharp for this protocol. The example has an easy answer. Every endpoint is blue, so on the family alone zero bits suffice. This is a counterexample to bounding the cost by a better analysis of these same restarts.

## Counting on a clock

Write $`T_u`$ for a thermometer clock with its first $u$ positions set and all other coordinates zero. Start at $`T_u`$ and observe the successors $`T_{u+1},\ldots,T_{u+j}`$ while the clock still advances. Denote the matching catalogue size by $`C_j`$. At the first position exactly one table value in each row is fixed, so $`C_1=2^{-m}C_0`$ and the first checkpoint is one.

At $`j=1+k`$ precisely $k$ distinct input coordinates have changed once during the observations. Of the output rows, $k$ have switched and the other $`m-k`$ are constant. A constant row can be described in $`A(k)`$ ways and a switching row in $`B(k)`$ ways, where

```math
\begin{aligned}
 A(k)&=1+2(m-k)+k+8(m-k)(m-k-1)+8k(m-k)+2k(k-1)\\[0pt]
     &=8m^2-6m+1-8mk+5k+2k^2,\\[0pt]
 B(k)&=1+4(k-1)+8(m-k)=8m-4k-3,\\[0pt]
 C_{1+k}&=A(k)^{m-k}B(k)^k .
\end{aligned}
```

For a constant row the three binary cases have zero, one and two changed names, fixing one, two and three table entries respectively. For a switch the row must read the coordinate changing at that transition. There is one unary choice. In a binary row the other name can have changed too, leaving one free table entry, or stayed fixed, leaving two. Both orders count. All rows are independent. Hence the count depends only on $m$ and $k$ even after a restart at a different clock value.

## Avoiding accidental alignments

First compute the schedule for a hypothetical $`\lfloor m/4\rfloor`$ advances. Denote the successive drops **after** position one by $`j_s=1+k_s`$ for $`s\ge1`$, and set $`J=j_1`$. For some integer $m$ in every sufficiently large interval $`[M,2M]`$, we have

```math
 J=\Theta(m/\ln m),\qquad J\gt30,\qquad
 j_s\bmod J\notin\{0,1\}\quad(s\ge2) . \qquad (6)
```

Only drops through the hypothetical horizon enter (6). The qualification on $m$ matters because rounding can produce exact multiples.

To prove this, put $`R=\ln m`$ and $`x=k/m`$. Uniformly for $`0\le x\le 1/2`$ the count formula gives

```math
 \frac{1}{m}\ln(C_1/C_{1+k})=F_R(x)+O(1/m),\qquad
 F_R(x)=Rx+K(x),\qquad K(x)=-(2-x)\ln(1-x/2).
```

Indeed the leading factors of $A$ and $B$ are $`8m^2(1-x/2)^2`$ and $`8m(1-x/2)`$ with relative error $`O(1/m)`$. Since $`R\le F_R'(x)=R+1+\ln(1-x/2)\le R+1`$, a single step increases the normalized log loss by at most $`O(R/m)`$. The first long drop exists for large $m$. Each drop overshoots $`\ln 2`$ by at most this step bound. Thus

```math
 F_R(k_s/m)=s\ln 2+O(sR/m).
```

The total loss through the horizon bounds $`s\le(\ln(2M))/2`$ for large $M$, since $`1/(4\ln 2)\lt 1/2`$. For every positive integer $s$ in this range and every $`R\in[\ln M,\ln(2M)]`$ define $`x_s(R)`$ by $`F_R(x_s)=s\ln 2`$. The solution lies in $`[0,1/2]`$ and is unique. Whenever the discrete drop exists, $`j_s=mx_s+O(s)`$ by the derivative bound. This gives the size of $J$ and

```math
 \frac{j_s}{J}=\frac{x_s}{x_1}+O(R^2/m).
```

For $`s\ge2`$ the continuous ratio moves strictly down as $R$ increases. In fact implicit differentiation gives

```math
 \frac{d}{dR}\ln\frac{x_s}{x_1}
 =\frac{1}{R+K'(x_1)}-\frac{1}{R+K'(x_s)} .
```

Since $`K''(x)=-1/(2-x)`$, the magnitude is at least $`(x_s-x_1)/(2(R+1)^2)\ge\ln 2/(2(R+1)^3)`$. The derivative of the ratio itself has at least this magnitude as well. If a drop equals $`hJ`$ or $`hJ+1`$, then $`x_s/x_1`$ is within $`O((\ln M)^2/M)`$ of the integer $`h=O(\ln M)`$. For fixed $`s,h`$ this confines $R$ to an interval of length $`O((\ln M)^5/M)`$ by the mean value theorem. It eliminates at most $`O((\ln M)^5)`$ integer widths. Over all pairs this removes $`O((\ln M)^7)`$ widths, leaving (6).

## Six breaks per period

Choose such an $m$ and take $`Q=\lfloor R/(8\ln R)\rfloor`$ periods of length $J$. The clock has $`H=QJ`$ bits, less than $`m/4`$ for all sufficiently large $m$. Reserve a first colour bit and eleven auxiliary bits per period. This fits because $`1+H+11Q\le m`$. Pad the remaining coordinates with zeros.

On clock input $`t_1,\ldots,t_H`$, the successor outputs one, then $`t_1`$, then $`t_{i-1}\land t_{i-2}`$ at each $`i\ge3`$. The predecessor outputs $`t_2,\ldots,t_H,0`$. The successor clears everything else. The predecessor clears colour and padding. For each base $`u=0,J,\ldots,(Q-1)J`$ the predecessor has the following independent block. Primes denote the output of one predecessor application. All right sides read its **input**.

```math
\begin{aligned}
 e_\ell'&=t_{u+\ell}\land\neg t_{u+\ell+1}
             &&(\ell\in\{2,3,J-1,8,16,24\}),\\[0pt]
 g'&=e_3\lor e_{J-1}, & f'&=f\oplus g,\\[0pt]
 z_1'&=e_8\lor e_{16}, & z_2'&=e_{24},\\[0pt]
 y'&=z_1\lor z_2 .
\end{aligned}
```

Every output has at most two names. Every mutual head must have all nonclock bits zero. Composing the clock maps at a head forces the first clock bit to be one. At every position from three through the last, a one requires a preceding one. These conditions give exactly $`T_i`$ for $`1\le i\le H`$. Conversely each $`P(T_i)\to T_i`$ is an edge since the successor ignores auxiliaries. The source is valid since $`P(T_0)=P(T_1)=T_0`$ and $`S(T_0)=T_1`$.

The tail $`P(T_i)`$ differs from $`T_{i-1}`$ exactly at the six specified offsets in each period. Each such difference creates a source and leaves $`T_{i-1}`$ as a sink. The last $`T_H`$ is also a sink. There are $`6Q+1`$ sinks and no other components with edges. All endpoints are blue. In particular, from $`T_u`$ the first true sink is $`T_{u+1}`$.

## Why the protocol restarts

At each planned start $`T_u`$, the schedule through $`H-u`$ is the same initial segment from (6). Beyond this distance the successor stays at $`T_H`$ and the incoming-edge test fails. We show that the only passing checkpoints are $`0,1,J`$.

* Starting backwards from $`T_{u+J}`$, the first step gives $`T_{u+J-1}`$. A trigger at clock value $`u+\ell`$ produces $`e_\ell`$ one tick earlier. The two triggers at offsets $`J-1`$ and three propagate through $g$ to toggle $f$ three ticks earlier, so they cancel exactly at $u$. The triggers at offsets eight, sixteen and twenty-four give $y$ at offsets five, thirteen and twenty-one. All pulses clear by the time $u$ is reached. Thus the reverse path first hits $`T_u`$ at exactly $J$ steps with the required immediate predecessor.
* At any later drop within the clock, write its distance as $`hJ+r`$ with $`2\le r\le J-1`$ by (6). In the block at $`w=u+hJ`$, offsets two and $`J-1`$ fail the immediate test. At offsets $`3\le r\le J-2`$ the reverse walk encounters trigger three without trigger $`J-1`$. The flag $f$ in that block turns on at $w$ and stays on all the way back to $u$. A first hit at the claimed distance is impossible.

Consequently the final adjacent pair has left distance $J$. Let $`v_k`$ be the vertex at relative clock time $k$ on the predecessor history from $`T_{u+J}`$ back to $`T_u`$. No successor in the catalogue can produce this prefix. For each $`k\in\{5,13,21\}`$, the coordinate $y$ of this block changes from zero at $`v_{k-1}`$ to one at $`v_k`$. A successor row for $y$ must distinguish $`v_{k-2}`$ and $`v_{k-1}`$. In each pair all auxiliary bits coincide. The flag $f$ is on, the other bits are quiet and other blocks have not fired. The only difference is thermometer position $`u+k-1`$. These three positions are distinct, so a row reading at most two names fails one of the three comparisons.

Bob therefore gets prefix count zero and the trial fails. The next start is $`T_{u+J}`$. In the absence of the budget cutoff this forces $Q$ failures.

For at least the first half of the periods there are $`\Omega(Q)`$ checkpoints remaining. Indeed the normalized loss at distance $`H-u\ge H/2`$ is $`\Omega(Q)`$ by the formula for $`F_R`$ and the size of $J$. Each drop uses at most $`\ln 2+O(R/m)`$ and the leftover loss is less than $`\ln 2`$. Even the shorter branches of midpoint halving therefore take $`\Omega(\log Q)`$ tests. Each sends at least $m$ bits in the specified fields. The total is $`\Omega(Qm\log Q)=\Omega(m\log m)`$, or at least $`N/2`$ already if the budget cutoff intervenes. This establishes the claim.

## Finite checks

Run `python3 -B pulses.py`. The [check](pulses.py) enumerates row names and tables for widths four through eleven, including every possible switching time. It uses exact integer counts to compute drops for larger widths and checks the edges, failed tests and three disjoint difference sets. For these finite tests only, use as many periods as fit in a quarter of the width. At width 512 the drops after one are 51 and 101, giving thirteen sinks and two forced restarts before applying a budget cutoff. At width 16,384 they are 1,064, 2,130 and 3,200, giving nineteen sinks and three forced restarts. The other five sampled widths have a short jump or an alignment. The asymptotic spacing argument and the reduction to clock heads are hand proofs.
