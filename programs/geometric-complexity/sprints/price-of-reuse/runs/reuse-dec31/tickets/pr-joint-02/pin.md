# Fixing mixed directions by changing the whole factorization

**JOINT · [slack](../../../../../../OBLIGATIONS.md) · author argument.** I test the [scalar cost (22)](../pr-joint/scalar.md) at `5248b34bde97` on all negative components of scaled DESIGN. One paid replacement works over the complete tree. At an old positive position loose over a terminal face, it installs any specified sums of binary differences in the mixed readings, within the stage budget below. The new readings are forced even by the supervisor's [grouped equations (1)](../../reports/2026-12-31-140500-ray-payments.md) at `b5ed0993914a` with these averaged payments. The cost is constant per old position. This changes the physical list. It gives no upper estimate for the length on the original list or for the number of affine coefficient appearances in a different test.

## 1. Bodies, end columns and price rows

Use the [sprint model](../../../../SPRINT.md), including real coefficients, arbitrary redesign, free equations, affine output, unbounded fibers and all real prices. Take any pair $Q$, $`R=Q+C_n`$ of widths $a,b$ with $`a+b\le n^3`$. The dimensions are $`d=2\lfloor n/6\rfloor`$, $`m=\lfloor n/3\rfloor`$, $`r=\lceil\log_2(d+1)\rceil`$ and $`t=\lfloor n/(3r)\rfloor`$. Work for sufficiently large $n$. Take any polynomially bounded integer $`L\ge1`$. Add to both bodies $L$ copies of each of REGISTER's $td$ segments

```math
 M[0,g_{hi}],\qquad g_{hi}=E_{u_{h,1}}/2+E_{i,u_{h,0}} .
```

The register bits have weights two and one respectively. Denote the bodies by $`Q_0,R_0`$ and widths by $`a_0=a+2Ltd,\ b_0=b+2Ltd`$. With $`T=A\cdot x-u_h`$, the reading $`F_j=T(T+1)/2-Ty_j`$ prices this direction at $`1/2-A_i`$, the close $`G=T^2`$ at $`2-2A_i`$. Other stages price it at zero. The optimizing segment parameter is $`A_i`$ after its stage starts, with sufficiently large positive cumulative multipliers. Product lifts and product duals suffice.

Use the preliminary padding of [ENERGY](../pr-energy/tilt.md) at scale one, then [DESIGN](../pr-design/adaptive.md) at `42d91187e36a` with $`\lambda=n^9`$.

```math
 \begin{aligned}
 Q_1&=Q_0+R_0,&R_1&=2R_0,\\[0pt]
 Q_*&=Q_1+\lambda R_1=Q_0+(1+2\lambda)R_0,& R_*&=(1+\lambda)R_1=2(1+\lambda)R_0 .
 \end{aligned}                                                        \qquad (1)
```

Thus $`R_*=Q_*+C_n`$. The starting lifts in (1) use $`a_0+b_0`$ and $`b_0`$ inequalities. For a price $w$ let $`d_w(v)=w\cdot v-\min_{u\in Q_*}w\cdot u`$. Use the whole ordinary tree with one fixed payload order. At each step add a sufficiently large multiple of the preceding price to the new reading, retaining the successive minimizing face. There are finitely many nodes and bodies. A sufficient ratio at each transition follows by testing vertices outside the preceding face. The faces and terminal optimizers depend only on the successive readings. Redundant copies of a price may be labeled separately.

For every leaf $V$ choose any terminal optimizer $`q_V`$ of $`Q_0`$. In the lift of $`R_0`$ choose a terminal preimage with **positive slack simultaneously on every position not tight throughout that lifted face**. Average finitely many witnesses, one per loose position. Write $`\rho_V`$ for its output. This is a single choice across all the prices. The optimizer in $`Q_1`$ is $`q_V+\rho_V`$. Use all the matched component labels of DESIGN, with data empty or singleton at zero or unit payload and also data pairs at zero payload. In the word image $`c=c_V(X,y)`$ each register reads the appropriate count. Use the outputs

```math
 v_{Vc}=(1+\lambda)(q_V+\rho_V)+\lambda c
       =q_V+(1+\lambda)\rho_V+\lambda(q_V+c).                         \qquad (2)
```

Indeed $`q_V+c\in R_0`$ wins the leaf since all its target readings vanish. Use the indicated convex mixture in the scaled $`R_0`$ factor. The old slack $`z_\ell`$ at each of its $`b_0`$ positions is strictly positive on **every** component of $V$ when loose there and zero throughout otherwise. Use the same old $`Q_0`$ preimage across this grid. Retain the uniform average, all genuine vertices, all other points, repeated outputs as separately fixed labels and every translated word on the positive side. No column can depend on the row.

## 2. Four histories and seven private rows

For each $`\ell\le b_0`$ and $`\sigma\in\{0,1\}`$ use a separate block. Its distinguished column set $`\Gamma`$ consists of the components (2) at leaves where $`\ell`$ is loose and $`V_{t,i_0}=\sigma`$, for one fixed guard coordinate $`i_0`$. The two sets per position are disjoint. A leaf can belong to many blocks. For each block choose four histories. Their first masks $`P^1,P^2,P^3,P^4`$ have common bits except for a pair running through $`00,01,10,11`$, so

```math
                          P^1-P^2-P^3+P^4=0 .
```

Use different remaining bits for each block. There is room since $`2b_0\le 2^{d-2}`$ eventually. Each private history starts at a **distinct first child**. Every node on it is the same node for all other paths that share that prefix. No choice below prescribes two values at such a node.

At each intermediate stage $`2\le g\le t-1`$ choose arbitrary masks $`a_g,b_g`$, and a vector of increments $`p_{gj}\in[0,1]`$, $`1\le j\le m-1`$. Use masks $`a_g,a_g,b_g,b_g`$ respectively. The four last masks are identical with bit $`i_0`$ opposite to $`\sigma`$. Use the first $`m-1`$ payload rows of that last stage, then its final payload. Denote the latter cumulative prices by $`w_i`$ and the immediately preceding prices by $`w^-_i`$, so $`w_i=\theta_i w^-_i+F_m`$ for the appropriate last mask.

In the expansion of each $`w_i`$ in elementary readings, use common decreasing weights, the last weight one. Increase just the weights of the intermediate $`(g,j)`$ by $`p_{gj}`$ on histories one and three. This is legal. Choose the common weights backwards with enough room that even increasing any denominator by one leaves each successive ratio sufficiently large. Consecutive ratios are the multipliers of the preceding cumulative prices. Their products give exactly the prescribed weights. All other branches inheriting any of these prefixes use those same prefix prices, and choose their remaining ratios large enough. This construction chooses the tree before testing any path.

Define column functions on $`\Gamma`$ by

```math
              W_i=\theta_i d_{w^-_i},\qquad C_i=d_{w_i}-W_i .
```

For $`i=1,2,4`$ the function $`C_i`$ is strictly positive there for one common sufficiently large $M$. To see this, evaluate $`C_i`$ as the elementary last reading on the column minus that reading at a minimizer of $`w_i`$ which also minimizes $`w^-_i`$. The guard at $`(t,i_0)`$ contributes at least $`(2+2\lambda)M/2`$ since both copies in (1) use the opposite endpoint on the component. The other segment contributions are nonnegative. Bound the old contribution below by minus the width of $`Q+(1+2\lambda)R`$ at this elementary reading. Choose $M$ before cumulative pricing using the maximum of these finitely many old widths. For example $`M=1+2\max\mathrm{width}`$ suffices. This estimate uses no bound on a cumulative width. Outside $`\Gamma`$ we will not subtract these losses.

Take positive constants $`\epsilon,\delta,\gamma`$ in this order, separately per block. On $`\Gamma`$ put

```math
 \begin{aligned}
 U_1&=C_1-\epsilon W_1,& U_4&=C_4-\epsilon W_4,\\[0pt]
 J&=U_1+U_4+\epsilon W_2+\epsilon W_3,&
 Z&=\gamma(C_2-\delta J).
 \end{aligned}                                                        \qquad (3)
```

Take $`\epsilon`$ small enough for both $U$ values to be positive, then $`\delta`$ for $`C_2-\delta J`$ positive, then $`\gamma`$ for $`0\lt Z\le z_\ell`$. This is possible on a finite list with strict margins. On an empty list the constants may be one. Set all four $W$, both $U$ and $Z$ to zero on other generating or separately labeled columns. Each of seven rows has one more nonnegative position $`O_w`$ with right entry zero on $`\Gamma`$ and $`d_w`$ elsewhere. Use the following complete nonnegative expressions **instead of the old duals on just those seven rows**.

```math
 \begin{aligned}
 d_{w^-_i}&=W_i/\theta_i+O_{w^-_i} &&(i=1,2,3,4),\\[0pt]
 d_{w_i}&=(1+\epsilon)W_i+U_i+O_{w_i} &&(i=1,4),\\[0pt]
 d_{w_2}&=W_2+\delta J+ Z/\gamma+O_{w_2}. &&
 \end{aligned}                                                        \qquad (4)
```

The right sides agree with the true losses by (3) or the off-list residuals. In particular the coefficient of $`W_2`$ in the last row includes the additional $`\delta\epsilon`$. The final row $`w_3`$ retains the old rule. The only replaced rows are at steps $`m-1,m`$ of stage $t$. The special prices, including $`w^-_i`$, still have their original numerical values at every descendant and cross.

## 3. Physical implementation

In the true negative product replace each old inequality $`z_\ell\ge0`$ of the scaled $`R_0`$ part by a nonnegative residual $`z'_\ell`$ and impose the equation

```math
                  z_\ell=z'_\ell+Z_{\ell,0}+Z_{\ell,1}.                \qquad (5)
```

Adjoin nonnegative variables for the fourteen new positions per block, including $Z$, and the free equations (4) on the actual output. Keep all old equations and the entire $`Q_0`$ part. There are $`a_0+b_0+28b_0`$ negative and $`b_0`$ positive inequalities, totaling

```math
                              a_0+30b_0 .                              \qquad (6)
```

Every point has a preimage. One can take all the new variables except the off-list residuals zero and put the true gaps there. For the labeled components use (3)–(5) simultaneously. Only one $Z$ per old position can be positive at a label and it fits under that position. Use their actual averages on averaged columns, including the averages of $`O_w`$. Coincident labels can use the same chosen preimage when the choice is the same, or separately indexed preimages. On all other outputs, the preceding zero choice or fixed convex mixtures suffice. Conversely (5) implies all old inequalities. The projection is exact at **every real objective**. On ordinary rows the old multiplier at $`\ell`$ multiplies all three positions of (5). On the seven special rows use (4), valid optimal certificates by attainment. There is no extra charge for the number of histories. Both lifts retain the genuine vertices and every losing column, including the old loss. On the whole joined list take the two true factorizations extended by zeros to the other block.

This uses the same principle as [the earlier transfer](../pr-joint/transfer.md) at `ee30f34b4f48`. The [full-matrix comparison](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-check/review.md) at `b1bf8cbb3f80` requires facet coverage in addition to generating columns to infer exact projection from the table alone. Here (5) keeps the true system. A chosen nonnegative list for sampled rows alone would cost its entire width again if adjoined to a true lift without replacing any inequalities.

## 4. What the mixed equations force

Use the four signs $`+,-,-,+`$ on $`(\{i\},e_j),(\{i\},0),(\varnothing,e_j),(\varnothing,0)`$ to define $`\Delta_{ij}`$. Use $`\Delta_{:j}`$ for the data vector. No rescaling is included yet. At each active end of a block every off-list residual in that block has average zero and hence zero mixed entries. Also $`\Delta_{:j} C_i=0`$ for $`j\ne m`$ because only the last payload occurs in the elementary difference. In (4) the first four equations thus fix the mixed $W$ entries, the next two force the mixed $U$ entries and the last forces the mixed $Z$ entries. Explicitly for $`j\lt m`$,

```math
 \begin{aligned}
  \Delta_{:j} Z
    &=\gamma\delta\epsilon\,\Delta_{:j}(W_1-W_2-W_3+W_4)\\[0pt]
    &=\gamma\delta\epsilon\lambda
                      \sum_{g=2}^{t-1}p_{gj}(b_g-a_g).                 \qquad (7)
 \end{aligned}
```

Indeed the mixed contribution from a stage with mask $A$ to the elementary $j$ reading on (2) is $`\lambda(V_g-A)`$, from $`-Ty_j`$. The close contributes zero. The first masks cancel by the rectangle identity. The last masks agree. Every common weight on an intermediate stage cancels between equal masks. The two increments at that stage leave precisely the difference in (7). This holds on the whole grid, including all earlier register values fixed by the terminal history.

The derivation also holds for any auxiliary signed matrices satisfying the same mixed equations and vanishing on positions of zero average. In particular consider the [supervisor's normalized groups](../../reports/2026-12-31-140500-ray-payments.md#one-dictionary-chosen-before-the-path). A feasible group vector $`D_g`$ can be distributed back to its members as $`\bar z_\ell D_g/y_g`$ in the original units, with $`y_g=\sum_{\ell\in g}c_\ell\bar z_\ell`$ and $`c_\ell`$ the multiplier column maximum. Take zero when $`y_g=0`$, since then the group vector is forced zero. This preserves every mixed equation and vanishes on individual zero averages. If a slot $Z$ is used at an ordinary row, its left column has its private $`w_2`$ entry and an ordinary entry. No other column with the latter entry is used at that private row. It is a singleton group. The prescribed minimizer must therefore contain (7) there up to the stipulated normalization. The full list of private rows matters. Deleting those equations could remove this constraint. The old residual $`z'_\ell`$ in (5) is free to carry the balance of the old mixed reading. The construction pins neither its value under all auxiliary changes nor the lift under another redesign.

## 5. Verification and status

[Pin.lean](Pin.lean) checks the overlap identity for two nonnegative columns, (5) at one price, the three nontrivial identities of (4), forced recovery from the signed mixed equations, and the sum over coded stages. Lean 4.19.0 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` at trust zero reports only `propext`, `Classical.choice` and `Quot.sound` for all five. [Exact replay](pin.py) checks 25,088 private entries, 256 coded coordinates, 28,672 old contributions and 192 overlap identities. The test uses separate small bank sizes, four blocks, a nonconstant old segment and columns outside each block. It checks the algebra, with strictness tested on the named segment positions. The geometry, width, asymptotic availability of tags and interpretation of the group minimum are hand arguments. No independent verdict or priority claim.

```sh
p="$PWD/programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-joint-02"
python3 -B "$p/pin.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "$p/Pin.lean")
node graph/github_math.cjs "$p/pin.md"
```
