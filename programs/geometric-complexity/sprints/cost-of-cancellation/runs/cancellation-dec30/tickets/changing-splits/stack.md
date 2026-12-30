# Fresh copies can force the same inequalities to pay twice

**COVER · structural countertest.** Use the actual common additions in [Absorption](../outside-switches/absorption.md) at `7a9cbc9d6caf8092e0927421b75843deb5023e85`. We show a conflict **on the resulting body**, independent of the choice or number of nonnegative factors. On all balanced splits of one size, even the equality on an individual pair from (6) of that note can miss by a constant fraction. This disproves a particular simultaneous construction. We do not infer an unrestricted inequality lower bound from its failure.

## 1. A common-row test

Write $`S_0,S_i=S_0+\Delta_i e_i,S_j=S_0+\Delta_j e_j`$ for three actual sums and $`V=S_0+\Delta_i e_i+\Delta_j e_j`$ for their coordinate corner, with positive increments on two singles. Suppose a price $w$ has $`w_i=w_j=1`$ and

```math
                          w\cdot V-h_R(w)\ge G\gt0.                    \qquad (1)
```

Take any one exact nonnegative table of all prices against distinct sums. At this row let $`P_x`$ be the nonnegative payment vector at $`S_x`$, the entrywise product of the row factor with its column. All of the following is compulsory, even for entirely new factors. The decreases $`A_i=(P_0-P_i)_+`$ and $`A_j=(P_0-P_j)_+`$, taken entrywise, satisfy

```math
       \sum_l \min(A_{i,l},A_{j,l})\ge G,\qquad
       \|P_i-P_j\|_1\le\Delta_i+\Delta_j-2G.                            \qquad (2)
```

Indeed each decrease has mass at least its net change $`\Delta_i`$ or $`\Delta_j`$. Their maximum is bounded by $`P_0`$, of mass at most $`\Delta_i+\Delta_j-G`$. This proves the first assertion. Adding the two endpoint slacks proves the second. The requirement of one base column across both changes is essential to the overlap assertion. If the two endpoints are separated for a common split excluding both labels and their totals on its outside coordinates agree, the required coordinate payment would be $`\Delta_i+\Delta_j`$. No mixtures are needed for this contradiction.

## 2. The stacked addition

Start with $`Q_0=\{0\}`$ and $`R_0=C_n`$, the full hull of singles and distinct pair products. This is a finite control with a supplied simplex budget $`2^n`$. We make no polynomial initial cost claim. Use a family $`\mathcal B`$ of $T$ outside sets of the same size $`s\ge3`$. Let $`J_B`$ be all coordinates on $B$, $`U_B`$ the rest. Choose different special labels $`h,k`$. Put $`K=2^{s-1}`$, $C=2K$, $M=2$. Let $`d_B`$ be a binary linear code on the singles in $B$, with weight one on $h$ when present and $K$ on $k$ when present, except for a specified change in Section 5. Write $`K_B`$ for the weight on $k$ if present.

Use one copy per split of the following construction with the original projection $`Y_B=\pi_{J_B}R_0=C_s`$.

```math
 L_B=M(2C+d_B(y_B^+)-d_B(y_B^-)),\quad y_B^\pm\in Y_B,\qquad
 H_B=\{(y_B^++y_B^-,u_B):\|u_B\|_\infty\le L_B\}.                      \qquad (3)
```

The two blocks in the output use the original $`J_B,U_B`$ positions. Take $`Q=\sum_B H_B`$ and $`R=C_n+Q`$. With separate simplex lifts the added cost per side is at most $`T(2^{s+1}+2q)`$, $`q=D-s(s+1)/2`$, $`D=n(n+1)/2`$. Individually every addition meets the earlier size and scale hypotheses. The test does not delete any other copy, even on coordinates where it is inactive.

Use primary price $`e_h`$. Let $`\mathcal P`$ consist of those $B$ containing both $`h,k`$. Specify a reference pair of words per copy as follows.

* If $`h\in B`$, set $h=1$ in both words. Every other bit is one in the plus word and zero in the minus word, except that $k$ when present is initially zero in both.
* If $`h\notin B`$, use all ones and all zeros respectively, the maximum radius choice, and set $`(u_B)_h=L_B`$.

Let $`L_B^0`$ denote the reference radius. Mark exactly $`\ell`$ members of $`\mathcal P`$ and change $k$ in their plus word to one. This raises the radius by $`M K_B`$ in each marked member and still maximizes $`e_h`$. Always set $`(u_B)_k=-L_B^0`$ when $`k\notin B`$. With the zero target word the two single totals, unchanged by the choice of marks, are

```math
   S_h^*=2|\{B:h\in B\}|+\sum_{h\notin B}L_B^0,\qquad
   S_k^*=|\{B:k\in B,\ h\notin B\}|+\ell-\sum_{k\notin B} L_B^0 .       \qquad (4)
```

All these sums are separated for **every tested split containing $h$**. The primary leaves every other bit tied. The zero outside code is strictly below the entire winning code interval, and the chosen negative points are genuine optimizers.

## 3. Holding all the pair totals fixed

Write $`t_a=|\{B:a\in B\}|`$ for each $`a\ne h,k`$. In the base sum $`S_0`$ set every such single to $`t_a`$ by setting its box contributions to zero. To make $`S_i`$, use any other allowed marking and set all the available box coordinates for $i$ to their upper endpoints, leaving the other singles unchanged. Thus

```math
             \Delta_i=\sum_{i\notin B}L_B^0+
                         M\sum_{B\ \mathrm{marked},\, i\notin B}K_B.    \qquad (5)
```

Make $`S_j`$ separately in the same way. There is just one $`S_0`$.

Only pair totals involving $k$ could change with the marking. The $hk$ contribution from the marked copies is always $`\ell`$. For a pair $ka$ with $`a\ne h,k`$, the variable contribution is the number of marked members containing $a$. If this number varies, cancel it in available box coordinates for $ka$. Those coordinates are independent of the single choices. In the two-copy cases $`\ell=1`$ and at least one box is available whenever adjustment is needed. In the full family below at least $`\ell`$ copies omit $a$, and every radius exceeds one. Thus the cancellation is feasible simultaneously for every such pair. If the number is constant just leave it. This proves the three sums differ **only** as in Section 1. No factorization has been assigned yet.

## 4. A supporting inequality for the full family

First use $`K_B=K`$ whenever $`k\in B`$. Write $`m_{ij}=|\{B\in\mathcal P:i,j\notin B\}|`$. Suppose at least $`\ell`$ members of $`\mathcal P`$ omit $i$ and at least $`\ell`$ omit $j$. In (5) choose all marks to omit the corresponding label, so both gains above the reference radii are $`MK\ell`$.

Consider **any** $`X\in R`$, with any decomposition. Let $`d=1+S_h^*-X_h\ge0`$ be the deficit at $h$. It includes the target deficit, $`d_B'=2-(y_B^+)_h-(y_B^-)_h`$ when $`h\in B`$, and $`d_B'=L_B^0-(u_B)_h`$ otherwise. Thus $`d_B'\ge0`$ and $`\sum_B d_B'\le d`$. For $`B\in\mathcal P`$ put $`a_B=(y_B^+)_k\in[0,1]`$ and set $`a_B=0`$ in the other copies. Fractional points are allowed throughout. From (3) and the reference choices,

```math
             L_B\le L_B^0+M d_B'+MK a_B .                               \qquad (6)
```

In a copy containing $h$, the only possible increases are dropping the minus bit at $h$ and raising the plus bit at $k$. Without $h$ the reference radius is already maximal. For $`k\in B`$ and $`h\notin B`$, any decrease of the plus bit at $k$ from one is bounded by $`d_B'/(MK)`$, since the radius loses at least that bit decrease times $MK$. For $`k\notin B`$ the $k$ output is at least $`-L_B^0-Md_B'`$ by (6). Adding these disjoint cases and using nonnegativity of the target bit gives

```math
                   \sum_B a_B\le X_k-S_k^*+\ell+Md .                    \qquad (7)
```

For $`u=i,j`$ write $`E_u=t_u+\sum_{u\notin B}L_B^0`$. The target contributes at most one. A copy containing $u$ can increase its output by at most one over its reference single value one. Hence

```math
           X_u\le E_u+1+t_u+Md+MK\sum_{u\notin B}a_B .
```

In the sum of the last terms the total weight of $`a_B`$ is at most $`\sum_B a_B+m_{ij}`$ since only copies omitting both can count twice. Therefore, with $`P=2M+M^2K`$, the price

```math
             w=e_i+e_j-MK e_k+P e_h
```

satisfies (1) with

```math
             G= MK(\ell-m_{ij})-(2+t_i+t_j)-P.                         \qquad (8)
```

Indeed the linear combination cancels $`X_k`$ and the deficit $d$, and the missing unit of $h$ at the corner costs $P$. All other price entries are zero in this particular test. The common table must still represent all rows.

## 5. Two swapped labels and the full family

**Two copies, equal leading weights.** Take sets with common $s-1$ labels including $`h,k`$, differing on $`i,j`$, with $`\ell=1`$. Both contain $k$, so (7) holds without the term $Md$ by direct nonnegativity of every other $k$ contribution. Use $P=2M$ in the test. Then $G=2K-8$. For $`s\ge4`$ the two changes have strictly positive mandatory overlap, although each changes a coordinate counted in the other split's outside total. This excludes independent payment slots. It does not alone exclude (3) of [Components](components.md) tested separately on those two splits. Testing a third split containing $h$ and omitting both labels on this same body gives the individual-pair contradiction.

**Two copies, unequal leading weights.** Keep the same two sets but now take $i$ outside the first set and inside the second, and choose $j$ free in both. In the first code assign $k$ weight $`K/2`$, interchanging its place with another bit other than $h$. Keep $K$ in the second code. For $`S_i`$ mark the first copy, for $`S_j`$ the second. The two radius gains are $`MK/2`$ and $MK$. In the upper bound for $`X_i+X_j`$ the first copy can count twice with coefficient $`MK/2`$, the second once with coefficient $MK$. The combined contribution is at most $`MK X_k`$ because both contain $k$. Thus the same price with $P=2M$ gives

```math
                 G=MK/2-(2+t_i+t_j)-2M=K-7 .
```

For $`s\ge4`$ this already contradicts the individual-pair equality on the **first** split of the two, even with arbitrary factor redesign. The second set can differ by a label other than $j$ since at least one further label is available.

**All fixed-size sets.** Take all $s$-subsets with $`s=\lfloor n/2\rfloor`$. Use the equal weights from Section 4. Now

```math
      T=\binom ns,\quad t_i=t_j=\binom{n-1}{s-1},\quad
      \ell=\binom{n-3}{s-2},\quad m_{ij}=\binom{n-4}{s-2}.
```

The choices in Sections 3–4 exist. The ratio $`(\ell-m_{ij})/T`$ tends to $`1/16`$ by counting sets containing $`h,k,j`$ but omitting $i$. With $M=2$ this gives $`G/(KT)\to1/8`$. Every radius is at most $12K$, so $`\Delta_i+\Delta_j\le24KT`$. In particular the relative loss in the individual-pair formula in (2) is bounded below by a positive absolute constant for large $n$. Both changed coordinates are free in some installed split containing $h$, and all pair totals agree there. This is a constraint on **every** exact factorization of this stack, even on one with far more inequalities. It is not an asymptotic cost lower bound on freely redesigned identities.

## 6. Comparison and verification

The independent-slot objection in [Components, Section 6](components.md) at `9ad12e88382b12e530f2f103ed7931586eb3ae2a` concerns where a particular assignment puts its changes. Here mixed use of the same inequalities is explicitly allowed in (2). The first inequality **requires** a quantitative common amount. The second contradicts the old exact payment in the cases specified in Section 5 even if no particular slots are prescribed. This does not rule out a new common addition, different tags or a different scaling rule chosen jointly. Nor does the cost of these fresh copies have order $`O(b+D)`$ in general.

[Exact controls](stack.py) assemble the full singles and pair columns for six traded-label examples and all 3,432 balanced splits on 14 labels. They compare the corner with the exact support at the stated row by expanding the two shifted **unary** scores in (3). The test row needs only four singles. The geometry allows every row, every pair and all ties. On the 14-label instance the two single increments are both 1,312,608, the proved gap is 23,186 and the direct gap is 26,378. The replay also checks (8) numerically for 387 sizes from 14 through 400. It does not enumerate arbitrary prices.

[Stack.lean](Stack.lean) checks the mass of a decrease, the overlap and endpoint estimates, and the elimination of the two adjustable totals in (8) given the preceding inequalities. The four declarations print only `propext`, `Classical.choice` and `Quot.sound`. The geometric construction, combinatorial estimates and limit remain hand proofs.

```sh
t=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/changing-splits
python3 -B "$t/stack.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j1 --trust=0 -DwarningAsError=true "../$t/Stack.lean")
```
