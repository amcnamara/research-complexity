# Every shifted basis can come from a full cell after a fixed addition

**KERNEL · [slack](../../../../../../OBLIGATIONS.md) · author proof using the external input V4.** On the [fixed common-winner mixtures](../../../../MODEL.md), start with **any** physical body $Q$ of lift cost $a$ and one joint dictionary of width $b$. There is a fixed auxiliary body $L$ depending only on the display, of lift cost at most $`p(n)=n^{O(1)}`$, such that $`R=Q+L`$ satisfies

```math
 \mathrm{xc}(R)\le a+p(n),\qquad
 b_{\rm bas}(R)\le b+p(n).                                             \qquad (1)
```

Use the [full-cell convention](../om-kernel-bases/dilation.md). Every full optimizer cell gets **one** nonnegative word basis of size $`d=\mathrm{rank}(G)`$. Each vertex inherits the basis of a containing full cell, even at a boundary-only region or an empty one. All its linearly extended coefficients, with a common multiple of its actual support deficit added, use one dictionary. The full-cell hypothesis holds automatically on $R$.

Consequently, writing $`J_{\rm full}`$ for the minimum lift cost plus shifted basis width under that convention,

```math
              B(n)/2\le J_{\rm full}(n)\le B(n)+2p(n).                  \qquad (2)
```

The key is to make **every auxiliary vertex win on an open set of actual mixtures**. All auxiliary comparisons are centered at the uniform mixture. In each chamber one basis coordinate is a scaled word loss. All the others are nonnegative on the entire auxiliary normal cone, so comparison slacks pay for them. This resolves the inheritance issue in [the supervisor's transfer](../../reports/2027-01-01-shared-regions.md) at `675d4b589b8aa2aed5d5f0ae347bd8f114321a0a` by a change of body. It supplies no cheap starting solution.

## Model and first test

For $`r=\lfloor n/12\rfloor`$, $`k=3r`$, a pure mask $A$ and $`j=|A\cap V|`$, direct substitution gives
```math
 -u_A(p(x))=t(1-s)+(s-t)j+\binom j2
          = (s-t+j)(s-1-t+j)/2\ge0 .
```
The factors are consecutive integers and the zero word wins throughout. Thus the support of $`C_n+Q`$ on each mixture is the support of $Q$. Fix one lift preimage per sum of a word point and a vertex. Optimal supporting multipliers combine its inequality slacks into the joint entry, since the image maximum is finite and attained. Equations have zero slack and unbounded fibers cause no change. This proves $`B(n)\le V(C_n)`$. No floor for $B$ follows. For the [specified historical prices](../om-kernel/segment.md#model-and-scope-check), both spaces of mask readings equal the quadratic restrictions. In the direct display the constant, single and pair slots give them. In the older display second-part word differences supply the direct readings and the specified extensions are quadratic. Linear sections therefore preserve all negative deficits, and the other part costs one extra fixed target column factor. This is a comparison for **one fixed order only**.

At $r=2$ the masks are the fifteen pairs. In the supervisor's example the auxiliary readings are $`0,-w_1,-\sum_iw_i`$ and the old readings $`0,w_3-w_4`$. The prescribed second coordinate $`w_2-w_1`$ fails on each full cell. After optimizing, use the fifteen pure target rows at **both** full cells. Every vertex, including the second and third auxiliary choices, inherits that same basis. Zero shifts give width exactly fifteen since the pair words give the identity. The translated entries use those fifteen functions and the two positive parts of $`\pm(w_3-w_4)`$, since both additional auxiliary deficits are sums of pair frequencies. With $r=1$ the analogous global singleton basis works. For either small layer one can keep $Q$ itself and use the pure rows, increasing $p$ by a constant if needed.

## A fixed comparison on differences

Take $`r\ge3`$. Write $`d=\binom k2`$, $`m=d-1`$ and let $w$ list the pair frequencies. The pure vectors span the pair space. Indeed if edge weights sum to zero on all masks, exchanging two labels forces the differences of their incident weights to sum to zero over every $`(r-1)`$-subset of the others. Exchanging again makes those differences equal, hence zero. All edge weights agree and vanish. The polytope $P$ of frequencies has affine hull $`\sum w_i=\binom r2`$, with the uniform mixture a relative interior point proportional to $`e=(1,\ldots,1)`$. The word map $`g:w\mapsto(g_x(w))_x`$ is injective since pair words give the coordinates. Thus the ordinary rank is $d$, also on any full mixture cell by affinity.

Put $`\ell=r(r-1)`$. Summing pairs at a label gives $r-1$ times its frequency, so

```math
   g_x(w)= b_x^\top w/\ell,\qquad
   b_{x,ij}=2t(1-s)+r(s-t)(v_i+v_j)+\ell v_i v_j .
```
Write $`B_x=b_x^\top e`$. Every nonzero word form has $`B_x\gt0`$ by nonnegativity and spanning at the uniform mixture. All $`b_x`$ are integral with $`\|b_x\|_1\le n^4`$, by the entry bound $`r^2+r+2\le n^2`$.

**Only external premise.** Use the fixed [SWITCH comparison body](../om-switch-local/local.md) in pair reading coordinates at index $`N=12n^2`$. Call it $H$ and its polynomial lift bound $`p_0(N)`$. This is the same zero-function input at a larger index, to cover the coefficient sizes below. No new mixture rows are used. The input is [V4, external preprint](../../../../../../LITERATURE.md#virtual-formulations), Black, Hertrich, Kober, Loho and Stargalla, Hexagon v1, 4 December 2026, [Lemma 4.3](https://hexagonmath.org/pdf/2612.00451v1#page=10), [Lemmas 8.1, 8.3 and Proposition 8.5](https://hexagonmath.org/pdf/2612.00451v1#page=19), as specified in [the local review](../om-check-local/review.md#exact-geometric-input-and-cost) at `9f1847f9ed55d239d322a771bdcab9d1b8062e2c`. The review concerns the local theorem. We give the needed restriction argument below.

For each pair index $j$, let $`A_jw=(w_i-w_j)_{i\ne j}`$ with a fixed ordering, and let $`E_j`$ insert zero at $j$. Thus $`A_jE_j=I`$, $`\ker A_j=\mathbb R e`$. Let $I_0$ insert the $m$ differences into the first $m$ slots of $H$'s input dimension $`d_N=\binom{3N/12}{2}`$ and pad the rest by zeros. In reading coordinates set

```math
     L=\mathrm{conv}\{-e_j:1\le j\le d\}
                   +\sum_{j=1}^d (I_0 A_j)^\top H .                     \qquad (3)
```

Here $`e_j`$ are coordinate units. Embed the result in the original space by negating the entries in the label-pair slots and setting all other slots to zero. This realizes precisely the indicated readings. Product lifts and linear images cost at most $`p(n)=d+d p_0(N)`$. Every point of the reading body has the same reading at $e$.

Fix a vertex $l$ of $L$. Its closed normal cone $`N_l`$ in pair space has full dimension and is invariant under adding multiples of $e$. A strict exposing vector, after subtracting its mean and scaling down, can be added to the uniform price inside $P$. It still exposes $l$ strictly. The preimage of that open set in the mixture simplex has full dimension. This proves the crucial full-cell property for **every** $l$.

Fix a summand decomposition of $l$. On $`N_l`$ every summand is optimal, since its deficit is nonnegative and their sum vanishes. The simplex summand selects a least coordinate $j$, fixed throughout this cone. Hence $`Y=A_jN_l`$ has full dimension $m$ and is nonnegative. Fix a preimage in $H$ of the corresponding comparison summand point. It wins on all $`I_0Y`$. Other charts need no sign condition. They are charged in (3).

## A basis on this chamber

Here are the details ensuring that padding and boundary ties cause no loss of dimension. Put $`U_N`$ equal to the least power of two at least $`(N+2)^2`$, $`H_0=2d_NU_N\ge2n^8`$ and $`C=2(8H_0+1)`$. Use [the retained signals](../../reports/2027-01-01-shared-regions.md#a-fixed-auxiliary-body-and-its-bases) on $`I_0Y`$. They are linear there because one comparison point wins throughout. In the comparison lift each convex summand then has zero convexity gap on every segment. The signals are homogeneous, including positive parts of contraction violations.

At every nonzero point the external input supplies a successful label with positive integer $`q_i`$, integral vectors $`v_i`$ and residuals
```math
 R_0=I_0 y,\quad a_i=\|R_{i-1}\|_\infty,\quad
 R_i=q_iR_{i-1}-a_i v_i,\quad R_s=0,\quad
 C a_{i+1}\lt a_i\quad(1\le i\le s).
```
There are finitely many labels, including lengths and integer data. Some label holds on a spanning subset of the interior of $Y$, since finitely many proper subspaces cannot cover an open set. Its identities extend by linearity to the closed cone. Its contraction inequalities hold weakly there because the retained positive parts vanish on that spanning subset. Fix one successful interior point $`y^0`$ of this label for the strict estimates.

At this witness a zero residual coordinate stays zero, since the next integer increment there has magnitude strictly below one. In particular each $`v_i`$ has zero padding. A coordinate of magnitude $`a_i`$ is eliminated at each step by the same integer argument, and $`\|v_i\|_\infty\le q_i`$. Thus $`s\le m`$. Drop the padding. With $`P_i=\prod_{j\le i}q_j`$ and $`Z_0=0`$, the telescoping [SWITCH identity (2)](../om-switch-local/local.md#positive-coefficients) gives
```math
       Z_i=v_i+Cq_i Z_{i-1},\qquad
       y=\sum_{i=1}^s\frac{a_i-Ca_{i+1}}{P_i} Z_i
                 \quad(y\in Y).                                        \qquad (4)
```
Indeed the residual sum gives $`y=\sum_i a_i v_i/P_i`$, and substituting the recurrence cancels adjacent terms. The coefficients are nonnegative. Since $Y$ spans, $`s=m`$ and the $`Z_i`$ are a basis.

For any of the integral tests $f$ below, $`\|f\|_1\le H_0`$ and $`f(y^0)\ge0`$ imply $`f(Z_i)\ge0`$ for all $i$. At the first nonzero $`f(v_i)`$, the old residual evaluates to $`P_{i-1}f(y^0)\ge0`$ with $`P_0=1`$. A negative integer increment would give $`f(R_i)\ge a_i`$, impossible by $`|f(R_i)|\le H_0a_{i+1}\lt a_i`$. Once $`f(Z_i)\ge1`$, the next value is at least $`(C-H_0)q_{i+1}\ge1`$. The all-zero case is immediate.

Among the nonzero word forms take one $z$ with least $`g_z(w^0)/g_z(e)`$ at an **actual** mixture $`w^0`$ obtained by adding a small positive multiple of $`E_j y^0-(e^\top E_j y^0/d)e`$ to the uniform price. Only existence among finitely many word values is used. For every nonzero word form take the cone test

```math
               f_x=(B_z b_x-B_x b_z)^\top E_j .
```
The difference before restriction vanishes on the common direction. The test has integer coefficients of total absolute value at most $`2n^8`$, and is nonnegative at $`y^0`$. Thus $`f_x(Z_i)\ge0`$ simultaneously. Define
```math
      c_0(w)=g_z(w)/g_z(e),\qquad
      u_i=E_jZ_i-c_0(E_jZ_i)e,\qquad
      A_jw=\sum_{i=1}^m c_i(w) Z_i .                                    \qquad (5)
```
Then $`g_x(u_i)=f_x(Z_i)/(\ell B_z)\ge0`$ for every nonzero word form, and zero forms vanish. Since $`A_ju_i=Z_i`$ and $`c_0(u_i)=0`$, the coordinates satisfy (6) on all of pair space.
```math
             w=c_0(w)e+\sum_{i=1}^m c_i(w)u_i .                         \qquad (6)
```
The $d$ word rows $`g(e),g(u_i)`$ are nonnegative and independent. The first coordinate is nonnegative on every mixture. The others are nonnegative on the **whole** $`N_l`$ by (4). These are the unique linear extensions from any full mixture cell with label $l$. The tests $`f_x`$ are only inequalities on the rays, with no added objective family.

## Inheritance and the common bill

Any vertex $v$ of $R$ is a sum $`q+l`$ of vertices of the summands, with winning region $`K_v=K_q\cap K_l`$. Every full $R$ cell has a unique auxiliary label, since two labels agreeing on a full cell have equal pair readings everywhere by spanning. Give it the basis (6) for that label.

The closed full $R$ cells of label $l$ cover $`K_l`$. Indeed the strict region of $l$ is dense in $`K_l`$ by mixing with a strict winner. The full cells of $Q$ cover the simplex by finiteness and closure. In the open strict region a dense set therefore belongs to full intersections, all with label $l$. Take closures. If $`K_v`$ is nonempty, take a relative interior point in one such covering cell. The other vertex's deficit is affine nonnegative on $`K_v`$ since $v$ wins there. Vanishing at that relative interior point forces it to vanish throughout $`K_v`$. Thus **one** full cell of the same label contains all of $`K_v`$. If empty, take any full cell of that label. This also works when distinct physical points have identical readings.

For each $`i\ge1`$, apply the finite homogeneous cone alternative to $`N_l`$. Write $`c_i(w)=\sum_{l'}\beta_{il'}w^\top(l-l')`$ with nonnegative coefficients on the vertices of $L$. Put $`\alpha=1/g_z(e)`$ and take one common $M$ at least all $`\alpha`$ and all sums $`\beta_i=\sum_{l'}\beta_{il'}`$ for every auxiliary label. With $`u=T^Q_\lambda(q)`$ and $`t_{l'}=T^L_\lambda(l')`$, the actual deficit at $v$ is $`u+t_l`$. The shifted columns are
```math
 \begin{aligned}
 c_0+M(u+t_l)&=\alpha(G_\lambda(z)+u)+(M-\alpha)u+Mt_l,\\[0pt]
 c_i+M(u+t_l)&=Mu+\sum_{l'}\beta_{il'}t_{l'}+(M-\beta_i)t_l .
 \end{aligned}                                                         \qquad (7)
```
The old word and zero-word columns use the supplied $b$ row functions. The $`t_{l'}`$ use at most $`p(n)`$ lift slack functions, with fixed preimages and finite supporting multipliers. This pays every pair, even when losing, without restricting corrections, optimizer changes, hidden width or real coefficient sizes. The lift of $R$ costs at most $`a+p(n)`$. This proves (1). To refine the supervisor's original sum literally, first add its $`H_n`$ to $Q$, charging its lift once and its deficits once in the joint dictionary, then apply (1). This only adds $`p_0(n)`$ to each bound.

For the reverse price take **any** admissible body of lift cost $a'$ and shared width $b'$, with shifts $`M_{vi}`$ and word rows $`F_{vi}`$. Choose one positive $`\gamma`$ dominating $`m_{vx}=\sum_i M_{vi}F_{vi}(x)`$ over all vertices and words. The [dilation identity](../om-kernel-bases/dilation.md) is
```math
 G_\lambda(x)+\gamma T_\lambda(v)
    =\sum_i F_{vi}(x)(c_{vi}+M_{vi}T_\lambda(v))
           +(\gamma-m_{vx})T_\lambda(v).
```
One dictionary of width at most $`b'+a'`$ suffices. The residual scales the fixed lift columns and the scaled body still costs $a'$. Hence $`B\le b'+2a'`$, proving (2). In particular (1) returns all columns after one dilation at total cost at most $`2a+b+3p(n)`$.

The [marker obstruction](../om-kernel-bases/separation.md) concerns a supplied body, even after rechoosing all bases. Adding (3) changes the full cells and their contacts. No small joint solution for that supplied body, bound at counting order, or unrestricted upper or lower improvement for $B$ is inferred. The general argument is by hand. Independent review and priority remain open.
