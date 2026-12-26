# The one-block price of the alternating source

**VALUE · cr-rate · 26 December 2026 UTC.** The least mutual information in an exact mixture of visible quadratic laws for this four-bit block, in bits, satisfies

```math
0.0309486942\lt C\lt0.0309486945. \qquad (1)
```

Three positive, zero-field quadratic laws suffice to attain the minimum. This is an entropy cost. It gives an asymptotic list upper bound even when components may couple the copies. A converse for those couplings needs a further argument. The hand proof uses [a required interval certificate](single.py).

## Model and reduction

Use $r$ independent copies of the [reserved block](../cr-joint/receiving.md#source-and-successful-prediction). First draw a fair bit, then independent bits with probabilities of one $`1/3,1/5,1/3,1/5`$ if that bit is zero and their complements otherwise. Only the four bits are observed. The comparator samples one label $L$ from a list of $M$ before drawing the entire visible word with conditional density proportional to the exponential of a real polynomial of degree at most two in the $4r$ signs. Allow arbitrary fields, interactions, weights and closure. No other hidden spins or free shared seed. Charge $`\log_2 M`$ bits of list size, rounded up for a fixed-length message. Computation, local randomness and precision are free. Fixed error refers to whole-word TV, in particular $`1/8`$.

The [previous rate](../cr-joint/rate.md) at `6117d1f56dd92d1ae39cd8a99e84b1581eab271c` was about $`0.534591`$ bits at fixed positive error for mixtures of **products over individual bits**. [Xu, Liu and Chen v1, Proposition 1](https://arxiv.org/pdf/1301.2237v1#page=14) treat conditionally independent observations with a common crossover in the source example. [Montúfar v4, Problem 1](https://arxiv.org/pdf/1008.0204v4#page=1) asks for universal exact mixture coverage. Here the source is fixed and both direct pair interactions and a global label are available.

Write $`X=(T,TY_1,TY_2,TY_3)`$ in signs, with $`T=X_1`$. Under the source $T$ is fair and independent of the triple $Y$. Take the ordered list of triples

```math
(+++, +{-}{-}, {-}+{-}, {-}{-}+, ++{-}, +{-}+, {-}++, {-}{-}{-}).
```

Here adjacent signs specify successive coordinates. Write $`s=(1,1,1,1,-1,-1,-1,-1)`$ for parity. The law of $Y$ is

```math
p=(65,16,20,16,20,34,20,34)/225. \qquad (2)
```

Indeed the two antipodes with first sign fixed up to reversal contribute powers $`2^k`$ and $`2^{6-k}`$ with $k$ the weighted count of plus signs using weights $`1,2,1,2`$. A positive triple law $q$ is quadratic exactly when $`s^\top\ln q=0`$ by the sign basis. For any four-bit quadratic, pinning $T$ gives a quadratic on $Y$, also in limits on positive-probability fibers. Conversely every quadratic on $Y$ lifts to a zero-field quadratic on $X$ with independent fair $T$, since unary signs lift to pairs and pairs stay pairs. Consequently the minimum of $`I(X;L)`$ equals the triple minimum. The lower direction uses $`I(X;L)\ge I(Y;L\mid T)`$ and the upper direction uses the lift. Lifting interactions between **different** triples this way can produce degree four.

## An exact mixture and its dual

All calculations below use natural logs. Define probability vectors

```math
a=(a_0,a_1,a_2,a_1,a_4,a_5,a_4,a_5),\qquad
c=(c_0,c_1,c_2,c_1,c_4,c_5,c_6,c_5).
```

Let $`c'`$ swap positions four and six of $c$, with indices starting at zero. Use the solution in the box specified below of

```math
\begin{aligned}
\sum_j a_j&=\sum_j c_j=1,\qquad s^\top\ln a=s^\top\ln c=0,\\[0pt]
p&=(1-t)a+t(c+c')/2,\\[0pt]
w_j&=\ln a_j-s_j b/a_j=\ln c_j-s_j d/c_j .
\end{aligned} \qquad (3)
```

For clarity, approximate masses and multipliers are

| Law | 0 | 1 and 3 | 2 | 4 | 5 and 7 | 6 | Multiplier |
|---|---|---|---|---|---|---|---|
| $a$ | .295059 | .075451 | .093622 | .088486 | .141722 | .088486 | .068583 |
| $c$ | .244199 | .039674 | .054604 | .002412 | .219115 | .181206 | .010560 |

The total weight $t$ of the two asymmetric laws is about $`0.121313`$. They differ by which of the two equally likely odd letters gets the smallest mass. Put $`W_j=\exp w_j`$. I claim

```math
F(q)=H(q)+q^\top w\le0\quad\text{for all quadratic triple laws},\qquad
C=\frac{p^\top(w-\ln p)}{\ln 2}. \qquad (4)
```

Indeed (3) gives equality in the bound for all three laws since the signs sum to zero. Thus the bound proves the formula by averaging over any label with barycenter $p$, and the mixture in (3) attains it.

### Reducing the dual bound to one variable

The Lagrange argument adapts the [symmetric triple calculation](../../../../../../../../metrics/information-dec20/i20-mix-weak.md) at `1596672cfca8aea3bdbc06f726db1f3fa4678ec6`. The unequal weights and coexistence of two types of maximizer require checking the branches anew.

Maximize $`\sum_j y_j(1+w_j-\ln y_j)`$ over nonnegative vectors satisfying equality of the even and odd products. For fixed normalized law $q$, optimizing the overall mass gives maximum $`\exp F(q)`$ at that very mass. A maximum exists by compactness of the normalized constraint set. At a nonzero boundary point both products vanish. With $e$ even zeros and $o$ odd zeros insert $`\epsilon^o`$ in the even zeros and a common constant times $`\epsilon^e`$ in the odd zeros, choosing the constant to restore equality. All inserted terms strictly increase the objective for small $`\epsilon`$. Thus a maximum is interior.

The critical equations with one multiplier $`\lambda`$ are

```math
y_j\ln(y_j/W_j)=s_j\lambda,\qquad f(\lambda)=\sum_j s_j\ln y_j=0 . \qquad (5)
```

At a critical point the objective equals $`\sum_j y_j`$. The sign $`\lambda\gt0`$ follows from $`s^\top w\lt0`$. Even masses are uniquely above $`W_j`$, and odd masses solve $`y\ln(W_j/y)=\lambda`$ with two possible branches. Call the one below $`W_j/\exp(1)`$ small. At most one odd mass can be small. In the coordinates $`\ln y_j`$ the constraint is linear and the diagonal second derivative of the objective is $`\lambda-y_j`$ on the odd side. Oppositely varying two small coordinates contradicts maximality. If one is small its mass is below $`\lambda`$, while masses on the other branch are at least $`\lambda`$. Swapping coordinates on the odd side shows this minimum must have minimum $`W_j`$, hence index four or six.

For no small mass, $f$ is strictly increasing by (5), so the solution is $a$ with multiplier $b$. For one small mass choose index four. Put $`u_j=|\ln(y_j/W_j)|`$. Then

```math
u_j\exp(s_ju_j)=\lambda/W_j,\qquad
f=s^\top w+\sum_j u_j,\qquad
\lambda f'=\sum_j\frac{u_j}{1+s_ju_j}. \qquad (6)
```

Only $`u_4`$ exceeds one. Up to $`\lambda=.013`$ its slope contribution is below $`-1`$, while the other seven together are increasing and below one at the right endpoint. Thus $c$ at $d$ is the unique root in that range. From $`.013`$ through $`.060`$ each certified interval has either negative $f$ or total mass strictly below one. At larger feasible $`\lambda`$ use $`u_4+u_6\ge2`$. Indeed $`(1+v)\exp(-1-v)\ge(1-v)\exp(-1+v)`$ for $`0\le v\lt1`$ by the log ratio or differentiation. The decreasing branch must therefore reach at least $`1+v`$ when the increasing branch is $`1-v`$. The other six contributions increase and already give $`s^\top w+2+\sum_{j\ne4,6}u_j\gt0`$ at $`.060`$. This excludes every larger root. The maximum is one, proving (4).

### Certificate details

Run `python3 -B single.py`. The 14 unknowns are the five distinct entries of $a$, six of $c$, then $`b,d,t`$ in the order in `center`. Take the closed box of radius $`10^{-12}`$ around those decimal rationals. The residual $G$ uses the six distinct weight equalities, the two normalizations, the two log contrasts and the four mixture equations at indices zero, one, two and four. Symmetry and normalization imply the remaining equations. Let $R$ be the point preconditioner printed in algorithmic form in `inverse`, computed by rational elimination followed by truncation. For the center $`z_0`$ the interval calculation gives

```math
\|RG(z_0)\|_\infty\lt10^{-14},\qquad
\sup_z\|I-RG'(z)\|_\infty\lt1/100
```

using maximum row sum. Thus $`z\mapsto z-RG(z)`$ is a contraction into the box and $R$ is nonsingular. This proves existence of the specified root. The code also checks the branch assignments, inequalities in (1), (5) and (6), and the 470 intervals of length $`.0001`$ in the middle range. Of these, 336 have certified negative contrast and the remaining 134 have certified subunit mass.

Integer endpoints use units $`10^{-32}`$. Products and reciprocals round outward. Python Decimal log and exponential at precision 65 use correctly rounded values padded on both sides by one endpoint unit. The arguments are exactly represented decimals and the outputs have magnitude below $`10^{10}`$. Floating-point root searches only suggest brackets which are verified by interval substitution on the chosen monotone branch.

## List construction and remaining test

At any rate $`R\gt C`$ in bits, draw $`\lceil2^{rR}\rceil`$ independent strings of labels according to (3). Each string specifies the product of its $r$ lifted four-bit laws, one permitted visible quadratic with **no cross edges**. Average uniformly. [Cuff v3, Corollary VII.2](https://arxiv.org/pdf/1208.4415v3#page=16) gives vanishing expected TV. Directly, at a fixed word the density relative to the target has mean one over a single random string. Truncate at $`2^{ru}`$ with $`C\lt u\lt R`$. The integrated expected discarded mass tends to zero by the law of large numbers for information density under the joint channel. The empirical average of truncated densities has variance at most $`2^{ru}/\lceil2^{rR}\rceil`$ pointwise. Integrating the square-root bound on mean absolute deviation and adding both discarded tails proves that some fixed list works.

There is no need to communicate a random codebook. Each entry can store $r$ ternary choices and the three fixed parameter tables are shared. This does not bound the work of finding an optimal list. The fixed-error converse requires controlling the entropy of a **single coupled conditional law**. A triple marginal need not be quadratic after other blocks are summed out.
