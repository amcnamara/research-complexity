# What aspect ratios cost

Use the [square sign notation](square.md). Define two ranks of a real matrix subspace $`E\subseteq\mathbb R^{m\times j}`$ by

```math
 \rho=\max_{z\in\mathbb R^j}\dim\{Wz:W\in E\},
 \qquad
 \eta=\max_{v\in\mathbb R^m}\dim\{W^\top v:W\in E\}.
```

They need not be attained on sign vectors. With $`d=\dim E\gt0`$, $L$ readings and uniform sign mean $s$, one can use

```math
               q_*=\max\{\rho,\eta,\lceil L/d\rceil\}
```

in [equation (1)](square.md) at a factor of two in cost. In particular the following two estimates for **all** sign schemes are each equivalent to the full square worst-case sign milestone and sufficient for the grid milestone.

```math
 \begin{aligned}
 d&=O(s\sqrt{q_*}),\\[0pt]
 d^3&=O(s^2 L)\quad\text{whenever }L\ge d\max\{\rho,\eta\}.
 \end{aligned} \qquad (10)
```

For the second criterion, pad the bank to $`L'=\max\{L,d\rho,d\eta\}`$ with unused readings if needed. This is a comparison between universally quantified inequalities. No such padding at the original grid size is needed for sufficiency since the full square can use exactly $`u^3`$ slots. The first criterion follows from the sign milestone by the crop below and (1), and gives the second since $`q_*\le2L/d`$ in the stated range.

## Simultaneous recovery after reducing the shape

For a maximum-rank $z$, choose $`\rho`$ coordinate rows $I$ injective on $Ez$. The same rows see all of $E$. Indeed for every $w$ the map $`W\mapsto(W(z+tw))_I`$ still has rank $`\rho`$ for small real $t$, by persistence of one nonzero minor. Its kernel equals that of $`W\mapsto W(z+tw)`$ since projecting cannot increase rank and $`\rho`$ is maximal. Thus a matrix whose entire rows in $I$ vanish kills $z$ and $`z+tw`$ for some nonzero $t$ for every $w$. It is zero.

Apply this argument to the transpose of the **restricted** space to retain at most $`\eta`$ columns. Its maximum cannot increase since the retained row tests extend by zeros. The resulting rectangle still has dimension $d$, in particular $`d\le\rho\eta`$. Store the old readings using the linear inverse on the image. With one fixed fill of the discarded signs, average the costs of a request and the request negated on just the retained rows. Some fill gives mean sum at most $`2s`$. Half the answer difference cancels the discarded rows. Keep only the retained outputs. This proves the asserted crop. The same proof applies to any uniform centered digit alphabet, so [equation (7)](digits.md) can use $`\max\{2,\rho(F),\eta(F),\lceil L/e\rceil\}`$ for the projected space $F$ at a factor two.

**Independent pivot choices fail.** For the three-dimensional space of skew matrices of order three, both ranks are two. Taking the last coordinate vector in each maximum independently permits the first two rows and first two columns. Their intersection sees just one dimension. After retaining the first two rows, taking columns two and three sees all three dimensions. Projection to one direction and recovery of an entire matrix require different tests.

[Crop.lean](Crop.lean) checks injectivity of the projected evaluations assuming a separating linear family, a rank cap and an independent projected tuple at one parameter. The two printed declarations have only the three standard axioms in the [replay](formal.md#replay) with `Crop` added. The row and column instantiation and the cost argument are by hand. [shape.py](shape.py) checks the skew example and 568 successive pivot choices in 560 presentations by two or three distinct nonzero binary matrices of shape $`2\times2`$. The parameter grid $`\{0,1,2\}^2`$ detects the peak ranks by interpolation on minors of degree at most two.

## A shape-free consequence and its limit

For all these schemes one has the unconditional estimates

```math
 \rho\le s+H(J)\le s\big(1+\log_2(\mathrm e L/s)\big),
 \qquad \eta\le 2s,\qquad
 d\le 2s^2\big(1+\log_2(\mathrm e L/s)\big), \qquad (11)
```

where $J$ is the random set of distinct indices used, $H$ is Shannon entropy in bits and $`\mathrm e`$ is Euler's number.

For the first, fix a maximizing $z$. The map from real requests $x$ to the scalar functional $`W\mapsto x^\top W z`$ has rank $`\rho`$. All words using list $A$ land in a span of dimension at most $`|A|`$. Its inverse image has dimension at most $`m-\rho+|A|`$ and hence contains at most $`2^{m-\rho+|A|}`$ sign words by pivot projection. The conditional entropy bound and $`m=H(J)+H(x\mid J)`$ give the result. The sum of the binary entropies of the membership indicators is at most $`L H_2(s/L)`$ by concavity, giving the last entropy bound.

For the second, choose a nonzero order-$`\eta`$ minor of the matrix of $`W\mapsto W^\top v`$ as a polynomial in $v$. At rank $k$ it vanishes to order at least $`\eta-k`$, by multilinearity in columns. The mean order on the sign cube is at most $`\eta/2`$, as in [Dvir, Kopparty, Saraf and Sudan, Lemma 8, p. 9](https://www.math.toronto.edu/swastik/multiplicities.pdf#page=9). Indeed for a nonzero polynomial of degree $D$ with last-variable degree $a$, its leading coefficient has degree at most $`D-a`$. At fixed preceding signs translate those variables and select a lowest-degree monomial of the translated leading coefficient. Its coefficient in the full polynomial has last-variable degree $a$. At each last sign the total order is at most this monomial's degree plus that coefficient's univariate order there. Average the two root orders and induct from constants to get $`D/2`$. Thus mean rank is at least $`\eta/2`$, and each list pays at least its answer rank. Combine with the crop for the last assertion.

The [previous sign completion argument](https://github.com/amcnamara/research-complexity/blob/bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/reports/2026-12-31-sign-completion.md) already uses that mean rank estimate. The [affine selection calculation](https://github.com/amcnamara/research-complexity/blob/bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/reports/2026-12-31-affine.md) uses the related maximal-rank perturbation. Here successive coordinate restriction preserves the entire data dimension. Substitution into (10) would give the shape-free estimate

```math
        d=O\!\left(s^{3/2}\sqrt{1+\log_2(\mathrm e L/s)}
                      +s^{2/3}L^{1/3}\right). \qquad (12)
```

Indeed use (11) if a shape rank dominates and rearrange $`d\le C s\sqrt{2L/d}`$ otherwise. Merely substituting $`d=u^2,L=u^3`$ into (12) allows $`s=u^{4/3}`$. In contrast, (10) retains both shape ranks equal to $u$ on those square data. This is a loss in a deduction, without an example of such a cheap scheme.

## How weak can the numerical test be?

For an estimate $`d\le C s^\alpha L^\beta`$ with $`\alpha\gt0,\beta\ge0`$, direct substitution on the square forces $`s=\Omega(u^{(2-3\beta)/\alpha})`$. Thus the milestone needs only $`3\beta+3\alpha/2\le2`$ in this substitution. Two boundary estimates are $`d=O(sL^{1/6})`$ and $`d^3=O(s^2L)`$. Neither unrestricted estimate follows here. Replicating a fixed scheme on disjoint diagonal blocks multiplies $d,L,s$ by the same integer, so a universal monomial estimate needs $`\alpha+\beta\ge1`$. When $`\beta=0`$, the scalar one-block table with $`m=d,j=1,L=2^d,s=1`$ defeats every such estimate.

An additive residual of $`(1-\delta)u^2`$ with fixed $`\delta\gt0`$ on the full square leaves the same power threshold. At equality in the exponent test, a growing multiplicative logarithm in the right side need not suffice. For example the formal profile $`s=u^{3/2}/\log_2 u`$ satisfies $`u^2=s (u^3)^{1/6}\log_2 u`$. No realization of this profile is assumed.

Unbalanced directions matter even with full rectangular data. Take $`u=t^3`$, $`d=u^2`$, $`L=u^3`$ and shapes $`t^4\times t^2`$ or $`t^2\times t^4`$. Both have $`q_*=t^4`$. Estimate (10) gives order $`t^4`$ in place of the square's $`t^{9/2}`$. The second criterion in (10) requires padding to $`t^{10}`$, beyond the original $`t^9`$ labels, with precisely that loss. The examples compare guarantees without asserting optimality.

Finally for a full rectangle of $m$ rows partitioned into equal blocks of width $a$ dividing $m$, the [sign table](../../../../TRANSFER.md) has $`d=mj`$, $`s=d/a`$, $`L=2^a d/a`$. Hence the loss $`d/s`$ can grow logarithmically, even for $j=1$ and polynomial storage with $`a\asymp\log m`$. A loss controlled only by the smaller side fails. For this table $`L/d=2^a/a`$, so (10) allows the example. The [checked full-grid upper rate](https://github.com/amcnamara/research-complexity/blob/bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-check-address/review.md) also permits no lower target growing faster than $`u^2/\log u`$. Its complete grid dictionary induces full-rank sign recovery with at most twice that cost.
