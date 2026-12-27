# Packing expanding subdivisions down to the local sparsity scale

**Graph lemma for the residual step.** Put $b=4096$, $`D=64b^2`$, $`\beta=1/(2D)`$ and $`\sigma=\beta/(2D(D+1+\beta))`$. All logs are binary. For each $`\Delta\ge3`$ and $`\alpha\gt0`$, take any sufficiently large simple $v$-vertex graph with maximum degree at most $`\Delta`$ and edge expansion at least $`\alpha`$. For each integer $`r\ge1`$ with $`v/(r\log(2r))`$ sufficiently large in terms of $`\Delta,\alpha`$, it contains $r$ **vertex-disjoint subdivisions** of simple graphs $`F_i`$ satisfying

```math
|F_i|=\Theta_{\Delta,\alpha}\big(v/(r\log(2r))\big),\qquad
\Delta(F_i)\le\min(\Delta,2D),\qquad h(F_i)\ge\sigma .
\qquad (10)
```

Here $`|F_i|`$ counts vertices and $h$ is the minimum ratio of crossing edges to smaller shore size. The expansion of the **suppressed** graphs is absolute. The choice of graphs is part of the conclusion. Prescribing the guest in advance can introduce a separate logarithmic loss. For example an arbitrary guest with many disjoint triangles must pay the full girth per triangle.

## Finding one piece

Work first on an $n$-vertex graph of expansion at least $`\gamma\in(0,1]`$ and maximum degree at most $`\Delta`$. For integer $`t\ge 6`$ with $p=t/n$ sufficiently small in terms of these parameters, we will use at most $`C_{\Delta,\gamma} t\log(2n/t)`$ vertices to obtain a subdivision with between $2t/3$ and $2Dt$ vertices after suppression and the degree and expansion bounds in (10).

Use the symmetric walk matrix $P$ with probability $`1/(2\Delta)`$ per neighbor and remaining probability on the diagonal. On mean-zero real vectors its norm is at most $`\theta=1-\gamma^2/(4\Delta^2)`$. Indeed for a nonnegative function $f$ supported on at most half the vertices, integrate the edge boundaries of the level sets of $`f^2`$ to get $`\sum_{xy\in E}|f(x)^2-f(y)^2|\ge\gamma\sum_x f(x)^2`$. Cauchy–Schwarz and $`\sum_{xy\in E}(f(x)+f(y))^2\le 2\Delta\sum_x f(x)^2`$ give the Laplacian bound $`\gamma^2/(2\Delta)`$. Subtract a median and apply this to both parts of a mean-zero vector. The energies of the parts sum to at most the full energy and their squared norms sum to at least the original squared norm. The upper bound $`2\Delta`$ on the Laplacian follows by the same square inequality, so $P$ has nonnegative spectrum.

Set $`F=1+2/(1-\theta)`$. Choose an integer $`J\ge 1`$ with $`2\theta^J/(1-\theta)\le1/(2b^2 F)`$. Take the smallest even $`L\ge2J+2`$ with $`\theta^{L/2}\le p^2/16`$. Thus $`L=O_{\Delta,\gamma}(\log(2/p))`$. Decrease the allowed upper bound on $p$ so

```math
2(L+1)\sqrt p\le \frac{1}{2b^2 F}.
```

We can also choose $t$ terminals $T$ pairwise at graph distance greater than $2J$ by greedily excluding balls of radius $2J$, each of bounded order. This costs a further constant restriction on $p$.

## The return distribution

Sample an $L$-step stationary walk conditioned on **both** ends lying in $T$. No specified endpoint matching is required. Write $`f_j=P^j\mathbf1_T`$ and $`Z=\langle\mathbf1_T,f_L\rangle`$. Use counting measure for the vector norms. Then

```math
\|f_j-p\mathbf1\|_2\le\theta^j\sqrt t,\qquad
pt\le Z\le pt+\theta^L t\le 2pt,\qquad
\mu_j(x)=\frac{f_j(x)f_{L-j}(x)}{Z}.
\qquad (11)
```

The lower bound on $Z$ follows by the constant projection and positivity of $`P^L`$. The formula for the law at time $j$, written $`\mu_j`$, follows by summing the two halves of the walk independently at $x$, using symmetry. For a partition $A,B$ of the terminals with both sizes at least $t/3$, the chance of starting in $A$ and ending in $B$ is

```math
\frac{\langle\mathbf1_A,P^L\mathbf1_B\rangle}{Z}
\ge\frac{pt/9-\theta^L t}{2pt}\ge\frac1{20}.
\qquad (12)
```

The error bound uses the centered vectors, each of norm at most $`\sqrt t`$.

**Interior collisions.** For $`j\le L/2`$, use $`0\le f_j\le1`$ to obtain

```math
\|f_j f_{L-j}\|_2
\le p\|f_j\|_2+\|f_{L-j}-p\mathbf1\|_2
\le p(p\sqrt n+\theta^j\sqrt t)+\theta^{L/2}\sqrt t .
```

Divide by $pt$ and use symmetry. With $`I=\{J,\ldots,L-J\}`$ this gives

```math
\begin{aligned}
\sqrt t\,\|\mu_j\|_2&\le2\sqrt p+\theta^{\min(j,L-j)},\\[0pt]
\sqrt t\sum_{j=0}^L\|\mu_j\|_2&\le F,\qquad
\sqrt t\sum_{j\in I}\|\mu_j\|_2\le1/(b^2 F).
\end{aligned}
\qquad (13)
```

For two independent walks the probability that the first meets the second at some interior time of the first, with **any** time of the second, is at most $`1/(b^2t)`$. Sum $`\langle\mu_i,\mu_j\rangle`$ over $`i\in I`$ and all $j$, using Cauchy–Schwarz and (13). This controls entire paths even if a walk often returns near one of its terminals. It makes no independence assumption between steps of a walk.

## Simultaneous cuts and clean routes

Sample $bt$ independent walks.

1. For each cut in (12) the number crossing from the designated side has mean at least $bt/20$. The probability of fewer than $bt/40$ is at most $`\exp(-bt/160)`$ by the elementary binomial lower tail. For example apply Markov's inequality to $`2^{-X}`$, using $`\mathbb E 2^{-X}\le\exp(-\mathbb E X/2)`$ for a sum of independent indicators $X$. Union over at most $`2^t`$ cuts costs less than $1/8$ in failure probability.
2. The expected number of ordered pairs of distinct sampled walks with the collision in (13) is at most $t$. Delete both walks in every such pair. The chance of losing more than $16t$ is at most $1/8$.
3. Let $`N_z`$ count all sampled ends at terminal $z$, including both occurrences of a repeated endpoint. Then $`\mathbb E\sum_z N_z^2\le4bt+36b^2t\le40b^2t`$. Indeed ordered pairs of ends from the same walk contribute at most $4bt$, and ends from different walks match with probability $`\|\mu_0\|_2^2\le9/t`$. Remove all walks at any terminal with $`N_z\gt D`$. Their expected number is at most $`40b^2t/D`$. More than $8t$ removals have probability below $1/8$.

Choose a sample passing all three tests. Keep all $t$ terminal names, even those with no remaining walks. Drop loops and merge parallel pairs of endpoints, retaining one walk per surviving edge. Every middle cut had at least $bt/40$ directed crossings and lost at most $24t$ before merging. No remaining pair has multiplicity over $D$. Hence the resulting simple graph has maximum degree at most $D$ and at least $t/D$ crossing edges on all middle cuts.

Discard smaller shores of cuts of expansion less than $`\beta=1/(2D)`$ until no such cut remains. If the discarded set first reaches $t/3$, its size is at most $2t/3$, since only a smaller shore was added. Its boundary in the original terminal graph is at most $`\beta`$ times its size by summing the discarded cuts, contradicting the middle cuts. We have a connected simple graph $Q$ of expansion at least $`\beta`$ on more than $2t/3$ terminals.

## Keep the branching vertices

Use the walk chosen for each edge of $Q$. For each terminal take the union of the first $J$ vertices of walks from it and the last $J$ vertices of walks to it. These connected sets include their terminals and are disjoint by separation. No interior time of a retained walk meets any other retained walk. An interior time can visit its own end sets. Truncate just before the first visit to the far end set, using that visit as the last vertex, and start at the last visit to the near end set before it. Erase loops on the segment. This gives internally disjoint paths between the sets, meeting no set in their interiors. A retained endpoint can serve more than one path.

Inside each end set take a minimal tree spanning its attachment vertices, with a singleton allowed. Keep the attachment vertices and all vertices of tree degree at least three. Suppress all other tree vertices of degree two and the interiors of the links between trees. This describes a genuine subdivision of a simple graph $`F_*`$ in the host. There is at most one link between any two distinct trees, no internal link to itself and no extra edge is required between trees. Each suppressed tree has at most $2D$ vertices, since its leaves are among at most $D$ attachments. Thus $`2t/3\lt |F_*|\le 2Dt`$. Degrees cannot exceed the host bound. Each tree vertex has at most $D$ tree neighbors by the leaf count and at most $D$ external links. The whole model used at most $bt(L+1)$ original vertices. This is where allowing a freely chosen expander is useful.

To check the expansion of $`F_*`$, let a cut have $s$ vertices on the smaller side and $j$ crossing edges. At most $j$ trees are split. Each side has at least $s/(2D)-j$ entire trees. Give split trees arbitrary sides to obtain a cut in $Q$. Its size is at most $(D+1)j$, counting the links between unsplit trees directly and allowing $D$ more per split tree. Therefore

```math
(D+1)j\ge\beta(s/(2D)-j)
\quad\Longrightarrow\quad
j\ge\sigma s.
```

This proves the one-piece assertion. In particular this construction has avoided replacing a high-degree parity vertex by a gadget tree with an unproved search reduction.

## Repetition on one host

Write $`a=\min(\alpha,1)`$. After using at most $`av/(8\Delta)`$ vertices, remove the used set from the **original** host and discard smaller shores of expansion below $a/4$. The combined removed set cannot first reach $v/3$. At that time its size would be at most $2v/3$ and its boundary at most $`av/8+(a/4)(2v/3)\lt av/3`$. This contradicts expansion. Hence more than $2v/3$ vertices remain with expansion at least $a/4$. Discards outside the used set need only hold for this call.

Take $`t=\lfloor\eta v/(r\log(2r))\rfloor`$ with a fixed sufficiently small $`\eta\in(0,1)`$ depending on $`\Delta,a`$. Then $`t/n\le 3\eta/2`$ on each call. If $`v/(r\log(2r))`$ is sufficiently large we have $`t\ge 6`$ and $`t\ge\eta v/(2r\log(2r))`$. Consequently

```math
r C_{\Delta,a/4}\, t\log(2v/t)
\le C_{\Delta,a/4}\eta(4+\log(1/\eta))v
\le av/(8\Delta)
```

by the choice of $`\eta`$. Apply the one-piece assertion $r$ times, charging the entire model each time. This gives (10) without choosing a new original host or charge at a new scale.

## Verification and prior comparisons

[Returns.lean](Returns.lean) verifies the norm inequalities in (13) up to the scalar substitutions. In `marginal` the normalized product law is a hypothesis, with $f,g$ the nearer and farther return probabilities. In `collisions` take the scale $`s=\sqrt t`$ and the two bounds $`1/(b^2F)`$ and $F$. It bounds the scaled sum of inner products. The walk law, spectral estimates, independence, probability argument, trimming, subdivision and repetition are hand steps. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` passed with trust zero and warnings as errors, using only `propext`, `Classical.choice` and `Quot.sound`.

Run `python3 -B programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-general/walks.py`. [The finite counts](walks.py) compare all time marginals and endpoint cuts from exact enumeration with integer matrix powers on a cycle, an irregular graph and a clique. Respectively 6,144, 109,012 and 7,470 walks return, counting holding multiplicity. The test also counts ordered pairs with a meeting interior to the first walk, checking the union bound against the sum of products of marginals on these small graphs. They test the laws without asserting that the asymptotic constants apply at these sizes.

[Chuzhoy and Nimavat, Theorem 1.1](https://arxiv.org/pdf/1901.09349v2#page=3) allow an arbitrary guest with total size of order $`v/\log v`$. [Minors in small-set expanders](https://arxiv.org/pdf/2503.06826#page=3) studies another universality guarantee with a small-set expansion parameter. [Finding large expanders in graphs, Theorem 1](https://arxiv.org/pdf/2012.15722#page=2) starts with an expanding topological minor of linear relative size. Here we choose the graphs using terminal returns and bound the **total support per piece** at every scale. The proof above uses none of these three results as a premise. Priority and independent review are open.
