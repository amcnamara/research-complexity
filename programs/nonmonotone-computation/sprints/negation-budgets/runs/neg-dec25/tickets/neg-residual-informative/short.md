# Short exchanges and a fixed set of zeros

Use [the sampling setup](pools.md) with a fixed choice of matching $`\sigma_\pi\subseteq Y(\pi)`$ whenever possible. Take $`D_\pi=\sigma_\pi\setminus\pi`$, $`m=|D_\pi|`$, $`t=w/n\to\infty`$.

**Fixed test.** Let $B$ be any fixed pool of at most $n$ cells. Let $F$ be any fixed set of at least $`w/2`$ forbidden cells. For uniform $`\pi`$, the probability of a witness with

```math
m\le n/4,\qquad D_\pi\subseteq B,\qquad \sigma_\pi\cap F=\varnothing
```

is at most $`(n+1)^2\exp(-\Omega(t))`$, uniformly. The conclusion allows the witness to depend arbitrarily on the permutation.

Fix $m$ and pad $B$ to $n$ positions by dummies. For a choice of $m$ positions giving a real matching $D$ on rows $I$ and columns $J$, we must have $`\pi(I)=J`$. This costs $`1/\binom nm`$. Conditional on that event the complement is a uniform bijection. It must avoid every cell of $F$ off $I$ and $J$.

We show that, apart from a proportion $`(n+1)\exp(-\Omega(t))`$ of the choices of positions, every such real matching leaves at least $`|F|/10`$ of $F$ on the complement. Instead of sampling exactly $m$ positions first, take each independently with probability $`\theta=m/n`$. Conditioning on count $m$ costs at most $`n+1`$ since this is a mode.

For each row $i$ let $`Z_i`$ indicate that **exactly one** of its $b_i$ real positions has been sampled. These indicators are independent across rows. A row of positive degree has

```math
\Pr[Z_i=1]=b_i\theta(1-\theta)^{b_i-1}\le 27/64 .
```

For degrees one through four maximize on $`[0,1/4]`$ at the right endpoint. For larger degrees the unconstrained maximum is $`(1-1/b_i)^{b_i-1}`$, decreasing with $b_i$, since $`(1+1/x)^x`$ increases. A row of degree zero contributes nothing. Write $`u_i=|F\cap(\{i\}\times[n])|/n`$ and $`U=\sum_i u_i=|F|/n\ge t/2`$. For any small constant $`\lambda\gt0`$,

```math
\mathbb E\exp(\lambda\sum_i u_iZ_i)
\le\exp((27/64)(e^\lambda-1)U)
```

by convexity on the unit interval and independence. Since $`27/64\lt 9/20`$, Markov bounds the probability of covering more than $`9U/20`$ in this sum by $`\exp(-\Omega(t))`$. The same calculation holds on the column side. A valid matching covers records only at rows and columns counted by these indicators. A union bound now proves the claimed remaining area.

On the complement of side $`n-m`$ apply the [elementary fixed-set avoidance estimate](https://github.com/amcnamara/research-complexity/blob/cef87522689c0e09f50c4f1655518a6194c8d03d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-subgraphs/subgraphs.md#two-counting-facts-for-a-single-call). Avoidance of $v$ cells costs at most $`\exp(-v/(2(n-m)))`$. With the remaining area above this is at most $`\exp(-t/40)`$. Summing over $D$ cancels the conditional binomial price exactly. Then sum over $m$. The zero-change case uses the empty matching and is included.

## Variable certificates

Let each partial permutation $R$ of size at most $`k=O(\ln n)`$ specify any fixed set $`F(R)`$. For any fixed $`C\ge2`$ take the pools from [the unconditional cover](pools.md#the-final-union) for the chosen witnesses, leaving error below $`n^{-C}`$. Taking the union of the fixed estimate over those pools and the at most $`n^{3k}`$ records gives

```math
\Pr\left[
\begin{aligned}
&m\le n/4,\quad\exists R\subseteq\pi,\quad |R|\le k,\\[0pt]
& |F(R)|\ge w/2,\quad \sigma_\pi\cap F(R)=\varnothing
\end{aligned}\right]
\le n^{-C}+\exp(O_C((\ln n)^2)+3k\ln n-\Omega(t)).                  \qquad (5)
```

Only inputs with a witness are counted. In particular for $`t\gg(\ln n)^2`$ this is at most $`2n^{-C}`$ eventually. The second term pays separately for the records and the unrestricted pool cover. It does not give the desired inverse polynomial estimate for $`\ln n\ll t\ll(\ln n)^2`$.
