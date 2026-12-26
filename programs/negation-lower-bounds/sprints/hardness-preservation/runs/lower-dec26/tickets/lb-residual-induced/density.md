# Induced edges on an adaptive sparse witness

Let $m$ be prime, $`k=\Theta(\sqrt m)`$ and $`0\lt u\lt1`$ fixed. On $`\mathbb F_m`$ let $R$ be a product background of density $u$ and $Y$ a set of at most $k$ points drawn independently of $R$. A witness $W$ of size at most $k$ may use all of $R$, $Y$ and other randomness before applying an independent uniform invertible affine map $`\phi`$ to these sets. Primes denote images. All graphs are deterministic, simple and undirected, with the field as vertex set. Write $`e_G(E)`$ for the number of edges inside $E$, $M$ for the total and $`V(G)`$ for the nonisolated vertices.

Fix constants and scales

```math
C=32/u^2,\qquad \eta=u/(64C),\qquad
D=\lceil 128u^{-4}\ln m\rceil,\qquad L_0=D^{24},\qquad \theta_0=u/(8D).
\qquad (1)
```

All estimates allow conditioning on any fixed orders or graphs independent of this entire experiment. They will be used with one map shared by a fixed number of rows.

## An orientation with small outdegrees

For $`\theta_0\le\theta\le1`$ and $`\theta^2\sqrt M`$ above a sufficiently large absolute constant, uniformly in the sets before the map,

```math
\Pr_\phi[e_G(W')\ge\theta M]
=O\left(\frac{\theta^{-7}}{m\sqrt M}\right).
\qquad (2)
```

Orient each edge toward the endpoint of larger degree, breaking ties by any vertex order. A vertex of degree $`d>0`$ has at most $`\min(d,2M/d)\le\sqrt{2M}`$ outgoing edges, since each head has degree at least $d$. Charge a present edge to its tail. With the vertices in decreasing order of outdegree $`a_i`$, let $`A_j`$ be the first $j$ and put $`a_{m+1}=0`$. Thus

```math
e_G(W')\le \sum_{j=1}^m(a_j-a_{j+1})|A_j\cap W'|,\qquad
\sum_{j=1}^m j(a_j-a_{j+1})=M. \qquad (3)
```

Take $`s_0=\lfloor\theta\sqrt M/4\rfloor`$. If all prefixes of length $`j\ge s_0`$ have at most $`\theta j/2`$ hits, the bound in (3) is at most $`s_0\sqrt{2M}+\theta M/2\lt\theta M`$. A large induced count therefore requires a dense intersection in a long prefix. This is an upper estimate on a count. The threshold function itself need not respect that prefix order.

## Counting maps with a dense intersection

We track the dependence on $`\theta`$ in the [earlier fixed-density argument](https://github.com/amcnamara/research-complexity/blob/82255e09f501b98cb4c4dfdb3afc3d96d7fcb624/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-weighted/prefixes.md#a-rich-prefix-of-the-witness). Round a violating $j$ up to a power of two $r$ with $`j\le r\lt2j`$. Then $`s_0\le r\lt4k/\theta\lt m`$ eventually, and the grid $`A_r\times W`$ has more than $`\theta r/4`$ points on the line of the inverse map. Let $N$ be the number of such lines for this $r$. Ordered pairs of distinct points determine at most one line, yielding $`N=O(k^2/\theta^2)`$ since $`\theta r`$ is sufficiently large.

Write $`a=\min(r,|W|)`$, $`b=\max(r,|W|)`$. The characteristic condition $`aN=O(k^3/\theta^2)=o(m^2)`$ holds since $`1/\theta=O_u(\ln m)`$. If $`N^3\ge ab^2`$, [Stevens and de Zeeuw, Theorem 4](https://arxiv.org/pdf/1609.06284v4#page=3), exchanging axes if needed, gives

```math
(\theta r/4)N\ll a^{3/4} b^{1/2}N^{3/4}+N
\ll r^{3/4}(k/\theta)^{1/2}N^{3/4}+N .
```

Absorb the linear term using $`\theta r\ge\theta s_0`$ and raise to the fourth power to obtain $`N=O(\theta^{-6}k^2/r)`$. If $`N^3\lt ab^2`$, then $`N=O((rk^2/\theta^2)^{1/3})=O(\theta^{-2}k^2/r)`$ using $`r\lt4k/\theta`$. Sum the first, weaker bound over dyadic $`r\ge s_0`$ and divide by $`m(m-1)`$ maps. Since $`s_0=\Theta(\theta\sqrt M)`$ this proves (2).

In particular, among $`O(mD^2)`$ specified graphs with $`M\gt L_0`$, the chance that **any** has $`e_G(W')\ge\theta_0 M`$ is $`O_u(D^2D^7/D^{12})=o(1)`$. The size condition in (2) holds as $`\theta_0^2\sqrt{L_0}=\Omega_u(D^{10})`$.

## Two background bounds

For every one of $`O(mD^2)`$ fixed graphs and all vertices simultaneously, except with probability $`o(1)`$,

```math
\begin{aligned}
M\gt0,\quad\Delta(G)\le 2M/D
&\ \Longrightarrow\ e_G(R')\ge u^2 M/2,\\[0pt]
d=\deg_G(v)\ge D
&\ \Longrightarrow\ |R'\cap N_G(v)|\ge ud/2 .
\end{aligned}\qquad (4)
```

Here $`\Delta`$ denotes maximum degree and $`N_G(v)`$ the set of neighbors. The mapped background has the same product law. The first count has mean $`u^2M`$ and changing one bit changes it by at most the corresponding degree. The sum of squared bounds is at most $`2M\Delta\le4M^2/D`$. The bounded differences inequality gives lower tail at most $`\exp(-u^4 D/8)`$. Indeed reveal independent bits in order. Each centered conditional mean increment with range length $a$ has conditional exponential moment at parameter $`\lambda`$ at most $`\exp(\lambda^2a^2/8)`$ by the bounded variable inequality. Multiplication and optimization give probability $`\exp(-2t^2/\sum a^2)`$ or less for a downward deviation by $t$. The second count has binomial lower tail at most $`\exp(-ud/8)`$. Both permit the stated union bounds.

## Protecting a vertex when it is nearly necessary

Discard constant slots. Write $`f(E)=[e_G(E)\ge b]`$ with integer $`1\le b\le M`$. Choose a maximum-degree vertex $p$ once with fixed tie breaking. Let $`M_-=M-\deg_G(p)`$. At an integer cutoff $T$ sufficiently large depending on $u$, protect the vertex $p$ of this slot if

```math
M\ge T,\qquad
M_-\lt b\quad\text{or}\quad (b\gt T\ \text{and}\ M_-\le Cb),
\qquad (5)
```

where the first inequality is required in both cases. This property can only be lost as $T$ increases. Take $`Q=O(m)`$ slots satisfying (5). Consider a fall on deleting **any** nonfirst point, namely

```math
x\in(Y'\cap W')\setminus\{p\},\qquad
f(W')=1,\qquad f(R'\cup(W'\setminus\{x\}))=0. \qquad (6)
```

The chance that (6) occurs in any of these slots is at most

```math
O_u\left(\frac{Q}{m}\left(T^{-1/2}
+\sum_{d\ge\lfloor T/2\rfloor}d e^{-ud/32}\right)\right)+o(1).
\qquad (7)
```

To prove this, first discard the event $`e_G(W')\ge\eta M`$ in any of the slots at cost $`O_u(Q/(m\sqrt T))`$ by (2). When $`M_-\ge b`$, also discard the event $`e_{G-p}(W')\ge M_-/C`$ at the same cost since then $`M_-\ge b\gt T`$. Here $`G-p`$ deletes all edges at $p$. Outside these exceptions a pass requires $`p\in W'`$, including when $`M_-\lt b`$. It also forces

```math
b\lt\eta M,\qquad M_-\le Cb\lt uM/64,\qquad d=|V(G)|\ge M-M_-\ge M/2 .
\qquad (8)
```

A fall requires $`x\in V(G)`$. The new word contains $p$ and the background. At most $`1+2M_-`$ active vertices are outside the neighborhood of $p$, counting $p$ itself. Thus a fall requires

```math
|R'\cap V(G)|\lt b+1+2M_-\lt ud/2 \qquad (9)
```

for sufficiently large $T$, by (8). This deficit is accompanied by $`p\in W'`$ and $`x\in Y'`$ in the same active set. It need not be independent of either fact.

Order the vertices starting with $p$, then the rest of $`V(G)`$, then the isolates. For $`d\ge D`$ the binomial lower tail alone rules out (9) simultaneously with probability $`1-o(1)`$. For smaller $d$ apply the [two-hit deficit estimate (3)–(7)](https://github.com/amcnamara/research-complexity/blob/82255e09f501b98cb4c4dfdb3afc3d96d7fcb624/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-weighted/prefixes.md#a-background-deficit-with-two-prescribed-hits) at cutoff $`\lfloor T/2\rfloor`$. To recall why it applies, condition only on $Y$ and try each possible preimage $z$ of $p$. As the preimage of $x$ varies over $`Y\setminus\{z\}`$, every other active position except $p$ pulls back injectively as a function of that preimage. After dropping $p$, the expected number of deficient choices is at most $`k e^{-ud/32}`$. A changed background bit affects at most $d$ choices and at most $`kd`$ bits matter. Bounded differences as in (4) gives error probability $`\exp(-2\sqrt k/D^3)`$ for an excess of $`k^{3/4}`$. This holds uniformly over all the polynomially many choices with probability $`1-o(1)`$. Only then restrict $z$ to $W$, which may depend on $R$. Summing over at most $k$ such $z$ and at most $d$ choices for $x$ and dividing by $`m(m-1)`$ gives the second term in (7), since $`D^2 k^{-1/4}=o(1)`$. This proves (7). No distributional assumption on the minimizing witness was used.
