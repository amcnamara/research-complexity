# Choosing the intervals after partial information

The [interval price (4)](boundary.md) survives two relaxations. Work on arbitrary large subsets of orders and allow a different choice of intervals on each. Also permit setting aside arbitrarily many comparisons if their **joint signs** have little entropy. Only the latter relaxation is needed to attain the cubic scale with zero remaining formal interaction in every minimum design of the [binary control](paths.md).

## Elimination for the sign count

Draw $`U`$ uniformly from the position grid and let $`T`$ be any finite deterministic record of $`U`$. Within a value of $`T`$ one may choose a topological order, orientations, a set $`P`$ of gates with known ternary signs, and descriptions of the remaining gates $`R`$. Here and below such choices are common to all orders in that part. Knowing the record must determine the set and the signs. Charge $`H(T)`$ bits. The graph need not compute or send this information. Its cost is still $`G`$, including every gate set aside.

In the homogeneous graph let $`D_P`$ be the diagonal matrix with ones for the strictly positive signs on $`P`$ and zeros elsewhere. On this part, the equation $`h_P=D_P(L_P w+N_{PP}h_P+N_{PR}h_R)`$ gives

```math
 \begin{aligned}
 B&=(I-D_PN_{PP})^{-1}D_P,\\[0pt]
 s_R&=L' w+N'h_R,\qquad h_R=[s_R]_+,\\[0pt]
 L'&=L_R+N_{RP}B L_P,\qquad
 N'=N_{RR}+N_{RP}B N_{PR}.
 \end{aligned}                                                          \qquad (25)
```

The inverse is a finite geometric series since the matrix after the minus sign is strictly lower triangular. Each extra term in $`N'`$ follows a strictly increasing sequence of indices, so $`N'`$ is strictly lower triangular in the induced order. The substitution uses actual hinge values at zeros. It is valid for **forward replay at the centers**. A tied gate could still affect a directional derivative. Keep the original graph for all face and adjoint arguments.

## A bound on every subset

Use generic centers as in [the grid test](boundary.md#the-orders-and-the-observations). On a nonempty part $`F`$ of the record, restrict the order pairs to $`F\times F`$, permitting any compatible continuations there. Use the original whole-gate matrices. Each gate in $`P`$ vanishes on every such pair by equality of the signs. Partition the remaining gates into consecutive intervals in their induced order and select any subfamily spanning the restricted off-column sums of this partition. Its label set is $`E_F`$. Write $`C_F`$ for the cost from (2) of the omitted intervals, using all external indices in (1) on the original graph. One can always use $`C_F\le2kG`$ for omitted lengths at most $`k`$.

For the selected gates use (25) and any further subdivisions. As in (3)–(4) let $`r_F`$ be the affine dimension of the joint incoming values over $`F`$, allowing arbitrary local triangular subtractions. Count $`m_F`$ local forms. Put $`\phi(r,m)=r\log_2(2\mathrm e m/r)`$ for $`0\lt r\le m`$ and $`\phi(0,m)=0`$. Then

```math
 \log_2 |F|\le a\log_2(1+4C_F/a)+\phi(r_F,m_F).                          \qquad (26)
```

Indeed each fixed sign word on $`E_F`$ leaves at most $`(1+4C_F/a)^a`$ orders by the projection argument of (2), which only uses pairs within that word. The arrangement count in (4) bounds the number of such words by $`2^{\phi(r_F,m_F)}`$. This proof applies also to a single specified subset without a record. The basis only has to span on that subset.

With bars denoting averages weighted by the probability of the part, we obtain

```math
 a\log_2(q+1)\le H(T)+a\log_2(1+4\bar C/a)+\phi(\bar r,\bar m).          \qquad (27)
```

Use $`H(U\mid T)=\mathbb E\log_2|F|`$ and concavity. For the last term, average $`\log_2(2\mathrm e m_F/r_F)`$ with probabilities proportional to $`\Pr(F)r_F`$ and use Jensen's inequality. Parts with zero dimension can only increase the resulting bound through their contribution to $`\bar m`$.

At balanced $`t,p,q`$ and $`G=O(D\log D)`$ let $`k`$ be polylogarithmic, and let the selected subdivisions have length at most $`\ell`$. On **every** subset of size at least $`(q+1)^{\epsilon a}`$ for fixed $`\epsilon\gt0`$, equation (26) requires $`r_F=\Omega_\epsilon(D\log n/\ell)`$. Equation (27) requires

```math
 \bar r=\Omega_\epsilon(D\log n/\ell)
 \qquad\text{if}\qquad H(T)\le(1-\epsilon)a\log_2(q+1).                  \qquad (28)
```

Indeed the omitted cost term is $`O(a\log\log n)`$ and $`\bar m\le G2^\ell`$. If $`\bar r\ell=o(D\log n)`$ on a subsequence, then $`\bar r=o(G)`$ and $`\bar r\log_2(2\mathrm e G/\bar r)=o(G)`$, contradicting (27). The proof for one subset is identical. When $`\ell=o(\log n)`$ the varying raw prices contribute only $`a+tq=O(D)`$ to $`r_F`$, even with $`L'`$ in (25).

For example, on a fixed topological order, specifying a partition with at most $`b=o(G)`$ intervals and marking any of them as selected costs at most $`\log_2\sum_{j\le b}\binom Gj+ b=o(G)`$ bits. Encode right endpoints and the selection bits, and use $`\sum_{j\le b}\binom Gj\le(\mathrm e G/b)^b`$ for $`1\le b\le G`$ by weighting by $`(b/G)^j`$. Thus one may even choose such a partition and basis **as a function of the order point**. Apply (28) on the classes having identical descriptions, provided the spanning condition holds for every pair in each class. A choice of continuations separately for each single pair would lack that guarantee.

## An averaged cubic test without the generic perturbation

For **complete** records at equal weights, take $`T`$ to include the right histograms of [equation (20)](equal.md). It may contain arbitrary additional information. On each part set aside the gates $`P`$ of known ternary signs, and use all remaining labels in (25), in blocks of length at most $`\ell`$. Let $`\mu_F`$ be the rank of $`N'`$ after subtracting any matrix supported strictly below the diagonal within these blocks. The rank may be different on every part. Then

```math
 H(T)=O(a),\qquad \bar\mu=O(a/\log q)
 \quad\Longrightarrow\quad
 G=\Omega(aq/2^\ell).                                                    \qquad (29)
```

Here $`t,p,q`$ are balanced. The complete original record determines $`U`$ by the winning face, and $`T`$ supplies the omitted signs. Thus on every part we have $`\log_2 |F|\le\phi(r_F,m_F)`$ with $`r_F\le a+\mu_F`$, because the raw prices vary in at most $`a`$ dimensions there. No off-column or continuation claim at equal weights is needed. Average as in (27). Since $`G\ge a\log_3(q+1)`$, the function $`\phi(r,G2^\ell)`$ is increasing up to $`b=a+\bar\mu`$ for large sizes. Therefore

```math
 G \ge \frac{b}{2\mathrm e\,2^\ell}
         2^{(a\log_2(q+1)-H(T))/b}.
```

This gives (29). The same bound holds with $`b`$ any upper bound on $`\bar r`$ in $`[a,G]`$. The number of gates supplied by $`T`$ can be much larger than $`a`$. Their signs must be included in its information cost.

### Test on every minimum design

Use the [path family](paths.md) with $`p=t=q`$, equal weights $`3/2`$ and the fixed linear price map. Every grid point is recovered by the winning face. A given data vertex belongs to the winner at an option in the opposite bank exactly when its threshold bit is one. The full-record proof therefore applies to this different hull as well. Given the histograms, (9) is a linear image of raw prices with at most $`a`$ varying coordinates.

Normalize any minimum design in any topological order as in [the redesign argument (13)–(14)](redesign.md). Supply all exceptional signs and all regular spacers along with the histograms. This costs $`O(a)`$ bits, since there are $`O(a)`$ exceptions and every regular spacer is strictly negative. Each remaining gate is a regular comparison on data or a complement. Its only possible earlier updates are subtractions from regular spacers at a data vertex. Indeed an adjacent earlier path deletion occurred while that path and bank were still in the regular phase. No option adjacent to such a remaining vertex was removed other than by merging into an option, which only updates the survivor. Regular complements have no earlier updates. Hence $`N_{RR}=0`$ and the only possible nonzero columns of $`N_{RP}`$ are indexed by regular spacers. The corresponding rows of $`B`$ vanish by the zero bit, so $`N'=0`$ in (25).

Consequently **every** minimum design admits $`\ell=1`$ and $`\bar\mu=0`$ after this conditioning. Its cost $`\Theta(aq)`$ attains (29) up to constants. The same designs still have [near-full interval entropy (12)](redesign.md) on the original generic table. There is no conflict. Many different comparisons of the remaining raw coordinates can distinguish all positions at cubic cost. Equation (28) places a stronger dimensional requirement at counting cost. Neither proof supplies the cheap description in (29) for a general signed graph on the correlation hull.
