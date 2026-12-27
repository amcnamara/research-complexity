# A polynomial range of degrees by a walk on a finite grid

**Candidate extension using a 2026 preprint.** Keep [the exact model and parameters](transfer.md). There is a constant $`c_j\gt0`$ such that on **one** YES law (2) holds for all menus satisfying (1) with

```math
k\le d=\left\lfloor\frac{c_j}{n}\sqrt{S/s}\right\rfloor
=\Theta_j\left(N^{(\mu-\sigma)/2}/n\right). \qquad (6)
```

In particular $`(\mu-\sigma)/2\ge5/16`$. The law uses exact independence on short lists of positions at each step and a circuit evaluating *one requested bit* of the walk. A seed length bound or an efficient algorithm to print the entire table would not on its own give this cost.

## External input and relation to earlier walks

Use a polynomial sign function $`f(x)=(-1)^{P((1-x)/2)}`$ on $`\{-1,1\}^L`$ with binary degree at most $`d`$. Write its real multilinear extension as

```math
f(x)=\sum_{i=0}^L f_i(x),\qquad
f_i(x)=\sum_{|I|=i}\widehat f(I)\prod_{a\in I}x_a .
```

The extension at $`x\in[-1,1]^L`$ is exactly the expectation on independent signs of means $`x`$. In particular $`f(0)`$ is the mean on the sign cube. We use the following **external preprint premise** from [Chattopadhyay, Hatami, Lee, Lovett, Tal and Viola, v2 of 11 October 2026, Corollary 4.2, p. 17](https://arxiv.org/pdf/2609.28839v2#page=17). For all such functions, including all their Boolean restrictions, and $`1\le i\le L`$,

```math
\max_{u\in\{-1,1\}^L}|f_i(u)|\le(16d)^i . \qquad (7)
```

This bounds a **signed sum** at each level. We never bound the sum of absolute coefficients by (7). The constant is from v2. Restrictions have degree at most $`d`$ and one can leave unused variables as dummies.

The argument follows the polarizing walks of [Hatami and Hoza, TR23-019, §§5.1, Lemmas 5.1.12–13 and 5.1.17](https://eccc.weizmann.ac.il/report/2023/019/download/), and the Fourier truncation in [Cohen, TR26-243, Proposition 3.1 and §4](https://eccc.weizmann.ac.il/report/2026/243/download/). We give the needed walk and rounding arguments below. Here we can afford exact limited independence, need bounded arithmetic per address, and may spend unrestricted randomness to draw a table. Every resulting **table** must have a small circuit. This lets us truncate the number of rounding corrections directly, without constructing a short-seed product sampler.

## One step

Set

```math
r=8sn,\quad \rho=2^{-\lceil\log(32d)\rceil},\quad H=2^{16n},\quad
T_0=256n/\rho^2 .
```

In particular $`1/(64d)\lt\rho\le1/(32d)`$. Start at $`y=0`$ and take $`T_0`$ steps. At each step draw a fresh $`r`$-wise independent uniform sign vector $`Y`$ on the $`L`$ addresses. At each address independently of the other *values of the state*, use the update

```math
D_i=1-|y_i|,\quad
a_i=\lfloor H\rho D_i\rfloor/H,\qquad y'_i=y_i+a_iY_i . \qquad (8)
```

The coordinates of $`Y`$ need only the stated limited independence. Each state lies on the mesh $`1/H`$ in $`[-1,1]`$. The floor is part of the update and costs no additive error in the following calculation.

First, for every restricted sign function $`g`$,

```math
|\mathbb E g(\rho Y)-g(0)|\le
\sum_{i\gt r}\rho^i(16d)^i\le2^{-r}. \qquad (9)
```

Indeed the nonconstant levels through $`r`$ have zero mean, and (7) controls every remaining level pointwise. To use this at an arbitrary current $`y`$, put $`b_i=a_i/\rho\le1-|y_i|`$. As a function of $`x`$, the multilinear expression $`f(y+b\odot x)`$, with coordinatewise multiplication $`\odot`$, is a convex combination of restrictions of $`f`$. Independently at each position keep the variable with probability $`b_i`$ and otherwise fix it to a sign of mean $`y_i/(1-b_i)`$. For $`b_i=1`$ always keep it. Each monomial has the desired expectation by independence. Applying (9) to this combination for fixed $`y`$ gives $`|\mathbb E[f(y')\mid y]-f(y)|\le2^{-r}`$. Thus the mean of $`f`$ at the last state differs from $`f(0)`$ by at most $`T_0 2^{-r}`$.

## Rounding with a bounded number of changes

Fix one coordinate and write $`D=1-|y_i|`$ and $`a=a_i`$. The two possible new distances from the nearer endpoint are at most $`D-a`$ and $`D+a`$ in some order. Since $`0\le a\le D`$, the conditional mean of $`\sqrt{D'}`$ is at most

```math
\frac{\sqrt{D-a}+\sqrt{D+a}}2
\le\sqrt D\left(1-\frac{(a/D)^2}{8}\right) \quad (D\gt0). \qquad (10)
```

For the second inequality divide by $`\sqrt D`$ and square the left average. This gives $`(1+\sqrt{1-(a/D)^2})/2\le1-(a/D)^2/4`$. Taking the square root proves (10). At zero the distance stays zero.

If $`D\ge2/(H\rho)`$ then $`a/D\ge\rho/2`$. Below that threshold the mean square root does not increase. With $`\lambda=\rho^2/32`$ and $`b_*=\sqrt{2/(H\rho)}`$, the conditional mean is therefore at most $`(1-\lambda)\sqrt D+\lambda b_*`$ in both cases. Iterating from distance one gives

```math
\mathbb E\sqrt{D_{\rm final}}\le e^{-\lambda T_0}+b_*
\le e^{-8n}+\sqrt{128d/H}\le N^{-5}
```

eventually, using $`d\le N`$.

Given the last state, independently round its coordinates to signs of the specified means. Let $`F_i`$ indicate disagreement with the sign of the state, taking the sign of zero to be positive. Each disagreement has unconditional probability $`\mathbb E D_{\rm final}/2\le N^{-5}`$. Any $`r`$ coordinate histories are independent because the step vectors are independent across time and each coordinate update uses only its own history. Their private rounding coins are independent too, so the disagreement indicators are $`r`$-wise independent **unconditionally**. Hence

```math
\Pr\left[\sum_i F_i\ge2s\right]\le\binom L{2s}N^{-10s}
\le N^{-8s}=2^{-8sn}.
```

Whenever this event occurs replace the rounded vector by the signs of the state, keeping no disagreements. Otherwise keep the rounded vector. In every outcome there are fewer than $`2s`$ corrections to the state signs. Convert the result from signs to bits to obtain $`W`$. The ideal independent rounding gives exactly the multilinear expectation. Truncation changes a sign expectation by at most twice the exceptional probability. Thus

```math
|\mathbb E(-1)^{P(W)}-\mathbb E(-1)^{P(U)}|
\le(T_0+2)2^{-8sn}\le2^{-7sn}
```

for large lengths, since $`\log(T_0+2)=O(n)=o(sn)`$. Truncation changes the law on the rare outcomes and does not discard any seeds.

## Source gate accounting

For one step, generate $`Y`$ by evaluating a random polynomial at the distinct padded address indices in the binary field of dimension $`b=2^{\lceil\log n\rceil}`$. Take the first coordinate of each value as a sign bit. Use $`u^2`$ independent uniform coefficients with $`u=\lceil\sqrt r\rceil`$. Any $`r`$ evaluations are independent uniform field elements by interpolation. Use independent coefficients between steps and separate randomness for the old word $`Z(X)`$.

For a fixed draw, evaluation of one sign at the requested address costs $`O_j(r)`$ gates by the same [matrix computation](../tape-scale-stream/travel.md#source-parameters-and-gate-cost) used for the old word. To see the scaling, with $`p=\lfloor(\log u)/2\rfloor`$ and the same external bilinear rank bound $`8b`$, the cost is at most

```math
128bu^2/p+O(ub^2+b^2)=O_j(r).
```

Indeed $`p/n\to\sigma/4\gt0`$ and $`b\le2n`$. The computation forms powers through $`u`$, applies the fixed coefficient matrices by groups of $`p`$ columns using precomputed subset XORs, and combines the products by Horner evaluation in the $`u`$-th power. Each step has its own coefficients and **each copy** incurs this cost.

The state at one address is a signed integer scaled by $`H`$, of width $`O(n)`$. Its floor in (8) takes a subtraction and a fixed right shift on a nonnegative integer. Absolute value, selection and the signed update use $`O(n)`$ gates by elementary bitwise circuits with carries. No other address is needed. Each of the fewer than $`2s`$ corrections can be fixed by its address with $`O(n)`$ gates for equality and combination. The final sign and conditional flip finish a circuit of size

```math
O_j\big(T_0(r+n)+sn\big)=O_j(d^2s n^2).
```

Only the addresses of the retained corrections are fixed in this last part. There is no circuitry for a global test of their count. For the support assertion, one selects a circuit for each resulting table, with no requirement that the machine find it. All randomness, including the private coins to round, can be finite since the state coordinates are dyadic.

Choose $`c_j`$ sufficiently small to put the shift cost below $`S/16`$. The [old row circuit](transfer.md#the-distributional-input-to-the-proof), the final XOR and the two high address bits still fit the original budgets. This verifies both inputs to [the transfer](transfer.md#from-one-atom-to-arbitrarily-many-calls) for (6). The row uniformity is exact conditional on the entire walk and rounding. We never condition the walk on an observed polynomial value.

### The cost of seeding a larger comparison

For any integer $`u_0\ge1`$ with $`u_0 s n\le N^{1-\delta}`$ for fixed $`\delta\gt0`$, replace $`r`$ by $`8u_0sn`$ and the truncation threshold by $`2u_0s`$. The same proof gives error $`2^{-7u_0sn}`$ and cost $`O_j(d^2 u_0 s n^2)`$ for the shift. In particular a single enlarged law can supply joint point estimates on many outputs when the degree ceiling is smaller. This trade will be useful for lists of adaptive descriptions.
