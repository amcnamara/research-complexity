# The large-mass contribution in one preset batch

MIX · cr-feedback-bits · candidate hand proof

Keep $`T=n`$, $`d=10`$, $`N=n^{1/4}`$, $`\varepsilon=1/N`$ and the [model, smooth split (1) and random-level construction (2)](../cr-rounds/moments.md) at `7ffde1e5db965ea69be7d7b0c58b1a3478b3367e`. Recall $`q=q_1\in[c_0p,C_0p]`$, $`q_t\le Ctp`$, $`v_t=(q_2/q,q_t/(tq))`$ for positive mass. The small-mass cutoff $`\chi=\chi(v_n)`$ equals one on $`np\le1`$ and zero on $`np\ge2`$. Give zero sites zero contribution throughout.

I estimate all cell sums of $`(1-\chi)p`$ with expected total absolute error at most $`C/(N\sqrt K)`$ in expected duration $`O(KnN^2)`$ using **no feedback**. The cells must be known when choosing the list. This removes the addresses that would have to be specified if the second batch bought streams at first-batch hit locations.

## Windows and a subtraction

As in [the earlier one-batch control](../cr-rounds/one.md#windows-that-reconstruct-a-mass), choose $`4a\le c_0`$, $`a\gt0`$, a smooth nondecreasing $`\phi`$ zero up to $a$ and one from $`2a`$ on, and $`\psi(x)=\phi(x)-\phi(x/2)`$. Take a power of two $`m_0\asymp\sqrt n`$ small enough that $`m_0 C_0/\sqrt n\le a`$. This is where we use the mass cap. End at the **least** power of two $`m_*\ge n`$. For each power of two $`m_0\lt m\le m_*`$ put $`t=\min(m,n)`$, $`s=n/m`$. Use the function

```math
 f(x,y,z)=\psi(x)(m/t)P_t(y/x,z/x).
```

At the mean $`\mu_i=(mq_i,mq_{2,i},m q_{t,i}/t)`$, this gives $`f(\mu_i)/m=p_i\psi(mq_i)`$ because on support $`tp_i\le mp_i\le4a/c_0`$. Summing yields $`p_i\phi(m_*q_i)`$. At $`m=m_*`$ subtract a separate estimate using

```math
 f(x,y,z)=\phi(x)\zeta(x)(m/n)P_n(y/x,z/x),
```

where $`\zeta`$ is smooth, one up to $`4C_0`$ and zero beyond $`4C_0+1`$. This subtracts $`\phi(m_*q_i)\chi_i p_i`$ since $`P_n(v_n)=\chi np`$ and $`m_*\lt2n`$. The difference is exactly the desired contribution because $`\phi(m_*q_i)=1`$ whenever $`np_i\ge1`$.

Both functions extend by zero near $`x=0`$, have support in the first coordinate inside a common $`[a,b]\subset (0,\infty)`$, and are bounded through three derivatives. For this last assertion use [the small rectangle argument](../cr-prefix/calibration.md#small-arguments) at `2d92bf5c04abe4c683dd634ecc43c1cff679d7fe` with one further derivative. The integral for the removable quotient has bounded derivatives on the enlarged compact rectangle. The fast exponential absorbs even a cubic power of $t$, and the third inverse derivative is bounded by differentiating the inverse identity with the same uniformly bounded inverse Jacobian. The cutoffs can be fixed smoothly on the enlarged charts. The ratio support is compact, and $`m/t\le2`$.

## A difference of disjoint groups

For any group $I$ inside one cell, buy the count in that pool in $m$ independent shots at one, $m$ at two and $`k=\lceil m/t\rceil`$ at $t$. Sum within each time and scale the last coordinate by $`m/(tk)`$. Call the resulting vector $X$. It has mean $`\mu_I=\sum_{i\in I}\mu_i`$ and cost at most $`5m`$. Its components are nonnegative sums of independent scaled bits, each scale at most one. The preset estimator (2) applies with $`\lambda=m\sum_{i\in I}p_i`$ in place of $mp$. Indeed for bounded $`\lambda`$ its centered second and fourth moments are at most $`C\lambda`$ by expansion, and at large $`\lambda`$ the first-coordinate lower tail at $b$ for an average of $r$ copies is at most $`e^{-cr\lambda}`$ by the independent-bit Chernoff bound. Thus the estimator of $`f(\mu_I)`$ has second moment at most $`C\min(1,\lambda)e^{-c\lambda}`$.

Buy independent copies for a disjoint group $J$, with vector $Y$ and parameter $`\nu=m\sum_{i\in J}p_i`$. We need the function

```math
 H(x,y)=f(x)+f(y)-f(x+y)
```

of the two three-dimensional vectors. Use one random level for **the entire difference**. Return $`H(X_0,Y_0)+\Delta_j/\pi_j`$, where $`\pi_j\propto 2^{-3j/2}`$, $`j\ge1`$, and $`\Delta_j`$ is $H$ at the joint average of $`2^j`$ fresh copies minus the average of $H$ at the two half means. All draws are planned in advance. This costs $`O(m)`$ in expectation and gives

```math
 \mathbb E\widehat H=H(\mu_I,\mu_J),\qquad
 \mathbb E\widehat H^2\le C\min(1,\lambda)\min(1,\nu). \qquad (2)
```

Here are the second-moment details. For each fixed input the expected differences telescope by convergence of sample means and bounded continuity. The bounds below ensure absolute integrability.

* If both parameters are bounded, the base value vanishes unless both groups have at least one hit. Its second moment is at most $`C\lambda\nu`$. Write $`d_x,d_y`$ for the differences between the two half means in the respective groups, and $`s_x,s_y`$ for the sums of the two norms in each group. The $xx$ Hessian of $H$ is the difference of Hessians of $f$ at $x$ and $`x+y`$, hence has norm at most $`C\|y\|`$. The analogous $yy$ bound and the bounded mixed derivative give
  $`|\Delta_j|\le C(\|d_x\|^2 s_y+\|d_y\|^2 s_x+\|d_x\|\|d_y\|)`$.
  We have $`\mathbb E\|d_x\|^4\le C\lambda 2^{-2j}`$, $`\mathbb E\|d_x\|^2\le C\lambda 2^{-j}`$, $`\mathbb E s_x^2\le C\lambda`$ and the analogous bounds for $Y$. Independence gives $`\mathbb E\Delta_j^2\le C\lambda\nu 2^{-2j}`$.
* If $`\lambda`$ is above the large constant and $`\nu`$ is bounded, handle $`f(y)`$ by the one-group bound. The remaining $`f(x)-f(x+y)`$ is at most $`C\|y\|`$ in absolute value and vanishes if the first coordinate of $x$ exceeds $b$. At each of the three averages independence and the lower tail give second moment at most $`C\nu e^{-c2^j\lambda}`$, with the analogous estimate for the base. Interchange groups for the opposite case.
* If both are large, the one-group estimates for each child and their sum give a constant bound. The sum uses the same children, which have the required independent-bit law.

Summing $`\mathbb E\Delta_j^2/\pi_j`$ proves (2). Using independent differences for the three terms could lose the product at small parameters.

## Telescope in group size as well as in mass

For a cell of size $l$ put

```math
 F_g=\frac{l}{gm}\,\mathbb E_{|I|=g} f(\mu_I),
 \qquad
 F_1= F_G+\sum_{g=1,2,4,\ldots,\ g\lt G}(F_g-F_{2g}).
```

Use uniform subsets without replacement and $G$ the least power of two at least $`\max(1,s)`$. We have $`G=O(\sqrt n)\le l`$ eventually. At the top use one group and factor $`l/(Gm)=O(1)`$. For the difference draw a uniform ordered pair of disjoint groups of size $g$ each and use $`l\widehat H/(2gm)`$. Each child is uniform and the union is uniform, so the expectation is correct. Every group is a proper pool. Since the two groups cannot contain the same label,

```math
 \mathbb E_{I,J}\lambda\nu
 =\frac{m^2 g^2}{l(l-1)}\sum_{i\ne j\ \mathrm{in\ cell}} p_i p_j
 \le \frac{m^2 g^2}{l(l-1)}.
```

Thus (2) gives a uniform bound after rescaling, namely $`\mathbb E[(l\widehat H/(2gm))^2]\le C`$. Sampling with replacement could produce a diagonal term here.

Average $`\lceil K N^2\sqrt{s}\rceil`$ independent replicas of each term in each cell, independently across terms. There are $`O(1+\log(2s))`$ terms per scale, with $`s\gt1/2`$. The dyadic sum of $`(1+\log(2s))/\sqrt{s}`$ is bounded. The total expected duration is at most $`CKnN^2`$ because $`m=n/s`$. Total cell variance is at most $`C/(KN^2)`$, including the subtraction. Cauchy–Schwarz proves the stated error since $d$ is constant. All groups, times and levels come from the free partition and independent tape.
