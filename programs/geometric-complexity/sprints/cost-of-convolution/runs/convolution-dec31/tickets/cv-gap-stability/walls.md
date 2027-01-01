# Directional errors on three-label walls

**RADON · Author derivation, local part.** This note controls every direction on at most three bit positions with an absolute constant. It uses small projections of the **price space**, retaining all tied labels. It makes no assertion about the gradients of individual linear pieces.

## Model

Let $`n\ge2`$, $`D=n(n+1)/2`$, $`p_i`$ the vector of singles and pair products of a binary word $i$, and $`C=C_n`$ their convex hull. Use one pair of compact nonempty polytope images $R,Q$ before all signed real prices. Charge the inequalities of **both** lifts, allow arbitrary real data, free affine equations, unbounded fibers and complete redesign. There is no randomness. No size, width, conditioning or coefficient bound is assumed.

Write $`h=h_C`$, $`f=h_R-h_Q`$, $F=f-h$ and $`g_f(x,y)=f(x)+f(y)-f(x+y)`$. All unmarked norms are Euclidean. Use every closed ordered domain from [the exact test](../cv-radon/gaps.md), read with [its anchors](../cv-radon/coverage.md) at `9676285ff9568f8a63d7e8e373fd780b59b74c6f`,

```math
 N_{ij}=\{x:p_i\cdot x\ge p_z\cdot x\ge p_j\cdot x\text{ for every word }z\},
 \qquad i\ne j .
```

Assume, including at ties,

```math
 |g_f(x,y)|\le\varepsilon(\lVert x\rVert+\lVert y\rVert)
 \quad(x,y\in N_{ij}),\qquad \varepsilon\ge0. \qquad (1)
```

This is a bound on the difference of the two subadditivity gaps. Since $h$ is linear on each cone, (1) holds unchanged for $F$. Put $`s=4e_{12}+e_1`$ and $`t=4e_{12}-e_1`$. Use the exact anchors

```math
 g_f(s,t)=0,\quad g_f(-s,-t)=1,\quad f(e_a)=1
 \quad\text{for every singleton or pair coordinate }a. \qquad (2)
```

The proof uses only continuity, positive homogeneity, (1) and (2) for $f$. The sum identity for $R,Q$ is never assumed.

**Local bound.** If all nonzero entries of $v$ use at most three bit positions in total, then

```math
 |F(v)|\le 2^{24}\varepsilon\lVert v\rVert. \qquad (3)
```

Restrict the prices to these positions together with the first two bits, at most five in all. The other bits are free. Any pair of distinct restricted labels extends to a pair of full labels and its whole restricted cone embeds in the corresponding full cone. Supports of the target on these directions are unchanged, and both calibrations and all retained axes survive. In the proof of (3), use only the restricted labels and coordinates. There are at least four labels and at most fifteen coordinates. We can take $`\varepsilon\gt0`$ since (3) for zero follows by taking the bound for all positive errors.

## One linear comparison per closed cone

On the intersection of each cone with the unit ball, every two-point convex combination has error at most $`\varepsilon`$ by homogeneity and (1). A convex combination of at most $32$ points has error at most $`5\varepsilon`$. Group them in a binary tree of height five, weighting the errors by the total mass below each node and ignoring zero masses. Each level costs at most $`\varepsilon`$.

The convex hull of the graph there is compact. In the ambient dimension at most sixteen, any of its points uses at most seventeen graph points, by removing affine dependences among positive weights. Every vertical fiber has length at most $`10\varepsilon`$. Separate the hull strictly from its upward translate by $`12\varepsilon`$. For instance the line between closest points gives the separating normal. Its vertical component is nonzero by the common horizontal projection. The separating hyperplane is the graph of an affine functional lying between $f$ and $`f+12\varepsilon`$. Subtracting its value at zero costs at most $`12\varepsilon`$ in absolute error overall, since both deviations are in the same interval. By scaling, for each cone there is a vector $`d_{ij}`$ with

```math
 |f(x)-d_{ij}\cdot x|\le 12\varepsilon\lVert x\rVert
 \qquad(x\in N_{ij}). \qquad (4)
```

This use of convex combinations and separation is classical. Compare [Dilworth, Howard and Roberts, Theorem 1](https://arxiv.org/pdf/math/0011239v1#page=4) on extremal approximately convex functions and [Cabello Sánchez, Castillo and Papini, Proposition 3](https://arxiv.org/pdf/math/0505291v1#page=8) on affine comparison. The calculation above supplies the constants needed here directly.

## A uniform wall test

For three distinct labels $i,k,j$ put $`P=p_i-p_k`$. Take a bit $b$ distinguishing $i,k$ and one further bit so the three labels occupy different corners of their square. This is possible by separating the two labels agreeing at $b$. For an arbitrary tested coordinate $a$, keep these two bits and those used by $a$, at most four altogether. Set

```math
 v=e_a-(P_a/P_b)e_b .
```

Then $`P_b=\pm1`$, $`P\cdot v=0`$, $`\lVert v\rVert\le2`$ and the range of its scores is at most two.

On the selected square prescribe scores $0,0,-14,-7$ at the corners of $i,k,j$ and the unused corner, respectively. A constant, the two bits and their product suffice. On each occupied corner add minus the Hamming distance from the other retained bits of the top label there, or plus the distance from those of the bottom label there. The distance terms are affine in the remaining bits. Extend their coefficients, including constants, affinely in the two square bits from the three occupied corners. This gives a quadratic score. At the unused corner each bit contribution has magnitude at most three, by the affine square relation. There are at most two contributions. Thus after discarding the constant, the score vector $w$ has top labels $i,k$ and bottom label $j$, with at least unit gap against every other retained pattern at each end. The bits outside this test remain free.

The two square singleton coefficients have magnitude at most $14+4$, the square product at most $21$. For each further bit the singleton coefficient is at most three in magnitude and its two mixed coefficients are at most two each. Hence

```math
 \lVert w\rVert^2\le 2(18)^2+21^2+2(3^2+2\cdot2^2)\lt 34^2 .
```

Both $`w\pm v/2`$ belong to $`N_{ij}\cap N_{kj}`$ and have norm at most $35$. The endpoints may gain extra ties. Applying (4) on both sides and subtracting gives

```math
 |(d_{ij}-d_{kj})\cdot v|\le4\cdot12\cdot35\varepsilon .
```

Taking the slope from coordinate $b$ and using this for every $a$ gives, with $`A=2^{11}\varepsilon`$,

```math
 \begin{aligned}
 \lVert d_{ij}-d_{kj}-a_{ik;j}(p_i-p_k)\rVert_\infty&\le A,\\[0pt]
 \lVert d_{ij}-d_{il}-b_{jl;i}(p_l-p_j)\rVert_\infty&\le A .
 \end{aligned} \qquad (5)
```

The second line reverses the signs of the wall prices. In each line the three labels are distinct. Choose the distinguishing bit independently of the orientation of the edge. The slopes are then unchanged on reversal.

## Quantitative agreement of the slopes

Distinct unoriented chords of the binary labels are nonparallel. The single differences determine every changed bit after orienting equally, and a product with a changed bit determines each unchanged bit. Any nonzero proportionality would have magnitude one. Thus any two distinct unoriented chords have a nonzero integral minor of order two. If a linear combination has maximum norm at most $L$, each scalar coefficient has magnitude at most $2L$ by this minor, since all entries are in $`\{-1,0,1\}`$.

* Sum around a triangle in a fixed column of (5). After eliminating its third chord the two coefficients are differences of slopes. Their magnitudes are at most $6A$ by the minor bound with $L=3A$. Thus two edges sharing a vertex differ in slope by at most $6A$ and any two edges in that column by at most $12A$. The same holds in a row.
* Compare the two orders of differencing on a rectangle of four distinct labels. The combination of $`p_i-p_k`$ and $`p_l-p_j`$ has coefficients $`a_{ik;j}-a_{ik;l}`$ and $`b_{jl;k}-b_{jl;i}`$, with maximum norm of the combination at most $4A$. Thus each coefficient has magnitude at most $8A$. For any two columns there exist two rows avoiding both labels. Comparing through their common edge bounds the diameter of **all** column slopes by $`12A+8A+12A=32A`$. The same bound holds for all row slopes.
* Take the midranges $`\alpha,\beta`$ of column and row slopes respectively. Along each edge of the array the residual $`d_{ij}-\alpha p_i+\beta p_j`$ changes by at most $17A$ in maximum norm. Every two entries off the diagonal are at most three edges apart. One can use a common row different from the two column labels. The coordinatewise midranges of the residuals give a vector $d$ with error at most $26A$ everywhere.

Using (4), $`12\varepsilon+26A\le2^{16}\varepsilon=:E`$ and coverage by the closed cones, we have

```math
 |f(x)-d\cdot x-\alpha h(x)-\beta h(-x)|\le E\lVert x\rVert_1 .\qquad (6)
```

The [two-bit scores](../cv-radon/gaps.md#exact-price-theorem) at $s,t,s+t$ are $0,0,0$ for the first bit zero, $1,-1,0$ for $10$ and $5,3,8$ for $11$. So the target gaps are zero forward and one in reverse. The three one-norms sum to $18$. By (2) and (6), $`|\beta|,|\alpha-1|\le18E`$. Each target axis has upper endpoint one and lower endpoint zero, hence $`|d_a|\le19E`$. Since both supports are bounded in magnitude by the one-norm,

```math
 |F(x)|\le(1+19+18+18)E\lVert x\rVert_1
 \le224E\lVert x\rVert\le2^{24}\varepsilon\lVert x\rVert .
```

This proves (3) in the indicated small coordinate spaces. In particular the wall estimates concern one linear comparison on each cone. Taking derivatives of (1) at a nonzero price could instead divide a fixed error by an arbitrarily short displacement.

## Verification boundary

[Walls.lean](Walls.lean) checks the two-by-two minor inequality, subtraction at the two wall prices and the calibration bound. All three declarations print only `propext`, `Classical.choice` and `Quot.sound`. [walls.py](walls.py) checks the prescribed scores, coefficients and both tangent signs for two, three and four bits after relabeling the distinguishing positions. It returned $16$, $128$ and $1024$ wall patterns respectively and $384$, $12288$, $327680$ signed comparisons. The general geometric steps and propagation on the array are hand arguments. No independent verdict or priority claim.

From the repository root with Lean 4.19.0 and adjacent Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`,

```sh
d=programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-gap-stability
python3 -B "$d/walls.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Walls.lean")
```
