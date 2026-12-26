# A sharp slope test at the leading logarithmic scale

Use the biases, $g$, $L$, $x$, $`s_0`$ and $`\rho_w`$ from [the necessary test](directions.md), now allowing $`0\le u\le1`$. Pass to any subsequence on which
```math
D_w(u)=\sqrt{2g(u)/L}\longrightarrow D(u)
```
uniformly. Such a further subsequence always exists. In this note $D$ denotes a **function**, and $d$ denotes a fixed integer number of classes, at least two. The following two conditions are equivalent.

* For all $`0\le v\le u\le1`$,
```math
D(u)-D(v)\ge (u-v)/\sqrt d .\qquad (27)
```
* At these lengths there are deterministic increasing graph votes in $d$ counts of class sizes differing by at most one, independent of the bias, whose negative log rejection probabilities $`g^*`$ satisfy
```math
\sup_{0\le u\le1}|2g^*(u)/L-D(u)^2|\longrightarrow0. \qquad (28)
```

The votes produced below also recover the leading conditional shifts of **every class** at the differentiability points in the interior. An exact match to K3 by an arbitrary mixed tree and graph table on $d$ classes, even of unequal sizes, requires (27). The converse only produces (28) and leading shifts. In particular it does not solve the integral pin problem.

For two equal halves, the test is that every limiting secant slope is at least $`1/\sqrt2`$. A bound on the secants starting at zero alone, such as the one-quarter test in [equation (9)](geometry.md), would not check the other secants. If $`g(u)/L`$ tends uniformly to $`\beta u^2`$ the equivalence at this scale is exactly $`\beta\ge1/4`$, including equality.

## 1. Limits of rejection curves

For any increasing graph rejection event with $`g=O(L)`$ uniformly, put $`\Delta=\mathbb E[S\mid E]-\mu`$ as before. Uniformly $`0\le\Delta=O(x)`$ by monotonicity and binomial tails beyond a large fixed multiple of $x$, dividing the tail by $`e^{-g}`$. Direct differentiation in $u$ gives
```math
g'=\frac{x\Delta}{\mu(1-q)},\qquad
\Delta'=x-\frac{x}{\mu(1-q)}\mathrm{Var}(S\mid E).
```
Consequently $`g/L`$ has bounded derivative and $`g''/L\le1+o(1)`$ uniformly. In the second derivative the term from the denominator is $`O(x^3/(Lw^2))=o(1)`$ after division by $L$, and $`x^2/(L\mu(1-q))=1+o(1)`$.

For the actual graph these hypotheses hold by monotonicity and (2) at $`u=1`$. Uniform subsequential compactness of $`g/L`$ and hence $`D_w`$ follows. By (2) and continuity $`D(0)=0`$, $`D(u)\gt0`$ for $`u\gt0`$. Furthermore
```math
D(u)^2-u^2\quad\text{is concave}. \qquad (29)
```
Indeed subtract $`(1+o(1))u^2`$ from $`2g/L`$ using the uniform upper second derivative bound and pass to the limit. At every differentiability point of $D$ in the interior, convergence of these concave functions forces convergence of the derivatives by squeezing between left and right secants. Thus
```math
\Delta/x\to D(u)D'(u),\qquad \rho_w(u)\to D'(u).
```
This holds for any graph votes with (28), with the corresponding $`\Delta`$ and $`\rho_w`$. For the target, $`D'`$ lies between zero and $`1-c_*`$ at those points by (2). The function $D$ is locally Lipschitz on the interior by (29) and positivity, hence these derivative bounds extend to the secant bounds by integration and continuity. It is differentiable on a dense set.

## 2. Why the slope is necessary

For any exact match to all K3 pins, section 3 of [the count-vector test](directions.md#3-the-sphere) gives $`\rho\sum_i\sqrt{p_i}\ge1`$ from just the sphere and mean, where $`p_i`$ are limiting fractions. By Cauchy this requires $`\rho\ge1/\sqrt d`$. Pass to a further subsequence of fractions if needed. Apply the derivative convergence at each differentiability point and integrate. This proves (27).

For a graph vote satisfying (28) on nearly equal classes, fix an interior differentiability point. Conditional on its rejection the vector
```math
V_i=\frac{S_i-N_i q}{\sqrt{2N_i q g^*}}
```
has norm tending in probability to one. Indeed $`g^*=\Theta(L)`$ and on each rejecting vector its conditional mass is its original mass times $`e^{g^*}`$. Use [the binomial expansion (6)](directions.md#3-the-sphere), the polynomial number of vectors, and tails beyond a fixed large box exactly as there, now without a tree factor. The negative parts tend to zero in mean by monotonicity. Thus $`\sum_i V_i`$ has limiting inferior of its expectation at least one. The centered total divided by $`\sqrt{2\mu g^*}`$ equals $`\sum_i\sqrt{N_i/Q}V_i`$, with weights tending to $`1/\sqrt d`$ and bounded first absolute moments for the variables. Its conditional mean tends to $`D'(u)`$. This proves the same lower derivative bound and (27) even without assuming any individual pin information for (28).

## 3. A single region realizing all biases

Assume (27). Write $`a=(1,\ldots,1)/\sqrt d`$. For each differentiability point $t$ in the interior put $`\alpha=D'(t)`$ and take
```math
v=\alpha a+\sqrt{1-\alpha^2}\frac{e_1-a/\sqrt d}{\sqrt{1-1/d}},\qquad
y=t a-D(t)v .
```
Here $`e_1`$ is the first coordinate vector. The vector $v$ is a unit vector with dot product $`a\cdot v=\alpha`$. Its first coordinate is the largest and the other coordinates are equal and nonnegative by $`\alpha\ge1/\sqrt d`$. Include all permutations of $y$, and take the closure of this bounded set of centers. Use the union of all coordinatewise lower orthants ending at these centers.

**Distance identity.** At every $u$ in the interval the Euclidean distance from $`u a`$ to this union is $`D(u)`$. For a center from $t$ the distance to its orthant is
```math
\|(D(t)v+(u-t)a)_+\|_2 .
```
Before taking positive parts, the squared norm is
```math
D(t)^2+2D(t)\alpha(u-t)+(u-t)^2\ge D(u)^2
```
by the tangent bound in (29). This handles all $u$ at which no coordinate is negative. For smaller $u$, the $`d-1`$ equal smaller coordinates disappear together at some $`u_*\le t`$. If this occurs inside the interval, the first coordinate at $`u_*`$ is at least $`D(u_*)`$ by the preceding inequality. Going left its slope is $`1/\sqrt d`$, so by (27) it remains at least $`D(u)`$. Thus taking positive parts preserves the bound. It extends by continuity to the closure. Equality holds at $`u=t`$ for each generating center. Density and continuity give the identity everywhere.

## 4. From distance to an increasing table

At each length declare rejection precisely when
```math
z_i=(s_0/d-S_i)\sqrt d/x
```
lies, as a vector, in the union of lower orthants. This is increasing in the missing counts. For bounded $z$, independent binomial point probabilities satisfy
```math
\ln\Pr(Z=z)=-\tfrac12 L\|z-u a\|_2^2+o(L)
```
uniformly in $u$, where $Z$ is the random vector defined by the preceding display. This follows by the same expansion as (6), with $`N_i q=\mu/d+O(1/w)`$. The mass outside a sufficiently large box is negligible by binomial tails. Summing over at most $`(Q+1)^d`$ vectors gives the required upper bound on rejection probability. For the reverse bound take a nearest point in one minimizing orthant, which exists by compactness of the centers and coordinatewise projection. Round each of its implied counts **up**, keeping $z$ in that orthant and changing it by at most $`\sqrt d/x`$ per coordinate. All counts are feasible eventually since the centers and projections are uniformly bounded. This proves (28).

The rule is symmetric in the count entries. For unequal class sizes differing by one and $`S=O(w)`$, interchanging any two entries multiplies the mass by $`1+O_d(1/w)`$, from $`\binom{N+1}k/\binom Nk=(N+1)/(N+1-k)`$. Higher totals beyond a large constant times $w$ are exponentially negligible even after conditioning. Hence the conditional means of the counts agree up to $`O_d(1)`$. At every interior differentiability point,
```math
(\mathbb E[S_i\mid\text{vote rejects}]-N_i q)/x\to D(u)D'(u)/d .
```
This is also the target value by edge transitivity. For two halves the sphere argument gives the [opposite deviations](geometry.md#two-classes) at these points as well. Indeed along any hypothetical conditional limit of the centered counts, a direction realizing the distance at $u$ must have projection fixed by differentiating the squared distance there. More explicitly, every limiting nearest point $z$ from the union satisfies $`\|z-y a\|^2\ge D(y)^2`$ for all $y$ with equality at $`y=u`$, so $`a\cdot(u a-z)=D(u)D'(u)`$. Conditional mass outside any neighborhood of the nearest points vanishes by the compact box and the strict distance gap. This proves the plane, and permutation symmetry supplies the equal probabilities.

Each orthant tests one exceptional lower bound and a common lower bound on the other counts. Even with the closure, rounding leaves at most $`d(Q+2)^2`$ distinct such tests. Precomputing counts and taking the union costs $`O_d(Q^2)`$ positive gates. At the original majority root the leading shifts persist for fixed $`u\gt0`$ at differentiability points since branch failure has rate $`L+o(L)`$, strictly larger than $`g^*`$ by (2) and (28). The same hard branches remain, and the entire argument is only at the leading scale.
