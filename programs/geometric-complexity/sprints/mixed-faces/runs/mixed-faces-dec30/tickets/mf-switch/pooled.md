# The same separation at the paired upper bound

**SWITCH · author candidate.** Take the [paired outer](../mf-red/paired.md#1-two-pieces-with-independent-choices-of-the-fixed-bank) $`K_2`$ of RED, (1)–(3) at `8d6aef0cda9519b38b63a5a01118a93526c5f044`. Use exactly [the diamonds and the mixed box](neighborhoods.md#1-separation-of-costs) $H$, with $`L=m+2C`$ for the chosen rational recursion. Write $`R_2=K_2+H`$. At balance,

```math
 2pm^2\ \le\ \mathrm{xc}(R_2)\ \le\ 2pm^2+O(D).
```

Yet on the union of all closed balls of radius $`1/(8(m+1))`$ in the price sum norm, $`O_\tau(n^\tau)`$ nonnegative products suffice for **every point of this same body**, for any fixed $`\tau\gt\omega_{\mathbb Q}`$ as in [Neighborhoods](neighborhoods.md). In particular one can use $`\tau=2.38`$. The bound on total size uses independent lifts of the two summands. Appending the tested products as actual inequalities for optimal multipliers costs at most their stated width in addition.

## 1. Total cost

The price $`g=g_0+\delta g_1`$ of [Cost, §2](cost.md#2-when-the-four-vertex-addition-is-paid) exposes the whole active piece. Indeed $`g_1`$ vanishes there by the single-bank output equations, and the guard has a unit gap at $`g_0`$. The active piece contains every one-selector atom. Every parity-zero cell row in [the count](result.md#a-count-after-changing-optimizers) is nonnegative there, since taking $`S=\{j\in G:u_j=0\}`$ in each group of RED (2) and adding gives exactly that inequality. These two properties suffice for the rectangle proof with just this parity. Translate all atom columns by the same point of $`F_H(g)`$, with each diamond at its unique optimum and each box coordinate at $-1$. The additional loss is then zero for **all these rows at once**. This gives $`2pm^2`$ even after replacing the entire lift. The paired upper construction and the $`4pm+2m^2`$ inequalities of $H$ give the reverse bound up to $`O(D)`$.

The one-parity count on $`K_2`$ alone is already in [RED, masks](../mf-red/masks.md) at `7a727ed4a36aaa6705ef7c572cacb35fd9669ea1`. Here the positive face and the common minimizing translate are necessary steps in applying that count to the sum.

## 2. One fractional column

Each active point has weights $`\lambda_j\ge0`$ summing to one, selector-bank entries $`0\le x_{ja},y_{jb}\le\lambda_j`$ and mixed matrix $V$. Bank singles are sums over labels. A mixture need not admit separate product bounds by label. For $`p=m=2`$ use equal weights and each bank entry equal to $`\lambda_j/2`$. Put $`V_{11}=2`$ with all other entries zero. All lower bounds are zero and each label can supply $1/2$ per line in both directions, giving total two. At these bank singles $`K_*`$ would require $`V_{11}\le1/2`$ on the active piece.

Set $`z_{jab}=[x_{ja}+y_{jb}-\lambda_j]_+`$. Define
```math
 W_{ab}=V_{ab}-\sum_j z_{jab}, \qquad
 R_j=\sum_a\min\left(m x_{ja},\sum_b y_{jb}\right),\qquad
 C_j=\sum_b\min\left(m y_{jb},\sum_a x_{ja}\right).
```
Choosing the positive subset at each entry of each group gives $`W\ge0`$. Summing the total equations and using the line bounds gives
```math
 \sum_{ab}W_{ab}\le\sum_j\left(\min(R_j,C_j)-\sum_{ab}z_{jab}\right).       \qquad (1)
```

Use the four states of [Neighborhoods, §§2–3](neighborhoods.md#2-slack-on-a-label). For any array $Z$, let $`\ell_{Z,ja}`$ be the absolute difference of the indicated bank entry from $`\lambda_j`$ times the indicated bit. Write
```math
 \begin{aligned}
 d_{Z,j}&=\sum_a\ell_{Z,ja}+\lambda_j\sum_{a=2}^m
       [\mathrm{side}(Z_{ja})\ne\mathrm{side}(Z_{j1})],\qquad d_Z=\sum_j d_{Z,j},\\[0pt]
 M_Z&=V-(Z^X)^\top y-x^\top Z^Y .
 \end{aligned}
```

**Claim.** Each entry of $`M_Z`$ has magnitude at most $`(m+1)d_Z`$.

To bound (1) for a label, change all indicated sides to the first side while keeping the bits. This costs at most $`\lambda_j`$ in distance per changed site, so the resulting total distance is at most $`d_{Z,j}`$. Suppose the first side is $X$. At bit zero the row cap minus the sum of the row of $`z_j`$ is at most $`m x_{ja}`$. At bit one it is at most $`\sum_b(y_{jb}-z_{jab})\le m(\lambda_j-x_{ja})`$. Thus $`R_j-\sum_{ab} z_{jab}\le m d_{Z,j}`$. When the first side is $Y$ the column bound gives the same estimate for $`C_j`$. Hence $`0\le W_{ab}\le m d_Z`$.

Use the **original** $Z$ for the residual. At a uniform-side label the four scaled product bounds on $`z_j`$ give
```math
 \left|z_{jab}- Z^X_{ja} y_{jb}-x_{ja} Z^Y_{jb}\right|\le d_{Z,j}.
```
At a conflicting label the left side is at most $`\lambda_j`$ by $`0\le z_{jab}\le\lambda_j`$ and $`z_{jab}\ge x_{ja}+y_{jb}-\lambda_j`$. Such a label has $`d_{Z,j}\ge\lambda_j`$. Summing and adding $W$ proves the claim, including zero weights.

## 3. Same factors across the pooled sums

Use $`P_{ja}`$ for the state at a row center and $`U_{ja}`$ for an arbitrary diamond corner. Set $`\rho=\|T\|_1`$ for the mixed price block and $`\sigma=(m+1)\rho\le1/8`$. The row has uniform side within each label so $`d_P=\sum_{j,a}\ell_{P,ja}`$. Let $`h_j`$ be the binary label optimum in [Neighborhoods, (3)](neighborhoods.md#2-slack-on-a-label), and $`h=\max_j h_j`$. For label $j$ call the fixed fields $`A_j`$, the adjusted free fields $`B'_j`$ and the scaled free entries $`v_j`$, exchanging sides and transposing $T$ when necessary. For any active point $c$, direct expansion gives

```math
 \begin{aligned}
 h-w\cdot c={}&\sum_j\lambda_j(h-h_j)
   +\sum_{jb}\left(\lambda_j[B'_{jb}]_+-B'_{jb}v_{jb}\right)\\[0pt]
 &+\sum_{ja}(|A_{ja}|-\sigma)\ell_{P,ja}
   +\sigma d_P-\langle T,M_P\rangle .
 \end{aligned}
```

The first three sums have nonnegative terms and $`O(pm)`$ separated products by the two choices of side and bit. The remaining part is nonnegative by §2. Equality is attained on an optimal binary atom. As before the guard scores at most $1/8$ and there is an atom scoring at least $7/8$. Thus $h$ is the true support.

Write $`E_{ja}=[P_{ja}\ne U_{ja}]`$ and $`E=\sum_{ja}E_{ja}`$. Add $`m\sigma E`$ from the diamond losses to the last part. Its exact expansion is

```math
 \begin{aligned}
 &\sigma d_U-\langle T,M_U\rangle\\[0pt]
 &\quad+\sigma(mE+d_P-d_U)\\[0pt]
 &\quad+\langle(P^X-U^X)T,y\rangle
   +\langle(P^Y-U^Y)T^\top,x\rangle .
 \end{aligned}
```

* For each mixed entry pay the positive and negative price parts against $`(m+1)d_U\mp M_U(a,b)`$ respectively. These $`2m^2`$ products are nonnegative by §2.
* At each site use $`\lambda_j E_{ja}+\ell_{P,ja}-\ell_{U,ja}\ge0`$. For $`a\ge2`$ also use $`\lambda_j(E_{j1}+E_{ja}-[\mathrm{side}(U_{ja})\ne\mathrm{side}(U_{j1})])\ge0`$. The multiplicity used on any site is at most $`m\lambda_j\le m`$. The leftover coefficient of each disagreement depends only on the column and the site. Conditioning on the row state or state pair gives $`O(pm)`$ nonnegative products for the second line including its factor $\sigma$.
* The last two matrix products have entries of $x,y$ bounded by one. Apply [the square completion](neighborhoods.md#4-paying-a-signed-matrix-product-by-squared-disagreements) to each. Together with the earlier withdrawal, they use at most $`(m\sigma+2C\rho)E_{ja}\le LE_{ja}/8`$ at each site, covered by the loss of at least $`3LE_{ja}/4`$. Factor the exact nonnegative remainder by column state as before.

Guard, box, convex extension with **one column per distinct sum** and the lift augmentation are unchanged from [Neighborhoods, §5](neighborhoods.md#5-from-the-factors-to-actual-sums-and-lifts). The constant $C$ and the asymptotic width are the same. This argument covers arbitrary joint perturbations in the displayed prices with flexible multipliers. [RED, radius](../mf-red/radius.md) at `a43f110fe3779b652994747a04c86a705a589c6f` studies affine multipliers for the corrected mixed perturbations on the original outer body, without the changing optimizer in $H$. No optimality of the present radius is claimed.

[pooled.py](pooled.py) checks 15,664 local line and residual bounds on quarter units at $`p=m=2`$. Seven active columns include the point of §2, its relocations and a vanishing weight. Four mixed directions including zero at all 64 tests and all 256 diamond corners give 458,752 exact payment checks with 36 zeros. The script checks the active and diamond terms with the seven-product instance from [payments.py](payments.py). It splits each quarter-unit matrix into the average of two half-unit matrices for the signed products. The independent mixed box term, guard, general proof and asymptotic bound are outside this finite replay.
