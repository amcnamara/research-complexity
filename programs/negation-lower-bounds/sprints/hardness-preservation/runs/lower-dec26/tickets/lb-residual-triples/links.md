# Restoring background trials for a shared pair

For triples $`\{p,q,v_i\}`$ with distinct $`v_i`$, retaining $p$ still leaves every trial dependent on $q$. On an independent background of density $u$ outside $p$, the number of completed triples has law $`[q\text{ present}]\cdot\mathrm{Bin}(d,u)`$ for $d$ triples. It is zero with probability at least $`1-u`$. With triples $`\{p,v_i,w_i\}`$ and all $`2d`$ other vertices distinct, the count has law $`\mathrm{Bin}(d,u^2)`$. This is the distinction missing from a direct use of [the graph step (11)](https://github.com/amcnamara/research-complexity/blob/610bd7ccd2c566eb3455918088daa3dc060e58b7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-induced/peeling.md#the-list-of-vertices).

The first family offers a different comparison. Retaining **both** $p$ and $q$ gives $d$ different one-point trials. Deleting either can be dangerous only if the sparse witness contains both. We give a deterministic choice of common vertices for which this reasoning covers arbitrary overlaps.

## Setup and two scales

The requested case has $`r=3`$ and every edge of size three. The proof below works without change for a fixed integer $`r\ge2`$ with edge sizes between two and $r$ inclusive. Let $H$ be a simple hypergraph on the prime field $`\mathbb F_m`$. Write $`e_H(X)`$ for the number of its edges contained in $X$, and $M$ for the total. Let $`k=\Theta(\sqrt m)`$. A product set $R$ of fixed density $`0\lt u\lt1`$ and a witness $W$ of at most $k$ points will be mapped by one fresh uniform invertible affine map. Denote their images by $`R',W'`$. The witness may be chosen from the entire background and other random data before the map. All the hypergraphs here are fixed independently of this experiment.

Use the parameters

```math
D=\lceil128 r u^{-2r}\ln m\rceil,\qquad
L_0=D^{12r^2},\qquad
\theta_0=\frac{u^r}{4D^{r-1}},\qquad C=4u^{-r}. \qquad (1)
```

## Few induced edges on the witness

Whenever $`\theta_0\le\theta\le1`$ and $`\theta^2 M^{1/r}`$ exceeds a sufficiently large constant depending only on $r$, uniformly conditional on the sets before the map,

```math
\Pr[e_H(W')\ge\theta M]
=O_r\left(\frac{\theta^{-7}}{m M^{1/r}}\right). \qquad (2)
```

The constant permits the fixed bounds in $`k=\Theta(\sqrt m)`$. Assign each edge to a vertex of minimum degree on that edge, breaking ties by any fixed order. The load at any vertex is at most $`r M^{1-1/r}`$. Indeed a vertex of degree at most this large satisfies the claim immediately. For a vertex of greater degree there are fewer than $`M^{1/r}`$ vertices of at least its degree by the degree sum. Every assigned edge is determined by a set of between one and $`r-1`$ such other vertices. Simplicity bounds the number of choices by $`\sum_{i=1}^{r-1}M^{i/r}`$.

Sort the loads $`a_i`$ in nonincreasing order, append a zero and write $`A_j`$ for the first $j$ vertices. Charging present edges to their assigned vertices gives

```math
e_H(W')\le\sum_{j=1}^m(a_j-a_{j+1})|W'\cap A_j|,\qquad
\sum_{j=1}^m j(a_j-a_{j+1})=M. \qquad (3)
```

If every prefix of length at least $`s_0=\lfloor\theta M^{1/r}/(4r)\rfloor`$ has hit fraction at most $`\theta/2`$, the first sum is at most $`s_0 r M^{1-1/r}+\theta M/2\lt\theta M`$.

For completeness, the [dyadic grid estimate](https://github.com/amcnamara/research-complexity/blob/610bd7ccd2c566eb3455918088daa3dc060e58b7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-induced/density.md#counting-maps-with-a-dense-intersection) holds also at this scale. Round a violating length up to a power of two $b$ with $`s_0\le b\lt4k/\theta\lt m`$. The line of the inverse affine map has more than $`\theta b/4`$ points in $`A_b\times W`$. The number $N$ of such lines is $`O(k^2/\theta^2)`$ by counting pairs of points. Put $`a=\min(b,|W|)`$ and $`c_1=\max(b,|W|)`$. We have $`aN=O(k^3/\theta^2)=o(m^2)`$ since $`1/\theta`$ is at most polylogarithmic. For $`N^3\ge a c_1^2`$, [Stevens and de Zeeuw v4, Theorem 4](https://arxiv.org/pdf/1609.06284v4#page=3) after swapping axes if needed gives

```math
(\theta b/4)N\ll b^{3/4}(k/\theta)^{1/2}N^{3/4}+N .
```

Absorb the last term since $`\theta b\ge\theta s_0`$ is sufficiently large. This gives $`N=O(\theta^{-6} k^2/b)`$. For $`N^3\lt a c_1^2`$ we have $`N=O((bk^2/\theta^2)^{1/3})=O(\theta^{-2}k^2/b)`$. Summing the weaker bound over dyadic $`b\ge s_0`$ and dividing by $`m(m-1)`$ maps proves (2). Thus over $`O(mD^r)`$ predetermined hypergraphs with $`M\gt L_0`$, the probability of any witness count reaching $`\theta_0 M`$ is

```math
O_{u,r}(D^{r+7(r-1)-12r})=o(1). \qquad (4)
```

## Choosing the common vertices

Start at $`H_1=H`$. At stage $i$ write $`M_i=|H_i|`$ and $`d_i(S)=|\{e\in H_i:S\subseteq e\}|`$. While $`M_i\gt L_0`$, look for a nonempty set $S$ with

```math
|S|\lt r,\qquad d_i(S)\gt M_i/D^{|S|}. \qquad (5)
```

If there is none, stop. Otherwise choose such a set $`S_i`$ of **largest cardinality**, breaking ties deterministically. Delete all edges containing it to obtain $`H_{i+1}`$. Call $`S_i`$ the core of that step. The terminal hypergraph is $`H_*`$. The number of steps is $`O_r(D^r)`$ because $`M_1\le r m^r`$ and each step removes more than a fraction $`1/D^{r-1}`$. Singleton steps have distinct vertices.

Write $`d_i=d_i(S_i)`$. The link

```math
\mathcal L_i=\{e\setminus S_i:e\in H_i,\ S_i\subseteq e\}
```

has $`d_i`$ distinct edges, possibly including the empty set for mixed sizes. Its maximum vertex degree is at most $`d_i/D`$. For $`|S_i|\le r-2`$, any greater degree would give a larger set in (5) by adjoining one vertex. For $`|S_i|=r-1`$ every degree in the link is at most one by simplicity, and $`d_i\gt M_i/D^{r-1}\gt D`$. This explains the preference for a pair over a singleton in the triple case.

## Concentration after exposure

For any fixed multiset of $Q$ sets of sizes at most $r$, let $Z$ count the members contained in $`R'`$, with multiplicity. Let $A$ be a fixed set of vertices outside which all degrees are at most $`Q/D`$. Conditional on the background bits in $A$, for $`Q\gt0`$ we have

```math
\Pr\left[Z\lt\mathbb E[Z\mid R'\cap A]-u^rQ/4\mid R'\cap A\right]
\le \exp(-u^{2r}D/(8r)). \qquad (6)
```

Indeed $`R'`$ has the product law. The remaining bits are independent after this exposure. Changing one changes $Z$ by at most its degree, and the sum of squares of those degrees is at most $`rQ^2/D`$. The bounded differences estimate, as derived in [the graph argument (4)](https://github.com/amcnamara/research-complexity/blob/610bd7ccd2c566eb3455918088daa3dc060e58b7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-induced/density.md#two-background-bounds), gives (6). It holds for each exposure with the same upper bound, so unconditioning requires no union over assignments to $A$.

Use (6) with $A$ empty on all links. Also use it on the terminal hypergraph when $`M_*=|H_*|\gt L_0`$, since then even singleton sets fail (5). The means are at least $`u^r`$ times the respective edge counts. Together with (4), outside an event of probability $`o(1)`$ we therefore have

```math
\begin{aligned}
e_{H_i}(W')&\lt\theta_0 M_i\lt u^r d_i/2\le e_{\mathcal L_i}(R'),\\[0pt]
M_*\gt L_0&\ \Longrightarrow\ e_{H_*}(W')\lt\theta_0 M_*\le e_{H_*}(R').
\end{aligned} \qquad (7)
```

These statements hold simultaneously for $`O(m)`$ original slots, each with its own list of steps, and a fixed number of rows. Indeed the exponential term in (6) is at most $`m^{-16}`$ and the family has size $`O(mD^r)`$. There is no conditioning on a core being present in a word. Once a new word contains both $`S_i`$ and $`R'`$, it completes all the edges counted by $`e_{\mathcal L_i}(R')`$.

## Forcing a large count away from a specified point

Take a hypergraph $F$ avoiding a point $p$, with $`Q=|F|\gt Cb`$ for positive integer $b$. We want at least $b$ of its edges in $`R'`$ by a test of only a few bits. Take $A$ to consist of the vertices of degree greater than $`Q/D`$. There are at most $`rD`$ and $`p\notin A`$. Require

```math
\mu(R'\cap A)=\sum_{e\in F} [e\cap A\subseteq R']u^{|e\setminus A|}
\ge u^r Q/2. \qquad (8)
```

This test is increasing in the bits of $A$. The left side is the conditional mean of $`e_F(R')`$, lies in $`[0,Q]`$, and has expectation at least $`u^r Q`$. Its probability of reaching the displayed level is at least $`u^r/2`$. Outside the lower tail in (6), (8) implies $`e_F(R')\ge u^r Q/4\gt b`$. The same global bound includes one such additional fixed $F$ per slot. This is a sufficient condition for an existence argument, with no test circuit assumed in the physical computation.
