# The price of restoring separated changes along nested faces

**COVER · quantitative alternative for arbitrary factors.** Large support differences are uncharged in the real model. The estimates here are invariant under adding any body which contributes the same support on the retained coordinates at both ends of the tested sequence. In particular independent coordinate boxes of any size do not help.

## 1. A test on the original identity

Use $`C_n+Q=R`$ and an arbitrary table (1) of [Components](components.md) at `9ad12e88382b12e530f2f103ed7931586eb3ae2a`. Fix any outside set $B$ of size $`s\ge3`$ with $`f=n-s\ge2`$ free labels. Use any prescribed binary code with distinct integer values. List the $`m=\binom s2`$ outside words of weight two in decreasing code order. For $`0\le r\lt m`$, use an outside price $`a_r`$ with target score, up to a constant,

```math
           -\left(\sum_{i\in B} x_i-2\right)^2
                          -\sum_{j=1}^r x_{u_j}x_{v_j},                \qquad (1)
```

where $`u_j,v_j`$ are the two labels on in word $j$. Choose instead, if necessary, successively smaller strictly positive coefficients on the penalties in their listed order. This preserves the target winners, precisely the last $m-r$ words with all free completions. It ensures nested maximizing faces $`Q_r=F_Q(a_r)`$ by taking each new step small enough to retain only optimizers within the previous face. This uses only finiteness. The outside pair prices are all strictly negative. In particular the same outside face sequence works for any further addition supported on a simplex of positive pair axes and zero.

Split the free labels as evenly as possible into two groups. Let $z$ give price one on every free pair across the groups and minus one within them, with zero elsewhere. Let $`p=\lfloor f^2/4\rfloor`$ be the number of positive coordinates. For a free assignment with group counts $`a,b`$, the score is $`(a+b-(a-b)^2)/2`$, so its maximum $c$ is at most $`f/2`$.

For step $`1\le r\lt m`$, take $v$ maximizing $z$ on $`Q_r`$. Use the $r$-th target outside word with free bits zero, plus this same $v$, as column $`S_0`$. Turn on both ends of each positive pair $e$ in turn to get $`S_e`$. Each is separated at $`a_r`$ because the code of word $r$ is strictly above the remaining interval. They have identical outside totals. All also maximize $`a_{r-1}`$ on $R$.

Test the **actual** row $`w_r=L_r a_{r-1}+z`$ for sufficiently large positive $`L_r`$. Its maximizers refine the earlier faces, and its slack at $`S_0`$ is exactly

```math
                c+d_r,\qquad d_r=h_{Q_{r-1}}(z)-h_{Q_r}(z)\ge0 .
```

Write $`P_0,P_e`$ for the vectors of nonnegative payments at this row. Define $`A_e=(P_0-P_e)_+`$ coordinatewise and

```math
              J_r=\sum_e\|A_e\|_1-\left\|\max_e A_e\right\|_1.            \qquad (2)
```

This counts the decreases beyond the largest one in each slot. Each decrease has mass at least one by the net slack change. The maximum uses at most the base payments, so $`J_r+d_r\ge p-c`$. Summing gives

```math
              \sum_{r=1}^{m-1}J_r+h_{Q_0}(z)-h_{Q_{m-1}}(z)
                      \ge (m-1)(p-c).                                 \qquad (3)
```

For the exact rule (3) of Components, $`J_r=0`$. Indeed weighted changes are nonpositive by equality with the net drop. For distinct edges their difference has weighted sum norm two by that same rule since the single prices vanish, so their payment decreases are disjoint. Even the individual pair equalities suffice.

For balanced sizes the right side of (3) is $`\Omega(D^2)`$ at one fixed bounded residual price. The alternative is unconditional on the table size. It gives neither that many different factors nor that many inequalities. Each row keeps its own budget.

## 2. One common addition against every split

Put $`H=M\,\mathrm{conv}(\{0\}\cup\{e_c:c\ \text{a pair}\})`$ for arbitrary $`M\gt0`$. It costs at most $`\binom n2+1`$ inequalities by the simplex formulation. Add it on **both** sides, obtaining $Q+H$ and $R+H$. The positive budget increases by at most this amount and the same holds for any supplied negative budget. Use this one addition before any choice of split, order or row.

Take $z$ supported on free pairs, with any real coefficients. At step $r$ replace the zero free target assignment by any one maximizing $z$. Its score is independent of the outside word. Keep this word and the maximizing $`v\in Q_r`$ fixed. Take the simplex component zero for $`S_0`$, and $`M e_c`$ for $`S_c`$ at each positive coordinate $c$ of $z$. All these simplex components maximize every primary in (1), even with the coefficient choices for an arbitrary $Q$. The resulting columns are separated sums with common outside total.

The new base slack is $`d_r+M\max_c[z_c]_+`$, and each net decrease is $`M z_c`$. With (2) on these columns,

```math
 \sum_{r=1}^{m-1}J_r+h_{Q_0}(z)-h_{Q_{m-1}}(z)
       \ge (m-1)M\left(\sum_c[z_c]_+-\max_c[z_c]_+\right).              \qquad (4)
```

Use $`J_r=0`$ for the empty list. Again exact payment forces zero repeated mass. Thus, writing $`\pi`$ for the free-pair projection, $`q=\binom f2`$, $`\Delta`$ for the convex hull of zero and the $q$ unit vectors, and $`t=(m-1)M`$, a necessary inclusion is

```math
                 \pi Q_{m-1}+t[0,1]^q\ \subseteq\ \pi Q_0+t\Delta.       \qquad (5)
```

Indeed (4) with zero repeated mass compares the two supports in every direction. Here $Q$ excludes the displayed simplex, but can include **any further redesign by common addition**. For a preexisting body and a later addition choose the steps small enough for both. Their support drops add. Thus any restoration must supply the right side of (4) less the old drop. At the all-ones free-pair price the required total is $`(m-1)M(q-1)`$. This is $`\Omega(MD^2)`$ at balance, simultaneously required on every split.

Fixing the old pair before choosing $M$ can make its contribution negligible on all splits by finiteness. In that order every table on the padded pair must exhibit large overlap. A new addition chosen after $M$ can have unbounded height. Equation (5) alone gives no superlinear cost for it.
