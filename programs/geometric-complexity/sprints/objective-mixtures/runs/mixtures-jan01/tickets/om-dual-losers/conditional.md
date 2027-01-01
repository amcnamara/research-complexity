# Conditional frequencies on the fixed uncentered body

DUAL · [slack](../../../../../../OBLIGATIONS.md) · Author result. Use the [direct fixed-winner model](../../../../MODEL.md), the [reversed pair slots and loss checks](payment.md) and exactly the supplied [physical comparison body](../om-switch-local/local.md), with all its [retained signals](../om-switch-local/checks.md). Assume their external intermediate property. Put $`r=\lfloor n/12\rfloor\ge3`$, $k=3r$, $`d=\binom k2`$ and $`L=r(r-1)`$.

## 1. Bound and coverage

For $`g(j)=(j-1)(j-2)/2`$ let $`R_m`$ be the nonnegative rank of the table $`g(|A\cap W|)`$ on **all** pairs of subsets of $m$ positions. Then for this particular $H$ the minimum width $`b_*`$ over $`\gamma\ge1`$ satisfies

```math
 b_*\le \mathrm{poly}(r)R_{2r}
     \le \varphi^{2r}\exp(O(\log^2(r+2))),\qquad
 \varphi=(1+\sqrt5)/2.                                               \qquad (1)
```

This pays **every** $`G_x(w)+\gamma(h_H(w)-w^\top z)`$, including every strict loser, with fixed column multipliers and one common row dictionary over the entire simplex. The estimate matches the [supervisor's upper bound](../../reports/2027-01-01-colours.md) at `53178ddbd07edbe012f32e643edf872675ee3cc9` obtained with a different, singleton-dependent body. Its auxiliary rank recurrence (5) and estimate (6) suffice for the second inequality and to absorb a constant number of extra positions in the first. There is no lower bound transfer from singleton-dependent bodies here.

More generally, use the following geometric property of a collection of vertices. Normalize nonnegative dual vectors $`y\ne0`$ in each of their normal cones $`N_z`$ by $`M(y)=1`$, where

```math
 M(y)=2\sum_{e}y_e/L,\qquad p_i(y)=\sum_{j\ne i}y_{ij}/(r-1),\qquad
 F_S(y)=M(y)-\sum_{j\in S}p_j(y)+\sum_{\{j,l\}\subseteq S} y_{jl}.
```

Use the following Fréchet inequalities, valid on all true rows and homogenized at other scales by $M$.

```math
 0\le p_i\le1,\qquad \max(0,p_i+p_j-1)\le y_{ij}\le\min(p_i,p_j).    \qquad (2)
```

Only the mode $01$ inequalities $`F_S\ge0`$ could now fail. At each such violating vector require that for **some** inclusion-minimal violating $S$ and **some** pin $`i\in S`$ the following test holds. Put $`y_{ii}=p_i`$ for convenience. Fix $`b\ge0`$ independent of size and $`0\le m\le k`$ integral.

```math
 U_j=y_{ij}/p_i,\qquad V_j=(p_j-y_{ij})/(1-p_i),\qquad
 s_j=\max(U_j,V_j),\qquad
 \sum_j(1-s_j) k^{-b s_j}+5(1+b\ln k)\le m .                         \qquad (3)
```

There is a single factorization of width $`\mathrm{poly}_b(r)R_m`$ for the collection on **all** true rows. In particular $`m=O(\log r)`$ suffices for polynomial width. One can take $m=k$ unconditionally by using all labels. These normal-cone tests introduce no extra price rows.

## 2. Two conditional marginals and a cover

Write $`W=S\setminus\{i\}`$. By (2), singletons and pairs have nonnegative readings, so $`|W|\ge2`$. Deleting $i$ shows $`\sum_{j\in W} y_{ij}\lt p_i`$. Also $`p_i=1`$ would imply $`y_{ij}=p_j`$ and $`F_S\ge0`$, so both denominators are positive. On actual rows $U,V$ would be the conditional frequencies given presence and absence of $i$. Here both vectors are still in the unit cube, by (2), with $`U_i=1,V_i=0`$. Each sums to $r$ by the incident equations. In particular

```math
       \sum_j s_j=r+\tfrac12\|U-V\|_1,\qquad
       \sum_{j\in S} s_j\lt4 .                                      \qquad (4)
```

Indeed the $U$ sum over $S$ is below two by the deletion at $i$. For the $V$ sum use the deletion identity with the pin kept,

```math
 \begin{aligned}
 F_S&=(1-p_i)-\sum_{j\in W}(p_j-y_{ij})+\sum_{\{j,l\}\subseteq W}y_{jl},\\[0pt]
 0\le\sum_{j\in W}F_{S\setminus\{j\}}
     &=(|W|-2)F_S+2(1-p_i)-\sum_{j\in W}(p_j-y_{ij}).
 \end{aligned}
```

Thus the $V$ sum is at most two. The absolute-difference term in (4) measures an advantage over singleton thresholds. For example two disjoint masks with arbitrarily small positive weight on one of them give total $2r$ for every pin in their union, regardless of the weights. For (1) just use $b=0$ and $`m=\min(k,2r+5)`$, by the lower bound $r$ on total score.

Take $`\bar s_j=\min(k-1,\lfloor k s_j\rfloor)/k`$. Independently flag labels using uniform thresholds with probabilities $`f(\bar s_j)`$, where $`f(t)=(1-t)k^{-bt}`$. The chance of flagging all of $S$ is at least $`k^{-4(b+2)}`$. Indeed concavity of $`\ln(1-t)`$ on the clipped interval gives $`1-t\ge k^{-kt/(k-1)}`$, and the selected scores sum to less than four. Conditional on that event the mean number of flags is

```math
 \sum_j f(\bar s_j)+\sum_{j\in S}(1-f(\bar s_j))
       \le\sum_j f(s_j)+5(1+b\ln k)\le m ,
```

by $`|f'|\le1+b\ln k`$ and the total rounding error at most one. By Markov's inequality the conditional chance of at most $m$ flags is at least $`1/(m+1)`$. There are at most $`k^k 2^k`$ grid and subset pairs. Consider just those with selected grid sum at most four and conditional mean at most $m$. Taking more than $`(m+1)k^{4(b+2)}\ln(k^k2^k)`$ independent threshold vectors gives positive probability of covering them all, by a union bound. Fix one such list. Only the comparisons on the finite grid matter. For any draw keep the first $m$ flagged labels in fixed order and pad with empty positions. At least one draw for the indicated pin now contains all of $S$.

This adapts the [threshold proof, sections 1–2](../../reports/2027-01-01-thresholds.md) at `18c5ee4c42549440eb9ad71603465ca2408e01bf`. For the transfer below the exact grid is essential. The sign need not have a uniform absolute margin, even for a conditioning event of vanishing probability.

## 3. One representative at termination

We use the graph solely through the given zero-function comparison signals. Start with the comparison epigraph lifted as in [SWITCH checks](../om-switch-local/checks.md#what-the-external-input-supplies) and (2). Every retained comparison value is forced at a graph contact. Use the [external premise and notation](dimension.md#1-a-negative-direct-profile-has-a-late-first-nonzero-pairing) at `e7ef7a964b2df776d3719b33e060d122c957e9f1`, specifically the intermediate property in [Black et al., Hexagon v1, (20)](https://hexagonmath.org/pdf/2612.00451v1#page=16), [(27), Lemmas 8.1 and 8.3](https://hexagonmath.org/pdf/2612.00451v1#page=18). For clarity, $`H_*=2dU_0`$, $`U_0\ge(n+2)^2`$ and $`C=2(8H_*+1)`$.

On a genuine nonzero copy terminating at $`h\le d`$ write the data as

```math
 R_0=y,\quad A_j=\|R_{j-1}\|_\infty,\quad
 R_j=q_j R_{j-1}-A_j v_j,\quad C A_{j+1}\le A_j,\quad
 A_h\gt0,\quad A_{h+1}=0 .
```

Here $`q_j\ge1`$ and $`v_j`$ are integral. Also $`\|v_j\|_\infty\le q_j`$ follows from $`\|R_j\|_\infty/A_j\le1/C\lt1`$ and integrality. Putting $`P_j=\prod_{l\le j}q_l`$ gives $`y=\sum_{j\le h}(A_j/P_j)v_j`$. Consider **any** other representative

```math
 Y=\sum_{j\le h}\alpha_j v_j,\qquad \alpha_h\gt0,\qquad
 C q_{j+1}\alpha_{j+1}\le\alpha_j\quad(j\lt h).                     \qquad (5)
```

All integer forms of one-norm at most $`H_*`$ have identical signs at $y$ and $Y$, including exact zeros. If the first nonzero pairing occurs at $j$ it has absolute value at least one. At $Y$ the sum of all later contributions has absolute value at most $`H_*\alpha_j/(C-1)\lt\alpha_j`$, by successive use of the inequalities and the bound on $`v_l`$. The original coefficients satisfy the same inequalities. When there is no nonzero pairing both values vanish.

This preserves every direct $`L F_S`$, all of (2) after clearing denominators, and all grid comparisons. In fact the latter use only $`k y_{ij}-l p_i`$ and $`k(p_j-y_{ij})-l(M-p_i)`$ for $`0\le l\lt k`$, with the pin itself fixed. After multiplication by $L$ the one-norm of each is at most $`k(L+2r(k-1)+2d)\le48r^3\lt H_*`$. The signs of the denominators are within the same bound. No division by an observed positive margin is needed.

## 4. Imposing the test in one cone

For each copy and length $h$ use scale $`a=A_h`$. Impose [the rescaling inequalities (8)](dimension.md#4-one-polyhedral-lift-including-inexact-copies) for the represented bits $u$ of $`q_j,v_j`$ through $h$. Thus with $`D_0=\sum_{j\le h}(C A_{j+1}-A_j)_+`$ from the retained comparisons, each original bit at scale $`A_j`$ has

```math
 0\le e_u\le u,\quad e_u\le A_j-u,\qquad
 0\le c_u\le a,\quad c_u\le u,\quad a-c_u\le A_j-u+D_0 .
```

At true signals we can take $`e_u=\min(u,A_j-u)`$, $`c_u=\min(u,a)`$, by telescoping. At contraction and binary endpoints $`e_u=0`$ and $`c_u`$ is forced to the same endpoint at scale $a$. Use the scaled Boolean inequalities from that section, namely complement $`a-x`$ and conjunction in $`[\max(0,x+y-a),\min(x,y)]`$. Let $B$ be the scaled bit indicating some $`q_j\lt1`$ or $`\|v_j\|_\infty\gt q_j`$. Put

```math
                    D=D_0+A_{h+1}+\sum_u e_u+B.
```

All terms are required nonnegative. The comparisons and the Boolean tests of the endpoint bits are imposed without allowance. The following additional system is imposed with allowance $`K D`$ on each inequality, and in both directions of each equality. Auxiliary variables can be bounded in absolute value by a finite constant times $a$. We justify all constants below.

* Require (5) with $`\alpha_h\ge\delta a`$, $`\alpha_j\ge0`$, $`M(Y)=a`$, and (2) on $Y$ at that scale.
* For each pin enforce the grid and flag decisions from section 2 by their first nonzero pairings with $`v_1,\ldots,v_h`$. Use a fixed empty list at a zero denominator. For each vector of thresholds take the first $m$ flagged labels. These Boolean tests on the given bits have polynomial size. Indeed there are polynomially many forms with polynomially many bits in all partial sums, one sign per index and form. A prefix of zero comparisons followed by a positive comparison certifies a positive sign, and all-zero comparisons certify equality. The clipped floor of the larger ratio uses the larger of the two clipped floors. The flags use a fixed table of $k$ values per label and draw. Position indicators use prefix counts. The tests can be imposed by scaled Boolean inequalities even at fractional inputs, with exact values forced on endpoints.
* With positions so assigned, use $`p'_l=p_{j(l)}(Y)`$ and $`y'_{lt}=Y_{j(l),j(t)}`$ for the indicated labels, zero for missing positions. All bit products with $`\alpha_j`$, entries of $Y$ or marginals require only linear inequalities. For $`0\le x\le M_0a`$ and scaled bit $c$ use $`0\le u'\le x`$, $`u'\le M_0c`$, $`u'\ge x-M_0(a-c)`$. Signed integers use their linear bit weights. Two simultaneous indicators use a conjunction.
* Fix column functions $`f_e(W)\ge0`$ witnessing $`R_m`$. For each pin and draw require its own $`\lambda_e\ge0`$ with

```math
 a-\sum_{l\in W}p'_l+\sum_{\{l,t\}\subseteq W}y'_{lt}
      =\sum_{e=1}^{R_m}\lambda_e f_e(W)\qquad(W\subseteq[m]).         \qquad (6)
```

Take an independent basis of these equations **before** allowing error. There are at most $`1+m+\binom m2+R_m`$ of them, because only these coordinates enter. At zero allowance all equations hold. This avoids a cost of two inequalities per subset when allowing error.

### Why finite constants suffice on actual mixtures

Subdivide the compact mixture simplex into finitely many closed cells of affinity for the retained graph. At the vertices use the true signals, the indicated choices for $`e_u,c_u`$ and minimum for each conjunction. At $a=0$ all additional variables may be zero. When $`D=0`$ and $`a\gt0`$, all raw bits through $h$ are endpoints and every scale through $h$ is positive. The residual update at endpoints is exact by the supplied formulas (20) and (27), even without any promise of success for this copy. Contraction, termination and the integer bounds hold. Thus witnesses are

```math
                  Y=a w,\qquad \alpha_j=a A_j/P_j .
```

For each list of positions take the distribution of the subset hit by an actual random mask in this mixture. Its expected $g$ against every $W$ is the left side of (6) divided by $a$. Averaging the corresponding factor rows and multiplying by $a$ gives the required weights, including for a truncated list or an empty list.

Choose a common $`\delta\gt0`$ no larger than the finitely many positive ratios $`\alpha_h/a`$ used above, and finite caps including $`M_0`$ large enough for all these choices. For each remaining case $`D\gt0`$ use zero additional variables beyond the unrelaxed Boolean tests and take $K$ at least the largest positive violation divided by its $D$, or zero if none. These choices are simultaneous over finitely many vertices, systems and inequalities. On each closed cell interpolate **entire feasible preimages**, retaining the correct height by affinity. This proves exact liftability for every actual mixture, including when scales or probabilities approach zero. Real constants have no bit charge.

### Why every retained contact is safe

Let a nonzero $y$ be at graph contact with a retained winning vertex. Scale $y$ to $M=1$ by nonnegativity. The pointwise premise gives at least one genuine copy with a last nonzero scale $`a\gt0`$. On this copy and length the unrelaxed constraints force $D=0$ for **every** preimage. If some $`F_S(y)\lt0`$, use the minimal violation and pin from (3), or any minimal violation at $m=k$. By (5) the representative in this system has $`F_S(Y)\lt0`$ and the decisions of section 2 on $y$ are forced. Choose a list containing $S$ and the positions $W$ corresponding exactly to it. Equation (6) has negative left side and nonnegative right side, impossible. At $y=0$ all signs hold trivially.

The total count of copies, lengths, pins, draws and all tests outside (6) is polynomial for fixed $b$. Hence the entire homogeneous lift has cost at most $`\mathrm{poly}_b(r)R_m`$. By [contact duality](contact.md#1-an-exact-contact-condition) at `f1b87864983e3a38c79374621cf80d03c950fbcd` one finite dilation pays every retained pair, with no uniform positive gap hypothesis.

## 5. Scope and checks

[SWITCH's cone](../om-switch-outer/cone.md#1-a-cone-of-valid-signs-can-be-used-at-every-residual-scale) at `1c1b9398536800ef43432af19094d76158ba13a9` uses a separate representative at each prefix in a shrink on the opposite side. Here one representative per terminal system simultaneously certifies the signs at all earlier rounds. [KERNEL's threshold transfer](../om-kernel-radial/thresholds.md) at `b5aa15c5a` uses another physical body. The exact subset table and position idea come from [the supervisor's threshold lift](../../reports/2027-01-01-thresholds.md#4-a-single-lifted-set-for-the-width) and [the block comparison](../om-switch-outer/blocks.md) at `d0495a8b756101a5a251933baa667f2bf8fa0bd7`. The new steps here are the simultaneous sign preservation, the conditional grid and the transfer on the given uncentered body. There is no claim that (3) always holds for logarithmic $m$, or that the auxiliary factor cost is necessary on this body. The unrestricted polynomial test remains open.

[Conditional.lean](Conditional.lean) checks the pinned identity, deletion bound, two conditional masses, variation identity, geometric remainder step, leading sign and allowance ratio. Seven declarations passed at trust zero with only `propext`, `Classical.choice` and `Quot.sound`. [Exact controls](conditional.py) check 206 pin and contrast cases from a tight mean and a disjoint mask, 72 two-mask cases down to probability $`10^{-100}`$ and 11,592 threshold signs on abstract pairs of actual mask directions. The signed contrasts are fixed linear tests of actual values. These controls do not evaluate the external graph. The count, list existence, transfer and liftability arguments are by hand. The intermediate signal and auxiliary rank claims retain their respective sources' qualifications.

Searches of the program and history indices for terminal tests and conditional thresholds returned no priority resolution, with the local history flagged stale. Academic comparisons included nonnegative rank, the [colour report's partial-table comparison](../../reports/2027-01-01-colours.md#3-related-results-and-verification), and citation records for arXiv `2607.27014` and DOI `10.1137/25M180130X`. Coverage included arXiv through 29 December 2026, partial S2AG CS through 10 November, Crossref links through July and selected later updates. The [external source limits](payment.md#6-verification) still apply. Priority and independent review are open.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dual-losers
python3 -B "$d/conditional.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Conditional.lean")
node graph/github_math.cjs "$d/conditional.md"
```
