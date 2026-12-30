# The best matched-flip reading on the product

**Author theorem.** In the signed graph [(1)–(6)](product.md) every actual backward slot over the whole two-bank table lies on one fixed line per slot, without additive subtractions. Let $`l=\min(t,q)`$ and $`e=m^2`$. Optimize the [parent test (12)–(15)](https://github.com/amcnamara/research-complexity/blob/c4af289580a0276041083cf577ecb2ca30b82225/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/two-changing-banks/destinations.md) over all reference bank pairs, positive subboxes, matchings of size $l$, incident continuations, determinant assignments and individual prediction reversals. The best advantage $`1/2-\epsilon`$ is

```math
 \begin{aligned}
 \Gamma_l&=\frac{1}{l}\max_{k=0,\ldots,l}
                            \{F(k)+F(l-k)\},\\[0pt]
 F(k)&=2^{-k}\max_{0\le r\le k}
        \binom{k}{r}\frac{r^2+(k-r)^2}{k}\quad(k\ge1),\qquad F(0)=0,\\[0pt]
 \Gamma_l&=\frac{1+o(1)}{\sqrt{\pi l}}\qquad (l\to\infty).                 \qquad (7)
 \end{aligned}
```

Here $r$ is integral. In contrast, a vertex-only choice of auxiliary continuations restores **every** reading with the same calibrations. This gap persists although the allocation of all $de$ entries, both banks and both penalty terms is exact.

## Slots and mixed changes

Write a maximum as its second input plus the positive part of its gap. Number physical maxima in topological order. Let $`L_0,N`$ give the normalized gap vector $`L_0 w_{\rm raw}+N h`$ in terms of raw prices and earlier hinges $h$. Let $c$ be the output coefficients on the hinges. For an incident resolution $`\sigma`$ the adjoints are $`\delta=\sigma\odot(c+N^\top\delta)`$. Form $Q$ with columns the adjoint changes from $`i0`$ to $ij$. The two backward slots at a label are its rows of $`N^\top Q-Q`$ and $Q$. Equivalently they are changes in incoming adjoint times the unselected and selected indicators, with the product taken separately at each endpoint before differencing.

Take one reference $`o=(A_0,C_0)`$ and the true forward derivatives in $X$ along (2). For a strict label $g$, let $`u_g^\top`$ be the derivative of the positive part of the gap if positive and of its negative if negative. Let $`v_g`$ be the corresponding first or second backward slot over all destinations at a variable setting $`(A,C)`$. Omit labels tied at the reference. With $`\Delta`$ denoting the anchored difference at $`(A,C),(A,C_0),(A_0,C),(A_0,C_0)`$ in signs $`+,-,-,+`$, we have

```math
 -\sum_g(\Delta v_g)u_g^\top
        =\big[X\mapsto(A-A_0)X(C-C_0)^\top\big].                            \qquad (8)
```

Indeed the hinge slopes minus gap slopes give the second forward slot. On adding the two products the terms containing $N$ cancel and the result before negation and differencing is $`-Q^\top L_0`$ applied to the reference price derivative. This evaluates the true endpoint differences by (3) of [the construction](product.md). This is the same signed identity as in the parent.

Call a calibration at $`p=ij,h=ab`$ the $p$ entry of $`\Delta v_g`$ when only $`A_{ia}`$ and $`C_{jb}`$ are flipped. A possible assignment uses only nonzero calibrations and an invertible set of forward rows at each destination. We first account for **all** physical labels.

* In a local flagged block of option $r$, every backward slot across destinations is proportional to $`e_r-\mathbf1`$, where $`e_r`$ is the address unit. The contribution via $W$ is zero near every test. The scalar depends only on the two rows of $r$. At $`p=r`$ the coordinate vanishes, and for $`p\ne r`$ one of the changed rows is absent. Thus **every** own calibration vanishes, including at a lower gate of the local maximum tree. This argument uses the incident winning paths in [the construction](product.md#actual-continuations).
* No-flag terms have zero input slopes and use the indicator vector of one selector row. Readout tree slots are constant across settings, since each endpoint reaches a fixed leaf. All readout comparisons tie at the tests. The clamp slots are constant since their choices are fixed. Every internal backward slot of the common computation is proportional to $`\mathbf1`$, since every flagged option uses the same scalar once and no unflagged option uses it. Marker-only signals have zero input slopes, and helpers feeding just the margin have zero incoming adjoint.
* In the second bank of (5), the hinge $`[y_{ab}+c_{bj}]_+`$ has selection bit $`\mathbf1_{\{j\le T_b\}}`$. Its backward slots depend only on $C$. They have zero mixed changes. The subtracted offset hinges in both banks have zero input slope. The actual incoming signal to the first bank at position $ab$ on any flagged option is $`T_b`$.

Consequently only $`g=(a,b,k)`$ with hinge $`[x_{ab}+b_{ak}]_+`$ can be assigned. In the following formulas $`R_a=\sum_i A_{ia}`$, $`T_b=\sum_j C_{jb}`$ and $`\theta=\mathbf1_{\{R_a\ge k\}}`$. Use a superscript $`0`$ at the reference. For a unit vector $`e_{ab}`$ of the input space,

```math
       u_g=(2\theta^0-1)e_{ab},\qquad
       v_g=\begin{cases}
         (1-\theta)T_b\mathbf1 & \theta^0=1,\\[0pt]
         \theta T_b\mathbf1 & \theta^0=0 .
       \end{cases}                                                         \qquad (9)
```

For each $`p=ij`$ and $ab$, precisely **one** label in (9) can contribute. It uses $`k=R_a^0+1`$ if $`A^0_{ia}=0`$ and $`k=R_a^0`$ if $`A^0_{ia}=1`$. Its calibration is $`\tau_p=1-2C^0_{jb}`$, since the multiplier of $`T_b`$ changes from zero to one. Other input positions have zero mixed change for this flip. The assignments are therefore forced, simultaneously for all destinations. The signed forward rows give exactly the required unit signs in (8).

## Optimum over all readings

At each $ab$ the matching splits into at most two groups by the left bit. Each nonempty group $I$ uses one physical gate. Flip a subset $`S\subseteq I`$ of assigned pairs together. At the gate all left counts move in the same direction, so the multiplier in (9) changes exactly when $S$ is nonempty. The right count changes by the signed sum of selected flips. Thus the mixed response on every coordinate is

```math
                   \sum_{p\in S}\tau_p .                                  \qquad (10)
```

In particular the parent reading at $p$ predicts inclusion when $`\tau_p\sum_{r\in S}\tau_r\gt0`$, because the sum is integral. For uniform $S$ the prediction is monotone in inclusion of $p$. Its success advantage is half the probability that the other signed bits sum to zero. Reversing a prediction cannot improve it. Writing $`k=|I|`$ and $u$ for the number of signs opposite to $`\tau_p`$ in $I$, complementing those $u$ random bits makes this probability $`2^{1-k}\binom{k-1}{u}`$.

If $r$ group members have positive sign, summing the individual advantages gives

```math
         2^{-k}\left(r\binom{k-1}{k-r}+(k-r)\binom{k-1}{r}\right)
           =2^{-k}\binom{k}{r}\frac{r^2+(k-r)^2}{k}.                        \qquad (11)
```

Take out-of-range binomial coefficients as zero. The maximum in (7) follows as an upper bound, since there are $el$ readings in all. It is attained. Choose any matching, repeat the desired left split in every column of $`A_0`$, and repeat the desired right signs within each group in every column of $`C_0`$. No two matched destinations use the same right row. This realizes both maximizing group compositions at all $ab$ simultaneously.

For the asymptotic, each individual advantage is at most $`2^{-k}\binom{k-1}{\lfloor(k-1)/2\rfloor}`$. Balanced signs achieve the same estimate to relative error $`o(1)`$ as $k$ grows, by the ratio of neighboring central coefficients. Stirling's formula gives $`F(k)\sim\sqrt{k/(2\pi)}`$. The maximum of $`\sqrt k+\sqrt{l-k}`$ is at a balanced split, and a bounded group contributes $`O(1)`$ to the numerator in (7). This proves the stated limit.

## Where the hidden changes go

At each fixed reference choose an auxiliary continuation for each vertex by setting all unused rows to their reference values. The vertex determines its displayed address and the used binary rows. For a no-flag vertex use only its left row. These are genuine incident words **at the resulting prices**, possibly incompatible at other occurrences. The unflagged adjoints on the product are independent of the right rows. Hence all four calibration values per assigned coordinate agree with the actual ones at the chosen reference. On simultaneous changes the auxiliary $p$ coordinate sees only inclusion of $p$. Every normalized bit is read exactly. For the first-bank carriers at the all-zero reference, for example, $`k=1`$ gives the auxiliary row with entries $`A_{ia}C_{jb}`$. Its direction can vary widely.

Let $`\widetilde Q`$ denote the auxiliary difference matrix. Always $`L_0^\top(\widetilde Q-Q)=0`$ since every selected gradient is the same true vertex at both occurrences. Thus (7) versus perfect decoding is entirely accounted for by changes in the common raw kernel. At a gate loaded with $k$ assignments the auxiliary mixed readings contain a diagonally scaled $k$-cube in their projection. Covering its undifferenced row by $K$ affine lines modulo arbitrary separate functions requires $`k\le4(\log_2 K+1)`$ by projecting each four-line sum onto at most four independent coordinates. Only the **actual** rows are guaranteed inexpensive here.

Arbitrary signed fan-out and the different incident words permitted in [the parent's test](https://github.com/amcnamara/research-complexity/blob/c4af289580a0276041083cf577ecb2ca30b82225/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/two-changing-banks/destinations.md) are included in this calculation. Changing the graph is a different quantifier. In the direct computation (1) all actual responses are local to the destination rows. Single-flip calibrations read perfectly there. The obstruction in (7) defeats a universal inference about a supplied triangular graph. Inferring a count lower bound after redesign needs a budget-sensitive step.
