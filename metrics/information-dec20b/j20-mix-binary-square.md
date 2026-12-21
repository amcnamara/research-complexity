# How much interaction must cross the two registers?

MIX · `j20-mix-binary-square` · start `b4080581c` · 21 December 2026 UTC. Hand proof, exact finite controls and partial Lean. Independent verification and priority open.

## A necessary condition on every linear-sized input subset

Take the uniform graph of ordinary unsigned $m$-bit squaring with one $2m$-bit output register and no auxiliary bits. The designer knows the graph and chooses a mixture of $M$ visible quadratic laws, with a private label selected before sampling. Precision, description of fields, randomness and computation are free. Error is TV on all $3m$ bits. This note proves a lower bound with a restriction on the interactions **between** registers. The unrestricted question remains open.

In fact let $X$ be uniform on $m$ signs and $`Y=f(X)`$ for **any injective map** into $l$ signs. Write $P$ for this joint law. Use signs obtained by the fixed affine recoding of both registers. A component can have arbitrary local log weights $`a,b`$ on the two registers and a real $m$ by $l$ matrix $J$,

```math
 \log q(x,y)=a(x)+b(y)+x^\mathsf T J y .
```

Normalization is absorbed into the local weights. For a set $R$ of input indices put

```math
 T_R=\max_{x,y}\left|\sum_{i\in R} x_i(Jy)_i\right|=\max_y\sum_{i\in R}|(Jy)_i|.
```

Fix $`C\ge0`$ and $`0\lt\alpha\le1`$. In each component allow a different $R$, of size $`n\ge\alpha m`$, and require $`T_R\le Cn`$. The other rows are unrestricted. For overlap $`\rho=1-\mathrm{TV}(P,Q)`$ with the mixture,

```math
 \log M\ \ge\ c(C)\alpha m+2\log\rho,\quad c(C)=\min\{\delta,\delta^2/L^2\},\quad \delta=e^{-4(C+1)},\quad \eta=\delta/16,\quad \tau=\eta^2/(12(C+1)^2),\quad L=4(C+1)/\tau . \qquad (1)
```

Logs are natural. This includes limits of eligible components. At TV $`1/8`$ the label count is exponential and its address length in bits is linear, matching the trivial point-mass upper in order. For subexponential lists with overlap bounded below, at least one component must eventually exceed every fixed price per input on **every** subset of size at least $`\alpha m`$, for each fixed $`\alpha`$. More precisely, for a given fixed $`C,\alpha`$, eligible components together contribute at most $`\sqrt{M}\exp(-c(C)\alpha m/2)`$ to overlap even if the list also contains ineligible components.

The condition is on a bilinear form, so an arbitrary choice of diagonal terms cannot change it. For example a cross operator norm bounded by a constant works at $`l=2m`$. Within either register one can still use arbitrarily strong interactions on every edge.

## Removing concentrations of the row budget

On rows $R$ greedily remove disjoint subsets of size at most $`\tau n`$ with restricted price greater than $`\eta n`$ until none remain. Their union has size at most $`n/4`$. To see this, let the number removed be $k$, with maximizing row sign witnesses $`x_j`$ supported on their respective sets and zero elsewhere. Put $`v_j=J^\mathsf T x_j`$, so $`\|v_j\|_1\gt\eta n`$. For independent fair signs $`\sigma_j`$ we have

```math
 Cn\ge\mathbb E\left\|\sum_j\sigma_j v_j\right\|_1 \ge \frac{1}{\sqrt3}\sum_i\left(\sum_j v_{j,i}^2\right)^{1/2} \ge \frac{1}{\sqrt3}\left(\sum_j\|v_j\|_1^2\right)^{1/2}.
```

Disjoint supports give the first bound, since zero rows can be filled by averaging random signs. For a scalar signed sum $Z$ its fourth moment is at most three times the square of its second moment by expansion. Two applications of Cauchy–Schwarz to the second and third absolute moments give $`\mathbb E|Z|\ge\sqrt{\mathbb E Z^2/3}`$. The last bound is the triangle inequality on the column vectors of absolute values. Hence $`k\eta^2\le3C^2`$ and $`k\tau\le1/4`$.

Keep the remaining $`r\ge3n/4`$ rows. Denote the input on these rows by $A$, the remaining input by $B$ and the retained submatrix by $`J_0`$. For any output signs $y$,

```math
 |(u-v)^\mathsf T J_0 y|\le 2\eta n \quad\text{if}\quad d_{\rm Ham}(u,v)\le\tau n. \qquad (2)
```

Always the upper bound $2Cn$ holds. This selection is important for heavily concentrated rows.

## A comparison preserving both register laws

Fix any law $`\nu`$ on the graph, and use $`D=D(\nu\Vert P)`$ and $`D_q=D(\nu\Vert q)`$. Under $`\nu`$, couple $A$ given $B$ to uniform signs $U$ independent of $B$. Successively couple the next input coordinate maximally to a fresh fair sign. By Pinsker on those bits, Cauchy–Schwarz, and the chain rule,

```math
 \mathbb E d_{\rm Ham}(A,U)\le\sqrt{rD/2},\qquad H(A\mid B)\ge r\log 2-D.
```

This is the product Hamming transportation inequality [of Marton, exposition Theorem 8.2](https://www.hse.ru/data/2016/11/24/1113029206/Concentration%20inequalities.pdf#page=243). The displayed coupling also proves the version used here.

Independently flip each coordinate of $U$ at rate $`\delta`$, obtaining $V$. Draw $`A'`$ by running the conditional channel from $`(B,U)`$ to $A$ with $`(B,V)`$ as input and fresh randomness. Then $`(A',B,V)`$ has exactly the original law of $`(A,B,U)`$. Use the trial law $T$ of $`(A',B,Y)`$ with the original output. Its register marginals are unchanged. Initially $`(A,B)`$ is determined by $Y$ by injectivity. With $h$ binary entropy in nats, conditional data processing gives

```math
 H(T)-H(\nu)=H(A'\mid B,Y) \ge H(A\mid B)-I(U;V\mid B) \ge r h(\delta)-D . \qquad (3)
```

The local scores cancel exactly, as do all cross rows off the retained set. Apply (2) on both couplings and Markov on their exceptional events. Between $`U,V`$ the mean is simply scaled by $`1-2\delta`$. The resulting score loss satisfies

```math
 \mathbb E_\nu\log q-\mathbb E_T\log q =\mathbb E[(A-A')^\mathsf T J_0 Y] \le 2\delta Cn+4\eta n+\frac{4C}{\tau}\sqrt{rD/2} . \qquad (4)
```

Since $`D(T\Vert q)\ge0`$, $`D_q`$ is at least the entropy gain minus the score loss. Use $`h(\delta)\ge4(C+1)\delta`$ and $`r\ge3n/4`$ to obtain

```math
 (D+D_q)/n\ge 2\delta-L\sqrt{D/n}.
```

If the square-root term with its multiplier exceeds $`\delta`$, use $`D/n\ge\delta^2/L^2`$. Otherwise use the displayed bound directly. Thus $`D+D_q\ge c(C)n`$.

Taking $`\nu`$ proportional to $`\sqrt{Pq}`$ makes this sum minus twice the log affinity. Approximation gives the result on limits. Bound pointwise overlap by geometric mean and apply subadditivity of square root and Cauchy–Schwarz over label weights to get (1). This also proves the separate assertion for the sublist, bounding the overlap of its subprobability with $P$.

## A different restriction on the full interaction

The supervisor suggested applying independent marginal refresh when the full zero-diagonal symmetric matrix $W$ of a quadratic score $`z^\mathsf T Wz/2`$ admits a diagonal upper bound $`W\preceq\mathrm{diag}(d)`$ with $`\sum_i d_i\le C m`$. Here arbitrary linear fields remain allowed. This covers e.g. the negative complete interaction $`I-\mathbf1\mathbf1^\mathsf T`$, which violates (1)'s cross hypothesis at $`l=2m`$ on every linear-sized input set.

For the same $`\nu`$, independently refresh every coordinate from its marginal at rate $`s\in(0,1)`$. The refreshed output has the same single-coordinate marginals. By independence of the channels and the chain rule its entropy is at least $`H_\nu(Y)=m\log2-D`$. Given original $Y$, the new input is independent of the new output. All but at most $8D$ input coordinates have probabilities in $`[1/4,3/4]`$ by Pinsker and subadditivity. Conditional on $Y$, each such input sign flips independently with probability between $`s/4`$ and $`3s/4`$, contributing at least $`h(s/4)`$ in entropy. Thus the entropy gain is at least $`(m-8D)h(s/4)`$. For the original covariance $`\Sigma`$, the score loss is

```math
 \tfrac12(2s-s^2)\mathop{\mathrm{tr}}\nolimits(W\Sigma) \le s\sum_i d_i\Sigma_{ii}\le s C m ,
```

since $`d_i\ge0`$ and all off-diagonal covariances shrink by $`(1-s)^2`$. A fixed sufficiently small $s$ therefore forces $`D+D_q=\Omega_C(m)`$, again giving an exponential lower bound. Free diagonal shifts of $W$ would invalidate the hypothesis, which is why its diagonal is fixed to zero.

## The direct difference-mask bound fails on the entire graph

Write $`L_0=2^m`$. Let $`t=x\mathbin{\oplus}x'`$ be the input XOR and $`s=x^2\mathbin{\oplus}(x')^2`$ the output XOR of two graph words, in unsigned representation. Define $`\lambda(x)`$ to count trailing zero bits, taking $`\lambda(0)=m`$.

**If $`\lambda(x)\ne\lambda(x')`$, the pair of masks identifies the unordered pair uniquely, even against competitors with equal trailing counts.** To see this, let $h$ be the first differing input position, starting at zero. Unequal trailing counts force both words divisible by $`2^h`$, with opposite parities after division. Thus the first differing output position is $2h$.

Conversely any alternative with these masks has the same first differing positions. The exponent of two in the input difference is $h$. The difference of the squares shows that the exponent in the sum is also $h$, because the exponent in any nonzero difference is exactly its first differing position. Adding and subtracting two odd multiples of $`2^h`$ gives multiples of $`2^{h+1}`$, so both alternative inputs are divisible by $`2^h`$.

Divide the inputs by $`2^h`$, shifting their squares right by $2h$. The two shortened masks are known. Orient the first input odd. Its square is one modulo eight. Thus bit two of the output mask gives bit one of the even input, and the input mask gives bit one of the odd input, whenever two input bits remain. For a longer alternative let $`j\ge2`$ be the first differing position between the two oriented candidates. The input mask forces the same position for the corresponding even candidates. Changing an odd input $z$ by $`2^j v`$ for $v$ odd changes its square by

```math
 2^{j+1}v(z+2^{j-1}v),
```

an odd multiple of $`2^{j+1}`$. The corresponding change for an even input is divisible by $`2^{j+2}`$. This would toggle bit $`j+1`$ of the output mask, a contradiction. All positions used fit the two registers.

The class sizes for $`\lambda`$ are $`L_0/2,L_0/4,\ldots,1,1`$, so exactly

```math
 L_0^2-\left(1+\sum_{j=0}^{m-1}4^j\right)=\frac{2(L_0^2-1)}{3} \qquad (5)
```

ordered pairs have unequal counts. This is slightly less than two thirds of all ordered pairs including repetitions, and more than two thirds among distinct words.

For each such mask the unchanged projection is fixed and the two changed projections differ. Thus the graph of the two projections has two edges sharing a vertex, a constant common value for **every** value recoverable from both sides, and maximum degree product two. Both the largest-fiber sum of [`4508c64c7`, (2)](j20-mix-parabola-extensive.md) and the degree-product sum of [`0286f3fb7`](j20-check-parabola-extensive.md) are at least (5). This blocks an exponential lower from either single application. More generally on any retained set $H$ of size $`u\gt L_0/2`$ at least $`u(u-L_0/2)`$ ordered pairs have unequal trailing counts since no class has more than $`L_0/2`$ elements. Thus keeping any fixed fraction above one half still leaves the same obstruction. One might instead work on a single class, for instance only the odd inputs. A proof there could matter at error $`1/8`$.

## Why this leaves an unrestricted problem

The result on [five registers `4508c64c7`](j20-mix-parabola-extensive.md) and the [degree check `0286f3fb7`](j20-check-parabola-extensive.md) permit arbitrary cross strengths. The unchanged-input value can still be recovered on nonzero input masks by (3) of the five-register proof. With a single ordinary register, many difference masks already name the entire unordered pair at small sizes. At $`m=11`$, among $`4{,}194{,}304`$ ordered pairs, $`4{,}075{,}834`$ have no other pair with the same mask up to order. The sum of maximum unchanged-input fiber counts, using a constant on the zero mask, is $`4{,}139{,}222`$. This finite test gives no asymptotic bound.

Neither can closeness of covariances to identity by itself remove all large interactions. The [supervisor's sum graph `d263dedda`](j20-supervisor-sum-graph.md) has this closeness even for all retained subsets of entropy deficit $`o(m)`$, yet admits one component with arbitrarily strong affine penalties. It uses full sums in place of a square. This is a counterexample to the suggested covariance implication, with no conclusion about whether the square has such approximants.

[Jain, Koehler and Mossel, Theorem 1](https://proceedings.mlr.press/v75/jain18b/jain18b.pdf#page=3) bounds the mean-field free energy gap in terms of the whole Ising interaction's Frobenius norm. Here the local factors are arbitrary in (1), the trial is coupled, and the cost is visible mixture size at fixed whole-word error. The new comparison uses the inverse conditional channel after fair-bit noise and removes small groups carrying disproportionate price. Archive and primary searches did not identify the same implication. No priority or complexity claim.

[Python](j20-mix-binary-square.py) checks 2,430 row partitions and 6,400 coupling entries with exact marginals, numerical entropy comparisons and all paired masks through $`m=11`$. [Lean](j20-mix-binary-square.lean) checks the scalar moment, deletion, entropy margin and threshold steps with `--trust=0` and only `propext`, `Classical.choice` and `Quot.sound`. It also checks the parity expansions, the seed residues and scalar estimates for the count. The general probability, digit induction and counting proofs remain handwritten.
