# Both banks force a quadratic space of nonlinear differences

**INTERSECT · author candidate · 30 December 2026.** [Experiment](../../../../SPRINT.md) · [Faces obligation](../../../../../../OBLIGATIONS.md) · [Parent relation model](../mf-relations/relations.md) and [residuals (18)](../mf-relations/fibers.md) at `e99c5c0e7f032c51412f8de35670a33bd8e1228f`. Starting main `ba08a68c49d8c72f9453cff3d3b0f2b642d57ad6`.

## Statement

Keep the value-preserving relaxation, all displayed coordinates, binary atoms and tests, and a single section of a real lift with $b$ inequalities before testing. Free equations, affine output and unbounded fibers are allowed. At each test the available slots $I$ are those zero at all chosen winning preimages. The relation requirement is that every linear dependency among those slack columns holds with the same coefficients among the mixed readings. Equivalently a common linear map on the available coordinates reads all the mixed entries on all atoms. We only use its restriction to one-selector atoms. At label $j$ write $`z_j(x,y)\in\mathbb R^b`$ for the full slack column and $`\pi_I`$ for coordinate restriction. The same $V$ for all labels satisfies

```math
 V\pi_I z_j(x,y)=
 \begin{cases}
 (x-q_j)y^\top & B_j=X,\\[0pt]
 x(y-q_j)^\top & B_j=Y .
 \end{cases}                                                           \qquad (1)
```

Let $`K_j`$ now be the span of **both** families of residuals. For each fixed left word take

```math
 z_j(x,y)-z_j(x,0)-\sum_{a=1}^m y_a\big(z_j(x,e_a)-z_j(x,0)\big),        \qquad (2)
```

and include the counterparts fixing the right word. All these vectors lie in the kernel of **every** $`V\pi_I`$ by (1). The section is never changed. For slot $i$ let $`\alpha_{ij},\beta_{ij}`$ be the fractions of left and right words respectively occurring at some positive entry of that slot at label $j$. Set $`h_{ij}=(\alpha_{ij}+\beta_{ij})/2`$. No rectangle equality is assumed for the support.

**Local theorem.** Write $`d=m^2`$. Fix $`C\ge1`$. For sufficiently large $m$, at any test and any label satisfying

```math
                         \sum_{i\in I}h_{ij}\le C m^{3/2},                \qquad (3)
```

there are constants $`c,\tau,B\gt0`$ depending only on $C$ such that, for

```math
 P_j=\{i\in I:h_{ij}\le B/\sqrt m,\ \alpha_{ij}\beta_{ij}\ge\tau^2/m\},
```

one has

```math
       \dim\big((\pi_I K_j)\cap\mathbb R^{P_j}\big)\ge c d .             \qquad (4)
```

Here $`\mathbb R^{P_j}`$ means the coordinate subspace inside $`\mathbb R^I`$. The order of projection and intersection matters. The original vectors may have other entries outside $I$. Within $`P_j`$ **both** densities are between $`\tau^2/(2B\sqrt m)`$ and $`2B/\sqrt m`$. Its size is at most $`Cd/\tau`$. In particular (4) improves the [one-orientation bound (19)](../mf-relations/fibers.md) of order $`m^2/\log m`$ to order $`m^2`$ when both families are counted together. We prove a lower bound on the dimension of their sum and do not require independence of the two families.

## A rank estimate with Boolean coefficients

Let a matrix with affine entries in independent uniform Boolean variables have a nonzero minor of size $l$ as a polynomial. Then the expected rank of the submatrix of that minor is at least $`l/2`$. Indeed the determinant has degree at most $l$. At a point of rank $r$, its order of vanishing is at least $`l-r`$. Expand by columns about that point. Any term using fewer than $`l-r`$ perturbed columns retains more than $r$ constant columns and vanishes. The multiplicity bound of [Dvir, Kopparty, Saraf and Sudan, Lemma 8, v2](https://arxiv.org/pdf/0901.2529v2#page=9) gives mean order at most $`l/2`$ on the Boolean grid, over the reals as well.

For completeness, write a nonzero polynomial of degree at most $l$ in its last variable, of degree $s$ there. Its leading coefficient has degree at most $`l-s`$ in the other variables. At fixed earlier coordinates let that coefficient have order $t$. In an expansion around those coordinates choose a monomial of degree $t$ witnessing this order. Its coefficient as a polynomial in the last variable has degree $s$. At either last bit the full order is at most $t$ plus that coefficient's order there. The two univariate orders sum to at most $s$. Induction from nonzero constants proves the mean bound.

We will use the following application to any fixed linear map $`M:\mathbb R^{m\times m}\to\mathbb R^I`$. Suppose on some coordinates $L$ it has rank at least $`15d/16`$. For $`1\le R\le m`$, take independent uniform binary vectors $`x_t,x'_t`$ for $`1\le t\le R`$. On some **fixed** set $`Q\subseteq L`$ of $`l\ge15Rm/16`$ coordinates the map

```math
 (y_t)_{t=1}^R\ \longmapsto\space
          \pi_Q M\left(\sum_{t=1}^R (x_t-x'_t)y_t^\top\right)            \qquad (5)
```

has expected rank at least $`l/2`$. To see this, take $`15d/16`$ or more independent input columns on the restriction to $L$, indexed by matrix entries. Some $R$ rows of the input matrix contain at least $`15Rm/16`$ of them by averaging. Specialize $`x_t`$ to those unit vectors and $`x'_t`$ to zero. This witnesses a nonzero minor on some such $Q$. Apply the preceding estimate before seeing any draws. No tensor structure of the coordinates of $M$ is required.

## A support estimate with arbitrary real values

For $`0\lt u\le1/2`$ put $`\phi(u)=u\log_2(2e/u)`$ and $`\phi(0)=0`$. Let $Y$ be a uniform Boolean vector independent of a finite random variable $X$. Suppose an affine function of $Y$ of linear rank $`\rho(X)`$, chosen according to $X$, always lies in a subspace of dimension at most $`k+|S|`$ specified by $X$ and a random subset $S$ of a finite list. The subset can depend on all the inputs. If each item $i$ has inclusion probability at most $`u_i\le1/2`$, then

```math
                \mathbb E\rho(X)\le k+\sum_i\phi(u_i).                 \qquad (6)
```

For each $X$ and subset $s$, the conditional probability of $`S=s`$ is at most $`2^{k+|s|-\rho(X)}`$. The affine inverse image has codimension at least $`\rho(X)-k-|s|`$ and pivot coordinates bound its Boolean intersection. Use the product probability $`q(s)`$ with independent inclusion rates $`u_i`$, omitting items with zero upper bound. Then

```math
         \mathbb E\big[2^{\rho(X)-k-|S|}q(S)\mid X\big]\le1 .
```

Take the unconditional expectation and use concavity of the logarithm. Each summand in the resulting cost $`\mathbb E[|S|-\log_2 q(S)]`$ is increasing in its marginal inclusion probability. At probability $`u_i`$ it is at most $`\phi(u_i)`$ by $`-(1-u)\ln(1-u)\le u`$. This proves (6) without conditional bounds on the inclusion probabilities.

## Removing the coordinates outside the proposed support

Suppress the label index and write $`z=\pi_I z_j`$, $`K=\pi_I K_j`$, $`P=P_j`$ and $`O=I\setminus P`$. Choose a linear map $`F:\mathbb R^O\to K`$ which lifts every vector in $`\pi_O K`$ to a preimage in $K$. Extend by zero on a complement. With $`G=1-F\pi_O`$ we have

```math
       VG=V,\qquad G K=K_0=K\cap\mathbb R^P .                           \qquad (7)
```

Define a linear $M$ by its values on the matrix units, using the mixed difference

```math
 M(E_{ab})=G\big(z(e_a,e_b)-z(e_a,0)-z(0,e_b)+z(0,0)\big).
```

Then $`VM`$ is the identity by (1). Also, writing $`\Delta z=z(x,y)-z(x',y)-z(x,y')+z(x',y')`$, we have

```math
          G\Delta z-M((x-x')(y-y')^\top)\in K_0 .                       \qquad (8)
```

Indeed in the quotient by $K_0$ the function $`Gz`$ is affine on each bank separately by (2) and its counterpart. Interpolate first on zero and the units of one bank and then on the other. The resulting constant and single-bank terms vanish in the mixed difference. This is where the two families enter together. Using one bank alone leaves an arbitrary dependence on the fixed word in the matrix of (5).

## A sparse sum that must have high rank

Take $`A=16C`$, $`L=\{i\in I:h_i\le A/\sqrt m\}`$. The complement of $L$ has at most $`d/16`$ slots by (3), so $`\pi_L M`$ has rank at least $`15d/16`$. Choose a constant $`0\lt\lambda\lt1/2`$ with $`4\lambda A^2\le 2^{-10}`$. Set

```math
 R=\lfloor\lambda m\rfloor,\qquad B=128C/\lambda .
```

For sufficiently large $m$, $`R\ge\lambda m/2`$. Choose $`0\lt\tau\lt1`$ so small that $`4\lambda\tau^2\le1/2`$ and

```math
    2\sqrt{\lambda}\sup_{0\lt u\le4\lambda\tau^2}\frac{\phi(u)}{\sqrt u}
                 \le\frac{\lambda}{128C}.
```

This is possible by the limit at zero. Use these constants in (7)–(8), then choose the fixed $Q$ in (5). Take all $`x_t,x'_t,y_t,y'_t`$ independent and uniform. Let $`Z=\sum_{t=1}^R\Delta z_t`$. The vector

```math
            \pi_Q M\left(\sum_{t=1}^R(x_t-x'_t)(y_t-y'_t)^\top\right)
```

is affine in the $`y_t`$ after conditioning on everything else among the input words. Its expected linear rank is at least $`l/2`$. By (7)–(8) it lies in the sum of the following spaces.

* The fixed space $`\pi_Q K_0`$ and the span of the columns of $`\pi_Q F`$ on $`h_i\gt B/\sqrt m`$. The latter cost at most $`Cd/B=\lambda d/128`$ dimensions.
* Coordinate directions of $Q$ at which $Z$ is nonzero.
* Columns of $`\pi_Q F`$ on the remaining indices in $O$ at which $Z$ is nonzero. These indices have $`\alpha_i\beta_i\lt\tau^2/m`$.

Treat the last two lists as distinct even at equal indices. Nonzero $`Z_i`$ requires a hit in one of the $`4R`$ terms, so its probability is at most $`4R\alpha_i\beta_i`$ by the two projections. On $Q$ this is at most $`4\lambda A^2`$, giving cost at most $`l/32`$ in (6). On the last list put $`u_i=4R\alpha_i\beta_i`$. By the choice of $`\tau`$,

```math
 \sum_{\rm last}\phi(u_i)
 \le \frac{\lambda}{128C}\sqrt m\sum_{i\in I}\sqrt{\alpha_i\beta_i}
 \le \lambda d/128 .
```

Consequently (6) implies

```math
       l/2\le\dim K_0+\lambda d/64+l/32 .
```

Since $`l\ge15\lambda d/32`$, this gives (4) with $`c=\lambda/8`$. The proof even locates at least this much rank of $K_0$ on the chosen coordinates $Q$.

This is a real rank obstruction, with the random bits used solely in the proof. No bounds on coefficients, computational uniformity or regularity of the supports are needed. A bound for many labels requires a separate charge for the dimension of their sum.
