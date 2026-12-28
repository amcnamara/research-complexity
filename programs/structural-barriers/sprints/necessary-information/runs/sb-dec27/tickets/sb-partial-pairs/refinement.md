# Reducing an arbitrary label to visible edges and independent noise

Let $`Z`$ be the [early matching label](prediction.md), $M$ the uniform perfect matching, and $F$ the vector of paired flips, with crossover $`0\lt p\lt1`$ fixed as $n$ grows. The following reduction concerns the uniform prior on words. The label channel can be stochastic. In particular no list of edges is assumed to be encoded literally.

For any $`\xi\gt0`$ and all sufficiently large $n$, give a test observer a refinement $W$ of $Z$ sampled from $`(M,Z)`$ alone. It names a set $`S(W)\subseteq M`$ of edges with endpoint set $V$. Write $`R=[n]\setminus V`$. We can arrange, uniformly in the original channel,

```math
\begin{aligned}
\ln |\mathrm{range}(W)|&\le \tfrac n4\ln n+O_{p,\xi}(n),\\[0pt]
\mathbb E(|S|-n/4)_+&\le \xi n,\\[0pt]
\mathbb E_W D\big(\mathcal L(F_R\mid W)\,\Vert\,
\mathrm{Bern}(p)^{\otimes R}\big)&\le \xi n .
\end{aligned}
\qquad (1)
```

Entropies and divergences here use nats. The marks in $S$ and the sets $V,R$ are for analysis. The first list is fixed before $W$. Even at a fixed label, membership in $S$ can depend on the entire matching.

## From a flip predictor to short candidate lists

Consider any current label cell, already specifying some edges. Conditional on it, take a **synthetic** independent draw of shared flips under the current matching law, then corrupt their individual copies on $R$ by independent binary symmetric channels of crossover $`0\lt\theta\lt1/2`$. Write $U$ for these noisy bits. For $`i\in R`$ set

```math
t_i=\mathrm{TV}\big(\mathcal L(U_{R\setminus\{i\}}\mid F_i=1),
                     \mathcal L(U_{R\setminus\{i\}}\mid F_i=0)\big).
\qquad (2)
```

Here $F$ in the test means the synthetic flips. All laws in (2) condition on the current cell. Choose a binary test $`g_i`$ on those other bits whose mean for one minus its mean for zero equals $`t_i`$. For a string $`f\in\{0,1\}^R`$, use the product law of $U$ given $f$ to form the discrete differences

```math
b_{ij}(f)=\mathbb E[g_i(U)\mid f,U_j=1]
          -\mathbb E[g_i(U)\mid f,U_j=0]\quad(j\ne i).
\qquad (3)
```

Extend $`g_i`$ by ignoring coordinate $i$. The difference depends on neither $`f_i`$ nor $`f_j`$. The observer of the cell and string can compute every difference. For each row,

```math
\theta(1-\theta)\sum_{j\in R\setminus\{i\}} b_{ij}(f)^2
\le \mathrm{Var}(g_i(U)\mid f)\le1 . \qquad (4)
```

Indeed the centered noisy bits are orthogonal and each has variance $`\theta(1-\theta)`$. Its covariance with the test is that variance times (3). Expanding the nonnegative squared residual after subtracting this linear combination gives (4).

Crucially $`F_i`$ is independent of the matching within the cell. For each fixed matching, switching its shared flip on the pair at $i$ changes only one of the test inputs, at the genuine partner $`M(i)`$. The other pairs' flips keep their original law. Consequently

```math
t_i=(1-2\theta)\,\mathbb E_{M,F} b_{i,M(i)}(F). \qquad (5)
```

The synthetic flips in this expectation can be unconditional given the matching, since the difference ignores both copies of the switched flip. The test depends on the cell, never on the sampled matching beyond the cell.

## Refining the label

Fix $`0\lt\delta\lt1`$. Each row lists in increasing order all $j$ for which $`b_{ij}(f)\ge\delta/2`$. Equation (4) bounds the list length by $`K=\lceil4/(\theta(1-\theta)\delta^2)\rceil`$. Send the synthetic string and for each row the rank of the genuine partner if listed, zero otherwise. This costs at most $`n\ln(2(K+1))`$ nats. Mark every reported edge, counting duplicates once. Both endpoints are removed from subsequent tests. Previously marked edges stay marked.

Let $`T=\sum_{i\in R} t_i`$ at this stage. Since $`b_{ij}\le1`$, (5) gives probability at least $`t_i-\delta/2`$ that a row lists its partner. The expected number of **new** edges given this cell is at least $`(T-\delta n/2)/2`$. Averaging over cells, whenever $`\mathbb E T\gt\delta n`$ this increases the expected number marked by more than $`\delta n/4`$. Stop at the first stage with $`\mathbb E T\le\delta n`$. The stopping rule uses the law of the current refinement. Since there are at most $`n/2`$ edges, at most $`\lceil2/\delta\rceil`$ refinements suffice. The cell-dependent tests and their tie rules are fixed by the channel, and computations and descriptions are free.

All samples used to refine are independent of the **actual** flips conditional on the matching and label. Even after refinement, actual flips on marked edges are independent Bernoulli variables, independent of the residual flips and residual matching. Synthetic data require only a channel from the matching with extra randomness. This proves the first line of (1).

## Residual entropy

Write $h$ for binary entropy in nats. In the final cell add fresh independent noise of crossover $`\theta`$ to the actual residual flips, again denoting the noisy vector by $U$. For each $i$, the two conditional laws in (2) contain an identical submeasure of mass $`1-t_i`$. Introduce a flag choosing that common part independently of $`F_i`$, with the two remainders on the other branch. Giving this flag can only reduce conditional entropy. Hence

```math
H(F_i\mid U_{R\setminus\{i\}})\ge (1-t_i)h(p).
```

Flipping an independent biased coin to complement a bit cannot reduce its conditional entropy, by concavity. The entropy chain rule and $`H(U\mid F_R)=|R|h(\theta)`$ give, still within the cell,

```math
\begin{aligned}
H(F_R)&\ge H(U)-|R|h(\theta)\\[0pt]
&\ge\sum_{i\in R}H(U_i\mid U_{R\setminus\{i\}})-|R|h(\theta)\\[0pt]
&\ge (|R|-T)h(p)-|R|h(\theta).
\end{aligned}
\qquad (6)
```

The product cross entropy is $`|R|h(p)`$. Choose $`\theta,\delta`$ so that $`h(\theta)+\delta h(p)\le\xi`$ and average to obtain the divergence claim. Small noise here prevents a global parity identity from being mistaken for a useful predictor. The noise is removed in (6).

## How many genuine edges can the refinement name?

Any particular collection of $k$ disjoint edges is present under a uniform matching with probability

```math
\frac{1}{(n-1)(n-3)\cdots(n-2k+1)}
\le n^{-k}\exp(O(n)).
\qquad (7)
```

For example, the denominator is at least $`k!`$, and $`k\ln(n/k)=O(n)`$ uniformly. Each possible label value naming at least $k$ edges specifies some such collection. Union bound over the first line of (1) with $`k=\lceil(1/4+\xi/2)n\rceil`$ for $`0\lt\xi\lt1/4`$. This gives vanishing overflow probability and the second line of (1), with larger tolerances following from smaller ones. The use of the range bound works for randomized channels as well. No entropy bound on its own would justify this union bound.

## Using (1) without changing the first design

Simulate the original protocol on a uniform word in an auxiliary experiment. Draw $W$ independently of that word and of the protocol coins. Give it to the observer **after** fixing the first list. On the marked edges keep the shared flips and on $R$ give independent flips of probability $p$. The auxiliary experiment can run the protocol with exactly its first design, the original menu and report caps, and the original worst total read cap. Its mean per-bit error under the uniform word is at most

```math
1/3+\sqrt{\xi}. \qquad (8)
```

To see this, fix the tape and cell. Couple the residual first records, then the residual flip vectors by [the conditional transport bound (3)–(4)](https://github.com/amcnamara/research-complexity/blob/9c6e5b058b8c3514369c24f59424483899d0f05a/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-hidden-pairs/transport.md). The number of changed residual ladders has expectation at most $`\sqrt{|R|D_W}`$ where $`D_W`$ is the conditional divergence in (1). The empty residual set costs zero. Keep marked ladders identical. Sample virtual first records given real first records, and let the virtual protocol choose its list using its original label. Pay for the entire selected list on the real ladders. Only after commitment recover the actual flips from exact top parities and sample the virtual flips conditional on both first vectors and the real flips. Draw the virtual matching from its posterior given $W$ and those virtual flips. This posterior need not be uniform. It has no remaining dependence on local words or paid data.

On changed ladders regenerate the remaining observations using the [local posterior (6)](https://github.com/amcnamara/research-complexity/blob/9c6e5b058b8c3514369c24f59424483899d0f05a/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-hidden-pairs/simulation.md#why-the-observer-can-supply-the-rest-of-the-virtual-data). Keep actual observations elsewhere. No extra information reaches the reader. The original joint law is recovered on virtual words, and each changed ladder can increase the real error count by at most its width in bits, $`2B`$. Averaging and using Cauchy–Schwarz gives (8). For this lower bound no random relabelling of first counts and no pointwise simulation guarantee are required. In particular $W$ is still coupled with a uniform matching independent of the original first design. This last independence matters when counting which first reads could benefit from marked edges.
