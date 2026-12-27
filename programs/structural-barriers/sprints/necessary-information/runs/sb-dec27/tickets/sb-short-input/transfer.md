# Testing all pairs in a set with one restricted map

The [earlier transfer lemma](https://github.com/amcnamara/research-complexity/blob/22a74dbec8575523faf3008000edecd18cd23a1a/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-constant/transfer.md) used one row label per possible observer set. We keep its balanced coloring and allow each observation to expose many labels. Pair labels suffice because a legal question already witnesses a nonempty intersection.

## Which labels are exposed?

Let $N$ be a sufficiently large power of two. Write $`[N]=\{1,\ldots,N\}`$, $`J=[N]^2`$ and, for any $`A\subseteq[N]`$, put

```math
E(A)=\{(r,t)\in J:r\in A,\ t\in A,\ r\ne t\}.
```

A repeated pair $`(r,r)`$ is never exposed. For any sets $S,G$,

```math
E(S)\cap E(G)=E(S\cap G),\qquad
E(S)\cap E(G)=\varnothing\ \Longleftrightarrow\ |S\cap G|\le1.
\qquad (1)
```

Indeed two distinct common positions give a common ordered pair and conversely. Hence on $`i\in S\cap G`$ absence of a shared pair means the intersection is exactly $`\{i\}`$.

Use $`k=N^2`$ slots and blocks in $`F=\mathbb F_2^{10N}`$. An array $R$ with entries $`R_{j,v,l}\in F`$ for $`j,l\in J`$, $`v\in[k]`$ specifies a binary linear map with output in $`F^J`$. Its diagonal tuples, evaluation rule and restrictions are

```math
\begin{aligned}
D_j(R)&=(R_{j,v,j})_{v\in[k]}, \qquad
R(z)_j=\sum_{v,l} z_{v,l}R_{j,v,l},\\[0pt]
H_{u,G}&=\left\{z\in\mathbb F_2^{[k]\times J}:
                   \sum_{l\notin E(G)} z_{u,l}=0\right\},\qquad
W_{u,G}(R)=R|_{H_{u,G}}.
\end{aligned}
\qquad (2)
```

The normal is nonzero even for $`G=[N]`$, by the repeated pairs. For every $`j\in E(G)`$ and every slot $v$, the unit vector $`e_{v,j}`$ belongs to the hyperplane, so $`W_{u,G}(R)(e_{v,j})_j=R_{j,v,j}`$. Thus one restriction reveals all requested diagonals. It can also reveal other information. The comparison below accounts for the **entire** restricted map.

## A maximum over messages

Use a balanced public coloring $`c:F^k\to\{0,1\}`$ satisfying [inequality (1) of the earlier lemma](https://github.com/amcnamara/research-complexity/blob/22a74dbec8575523faf3008000edecd18cd23a1a/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-constant/transfer.md). Specifically, for any nonempty menu of at most $`2^N`$ messages and any Boolean functions $`b_{u,m}`$ ignoring coordinate $u$, let

```math
B(x)=\max_m\frac1k\sum_{u=1}^k b_{u,m}(x_{-u}).
```

For uniform $`x\in F^k`$, the conditional expectations of $B$ given color zero and given color one differ by at most $`2^{-2N}`$. To see existence, pair up the $`L^k`$ tuples for $`L=|F|`$, and give each pair opposite colors in independent fair order. The difference is an average of $`L^k/2`$ independent symmetric variables bounded by one in magnitude. Each has exponential moment at parameter $a$ at most $`\cosh a\le\exp(a^2/2)`$. Put $`\epsilon=2^{-2N}`$. The two tails at $`\epsilon`$ have total probability at most $`2\exp(-\epsilon^2 L^k/4)`$ by the exponential bound with $`a=\epsilon`$. Padding by duplicates gives at most $`2^{k2^N L^{k-1}}`$ families of tests. The union bound tends to zero since $`\epsilon^2 L=2^{6N}`$ dominates $`k2^N`$. Fix one good coloring for all inputs and protocols.

For a fixed $S$, let $`R_S`$ be uniform subject to

```math
c(D_j(R_S))=[j\in E(S)]\qquad(j\in J).
\qquad (3)
```

Let $`R_\varnothing`$ be the analogous array with every diagonal color zero. Each law has independent columns, each diagonal uniform in its specified color class, and all off-diagonal blocks free and uniform independently. Balance ensures every choice of $S$ is feasible.

**Comparison.** Fix a distribution $`\nu`$ on sets $G$ with $`|S\cap G|\le1`$. For each message $m$ in the above menu, slot $u$ and set $G$ take any Boolean test $`T_{u,m,G}`$ of the restricted map. These tests may depend on the fixed $S$. Write

```math
\mu_m(R)=\frac1k \sum_{u=1}^k\mathbb E_{G\sim\nu}
 T_{u,m,G}(W_{u,G}(R)).
```

Using the same tests under both laws, we have

```math
\begin{aligned}
\mathbb E\max_m \mu_m(R_S)
 &\le \mathbb E\max_m\mu_m(R_\varnothing)+\delta_N,\\[0pt]
\delta_N&=N^2 2^{-2N}+N^{-1/4}
           +\exp(N\ln2-2N^{3/2})=o(1).
\end{aligned}
\qquad (4)
```

**Proof.** Sample one independent $`G_u\sim\nu`$ per slot, independently of the array. For each fixed array, moving the maximum inside this expectation can only increase the score. Hence it suffices first to compare the expectations of

```math
\max_m\frac1k\sum_{u=1}^k T_{u,m,G_u}(W_{u,G_u}(R)).
\qquad (5)
```

Fix the entire sampled vector. Change the required colors in (3) one column at a time to zero. Every changed column $`j\in E(S)`$ obeys $`j\notin E(G_v)`$ for **every** slot $v$, by (1). Let $`x=D_j(R)`$. Keep other columns unchanged and write the changed column as

```math
R_{j,v,l}=R'_{j,v,l}+[l\notin E(G_v)]\,x_v.
\qquad (6)
```

This is a bijection between full arrays and pairs consisting of an array $`R'`$ with column $j$ diagonal zero and a free tuple $x$. Indeed the diagonal recovers $x$ and subtracting its specified shifts recovers $`R'`$. For each fixed $x$ this translates free off-diagonal blocks bijectively. Thus $`R'`$ is independent of $x$ and has the same distribution under both color requirements.

At fixed $`R'`$ the shift involving $`x_u`$ contributes exactly

```math
\left(\sum_{l\notin E(G_u)} z_{u,l}\right)x_u=0
```

to column $j$ of the output on every $`z\in H_{u,G_u}`$. Therefore every individual test at slot $u$ is a function of $`x_{-u}`$. The balanced coloring controls (5) even with the maximum taken **after** all scores are known. Its expected change per column is at most $`2^{-2N}`$, also after averaging $`R'`$. At most $`N^2`$ columns change. The same estimate holds after averaging the sampled vector.

Finally, condition on $`R_\varnothing`$. For fixed $m$ the average in (5) uses $k$ independent indicators with average expectation $`\mu_m(R_\varnothing)`$. For a Bernoulli variable of mean $r$, the centered log moment $`\ln(1-r+re^a)-ar`$ has value and slope zero at zero and second derivative at most $1/4$. Hence it is at most $`a^2/8`$. Using $`a=4\tau`$, $`\tau=N^{-1/4}`$, and a union bound over messages, the chance of any upward deviation above $`\tau`$ is at most $`2^N\exp(-2k\tau^2)`$. Scores never exceed one. Adding the tolerance and this failure probability gives (4). The population maximum is over the original menu.

## Formal coverage

[PairViews.lean](PairViews.lean) generalizes the [single-label algebra](https://github.com/amcnamara/research-complexity/blob/22a74dbec8575523faf3008000edecd18cd23a1a/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-constant/View.lean) to arbitrary exposed sets. It verifies the uniqueness criterion on legal inputs (`gate`), simultaneous exclusion across slots (`missPair`), reading any exposed diagonal (`readDiag`), the bijection and unchanged columns (`splitDiag` and `other`), and independence of a restricted map from the deleted coordinate in (6) (`invisible` and `factor`). The last statement is functional factorization for arbitrary Boolean tests. The random coloring, law of the residual array and expectations are mathematical arguments here.
