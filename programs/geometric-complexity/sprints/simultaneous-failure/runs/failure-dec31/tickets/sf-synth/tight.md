# Why almost all prescribed prices can still miss every tight change

**SYNTH · [slack](../../../../../../OBLIGATIONS.md) · structural lower bounds · author argument.** Suppose there is a subcubic sequence. At the **separate-lift minimum**, the opposite changes of support in [NORMALIZE, (4)–(5)](../sf-normalize/normalization.md) require a signed vector tight on the positive body. On the very same pair we can have the profitable splits of [BALANCE](../sf-balance/prices.md) with exact prices almost everywhere and all the adaptive subdivisions in [TRANSPORT, Section 1](../sf-transport/refinement.md), yet fail to obtain **any** such contribution from them. Even conic combinations, limits and signed adjustments on incident rows fail. This tests what the split guarantees alone imply. Selecting a different split using global information remains open.

## 1. Fix the sequence and both arrays

Use the [sprint notation](../../../../SPRINT.md). Write $C=C_n$ for the hull of the bits and their distinct unordered pair products, $D=n(n+1)/2$, $R=Q+C$ and $h_X$ for support. Allow arbitrary real polytopes $Q\ne\varnothing$, free equations, affine outputs, unbounded fibers and full redesign. Choose record sizes for $V(n)/n^3$ tending to zero. Set $`s=V(n)=o(D^{3/2})`$. Choose the minimum of NORMALIZE's $J(Q)$ at **total cost** $s$, with its secondary rule. The input gives $J(Q)\gt1-1/D$. Both lifts are fixed before testing prices. Their numbers $a,b$ of physical inequalities satisfy $a+b=s$.

On one finite set $W$ include all relative facet normals of $Q,R,C$, every panel row, and all prices and means defining $J$. Enforce affine hulls. Take fixed optimal multiplier arrays $`U_Q,U_R`$ for the two lifts. Write $`S^X_y=h_X-Wy`$ on $W$. By [MATRIX](../sf-matrix/proof.md), every such slack with $y\in X$ is a nonnegative combination of the respective columns. One preimage per point suffices, common to all rows. Keep the full generating lists for $Q$ and all sums with binary images for $R$. All arguments also apply to any replacement arrays with these slack identities at the same budget.

Take a list of $r$ nonnegative readings including one and the two arrays. Use $r=1+s$ or include a portfolio fixed first with $`r=o(D^{3/2})`$. For example the original, [the paid test (10)](small-sets.md) on the same bodies, and [coupled padding](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md) as extra tests give

```math
 r\le 1+(a+b)+(2a+b+D+3+2g)+(a+2b)
    =4s+D+4+2g,\qquad g=O(D^{11/8}\log^2 D).
```

Only the first two original arrays are used for the minimum. Neither the additional presentations nor the joint-factor minimum with cost cap $2s$ inherit it. The [launch record bound](../../reports/2026-12-31-063034-startup.md) on distinct rows removed by a restriction retaining $n-d$ bits remains $`t_{\rm removed}-e\le 3ds/n=o(dn^2)`$ at excess cost $e$. It is one shared observation. The test below neither spends nor claims any of those rows.

## 2. Statement on one panel

Let $`k=\lceil24\log_2D\rceil`$, $m=4k$. Choose any $m$ labels and another bit $z$. A price $w_A$ scores $`-(z-\sum_{i\in A}x_i)^2`$ on binary words. Thus $h_C(w_A)=0$. Take the uniform law $\pi$ on $u=\lceil5k/4\rceil$ element row sets $A$. This is the slice in BALANCE's price claim. Its mass on any family shattering no $k$-set is at most $`\sum_{i\lt k}\binom mi/\binom mu\le k2^{-k/4}\lt1/D`$ eventually. Keep NORMALIZE's original full panel laws in $J$ throughout.

Take column labels $B$ of size $k$ with $c_B$ at selector one, data support $B$, other bits zero. Keep the origin separately. Extend by zero to all unused rows and labels. Write $`P_j`$ for the uniform joint law at $`|A\cap B|=j`$, $j=0,1$. Both have marginals $\pi$ and $\sigma(B)=1/N$ with $`N=\binom mk`$. Set

```math
 t=6/5,\quad \epsilon=1/k,\quad \kappa=(1+(1+2t)\epsilon)^{-1},\qquad
 P_B^*=(1+t)\mathbb E_1[w_A\mid B]-t\mathbb E_0[w_A\mid B].
```

On these two layers $w_A\cdot c_B$ is respectively $-1$ and zero, so $`P_B^*\cdot c_B=t`$.

**Claim.** For every such list of readings $u_i$, there is one signed split $`\sum_B f_B=\pi`$ including a nonnegative remainder at the origin. It passes all decreasing prefix tests of all triple products of readings. For a set $G$ of labels,

```math
 \frac{|G^c|}{N}\le\eta:=r^3D^{-6}=o(D^{-3/2}),\qquad
 p_B=W^\top f_B=\frac{\kappa}{N}P_B^*\quad(B\in G),\qquad
 \sum_B p_B\cdot c_B\ge\kappa t(1-\eta)\gt1.                  \qquad (16)
```

After seeing the split take **any** $g$ in the nonnegative span of pair products $u_i u_j$. For $F=f_B g$ (pointwise product), even at an exceptional label,

```math
 U_X^\top F\ge0,\qquad
 F^\top S^X_y\ \ge\ \frac{1}{1000}\sum_{w\in W}\max(0,-F(w))
 \quad (X=Q,R,\ y\in X).                                      \qquad (17)
```

The same holds under arbitrary nonnegative combinations across labels and panels, addition of nonnegative vectors on $W$ and limits at the fixed size. Use the same arrays on $W$ for every panel. The split may change when the portfolio changes. We make no optimality claim for the split.

## 3. Keep every negative entry below a sufficiently large set of hits

Use [BALANCE's weighted prefix estimate](../sf-balance/orders.md#2-an-estimate-for-one-order) with [its unequal sizes](../sf-balance/prices.md#2-the-unequal-sizes). For any order, any prefix $L_B$ selected separately at each $B$, and any row weights $0\le\omega_A\le1$, the input is

```math
 \begin{aligned}
 \mathbb E_0[\omega_A 1_{L_B}(A)]&\le \tfrac74\mathbb E_1[\omega_A 1_{L_B}(A)]+\delta,\\[0pt]
 \delta&=2(4k+1)^4(2k+1)(3/2)^{k/4+1}\exp(16/49-219k/784).
 \end{aligned}
```

For every fixed $j$, $k^j D^6\delta\to0$. Use at most $r^3$ orders, decreasing in each triple product. They include the pair products since one is a reading. These are tests on numbers, with no extra physical rows.

**Compulsory deletions.** In each pair order, at each $B$, take the longest prefix with conditional single-hit probability at most $D^{-8}$. Delete every disjoint cell in that prefix. The estimate with weight one bounds the total $P_0$ mass of all these deletions by $`r^2((7/4)D^{-8}+\delta)`$. Any prefix in this order still bearing disjoint mass must now have single-hit probability **above** $D^{-8}$. This implication applies at every level of the product.

**Variable deletions.** As in [BALANCE, Section 3](../sf-balance/orders.md#3-balancing-all-the-orders-at-once), take provisional $`1/(1+t)\le\omega_A\le1`$. For each of the triple orders and each $B$, take the largest excess of conditional $\omega$-weighted disjoint mass over $7/4$ times conditional $\omega$-weighted hit mass on a prefix, including the empty prefix. Its mean over $B$ is at most $\delta$. Delete that much weighted disjoint mass from the start of the order, splitting an atom if needed. Each prefix of weighted disjoint mass $p$ retains the positive part of the difference between $p$ and the excess, hence satisfies the comparison.

Take the maximum fraction $d_{AB}$ deleted at each disjoint cell, including compulsory deletions. Each variable fraction is continuous in $\omega$, being the difference of consecutive cumulative masses capped at the excess, divided by a positive cell mass. The compulsory fractions are fixed. By Brouwer use a fixed point of the continuous self-map of the box $`\omega\mapsto(1/(1+t\mathbb E_0[d_{AB}\mid A]))_A`$. Write $`z_1=\omega_A`$ and $`z_0=\omega_A(1-d_{AB})`$ on the two layers. Then

```math
 \begin{aligned}
 L&:=\mathbb E_0[\omega_A d_{AB}]
    \le r^3\delta+r^2((7/4)D^{-8}+\delta),\\[0pt]
 (1+t)\mathbb E_1[z_1\mid A]-t\mathbb E_0[z_0\mid A]&=1,\qquad
 \mathbb E_\pi[1-\omega_A]=tL,\\[0pt]
 \Delta_B&:=\mathbb E_1[1-z_1\mid B]+\mathbb E_0[1-z_0\mid B],\qquad
 \mathbb E_\sigma\Delta_B=(1+2t)L .
 \end{aligned}                                                    \qquad (18)
```

Let $`d=1+m+\binom m2`$. Call $B$ good if $`\Delta_B\le1/((k+1)d)`$. By (18) the failure probability is at most $`(k+1)d(1+2t)L=o(r^3D^{-6})`$. The additional deletions fit inside (16).

**Restore the prices.** Apply [BALANCE's moment correction](../sf-balance/prices.md#3-restoring-the-prices) separately on both conditional spaces at each good $B$. For clarity, their degree-two spaces in the row bits have dimension at most $d$ and a transitive action preserving each space. The sum of squares of an orthonormal basis is constant and equals the dimension. Thus $`\|v\|_\infty\le d\,\mathbb E|v|`$ by Cauchy–Schwarz and $`\mathbb E v^2\le\|v\|_\infty\mathbb E|v|`$. In either conditional law this gives

```math
 |\mathbb E[(1-z_j)v]|\le (k+1)^{-1}\mathbb E|v|
 \le \epsilon\mathbb E[z_j|v|].
```

The last bound is the support in direction $v$ of the changes of moments by densities of absolute value at most $\epsilon z_j$. Separation of this compact convex image restores all moments at once, including constants and every price coordinate. The corrected densities $\widehat z_j$ are within factors $1\pm\epsilon$ of $z_j$. They retain all compulsory zeros. Leave bad labels unchanged. Set

```math
 f_B(A)=\kappa\big((1+t)P_1(A,B)\widehat z_1(A,B)
                           -tP_0(A,B)\widehat z_0(A,B)\big).
```

The signed total in each row before scaling exceeds the old one by at most $`(1+2t)\epsilon\pi(A)`$, so the origin can take the nonnegative remainder. Each good label gives its stated price. Bad labels still contribute nonnegative objective by the two possible scores. This proves the price and gain claims in (16).

## 4. A point cannot have small slack on many hits

Fix any $B$ and any $q\in Q$. Under the conditional hit law,

```math
 P_1\{S^Q_q(w_A)\le 1/10\mid B\}
 \le h\,2^{-(k-h+1)}=o(D^{-8}),\qquad h=\lceil 3k/5\rceil .          \qquad (19)
```

Indeed, fix the unique hit element of $B$. The rest of $A$ is a uniform $(u-1)$-set of the other $3k$ labels outside $B$. If the small-slack family there shatters no $h$-set, its fraction is at most

```math
 \frac{\sum_{i\lt h}\binom{3k}i}{\binom{3k}{u-1}}
 \le h\,2^{-(k-h+1)} .
```

The ratios through size $k$ are at least two and the counts keep increasing to $u-1$. The last power saves $D^{-48/5}$ up to a constant. Average over the hit element.

To exclude shattering, take one such row per nonempty trace on a shattered set. Keep the **same** $q$ and all $q+c_T$ for subsets $T$ of this set, including selector one at $T=\varnothing$. They are points of the original $R$. With common column preimages the positive width is $b$. On disjoint and single-hit traces the slacks are $1+\lambda_A$ and $\lambda_A$, where $`0\le\lambda_A=S^Q_q(w_A)\le1/10`$. One nonnegative product adds $1/10-\lambda_A$ to every entry in that row and supplies the empty trace row at $11/10$. The [reviewed grouped inequality](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-check/review.md) for one group now gives

```math
 b+1\ge 2^{h/(8\cdot 11/10)}\ge D^{18/11}.
```

This contradicts the size bound. This is where the width hypothesis is needed for (19). For $y=q+c\in R$, use $`S^R_y=S^Q_q+S^C_c\ge S^Q_q`$. Thus (19) also applies to any single $y\in R$, including a point chosen anew after seeing a refined price.

## 5. Pay for every refined negative entry

At fixed $B$ abbreviate $`M_j(v)=\mathbb E_j[\widehat z_j v\mid B]`$. On every triple-order prefix $L$, the retained masses before correction satisfy disjoint at most $7/4$ times hit. For $k\ge85$,

```math
 (1+t)M_1(1_L)-t M_0(1_L)
 \ge \left(\frac{11}5-\frac65\frac74\frac{1+\epsilon}{1-\epsilon}\right)M_1(1_L)
 \ge \frac1{20}M_1(1_L).                                        \qquad (20)
```

This proves prefix feasibility. By decomposing each product into nonnegative increments of prefix indicators, (20) holds for the nonnegative span of all triples.

Fix a pair product $m_{ij}=u_i u_j$ and let $S=S^X_y$ on the slice. On any prefix $L$ of its order with $M_0(1_L)\gt0$, the compulsory deletion ensures $`P_1(L\mid B)\gt D^{-8}`$. The hit density lies between $`(1-\epsilon)/(1+t)`$ and $1+\epsilon$. Consequently (19) bounds the corrected hits with $S\le1/10$ in that prefix by **less than half** its corrected hit mass for every sufficiently large size. On that prefix (20) therefore gives

```math
 M_0(1_L)\le 2M_1(1_L)\le40 M_1(1_L S).
```

The outer inequality also holds when the left side vanishes. Sum over prefix increments of $m_{ij}$ to get $`M_0(m_{ij})\le40M_1(m_{ij}S)`$. Now $m_{ij}S$ belongs to the triple span by the fixed slack identities. Applying (20) again yields

```math
 \begin{aligned}
 (f_B m_{ij})^\top S
 &\ge \frac{\kappa}{20N}M_1(m_{ij}S)\\[0pt]
 &\ge \frac{\kappa}{800N}M_0(m_{ij})
 \ge \frac1{1000}\|(f_B m_{ij})_-\|_1 .
 \end{aligned}
```

Here the last norm equals $`(\kappa t/N)M_0(m_{ij})`$. The origin is nonnegative. Feasibility on the physical arrays follows from (20) on each triple. Nonnegative combinations preserve (17) by subadditivity of the negative part. The inequalities are continuous, proving the assertion for limits as well.

## 6. What transfers to the minimum

**TRANSPORT.** After seeing the split choose any finite partition of unity $g_{B\ell}$ in the stated span separately for each $B$. These pieces preserve the original masses and multiplier totals. Let $`p_{B\ell}=W^\top(f_Bg_{B\ell})`$. Apply (17) to an actual maximizing point in $R$ at each new price, using $h_R=h_Q$ on the input panel. Since the pieces of each label have the same entry signs, their negative masses add. With $`J_*=\sum_B p_B\cdot c_B=\sum_B\|(f_B)_-\|_1`$ this gives

```math
 \sum_A\pi(A)h_Q(w_A)-\sum_{B,\ell}h_Q(p_{B\ell})
 \ge \sum_{B,\ell}h_C(p_{B\ell})+J_*/1000
 \ge J_*+J_*/1000.
```

Thus even fresh optimal multipliers in any negative lift cannot supply the reverse physical allocation of TRANSPORT. Such an allocation would bound the left side by zero by weak duality and conservation. We use the refinement rule on this slice law and derive the inequality here. TRANSPORT's own full-law optimality statement is separate.

**BALANCE.** Take $q$ maximizing $`\bar w=\mathbb E_\pi w_A`$ in $Q$. Before refinement use (17) at each maximizing point of $R$ and subtract $q\cdot p_B$. Each term $h_R(p_B)-q\cdot p_B$ is nonnegative since $0\in C$. Drop the exceptional terms and origin, keeping the gain bound in (16). Then

```math
 \mathbb E_\pi h_Q(w_A)-h_Q(\bar w)
 \ge \frac{\kappa}{N}\min_{|G^c|\le\eta N}
       \sum_{B\in G}\big(h_R(P_B^*)-q\cdot P_B^*\big)
       +\frac{\kappa t(1-\eta)}{1000}.                           \qquad (21)
```

This allows deletion of the largest terms. Their sizes are uncontrolled. BALANCE (8) itself applies separately to these same bodies with $bD^{-6}$ deletions in fraction and without the extra term. That smaller allowance cannot simply be used for this split.

**NORMALIZE.** Its separate minimum requires vertices $r_i=q_i+c_i$ of $R$ and changes $d_i^R$ with

```math
 W^\top d_i^R=0,\qquad (d_i^R)^\top h_R=0,\qquad
 \sum_i(d_i^R)^\top h_C=-J(Q)\lt0.                              \qquad (22)
```

For the proposed transfer even allow $d=F+a'$ where $F$ is any combination covered by (17) and $a'$ is an arbitrary signed adjustment on all rows incident to $r_i$. This includes subtracting the comparison multiplier in NORMALIZE (4). At each incident row both $S^R_{r_i}$ and $S^C_{c_i}$ vanish since $`0\le S^C_{c_i}\le S^R_{r_i}`$. If the first two equalities of (22) hold for $d$, then

```math
 0=d^\top S^R_{r_i}=F^\top S^R_{r_i}\ge\|F_-\|_1/1000.
```

Thus $F\ge0$ and $d^\top h_C=F^\top S^C_{c_i}=0$. This also holds for limits of adjusted vectors. Every negative entry **off** the incident set is bounded in magnitude by $`1000\,d^\top S^R_{r_i}`$ before taking the limit. At zero slack the limit is nonnegative there, and its zero pairing forces it to vanish there. Summing cannot give the required negative total. No matching between the two lists of prices in NORMALIZE was used.

This rules out extracting (22) from an arbitrary split with these guarantees by the specified operations, conditional on the same small pair. It does not contradict existence of the lists in NORMALIZE. A proof using that minimum still has to control the other signed vectors, or exploit a specially selected split beyond the guarantees here. Neither (21) nor the shared record bound yields such control. **The unrestricted cubic question remains open.**

## Evidence

* The [MATRIX argument](../sf-matrix/proof.md) at `2e0e3bb79a2d9d2a30f2587aa1bfab475074c40a` has a [scoped review](../sf-check/review.md) at `b1bf8cbb3f80c021e0587c32aba64319b0f11f85`. The grouped comparison at `b68593cc3391d01059190648b0045c729fdae37e` uses [Braun and Pokutta, ECCC TR13-056, revision 5, 23 June 2016, Theorem 4.4](https://eccc.weizmann.ac.il/report/2013/056/revision/5/download/#page=14), here at $\rho=11/10$. The [launch report](../../reports/2026-12-31-063034-startup.md) is at `0d59c9391e62a2940e636c7e09af15873fcf95e4`.
* The other inputs are author evidence. [NORMALIZE, Sections 1–3](../sf-normalize/normalization.md) at `b1c9622dd37546b3a21435f5d6c463856e921cd1` supplies the minimum and (22). [BALANCE](../sf-balance/orders.md) at `22c7ba44392c98c4e143d6642b008a3209c584f4` and [the price argument](../sf-balance/prices.md) at `8ea99ba25464ee6f14095bccf0e16c163ddc768d` supply the prefix input, fixed point and moment restoration. [TRANSPORT](../sf-transport/refinement.md) at `c473c4dac3500d3fd5d0a7b1c1b066c455eb4465` gives the refinement rule and triple tests. The change here is compulsory deletion at every sufficiently thin prefix, followed by (19) to force actual slack for every surviving signed piece. [Earlier comparisons and search coverage](prices.md#evidence) apply. Priority remains open.
* [Tight.lean](Tight.lean) checks the scalar reserve (20), the conditional prefix and product charge calculations, the zero-slack implication given a positive hit and reserve, and the final zero contribution for a finite sum with incident corrections. Lean 4.19.0 with trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. The structural argument, use of the prefix theorem, fixed point, moment restoration, rank and counting estimates, passage to limits and asymptotics are hand arguments. This composition has no independent verdict.

```sh
t=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-synth
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/Tight.lean")
node graph/github_math.cjs "$t/tight.md"
```
