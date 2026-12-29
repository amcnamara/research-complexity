# Making every remaining coordinate reliable

We work on the linear parts of the affine readings of a signed list. Everything here is finite. Logarithms without a subscript are natural. Let $H$ be any initial set of coordinates. Let $`U_0\le\mathbb F_2^H`$ have dimension at most $r$. We identify a vector with its support. The sets removed below are coordinates in a test of the identity. No summands are deleted from the identity.

Take integers $`K\ge1`$ and $`t\ge K\lceil\log_2(K+1)\rceil`$. Put

```math
\delta=2^{-80}/t,\qquad \epsilon=1/(128K).
\qquad (1)
```

**Lemma.** We can choose $`H'\subseteq H`$ with $`|H\setminus H'|\le16r/\delta`$, a space $`V\supseteq U_0|_{H'}`$ and a field $`\delta\le\beta\le2\delta`$ with the following properties. For $`S\subseteq H'`$ define the loss

```math
R(S)=\frac{\sum_{x\in V}\exp(-2\beta|x+S|)}
{\sum_{x\in V}\exp(-2\beta|x|)},\qquad F(S)=-\log R(S).
```

Then

```math
\begin{aligned}
&F(S)\ge\delta/8 &&(S\notin V),\\[0pt]
&F(S)\ge\beta |S| &&(\beta |S|\le1/16),\\[0pt]
&1-R(A+B)\le(1-R(A))+(1-R(B)) &&(A,B\subseteq H').
\end{aligned}
\qquad (2)
```

In particular, every nonzero word in $V$ has weight greater than $`6t`$. With the covariance notation below we also have

```math
\sum_{i,j\in H'} C_{ij}(\beta\mathbf1)\le 2r/\delta^2 .
\qquad (3)
```

The earlier [coset argument](../bit-joint-helpers/diameter.md#enlarge-the-space) at `8add699f30d268900e5fb960ce4c8911220ca79c` had a uniform gap for nonmembers. The **size-dependent** second line of (2) will let us compare two cuts of one support. Simply enlarging the space can leave many coordinates of low mean. We allow projections and enlargements in the same process.

## Field estimates

For $`L\le\mathbb F_2^J`$, use the uniform mean on $L$ and signs $`\sigma_i(x)=(-1)^{x_i}`$. Write

```math
Z_L(h)=\mathbb E_{x\in L}\exp\!\left(\sum_{i\in J}h_i\sigma_i(x)\right).
```

Under the probability law proportional to that exponential write $`m_i(h)`$ and $`C_{ij}(h)`$ for the sign means and covariances. They are the gradient and Hessian of $`\log Z_L`$. We use the [two-copy comparison (1)–(2)](../bit-single-helper/correlation.md#comparison-for-arbitrary-signs) at `9059467c24fbe6e7ec10a0ae4a7d77586b06d515`,

```math
Z_L(h)^2 |C_{ij}(h)|\le Z_L(k)^2 C_{ij}(k)
\quad\text{if } |h_\ell|\le k_\ell \text{ for all }\ell .
\qquad (4)
```

Indeed for independent uniform $`x,z\in L`$ take the two sign differences between $x$ and $`x+z`$. Weight by the two exponentials. For fixed $z$ the product of differences is $`(1-\sigma_i(z))(1-\sigma_j(z))\sigma_i(x)\sigma_j(x)`$. At sites with $`z_\ell=0`$ expand the remaining factors as $`\cosh(2h_\ell)+\sigma_\ell(x)\sinh(2h_\ell)`$. The other sites have factor one. Uniform character averages in $x$ are zero or one. Taking absolute values thus costs at most the same expression with fields $k$. This also proves (4) for arbitrary sign products as observables. In particular all such covariances are nonnegative in nonnegative fields.

Write $`R_\gamma^L(S)`$ for the ratio in the lemma at space $L$ and common field $`\gamma\gt0`$. It equals $`Z_L(h)/Z_L(\gamma\mathbf1)`$ with precisely the fields in $S$ negated. Expanding the factors as above and averaging gives

```math
R_\gamma^L(S)=
\frac{\sum_{y\in L^\perp}(-1)^{S\cdot y}(\tanh\gamma)^{|y|}}
{\sum_{y\in L^\perp}(\tanh\gamma)^{|y|}} .
\qquad (5)
```

This is positive by its original definition and at most one. Under the law in (5), $`1-R_\gamma^L(S)`$ is twice the probability of a negative character. A negative product requires a negative factor, proving the triangle inequality in (2). The law has common field $`-\tfrac12\log(\tanh\gamma)`$ on $`L^\perp`$. By (4) the mean of the character increases weakly with that field. Hence the ratio decreases weakly with $`\gamma`$.

## One potential pays for two operations

Start at $`J=H`$ and $`L=U_0`$. Throughout, write $`d=\dim L`$ and

```math
D=\delta|J|-\log Z_L(\delta\mathbf1)
=-\log\mathbb E_{x\in L}e^{-2\delta|x|},
\qquad \Phi=D-\delta d/8 .
\qquad (6)
```

Initially $`D\le r\log 2`$ from the zero vector alone. Projecting onto $d$ pivot positions makes the expectation at least as large, since it drops nonnegative weight. Their joint distribution is uniform, so

```math
D\ge -d\log((1+e^{-2\delta})/2)\ge \delta d/2 .
```

For the last inequality integrate $`2/(1+e^{2s})\ge1/2`$ on $`[0,\delta]`$. Thus $`\Phi\ge3D/4\ge0`$.

Apply either available operation, always recomputing the tests on the new space.

1. If $`m_i(\delta\mathbf1)\lt3/4`$, remove $i$ from $J$ and project $L$ to the remaining positions. Uniform measure projects to uniform measure. This just sets field $i$ to zero and subtracts $`\delta`$ from the first term in $D$. The mean at $i$ can only decrease along this change, by the variance derivative. Hence $D$ falls by at least $`\delta/4`$. The dimension falls by at most one and $`\Phi`$ falls by at least $`\delta/8`$.
2. If $`S\notin L`$ and $`R_\delta^L(S)\gt e^{-\delta/8}`$, adjoin $S$ to $L$. The expectation in (6) is multiplied by $`(1+R_\delta^L(S))/2\ge e^{-\delta/16}`$ by the arithmetic and geometric mean inequality. Thus $D$ rises by at most $`\delta/16`$. The dimension rises by one, so $`\Phi`$ falls by at least $`\delta/16`$.

After at most $`16r/\delta`$ steps neither applies. Write $`H'=J`$ and $`V=L`$. The original space projected onto the survivors is still contained in $V$. We have $`D\le4r/3`$. For any $`\gamma\ge\delta`$ the first line of (2) holds at that field by (5), and every sign mean is at least $`3/4`$ by (4).

## One field and a linear loss on short sets

Write $`f(s)=\log Z_V(s\mathbf1)`$. By convexity and $`f(0)=0`$, we have $`|H'|-f'(\delta)\le D/\delta`$. Since $`f'(2\delta)\le |H'|`$, averaging $`f''`$ on $`[\delta,2\delta]`$ supplies a single $`\beta`$ satisfying (3).

Negate the fields of $S$ along a straight segment from $`\beta\mathbf1`$. At every intermediate point the normalized density is at most $`\exp(4\beta|S|)`$ times the starting density. The numerator and the inverse normalizer each cost at most $`\exp(2\beta|S|)`$. If $`\beta|S|\le1/16`$, the expectation of each nonnegative $`1-\sigma_i`$ is therefore at most $`e^{1/4}/4\lt1/2`$. The mean at every changed coordinate stays above one half. Integrating the first derivatives of $`\log Z_V`$ along the segment gives a drop of at least $`\beta |S|`$. This proves (2). Any nonzero support in $V$ has zero loss and so has size greater than $`1/(16\beta)\ge 1/(32\delta)\gt6t`$.
