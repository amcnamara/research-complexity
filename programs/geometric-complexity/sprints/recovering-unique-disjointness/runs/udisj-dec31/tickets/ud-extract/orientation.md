# Tightening measured combinations of pairs

**EXTRACT · Stronger dimension theorem.** In the exact codimension case it suffices to have $`C k^7\log(2k)`$ missing dimensions, with an absolute constant $C$. One group gives residuals at most $`1/8`$. The elementary [first proof](existence.md) allows the pair errors to take arbitrary values in a box. Here we tighten selected combinations of pairs. The relevant ranges are evaluated on only $`2^k`$ words. A common choice of bit orientations makes those ranges small enough.

[Input moment estimates](selection.md) · [Common faces and cost](existence.md) · [Rank transfer](transfer.md)

## 1. Finite form

Use the signed coordinates and notation of [Section 1 of the first proof](existence.md#1-finite-statement). Thus $`N=n+1`$, $`D=\binom N2`$, $`m=k(k+1)/2`$ and $`R=C_n+Q`$ has a lift with $b$ inequalities. For integers $`1\le r\le D`$ put

```math
 J(N,r)=\left\lceil\log_2(512 N/\sqrt r)\right\rceil .
```

Use the following finite test on $r$ and $J$.

```math
 r\ \ge\ 2^{60}\max\left\{m^2 J^2,\; k m^3 J,\;
                       (k m^2 J)^{4/3}\right\}.                    \qquad (22)
```

Either of the following hypotheses suffices.

* **Small diameter.** There is an orthonormal system of $r$ price rows $Z$ satisfying just the diameter inequality in (8), that is, $`\mathrm{diam}(ZQ)\le\sqrt{r/(64N)}/(4\sqrt m)`$, and (22) holds at $`J=J(N,r)`$.
* **Exact codimension.** The affine codimension of $Q$ is at least $r$ and (22) holds at $`J=J(2r+1,r)`$. Use $r$ independent annihilators and the [anchor reduction](existence.md#2-reducing-exact-codimension-to-a-small-ground-set). This gives the preceding case with zero diameter on at most $`2r+1`$ labels. The reduction uses only independence of these $r$ rows. They need not exhaust the annihilator.

There is a common exposed face, one translation, and a presentation of the **whole** positive face with at most

```math
                  b_\circ=b-D+3m+\binom m2\le b                       \qquad (23)
```

inequalities. Simultaneous tightening on one point per column gives a table of all nonempty rows with unit scales and residuals at most one, or at most $`1/8`$ when the measured diameter is zero. In particular $`b_\circ+1\ge 2^{k/16}`$, improved to $`2^{k/9}`$ for zero diameter by taking $`\rho=9/8`$ in (1). Use the original $D$ for (23), even after the anchor reduction. The label and cost budgets hold by (22).

## 2. First sample more labels than needed

Work on the current ground set, again denoting its size by $N$. Use the actual $`J=J(N,r)`$, which only decreases under the reduction from the exact test. Take $`M=16\sqrt r`$. The [word and band argument](selection.md#2-a-sign-word-with-many-useful-readings) through (6) and the first two inequalities of (7) uses only $`r\ge 2^{16}`$, orthonormal rows and this choice of $`M,J`$. It gives a word $`\sigma`$, a contraction $K$, columns

```math
 u_{ij}=\sigma_i\sigma_j K z_{ij},\qquad v_i=\sum_{j\ne i}u_{ij},
```

and a band of $p$ eligible labels on which $`s\lt\|v_i\|^2\le 2s`$, with $`s\ge r/(64N)`$, $`sp\ge r/(16J)`$, $`s\le M`$. The label zero and the optional anchor are already excluded. Condition (22) implies $`p\ge r/(16JM)\ge 1024m`$.

Sample $`q=1024m`$ band labels uniformly without replacement. Let $V$ contain their $`v_i`$ and $U$ their internal pair columns $`u_{jl}`$. Write $`G=V^\top V/s`$, $`C=V^\top U/s`$. Use $F$ for the sum of squares of the off-diagonal entries of $G$, and $`B_1,B_2`$ for the sums of squares of $`C_{i,jl}`$ over incident and nonincident indices respectively. The [sampling estimates](selection.md#3-select-one-set-for-both-kinds-of-error) with sample size $q$ give

```math
 \begin{aligned}
 \mathbb E F/q &\le 2^{19}mJ/\sqrt r\le 2^{-11},\\[0pt]
 \mathbb E B_1 &\le 2^{25}m^2 J/r\le 2^{-35}/(km),\\[0pt]
 \mathbb E B_2 &\le 2^{43}m^3 J^2/r^{3/2}\le 2^{-47}/(k^2m).
 \end{aligned}
```

By adding the three Markov bounds, fix **one** sample satisfying

```math
 F\le q/16,\qquad k m B_1\le 2^{-24},\qquad k^2m B_2\le 2^{-24}.    \qquad (24)
```

## 3. Extract a well-conditioned subset

On some $m$ of these labels the principal Gram matrix has least eigenvalue at least $`1/4`$. This is an application of restricted invertibility. Here are details so the constants and sample used in (24) can be checked directly. The method is related to the moving barrier in [Spielman and Srivastava, v4, Theorem 2 and Section 2](https://arxiv.org/pdf/0911.1114v4#page=2).

Cap the eigenvalues of $G$ at four to get $`U_0^\top U_0\preceq G`$. The trace loss is at most $F$. Indeed on a unit eigenvector of eigenvalue $`x\gt4`$ the off-diagonal part has norm at least $`x-2`$ since the original diagonal is at most two. Sum $`x-4\le(x-2)^2`$ over those eigenvectors. Write $`u_i`$ for the columns of $`U_0`$ in this section only and $`l_i=G_{ii}-\|u_i\|^2\ge0`$. Thus $`\sum_i l_i\le q/16`$, $`U_0 U_0^\top\preceq 4\,\mathrm{Id}`$.

After $j$ choices maintain a matrix $A$ of the chosen columns with

```math
 A^\top A\succ b_j\,\mathrm{Id},\qquad
 \mathrm{tr}\big((A^\top A-b_j\,\mathrm{Id})^{-1}\big)\le 8j,\qquad
 b_j=1/2-j/(4m).
```

Start empty. For $`j\lt m`$, put $`b'=b_{j+1}`$, $`H=A^\top A-b'\,\mathrm{Id}`$. Let $T$ be the old inverse trace minus $`\mathrm{tr}(H^{-1})`$. Subtracting reciprocals at each eigenvalue gives $`T\ge\mathrm{tr}(H^{-2})/(4m)`$. Set

```math
 a_i=u_i^\top A H^{-1} A^\top u_i,\qquad
 d_i=\|H^{-1} A^\top u_i\|^2.
```

By the norm bound on $`U_0`$ and $`A^\top A=H+b'\,\mathrm{Id}`$,

```math
 \sum_i a_i\le 4(j+b'\,\mathrm{tr}(H^{-1}))\le20m,\qquad
 \sum_i d_i\le4(\mathrm{tr}(H^{-1})+b'\,\mathrm{tr}(H^{-2}))
                  \le32m+8mT .
```

The average of $`l_i+a_i+d_i/(4+T)`$ is at most $`1/16+28/1024\lt1/4`$. Pick an index below $`1/4`$. In the augmented Gram matrix shifted by $`b'`$ the Schur complement is

```math
                   S=\|u_i\|^2-b'-a_i\ge 1/4 .
```

Positive definiteness follows, so this is a new index. The block inverse formula adds $`(1+d_i)/S\le 8+T`$ to $`\mathrm{tr}(H^{-1})`$, proving the next trace bound. At $`j=m`$ the lower bound is $`1/4`$, also for the original principal submatrix by positive semidefinite order.

Retain these labels as $I$. Restrict $`V,U,G,C`$ to those labels and their internal pairs with the **original** measurement columns. The estimates on $`B_1,B_2`$ persist by deletion. Only the Gram lower bound was obtained using the capped matrix.

## 4. Choose one orientation for all required columns

As in [the product face construction](existence.md#3-choose-the-outside-fixing-and-encode-all-products), assign the $m$ positions to $k$ primary bits and all their distinct products. For a logical word $B$ let $`X_i(B)`$ be the assigned bit at position $i$, $`\xi_i(B)=1-2X_i(B)`$. Keep the outside signs at $`\sigma`$. At each retained label use the physical sign $`\sigma_i\theta_i\xi_i(B)`$ with an orientation $`\theta_i\in\{-1,1\}`$ still to be chosen. For $`i\in I`$ define

```math
 T_i(B)=\sum_{j\lt l\text{ in } I}
      C_{i,jl}\theta_j\theta_l\,\xi_j(B)\xi_l(B).
```

There is one orientation with

```math
 \sum_i\max_B |T_i(B)|^2 \le 8k B_1+64 k^2 B_2 \le 72\cdot2^{-24}/m.  \qquad (25)
```

To prove this take independent fair orientations. For fixed $i,B$ the incident sum in absolute value is a linear sign sum in the other labels, after removing the common factor $`\theta_i\xi_i(B)`$. The other sum is a quadratic sign sum. For coefficient vector $a$ the respective $`L^{2k}`$ norms are at most $`\sqrt{2k}\|a\|_2`$ and $`4k\|a\|_2`$. These also follow from [O'Donnell, Analysis of Boolean Functions, Theorem 9.21, v1, p. 262](https://arxiv.org/pdf/2105.10386v1#page=262).

For a direct proof expand the linear moment. Surviving monomials have all multiplicities even, so summing over pairings bounds the moment by $`(2k-1)!!\|a\|_2^{2k}`$. For the quadratic sum retain crossing edges of an independent fair bipartition. Twice their average recovers the sum. At fixed partition condition on the first side and apply the linear bound to the other side. The $`L^{2k}`$ norm of the Euclidean length of the resulting coefficient vector is at most the Euclidean length of its coordinate $`L^{2k}`$ norms by the triangle inequality in $`L^k`$ on the squares. Apply the linear bound again, then average with factor two. This proves the stated constants.

For either part separately the expected square of its maximum absolute value over $B$ is at most twice the squared moment norm bound, by summing the $`2k`$-th moments over $`2^k`$ choices and taking the $`k`$-th root. The squared sum costs a further factor two. Sum over $i$ and use (24) to obtain (25). This step precedes the choice of face and the new inequalities. There is no per-price or per-column choice of signs.

## 5. Pay for the measurements and tighten

Use the selected orientation in [the same product penalties and generic exposure](existence.md#3-choose-the-outside-fixing-and-encode-all-products), replacing the base sign of each retained label by $`\sigma_i\theta_i`$ in the flip readings. The face $F_0$ has exactly the words above and the exposed negative face $H_0$ has all its differences in the direction space of $`F_0`$. Row scores, supports and unit scales are unchanged in the logical bits. The negative face retains the diameter bound. The symbol $G$ again denotes the restricted Gram matrix.

On the ambient signed edges put $`Y_{jl}=\sigma_j\sigma_l y_{jl}`$ for internal pairs. Each row of $`CY`$ is a linear reading whose value at the chosen word is $`T_i(B)`$. Use its upper and lower extrema on the **whole positive face** as redundant inequalities. There are $`2m`$ paid rows. The [pullback dimension argument](existence.md#4-pay-for-the-new-rows-before-tightening) replaces at least $`D-m-\binom m2`$ old rows by equations, proving (23).

Take any common translation $`q_0\in H_0`$ and one feasible preimage for each translated word. Tighten all inequalities simultaneously. Each point of the new image has the form $`c+q'`$ with $`c\in F_0`$ and $`q'\in H_0`$. Put $`v=q'-q_0`$ and $`f=Y(v)`$. Both $`CY(c+v)`$ and $`CY(c)`$ lie in the coordinate intervals of the chosen words, the former by tightening and the latter by convexity. Hence

```math
       \|Cf\|_2\le 2\left(\sum_i\max_B |T_i(B)|^2\right)^{1/2}
                 \le 1/(64\sqrt m).                                   \qquad (26)
```

There is no box assumption on $f$.

## 6. Recover the bit readings

Let $d$ be the vector of changes of the $m$ oriented bit readings on $v$, with constants omitted. Let $L$ be the unsigned incidence matrix of internal pairs, with one row per pair and one column per label. Each column of $`V-UL`$ sums just the edges from its label to the outside. Writing $`\Theta`$ for the diagonal orientation matrix, we have

```math
               e=KZv=-2(V-UL)\Theta d+Uf .
```

Indeed each outside-to-inside signed edge, after the original sign factors are removed, changes by $`-2\theta_i d_i`$. Outside edges do not change. Internal edges are accounted for by $f$. These identities hold throughout the face direction space, including on $v$. This is why the internal sum was removed from $V$ before introducing the new signs.

Multiply by $`V^\dagger=(V^\top V)^{-1} V^\top`$. We have $`V^\dagger U=G^{-1}C`$, $`\|V^\dagger\|\le 2/\sqrt s`$ and $`\|G^{-1}\|\le4`$. Since $`\|L\|\le\sqrt{2m}`$ by summing squared pair sums,

```math
 \|G^{-1}CL\|\le4\sqrt{B_1+B_2}\sqrt{2m}\le1/512 .
```

Thus, using (26), the contraction and the diameter bound,

```math
 2(1-1/512)\|d\|_2
 \le 2\|e\|_2/\sqrt s+4\|Cf\|_2
 \le (1/2+1/16)/\sqrt m .                                          \qquad (27)
```

In the zero-diameter case the $`1/2`$ term drops. Every logical row has coefficient norm at most $`2\sqrt m`$ on the stored bit readings. Consequently its shift on $v$ is at most one in general and at most $`1/8`$ at zero diameter. This holds simultaneously for every point of the tightened image and every row. Singleton-intersection columns remain, giving the lower bound zero. Apply [the transfer](transfer.md#1-the-grouped-implication).

## 7. Asymptotic consequence and reach

For the exact alternative one can choose an integer $`r=O(k^7\log(2k))`$ satisfying (22) at $`J(2r+1,r)`$. Indeed for $`r=\lceil C k^7\log_2(2k)\rceil`$ the logarithmic factor is $`O(\log(2C)\log(2k))`$. The three terms before the fixed constant in (22) are bounded, for fixed $C$, by orders $`k^4\log^2(2k)`$, $`k^7\log(2k)`$ and $`k^{20/3}\log^{4/3}(2k)`$. The first and third are smaller asymptotically, and the dependence on $C$ is at most quadratic in its logarithm.

Take $`k=\lfloor9\log_2(b+1)\rfloor+1`$. If an exact codimension anywhere on a common correlation face image reached this $r$, its own ambient dimension would suffice for the construction and (1) would contradict the original positive budget. In particular polynomial $b$ requires codimension $`O((\log n)^7\log\log n)`$ on every such copy. For the sprint bound at zero diameter one may use $`k=\lceil(27/2)\log_2 D\rceil`$. The stated $`\lceil24\log_2 D\rceil`$ also works under the small diameter test.

The [edge-list argument](edges.md#2-preserve-the-missing-prices-while-avoiding-the-list) uses the dimension theorem only on its final signed blocks with zero diameter and at most $`2r+1`$ labels. Keeping (11), replace (9) by (22) with $`J(2r+1,r)`$ and use this construction on those blocks. This yields $`b+1\ge2^{k/9}`$ there too. The unchanged test on polynomial lifts can take $`r=O(k^7\log(2k))`$, with the same restriction on reuse of inequality slots. The [padding obstruction](padding.md) still applies. None of these conditions has been forced from the unrestricted combined cost.
