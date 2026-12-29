# The negative input from the other root

Continue [the two-signal calculation](tracks.md) at $`L\ge N^{16}`$ in the case

```math
 A_t=B_{t+p}\lor B_{t+q},\qquad B_t=A_{t+r}\land\neg A_{t+s},
 \qquad p\lt q,\quad r\lt s.
```

Set $Y=B$, $i=p+r$, $j=q+r$, $d=j-i$ and $h=s-r$. On the interior we have

```math
 Y_t=(Y_{t+i}\lor Y_{t+j})\land\neg(Y_{t+i+h}\lor Y_{t+j+h}).\qquad (1)
```

We show that this rule forces a linear recurrence on a long segment. We will work first with ordinary integer counts, and only at the end over the field of two elements.

## Two ways of counting changes

On an interval such as $`I=[4N,L-4N]`$ all indices used in the following counts are available. A one of $Y$ forbids another $h$ steps later by (1). Consequently $`Y_t`$ lies between $`Y_{t+i}`$ and $`Y_{t+j}`$. If both are zero, the OR fails. If both are one, both shifted bits are zero. Equivalently,

```math
 |Y_t-Y_{t+i}|+|Y_t-Y_{t+j}|=|Y_{t+i}-Y_{t+j}|.
```

With $-i,-j$ in place of $i,j$, the left side is at least the right side. On summing, the terms in this reversed comparison are translates of the three terms in the equality, by shifts of magnitudes $i,j,i+j$. The sum of a zero-one function over an interval changes by at most the shift magnitude. Thus at most $2(i+j)$ times fail the reversed equality. Outside those exceptions $`Y_t`$ also lies between $`Y_{t-i}`$ and $`Y_{t-j}`$.

For $`k\in\{i,j\}`$ let $l$ denote the other lead and put

```math
 P_k(t)=Y_t(1-Y_{t-k}),\qquad Q_k(t)=Y_t(1-Y_{t+k}).
```

These count starts and ends of runs at stride $k$. The following implication costs no exceptions.

```math
 P_k(t)\le Q_k(t+h+l-k).
```

Indeed, if $`P_k(t)=1`$, the OR at $t-k$ sees a one at $t$. Its output is zero, so a negative test there sees a one. The position $t+h$ is forbidden and the other position $t+h+l-k$ must be one. Its successor at $t+h+l$ is zero by (1) at $t$. This proves the implication even when $h+l-k$ is negative.

Now $`P_k(t)-Q_k(t-k)=Y_t-Y_{t-k}`$. Summing on $I$ and translating the second count shows that at most $k+h+l$ positions fail equality in the implication. Overall fewer than $N$ positions are exceptional. There is an interval of at least $`N^{12}`$ consecutive good positions after a further $4N$ margin at each end. In what follows all identities are taken there with this margin available for shifts.

## Three linear relations

Write $z$ for forward translation by one time unit. The equality of the translated starts and ends together with the difference identity gives

```math
 (z^{j+h}-1)Q_i=(z^i-1)Y,\qquad
 (z^{i+h}-1)Q_j=(z^j-1)Y.
```

The two between relations give

```math
\begin{aligned}
 Q_i(t)+Q_j(t)&=Y_t-Y_{t+i}Y_{t+j},\\[0pt]
 P_i(t)+P_j(t)&=Y_t-Y_{t-i}Y_{t-j}.
\end{aligned}
```

Shift the second equation forward by $i+j$, use $`P_k=z^{h+l-k}Q_k`$ and cancel the common product. This yields

```math
 (z^{i+j}-1)Y=(z^{2j+h}-1)Q_i+(z^{2i+h}-1)Q_j .
```

Multiply through by the product of the first two left coefficients and eliminate $`Q_i,Q_j`$. Reducing modulo two gives $`C(z)Y=0`$ where

```math
\begin{aligned}
 C(z)={}&(z^{i+j}+1)(z^{j+h}+1)(z^{i+h}+1)\\[0pt]
 &+(z^{2j+h}+1)(z^i+1)(z^{i+h}+1)\\[0pt]
 &+(z^{2i+h}+1)(z^j+1)(z^{j+h}+1).
\end{aligned}
```

All three products are monic of the same degree $`2(i+j+h)\lt N`$. Hence their sum is monic. This argument also covers coincidences between lower powers.

## From a recurrence to a cycle

Keep a window of $2N$ consecutive bits of $Y$ starting at the current word time. Its forward shift is linear by the recurrence, applying it to the final segment of the window. The earlier margin more than covers all shifts used in making the recurrence. Shrink the interval at the end by another $4N$ to use the update freely. Each coordinate of the word is a constant, a bit in the window, or an OR of two such bits by the depth identities and the equation for $A$. Include pair products of window bits in the vector. This expanded vector of length at most $`4N^2`$ still advances linearly and the word now decodes affinely. The [linear tests](phase.md) with $P=1$ rule out the resulting interval since $`N^{12}-4N\gt 1+4N^2+\binom{4N^2}2`$.

[Interlace.lean](Interlace.lean) checks the bit identities for separation, both counts, the translated implication and cancellation of the product. The interval accounting, polynomial elimination and linear tests are paper arguments.
