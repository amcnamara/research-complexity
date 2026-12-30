# (i) A varying row deficit and one endpoint at a time

**Confirmed** for every common exact table and every fixed choice in the question. I give a second argument for [repair (2)](../changing-splits/repair.md#1-tests-and-order-of-choices) at `08de8e0e83ea4a07980b7536e2396b2e87ec15d0`. The proof uses the same random index of the **center** payment for every position. It compares each endpoint separately to that index. In particular it gives the following intermediate bound, with logarithms in nats.

```math
 \begin{aligned}
 \rho_y&=\frac{1}{1+\lambda_y},&
 L&=\frac1k\mathbb E[|y|\rho_y],&
 d&=\frac1k\sum_{j=1}^k\mathbb E d_j,\\[0pt]
 L&\le \frac{4\ln B}{k}+16d .
 \end{aligned}                                                    \qquad (1)
```

## Actual masses

Use $`C_n+Q_0=R_0`$, the specified $H$, arbitrary common addition $A$, and $`R=R_0+H+A`$. Keep the all-ones display $p$ and the two optimizer choices $`v,z`$ fixed. Use the question's pool, ordered pairs and extra label. The set $Y$ is nonempty and proper. The definition of $H$ gives $`h_H(w_Y)\le M`$. One transfer of size $M$ along a pair between a label in $Y$ and a label outside, with the sign giving positive balance inside and all singles zero, attains the bound.

On the center $`u_X^0`$, each balance in $X$ is $`-(k-2)M`$. On $`u_X^i`$ the marked balance is $M$ and the others in $X$ are $`-(k-1)M`$. Outside $X$ they are zero. All these points belong to $H$. As $`p+v\in R_0`$ and $`z\in A`$, the two slacks defining $`\lambda_y`$ are nonnegative. Write $`\nu=x\cdot y`$. From the exact table, divide the vector of payments at the center and the one at the mark selected at position $j$ by $`M(1+\lambda_y)`$. Call the results $`P(x,y)`$ and $`Q^j(x,y)`$. Their masses are

```math
 \sum_l P_l=1+\rho_y(k-2)\nu,\qquad
 \sum_l Q^j_l=1+\rho_y\big((k-1)\nu-k x_jy_j\big).                 \qquad (2)
```

Thus both are probability vectors on disjoint inputs. There $`d_j=\lVert P-Q^j\rVert_1/2`$. At a unique intersection at $j$ the endpoint mass is $`1-\rho_y`$. Each slot of each array is a product of a function of $x$ with a function of $y$. The endpoint mark varies only with $x$, and the division scales only the row. This last fact would be lost if the translated center could depend on the priced row.

## Four corners

Draw independent fair selectors $`W_j`$ choosing which side of each pair receives an independent fair bit. Give the other side zero. This realizes the stated law. Given the inputs draw a label $K$ from $P$. This is a test of the table and costs no additional slot. Write $`V_j=(x_j,y_j)`$ and $`V=(V_1,\ldots,V_k)`$. Conditional independence of the pairs given $W$ and subadditivity after conditioning further on $K$ give

```math
 \sum_j I(K;V_j\mid W)\le I(K;V\mid W)\le \ln B.                \qquad (3)
```

Fix $j$ and all other selectors. Write $`P_{ab},Q_{ab}`$ for the averages of the respective arrays over the other bits with pair $j$ set to $ab$. Use $`Q^j`$ for the endpoint. Include the formal setting $11$ even though it has zero probability in the original experiment. With the other selectors fixed, the two sides are independent, so the slot products still factor after averaging. In each slot,

```math
 Q_{10,l}Q_{01,l}=Q_{00,l}Q_{11,l}.
```

The mass of $`Q_{11}`$ is $`1-\beta`$, where $`\beta`$ averages $`\rho_y`$ with $`y_j=1`$. Put $`\Delta(U,V)=\lVert U-V\rVert_1/2`$. For vectors $`U,V`$ let $`J(U,V)`$ denote the sum of the scalar terms

```math
 \psi(a,b)=\tfrac12\left(a\ln\frac{a}{\mu}+b\ln\frac{b}{\mu}\right),
 \qquad \mu=(a+b)/2 .
```

A zero-weight term vanishes, including at a double zero. For probability vectors $J$ is the mutual information between a fair bit and an output drawn from the corresponding law. With the other selectors frozen, the average over the two choices of $`W_j`$ gives

```math
 I_j^*=\tfrac12\big(J(P_{10},P_{00})+J(P_{00},P_{01})\big).
```

The following estimate on these averaged laws is the main check.

```math
 \frac{\beta}{4}
 \le 4 I_j^* +4\big(\Delta(Q_{10},P_{10})+\Delta(P_{01},Q_{01})\big).
                                                                    \qquad (4)
```

To see this, use $`r(U)=(\sqrt{U_l})_l`$. The product identity and twice the geometric mean bounded by the sum give

```math
 \lVert r(Q_{10})-r(Q_{01})\rVert_2^2
 \ge 2-\sum_l(Q_{00,l}+Q_{11,l})=\beta .
```

Join these two root vectors through the roots of $`P_{10},P_{00},P_{01}`$ in that order. By weighted Cauchy, one quarter of the squared end-to-end distance is bounded by the sum of the four squared step lengths with weights $`2,2/3,2/3,2`$, whose reciprocals sum to four. For the two outer steps use $`(\sqrt a-\sqrt b)^2\le |a-b|`$. For the inner steps use $`(\sqrt a-\sqrt b)^2\le 3\psi(a,b)`$, proved below. This gives (4).

Now average over the other selectors. The mean of $`\beta/4`$ equals $`\mathbb E[y_j\rho_y]`$ because $`\rho_y`$ depends on the row alone and $`\Pr[y_j=1]=1/4`$. The mean of $`I_j^*`$ is $`I(K;V_j\mid W)`$. By convexity of the norm, each distance of averages is at most the mean distance at that setting. The settings $10$ and $01$ each have probability $`1/4`$, so their two mean distances sum to at most $`4\mathbb E d_j`$. Sum (4) over $j$, divide by $k$ and apply (3) to obtain (1).

Finally $`B\ge2`$. The rows with opposite prices on a single coordinate have maximizing columns attaining the two distinct extremes. Their two-by-two slack submatrix has rank two. For $`0\lt t\le16`$, $`L\le1/4`$ and $`4\ln(B+1)/t\ge1/4`$. For $`16\le t\le k`$ use (1) directly. In particular for every integer asked for,

```math
 L\le\frac{4\ln(B+1)}{t}+t d .
```

## Scalar constant and formal coverage

For $`a+b\gt0`$ write $`a=\mu u^2`$, $`b=\mu v^2`$ with $`u,v\ge0`$. Then $`u^2+v^2=2`$. On $`0\le x\le3/2`$,

```math
 x\ln x-x+1\ge(x-1)^2/3 .
```

At zero check directly. Below one the derivative of the difference is nonpositive by $`\ln x\le x-1`$. Above one it is nonnegative by $`\ln x\ge(x-1)/x`$. The difference vanishes at one. Multiply by $`6x`$ for $`x=u,v`$ and add. The lower bound on

```math
 3\big(u^2\ln(u^2)+v^2\ln(v^2)\big)-2(u-v)^2
```

simplifies to $`2uv(2-u-v)\ge0`$. This proves the inner step estimate. At $`a=b=0`$ it holds with equality. [Corners.lean](Corners.lean) proves this scalar argument, the four-step inequality, the implication from the slot products and masses to (4), and the final tuning implication given (1), the quarter bound and the width premise.

The stronger information comparison with coefficient $`\ln 2`$ on squared Hellinger distance in nats is already in [Braun and Pokutta, revision 5, Lemma 2.4](https://eccc.weizmann.ac.il/report/2013/056/revision/5/download/#page=6). The coefficient $`2/3`$ used here suffices. Their Lemma 3.5 and Theorem 4.1 supply the related product and information method. Here the center provides a single label experiment, while the deficient corner in (4) comes from a different endpoint for each $j$.

## Audit of the pinned derivation

The [parent proof, §§2–3](../changing-splits/repair.md#2-an-information-estimate-with-missing-mass) also works. Fix an active set $T$ of $t$ positions and a disjoint draw on its complement. The minimum is taken slotwise over **column factors** of the $t$ marks. It remains independent of the row. On disjoint inputs the resulting normalized vector has mass at most one. Its deficit $r$ is at most $`\sum_{j\in T}d_j`$ since the positive decreases from the center toward a particular endpoint sum to $`d_j`$. In a slot the decrease to the minimum is at most the sum of those positive decreases. No requirement that the center itself attain the minimum is needed.

Append a slot of mass $r$ at disjoint inputs. In the three disjoint corners the resulting vectors are probability laws. Only the original slots obey the product identity. For a unique hit at $j$, their total is at most $`1-\rho_y`$ by (2). Conditional on other selectors, their affinity between $10$ and $01$ is therefore at most $`\sqrt{1-\beta}`$. The appended slot adds at most $`(\bar r_{10}+\bar r_{01})/2`$, where bars denote conditional means. Squared Hellinger distance, one minus affinity, is at least $`(\beta-\bar r_{10}-\bar r_{01})/2`$. The two-step triangle inequality through $00$ and the weaker bound of half squared Hellinger for mutual information yield a conditional contribution at least $`(\beta-\bar r_{10}-\bar r_{01})/16`$.

Sum over active positions and average over all selectors and the frozen draw. The entropy budget is $`\ln(B+1)`$. Deficits contribute at most $`4t\,\mathbb E\sum_{j\in T}d_j`$ since the missing-mass sum is $`4\mathbb E[r\sum_{j\in T}(x_j+y_j)]`$. The left side after multiplying by 16 is $`4\mathbb E[\rho_y\sum_{j\in T}y_j]`$. Uniformly averaging $T$ includes each index with probability $`t/k`$. Dividing by $`4t`$ gives precisely the assigned constants.
