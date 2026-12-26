# Which part of the partner charge needs integer incidence?

LIFT · comparison against a cheaper certificate · [notation](integral.md)

The three sublists in (6) are a structural conclusion about the actual representation. Summing their required costs gives a scalar lower bound. **This much of the numerical lower bound can already be proved by one fixed score.** Thus the charge alone supplies no separation between the two orders of optimization or between fractional and actual cost.

Write $`S_n=\sup_F\inf_{Q\in\mathcal B}F(Q)`$, $`A_n=\inf_{Q\in\mathcal B}\sup_F F(Q)`$ for the [previous tests](https://github.com/amcnamara/research-complexity/blob/216680fa433d0e6f650dcff60f6a01c54c89031a/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-lift-adaptive/comparison.md#model-and-weak-duality), and $K_n$ for the true minimum over the same TV ball. The direction class is a sum of real subadditive functions of each word's mass, each vanishing at zero. Every direction must cost at most one on every weighted label. Then

```math
 \frac7{150 b_n^2}+\frac2{3b_n}+\frac5{18b_{2n}}+\frac1{225b_n}-O(1)
 \ \le\ S_n\ \le\ A_n\ \le\ K_n .
 \qquad (27)
```

The coefficient of the term of order $`1/b_n`$ here is $`2/3+5\sqrt2/18+1/225`$. Indeed (6) gives the same coefficient for actual lists since the extra light mass totals $`\epsilon+o(1)`$ and has cheapest price on a cell differing in one sign. If a subsequence has bounded rescaled surplus $`b_n(K-7/(150b_n^2))`$, it satisfies the leading equality hypothesis of (6). The old fixed upper bound still allows a larger term at this scale. We test the meaning of the charge without claiming sharpness of that term.

## Combining the tests

Use $`c_i=P_i/H`$, $`t_i=c_i h`$, $`R_i=4m b^{(i)} t_i/D`$ and $`z=\max_i 1/R_i=\Theta(n^{-1/2})`$. Recall $`b^{(1)}=b^{(2)}=b_n`$ and $`b^{(3)}=b_{2n}`$. Work at sufficiently large $n$ that $`1/N\le z\le1/64`$.

For any vector of nonnegative word masses define

```math
 A=\frac1D\sum_{x\in C}\min(u_x,h),\quad B_i=\frac{u(C_i)}D,\quad
 B=\sum_i B_i,\quad e=A-B,\quad
 L_i=\frac1D\sum_{x\in C_i}\min(u_x,t_i).
```

Here $`B_i`$ denotes a normalized light mass only within this calculation. Define

```math
 J(u)=\sum_{i=1}^3\frac{L_i+c_i B_i}{R_i},
 \qquad F(u)=\frac{e+(1-8z)J(u)}{1+2/N}.
 \qquad (28)
```

The subadditive terms are positively scaled caps and linear functions, including the full negative miss charge. Nothing depends on $Q$.

**Unit price.** On a single weighted quadratic label, (1) holds and $`0\le J\le2zB`$. If $`B\le1`$ and $`e\le1/2`$ this suffices. Otherwise for $`B\le1`$ and $`e\gt1/2`$, (3) gives $`2(1-e)\ge1-e^2\ge B-4/N`$ since $`A\le2`$. Thus $`e+J\le1+2/N`$. For $`1\le B\le1/(8z)`$ we have $`e\le1/(2B)+2/N`$ by (3) and $`A\le B+1`$, while $`J\le1/4`$.

For $`B\ge1/(8z)`$ choose $i$ maximizing $B_i$. Set $`r=B-B_i`$, $`v=(-e)_+`$. The paired comparison used in (6) yields

```math
 r\le 2v+1/B+2A/(NB)\le2v+12z,\qquad
 e+v\le6z.
```

For the second inequality use $`e\le1/(2B)+2/N`$. Clipping on the common parity of $`C,C_i`$ at $t_i$ gives $`L_i+c_i A\le R_i+r`$, because each clipped heavy term is at least $c_i$ times its clip at $h$. Since $`B_i-A\le v`$, the contribution of this cell to $J$ is at most $`1+z(r+v)`$. The other two contribute at most $`2zr`$. Consequently

```math
 J\le 1+7zv+36z^2,\qquad
 e+(1-8z)J\le1-2z+36z^2-(1-7z)v\le1.
```

This proves the universal price without multiplying by the label weight. The small reduction by $8z$ is applied only to the additional reward.

## Whole-law error

At a law $Q$ in the ball let $`s=\epsilon-d_-`$, $`v=d_+`$ from (2). Let $x_i,y_i$ be respectively total additions and total deletions in $C_i$ relative to $P$. Thus $`\sum_i y_i\le s`$ and $`\sum_i x_i=\sum_i y_i+\epsilon-s-v`$. We have

```math
 e=\frac{L+2s+v}{D},\qquad
 L_i=\frac{P_i-y_i}{D},\qquad
 B_i=\frac{P_i+x_i-y_i}{D}.
```

The cheapest extra unit has coefficient $`\min_i c_i/(D R_i)=1/(4H b_n)`$ since $`b_{2n}\le b_n`$. The largest deletion coefficient is at most $`2z/D`$. Hence

```math
 \begin{aligned}
 J(Q)&\ge G-\frac{z(3s+v)}D,\\[0pt]
 G&=\sum_i\frac{(1+c_i)P_i}{D R_i}+\frac{\epsilon}{4H b_n}
 =\frac{2}{3b_n}+\frac5{18b_{2n}}+\frac1{225b_n}.
 \end{aligned}
 \qquad (29)
```

In deriving this, the full baseline reward $G$ loses at most $`z(s+v)/D`$ for the reduction in total additions and $`2zs/D`$ for the light deletions. The heavy margin $`(2s+v)/D`$ absorbs both losses in (28). We get $`F(Q)\ge(L/D+(1-8z)G)/(1+2/N)`$. Since $`zG=O(1)`$ and $N$ grows exponentially this proves (27).

The [ordering expansion](https://github.com/amcnamara/research-complexity/blob/fc7e769ce2aab2a6a17b744871884ecd9065b868/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-lift-mixtures/expansion.md) still multiplies both sides by $27$. The additional reward comes from separate prices for the light cells, using the actual paired estimate on a single label. It does not come from signed ordering amplification.
