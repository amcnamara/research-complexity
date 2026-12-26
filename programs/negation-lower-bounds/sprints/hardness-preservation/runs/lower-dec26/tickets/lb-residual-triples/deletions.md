# Which deletions can turn off a triple count?

Use [the core sequence and estimates (1)–(8)](links.md) for a slot $`f(E)=[e_H(E)\ge b]`$ with $`1\le b\le |H|`$. Put $`E=W'`$ and write $`R'`$ for the relabelled background. We compare $E$ with **any** $N$ containing $`R'\cup(E\setminus\{x\})`$. The slot, its cores and all tests below are chosen before sampling. We require only inequalities (7) and the lower-tail guarantee associated with (8) outside the specified exceptions.

## Why the first singleton matters

Read just the singleton cores, in order, as $`p_1,\ldots,p_a`$. The first such core may come **after** several pairs. For a singleton $`S_i=\{p_j\}`$ record the level

```math
\lambda_j=\lfloor u^r d_i/2\rfloor . \qquad (9)
```

By (7) the witness induces at most $`\lambda_j`$ edges in the current residual $`H_i`$. Any word containing $`R'`$ and $`p_j`$ induces at least $`\lambda_j`$ edges in $`H_i`$, hence also in $H$.

If $`a\ge1`$, write $`p=p_1`$. Let $F$ be **all edges of the original slot avoiding** $p$, including any removed earlier, and put $`Q=|F|`$. At fixed large cutoff $T$, protect $p$ if

```math
b\le\lambda_1,\qquad
\big(Q\lt b\quad\text{or}\quad (b\gt T\ \text{and}\ Q\le Cb)\big).
\qquad (10)
```

Protect no other point. A slot without a singleton has no protection. Raising $T$ can only remove protection.

For any $`J=O(m)`$ slots protected at $T$, the probability of **any** pass of $F$ on $E$ is at most

```math
O_{u,r}\left(\frac{J}{m T^{1/r}}\right). \qquad (11)
```

Indeed $`Q\lt b`$ makes this impossible. Otherwise $`Q\ge b\gt T`$ and $`b\ge Q/C`$, so apply (2) at fixed $`\theta=1/C`$ for sufficiently large $T$ and lengths. Outside this event a pass of $H$ requires $p$. For $`x\ne p`$, that point survives in $N$ and pays the whole quota by (9)–(10). This reasoning includes even a deletion from a high-codegree pair removed before $p$. It uses the first singleton's link to supply the edges on $N$, and the **original** off-vertex hypergraph to force its presence on $E$.

## Local tests for the other slots

For the slots handled by local tests allow only candidates $x$ outside the protected first positions at cutoff $T$. Use the following increasing tests on $`R'`$.

* If $`x=p_1`$ and $`b\le\lambda_1`$, protection must have failed. Hence $`Q\ge b`$ and either $`b\le T`$ or $`Q\gt Cb`$. In the first case require the endpoints of any fixed $b$ edges of $F$, of probability at least $`u^{rT}`$. In the second case use [the conditional mean test (8)](links.md#forcing-a-large-count-away-from-a-specified-point). Along with its global lower-tail guarantee, either test gives $`e_F(R')\ge b`$.
* If $`x=p_j`$ for $`j\ge2`$, require a hit of $`R'`$ among $`p_1,\ldots,p_{j-1}`$. This has probability $`1-(1-u)^{j-1}`$.
* Otherwise impose no test. In particular a first singleton with $`b\gt\lambda_1`$ cannot give a passing witness in its residual.

Each test reads at most $`O_{u,r,T}(D^r)`$ bits, excluding $x$. The negative logarithm of its passing probability is at most $`B_T/j^2`$ at rank $j$ for some fixed $`B_T`$. This uses $`\sup_{j\ge2} -j^2\ln(1-(1-u)^{j-1})\lt\infty`$.

## Where the two-hit condition goes

Require two further properties for a locally treated slot.

```math
\begin{aligned}
|S_i|\ge2,\quad S_i\subseteq E
&\ \Longrightarrow\ x\notin S_i,\\[0pt]
|H_*|\le L_0,\quad x\in \bigcup_{e\in H_*} e
&\ \Longrightarrow\ e_{H_*}(E)=0 .
\end{aligned} \qquad (12)
```

The first condition concerns the **core**, even when its incident edges cover nearly all points. The second concerns a small terminal hypergraph. [Independent list sampling](comparison.md#two-hits-and-an-independent-list) gives both. No vertex outside the core is excluded just because it occurs in some edge meeting the core.

**Deterministic conclusion.** Under (7), (12) and the local tests with their lower-tail guarantee,

```math
e_H(E)\ge b\ \Longrightarrow\ e_H(N)\ge b . \qquad (13)
```

Follow the removal sequence. If $E$ misses a core point, none of the edges removed there contributes on $E$. If a nonsingleton core is full on $E$, (12) retains all of it on $N$. Now (7) supplies at least as many edges on $N$ as $E$ has in the current residual. This pays for the entire pass if no earlier step has already settled the comparison.

At a singleton, the same supply works if its point is in $`R'`$ or is a retained witness point. A deletion at a later singleton has an earlier background hit by the local test, so that case is settled before reaching the deletion. At the first singleton, if the deleted point is that singleton, a quota above its recorded level makes the remaining pass impossible. Otherwise the test forces at least $b$ edges on $N$ without that point.

If no step settles the comparison, every witness edge is still present in the terminal hypergraph. The second inequality of (7) suffices for a large terminal hypergraph. For a small one, (12) rules out any witness edge if the hole is active. If the hole is inactive, every witness edge survives.

Thus the shared-pair case uses a different premise from a disjoint link. Retention of a pair supplies many one-point trials. The price of losing the pair is controlled by **two witness hits and one list hit**, independent of how many triples share it.
