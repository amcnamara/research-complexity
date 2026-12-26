# Checking the two cutoff inputs

This verifies the two instances used in the [pinned plane proof](https://github.com/amcnamara/research-complexity/blob/69d6ff86861e7dc4fbad791de5c1abbd5d51bf4a/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-affine-converse/planes.md#the-two-earlier-cutoff-estimates). I used the common cutoff and fractional trimming from [my earlier check](https://github.com/amcnamara/research-complexity/blob/da940943257207aec5d2839e593d6920dd0b27ca/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-thresholds/proof.md) of the [dyadic bound](https://github.com/amcnamara/research-complexity/blob/aaabbdc977f00eb62b9914c37165222975d143b7/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-dyadic/hierarchy.md). With at most three matches, a direct count replaces the general rearrangement argument.

Fix $`G=\mathbb F_2^m`$, $`m\ge4`$. For a nonnegative weight $f$ on any finite set of words with labels in $G$, write $`F_i`$ for its mass in cell $i$ and $`A_i(t)`$ for that mass with each atom clipped at $`t\gt0`$. Include impossible cells with mass zero. For $`p_0\in\{2,4\}`$ put

```math
 u(f)=\min_{|S|\lt p_0}\frac{\sum_{i\notin S}F_i}{p_0-|S|},
 \qquad L(f)=\sup_{i\in G,\ t\gt0}\frac{A_i(t)-u(f)}{t}.
```

The supremum is finite by cell size and nonnegative by taking large caps. The first quantity is superadditive as a minimum of linear forms. For a smallest minimizing set $S$, testing deletion and insertion shows that $`S=\{i:F_i\gt u(f)\}`$ and $`\sum_i\min(F_i,u(f))=p_0 u(f)`$. If only one unit remains in the denominator, the remaining sum already bounds each remaining mass.

Trim to this cutoff by removing each heavy cell's largest atoms first, splitting at most one per cell. The remainder is balanced, meaning each cell holds at most $`1/p_0`$ of its total. For such a profile the cutoff equals total mass divided by $`p_0`$, by bounding the mass of every deletion. If $`\alpha_x`$ is the fraction removed at word $x$ and $t$ is the last weight touched in a heavy cell $i$, then

```math
 A_i(t)=u(f)+t\sum_{x\text{ in }i}\alpha_x.
```

This holds also at ties and when the remainder vanishes. The sum of removed fractions in each cell is at most $`L(f)`$.

## Three matches suffice

Let $`f,k`$ be factors on disjoint words with labels added. I get

```math
 L(fk)\le (p_0/2)L(f)L(k).
```

With removal fractions $`\alpha_x,\beta_y`$, put $`Z(x,y)=\alpha_x\beta_y f(x)k(y)`$ and $`H=fk-Z`$. The identity $`1-\alpha\beta=(1-\alpha)+\alpha(1-\beta)`$ makes $H$ a sum of products with one balanced factor each. Thus $H$ is balanced since each fixed partner translates the cell labels.

For target $c$, bound the clipped product by $H$ plus the fraction $`\alpha_x\beta_y`$ of the original clipped product, atom by atom. The extra mass at $c$ consists of matches of removed cells $i$ on the left with $`c+i`$ on the right. Write $`a_i,b_i`$ for their removed masses and $`z_i`$ for the corresponding extra clipped contribution. Then

```math
 0\le z_i\le\min(a_i b_i,T),\qquad T=tL(f)L(k).
```

There are at most $`p_0-1`$ matches. It suffices to show $`\sum_i z_i\le(p_0/2)T+u(Z)`$ since $`H_c\le u(H)`$ and $`u(H)+u(Z)\le u(fk)`$. For $`p_0=2`$ this is immediate. For $`p_0=4`$, only three matches with $`e=\sum_i z_i-2T\gt0`$ need attention. Each $`z_i\ge e`$.

If $`Z_c\le u(Z)`$ the sum is at most $`Z_c`$. Otherwise the smallest deletion $S$ for $Z$ contains $c$. The three unordered pairs of matches give **distinct** cells $`c+i+j\ne c`$. At least $`4-|S|`$ of these cells survive. Each receives both orientations, giving at least

```math
 a_i b_j+a_j b_i\ge2\sqrt{a_i b_i a_j b_j}\ge2e.
```

Dividing the mass outside $S$ by $`4-|S|`$ yields $`u(Z)\ge2e`$. This proves the product estimate. Distinctness here uses just three indices.

## Return to the quadratic family

Allow block lengths $`\mathbf r=(r_1,\ldots,r_m)`$ with zeros and total $N$. Write $`B_a=\binom a{\lfloor a/2\rfloor}`$, $`B=\prod_i B_{r_i}`$, $`h(N)=\sqrt{\max(1,N-1)}`$, $`M=B h(N)`$. For exponential quadratics on these signs with parity labels, the desired bounds are

```math
 L_2(f)\le B,\qquad L_4(f)\le M.
```

For a subset $S$ of sites let $`\partial S`$ be its vector of block size parities, and $`x^S`$ the word flipped on $S$. Set $`W_S(x)=f(x)f(x^S)`$. In the sum of the two quadratic exponents, interactions across the cut cancel and all others stay on one side. This is the doubled energy of [Chayes, Machta and Redner, (13)](https://arxiv.org/pdf/cond-mat/9806312#page=7) applied by direct algebra to arbitrary signs of the couplings. Each factor on the two sides is eligible, even at empty cuts.

For $`\partial S=0`$, summing the full masses of $`W_S`$ in cell $i$ over those masks gives $`F_i^2`$ by the bijection of ordered pairs and first words with flip sets. Also $`A_i(t)^2`$ is at most the sum of their clipped masses at $`t^2`$. Using the same minimizing deletion $R$ for $f$ as a candidate for every $`W_S`$ gives

```math
 \sum_{\partial S=0}u(W_S)
 \le \frac{\sum_{i\notin R}F_i^2}{p_0-|R|}
 \le u(f)^2 .
```

Indeed each remaining mass is at most $`u(f)`$. Bounding a positive squared excess by the difference of squares gives $`L(f)^2\le\sum_{\partial S=0}L(W_S)`$.

Here is the count for either parity $v$ in a block of length $a$, using zero for an impossible lower index.

```math
 \sum_{k\equiv v\bmod 2}\binom ak B_k B_{a-k}
 =\binom a{\lfloor(a-v)/2\rfloor}
  \binom a{\lfloor(a+v)/2\rfloor}\le B_a^2 .
```

In fact the ordered subsets of the indicated sizes with a specified symmetric difference of size $k$ choose $`\lfloor k/2\rfloor`$ sites of the difference for the first subset, and $`\lfloor(a-k)/2\rfloor`$ common sites. Multiply over blocks. For even parities equality holds.

For $`N\le4`$ each cell contains at most $M$ words. A positive block contributes $`2^{r_i-1}`$, equaling $`B_{r_i}`$ through length two. At most one block has length three or four, with ratio $`4/3\le h(N)`$. The half bound has the one-word base at $`N=0`$.

In the other cases let $D$ be $B$ or $M$ respectively, and suppose the supremum $`\lambda`$ of $`L(f)/D`$ at these sizes exceeds one. Use induction on total size. In each product at most one factor can have the same total size, and then its block lengths are unchanged. The other factor has ratio at most one. With subscripts denoting the sides,

```math
 \lambda^2D^2\le\lambda\sum_{\partial S=0}(p_0/2)D_1D_2\le\lambda D^2 .
```

For the half bound the last inequality is the even count. For the quarter bound use also $`2h(j)h(N-j)\le h(N)^2`$ for $`N\ge5`$. At an endpoint this uses $`2\le\sqrt{N-1}`$, and for positive sizes the sum of the two squares is at most $`N-1`$. This contradiction verifies both inputs with their exact constants.
