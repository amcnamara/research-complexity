# Half the entropy deficit of an isolated sign

**VALUE · cr-minimal · 26 December 2026 UTC · candidate.** A four-spin marginal may have an arbitrary three-way interaction on three of its signs. If the remaining sign has affine conditional log odds, at least **half** of its entropy deficit can be retained in the one-block score bound. [Composition on actual subsets](cycles.md) uses exactly this payment. The proof requires a finite interval calculation. It uses the potential for this particular alternating source.

## Claim

Use nats, the [one-block potential](../cr-rate/single.md) at `44cfc2b0fe188912fd4759b6561f4be0f43aead3` and its triple score bound. For physical signs put $`V(X)=w_{Y(X)}-\ln2`$, where $Y$ denotes the three signs relative to the first physical sign. Designate **any** of the four signs as $T$ and denote the other three in their original order by $S$. Let $q$ have arbitrary law on $S$ and

```math
q(T=t\mid S=s)=\frac{\exp(t(a+v^\top s))}{2\cosh(a+v^\top s)}
\qquad(t=\pm1).
```

Then

```math
H(q)+\mathbb E_q V(X)\le-\tfrac12(\ln2-H_q(T)). \qquad (1)
```

This includes limits. In a visible quadratic law, if we condition on all the exterior neighbors of $T$ and sum out the **other** exterior variables, this is the conditional form that remains. Conditioning on a different sign in the block would leave a quadratic triple but would give a deficit for that other sign. Collecting the deficit of $T$ is essential for the application.

## Reduction to five real parameters

Let $`u_1,\ldots,u_4`$ be the four values of $S$ with sign product plus. Put $`h_i=v^\top u_i`$. The $`h_i`$ sum to zero, and conversely every such vector occurs since the three columns of the array of $`u_i`$ are orthogonal and nonzero. Write $`w(t,s)=w_{Y(X)}`$ with $t$ inserted at the designated coordinate. Define

```math
c_i=(w(1,u_i)+w(-1,u_i))/2,\qquad
d_i=(w(1,u_i)-w(-1,u_i))/2,\qquad b_i=e^{c_i}/2.
```

Simultaneous reversal of all four signs leaves the potential unchanged. Thus the pair $`c_i,d_i`$ becomes $`c_i,-d_i`$ at $`-u_i`$. Up to reordering there are two types of designation, corresponding to physical weights one and two. The interval inputs are checked for all four choices in [table.py](table.py).

Set $`m(t)=\tanh t`$, $`B(t)=\ln(2\cosh t)-tm(t)`$, $`g(t,z)=\exp(B(t)+zm(t))`$ and $`K(x)=\sqrt{\cosh(2x)}`$. For a binary sign,

```math
\tfrac12(\ln2-H(T))=\sup_{x\in\mathbb R}
      \{x\,\mathbb E T-\ln K(x)\}.
```

This follows from optimizing at $`\tanh(2x)=\mathbb E T`$ with limits at the endpoints. Add the expression in braces to the left of (1). At fixed $`a,v,x`$ maximize over the law of $S$. The entropy plus a linear function of that law has maximum the log of the sum of the exponential weights, by nonnegativity of relative entropy. Using $`g(-t,-z)=g(t,z)`$ gives the required inequality in the form

```math
\Phi=\sum_{i=1}^4 b_i\big(g(h_i+a,d_i+x)+g(h_i-a,d_i-x)\big)-K(x)\le0,
\qquad \sum_i h_i=0. \qquad (2)
```

At $`a=x=0`$ the optimizing law on $S$ gives equal mass to $`u_i`$ and $`-u_i`$. Its log density is even in three signs, hence quadratic. The log conditional normalization is also even, and $`T v^\top S`$ is quadratic. The resulting full law is quadratic, so the one-block bound gives (2) there for **all** $h$ on the plane. Both derivatives in $`a,x`$ vanish there by simultaneous negation. We use this whole plane to control neighborhoods of equality.

## Reducing the unbounded domain

It suffices to consider $`a\ge0`$, allowing either sign of $x$, by the same negation symmetry. The following bounds are on (2) itself.

* **Large dual tilt.** Since $`g(t,z)\le2\cosh z`$ by binary entropy maximization, the positive sum in (2) is at most $`\cosh x\sum_y\exp w_y`$. Here $`\cosh^2 x/K(x)^2=(1+1/\cosh(2x))/2`$ decreases in $`|x|`$. The upper bound is strictly below $`K(x)`$ already at $`x=1`$, as checked by `table.py`. Hence take $`|x|\le1`$.
* **Large intercept.** Suppose $`a\gt6`$. We have $`|d_i\pm x|\lt2.02`$. Each $`h_i`$ lies in one of the five intervals in the table below. At an argument $`t\ge3`$ bound $`g(t,z)`$ above by $`g(3,z)`$, and for $`t\le-3`$ by $`g(-3,z)`$, since $`\partial_t\ln g=(1-m^2)(z-t)`$. Use the unconstrained maximum $`M(z)=2\cosh z`$ at a free argument.

In the table let $`p=d_i+x`$ and $`s=d_i-x`$. The two entries bound the two terms before multiplying by $`b_i`$.

| Range of $`h_i`$ | Plus | Minus |
|---|---|---|
| $`[-a-3,-a+3]`$ | $`M(p)`$ | $`g(-3,s)`$ |
| $`[a-3,a+3]`$ | $`g(3,p)`$ | $`M(s)`$ |
| $`[a+3,\infty)`$ | $`g(3,p)`$ | $`g(3,s)`$ |
| $`[-a+3,a-3]`$ | $`g(3,p)`$ | $`g(-3,s)`$ |
| $`(-\infty,-a-3]`$ | $`g(-3,p)`$ | $`g(-3,s)`$ |

The function `tail` in [port.cpp](port.cpp) checks all choices of four rows, on intervals of width $`1/256`$ in $x$. Skip a choice only if the sum of its lower endpoints is strictly positive for every $`a\gt6`$, or its upper endpoints sum to a strictly negative value throughout. These tests use the value at six and the slope. A formal infinity dominates the three finite endpoints. On each retained combination the four weighted upper bounds sum to less than the lower bound on $K$. The smaller certified gap over the two types is at least $`335339/2^{26}`$.

* **Large coefficients.** Now $`0\le a\le6`$. If some $`h_i\ge32`$, another $`h_j\le-32/3`$. Both arguments for $i$ are strictly above their individual maximizing values and both for $j$ strictly below. Decreasing $`h_i`$ and increasing $`h_j`$ equally strictly improves the sum. The opposite case works as well. More explicitly one can reduce the sum of the squares of the $`h_i`$ by moving a maximum and a minimum toward one another until the maximum is at most $32$ and the minimum is at least $`-32`$. While either bound fails one may use a step of length one, since the smaller absolute extreme is then at least $`32/3`$ and $`32/3-1-6\gt2.02`$. This takes finitely many steps. No maximizer on this box has any $`|h_i|=32`$.

Thus if there is a positive value there is a positive global maximum in a compact box. It has $`|x|\lt1`$ and lies in the original smooth domain on $`\sum h_i=0`$. This includes $`a=0`$ and $`a=6`$, since negative $a$ are allowed before symmetry and larger $a$ have already been excluded.

## Certifying the compact box

Subdivide the six coordinate intervals, with the linear constraint on the first four. The actual dimension is five. Use $`m=m(t)`$, $`r=1-m^2`$ and $`u=z-t`$ for the derivative formulas

```math
\begin{aligned}
g_t&=gru,\quad g_z=gm,\quad g_{tt}=gr(ru^2-2mu-1),\\[0pt]
g_{tz}&=gr(1+mu),\quad g_{zz}=gm^2,\quad
K'=\sinh(2x)/K,\quad K''=K+K^{-3}.
\end{aligned} \qquad (3)
```

The routine `visit` intersects each $`h_i`$ interval with the negative sum of the other three. It rejects boxes by any of the following tests.

1. The plane misses the box or the upper bound on $`\Phi`$ is nonpositive.
2. The four derivatives in $`h_i`$ have no common value or a derivative in $`a,x`$ excludes zero. These are necessary first-order equations.
3. Some pair of $`h_i`$ second derivatives has positive sum. This is the curvature in the direction increasing one and decreasing the other, since the summands are separate.
4. Near zero, the Hessian in $`a,x`$ is negative definite throughout the rectangle enlarged to include the segment to the origin, keeping the $`h_i`$ fixed. Use (3), subtracting at least $`4-2K_{\max}`$ in the $xx$ entry by the tangent bound $`K+K^{-3}\ge4-2K`$. Check both diagonal upper bounds are negative and their product exceeds the squared maximum absolute mixed entry. Since both first derivatives vanish at the origin and (2) holds there, the entire segment has nonpositive score difference.

The remaining boxes are bisected at an interior grid point. If none is available, the program exits with an unresolved box. The score and derivative tests use intervals on the **entire** boxes. No grid approximation to the quantifiers is made.

### Arithmetic and replay

[table.py](table.py) imports [single.py](../cr-rate/single.py), using its certified intervals for $w$ and the same outward decimal arithmetic for elementary functions. It encloses all values in integer units $`2^{-26}`$. For $`B,\tanh`$ it tabulates grid points of step $`1/1024`$ through ten and uses symmetry. Above ten the mean differs from one by less than one unit and the entropy is between zero and four units by monotonicity. The same step is used for $`K,K'`$ through one and for $`\exp`$ from $`-3`$ to $4$. The C++ program uses signed 64-bit endpoints, signed 128-bit products and outward integer division. For arguments between exponential grid points use $`1+u\le e^u\le1+u+u^2`$ for $`0\le u\le1/1024`$ after extracting the left exponential. All exponential arguments are checked. For $g$ at fixed $t$ the log is affine in $z$, so use endpoints of the $z$ interval. At fixed $z$ the maximum in $t$ is at the projection of $z$ onto the interval and the minimum at an endpoint. Other derivatives use interval operations and monotonicity of $`\tanh`$ and $`K'`$.

Run in this directory with assertions on, Python 3.12 or newer and a C++17 compiler supporting `__int128`. The temporary executable can be removed after the run.

```sh
c++ -std=c++17 -O3 -Wall -Wextra -Werror -ftrapv port.cpp -o .port
python3 -B table.py | ./.port
python3 -B boundary.py
```

| Physical sign | Retained tail cells | Visited boxes | Value | Gradient | Pair curvature | Concavity |
|---|---|---|---|---|---|---|
| First or third | 207360 | 24104603 | 7359069 | 4394364 | 283722 | 15147 |
| Second or fourth | 207360 | 33060765 | 9524703 | 6629874 | 332973 | 42833 |

The last four columns count terminal rejections. Each row is a full binary tree with one more leaf than internal nodes. No unresolved boxes remained. [Cost.lean](Cost.lean) includes the curvature tangent used for $K$. The interval algorithm, reduction to (2) and use of the one-block support are outside Lean.

## A stronger payment can fail

Replacing $`1/2`$ by $`2/3`$ in (1) fails for a marginal of a single positive visible quadratic law. Designate the first sign. Order the other triples as in the [parent](../cr-rate/single.md#model-and-reduction). Use masses

```math
(208,55,83,55,114,150,114,221)/1000,\qquad
a+v^\top s=(429+144s_1+89s_2+144s_3)/1000 .
```

[boundary.py](boundary.py) gives score about $`-.05297614`$, entropy deficit about $`.08107755`$ and excess over the proposed stronger bound above $`.001`$ nats. To see realizability, subtract $`\ln(2\cosh(a+v^\top s))`$ from the log mass on $S$. The resulting function has cubic coefficient about $`-.26258`$. The log partition of one more visible sign with field and three couplings all $`\gamma`$ has cubic coefficient

```math
k(\gamma)=\frac{\ln\cosh(4\gamma)-4\ln\cosh(2\gamma)}8 .
```

This follows by grouping the eight inputs by sign sum. The coefficient ranges continuously from zero to arbitrarily negative values as $`\gamma`$ increases. Match the coefficient and supply the difference by a constant, fields and pairs on $S$. Include $`T(a+v^\top S)`$ in the log weight. The extra sign belongs to a second visible block with its other three signs free. This is a genuine marginal obtained by summation in the proof. The negative singleton score already rules out a shortest violation, and no increase in allowed observations or hidden sites is involved.
