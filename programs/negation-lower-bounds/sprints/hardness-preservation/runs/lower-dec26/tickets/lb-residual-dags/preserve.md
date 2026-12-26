# Keeping the original clique on a common input

Use [the density reduction](density.md) and its $`z,p`$ with $`2p\le z^{200}`$. Denote the indices satisfying (4) by $I$. Assume $`|I|m\ge Q/4`$. Fix a **single stage** of densities

```math
0\lt r_0\le r\lt u\lt v\le p .
```

All gaps shown as strict are fixed constants. They can be arbitrarily small. Let $`\tau\gt0`$ be another fixed constant.

## Sampling and claim

Select $i$ uniformly in $I$. Use the nested product masks of [the pivotal estimate](pivots.md) on that word and independently draw the random image $Y$ of the seed. Choose **any** $`S\subseteq R_r\cup Y`$ of size at most $k$ by a rule using only these word samples, including any other densities of the same mask process. Set $`Z=S\setminus R_r\subseteq Y`$. Now apply an independent uniform invertible affine map $`\phi`$ of $`\mathbb F_m`$ to the entire word experiment. Use primes for the transformed sets. On all other words use independent masks $`O_\ell`$ of density $z$, independent of this experiment. The two probes are

```math
\begin{aligned}
P_i&=S', & P_{-i}&=\varnothing,\\[0pt]
N_i&=R'_v\cup(Z'\setminus M), & N_\ell&=O_\ell\quad(\ell\ne i),
\end{aligned}
\qquad M\subseteq Z'. \qquad (10)
```

The reserve mask $W$ is $`R'_{r_0}`$ on word $i$ and $`O_\ell`$ elsewhere. For every physical edge $`e\in\mathcal E`$ of (5) we will specify a **deterministic** set $`F_e`$ of source positions with $`|F_e|=O(\log m)`$. A position $`x=(i,j)`$ is covered if

```math
\forall e\in\mathcal E\text{ with }x\in F_e,\qquad
(F_e\setminus\{x\})\cap W\ne\varnothing . \qquad (11)
```

There is a random exception set $`B_*\subseteq Z'`$ with

```math
\mathbb E|B_*|\le \tau k+o(k) \qquad (12)
```

such that, except on an event of probability $`o(1)`$, **every** deletion set $`M\subseteq Z'\setminus B_*`$ consisting of covered positions preserves every passing clique of $P$ on $N$. A position in word $i$ is identified with its index when unambiguous. The expectation includes the choice of word. The sets in (11) are the same for every possible choice of $i$.

We first show that the passage from a circuit to single positions can be made before the choice of $M$. Then we account for all exceptions and show why one physical set $`F_e`$ suffices.

## Reduction to singleton activations

By [the two density cutoffs](density.md#two-successive-cutoffs), with probability $`1-o(1)`$ the probe $P$ is admissible and every edge of any passing clique outside $`\mathcal E\cap E_i`$ already passes on $N$. Here $`R_r`$ is dominated by $`R_p`$. The conclusions hold for every $M$. For the remaining edges $e$ write $`g=g_{ei}`$ for the isolated restriction and apply [(2)](density.md#an-estimate-with-a-multiplicative-constant) to

```math
G(X)=g(R'_r\cup X)
```

at density $`d=(u-r)/(1-r)`$. Conditional on $`R'_r`$, the set $`Y'`$ still has the original image law, independently of the mask process, by affine invariance. We can realize $`R'_u=R'_r\cup V`$ with $V$ a fresh product mask of density $d$, filling in independent unused bits on $`R'_r`$. All label choices depend only on $`R'_r`$ and the fixed function.

Make a second reduction just at the output. In the label from (2), discard terms longer than $`s=\lceil 10\log_2 m\rceil`$. The probability of losing any acceptance below $`Y'`$ is at most $`\sum_{t\gt s}4^{-t}`$, by the same inclusion bound. Now apply the same closure step, with no subsequent trimming, to terms of width at most $s$. Use $`T'=16s\lceil\log_2 m\rceil`$, $`\lambda=64T'/d`$, adding a missing term on $A$ when the current function rejects $`V\cup A`$ with probability at most $`m^{-8s}`$. The [same product sampling and maximality argument](https://github.com/amcnamara/research-complexity/blob/afb24aa47598bb40fcb46b32885434e721aea98c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-one/essential.md#separation-estimate) gives at most $`\lambda^t`$ minterms at each positive width $`t\le s`$. Indeed the sampling failure is at most $`4^s2^{-T'}\le m^{-8s}`$, and a larger uniform level would give a proper subset of a minterm already accepted at closure. All minterms still have size at most $s$. There are at most $`(m+1)^s`$ additions, so the error anywhere above $V$ from this step is at most $`(m+1)^s m^{-8s}`$. This is [shortening on the whole upper interval](https://github.com/amcnamara/research-complexity/blob/0de9602a3d3bf9b0dcc0ce1ff3bfea925599402d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-unions/width.md#shortening-a-family-on-one-edge) used after the circuit approximation.

Write $`\widehat G`$ for this last label. Summing all errors over at most $`m^{6/5}`$ edges shows that with probability $`1-o(1)`$ simultaneously

```math
G(X)\le\widehat G(X)\quad(X\subseteq Y'),\qquad
\widehat G(X)\le G(X)\quad(X\supseteq V). \qquad (13)
```

Put into $`B_*`$ the positions in $`Z'`$ belonging to any term of size at least two of a last label contained in $`Y'`$, using the minimal terms only. Conditional on the base mask the expected cost is at most

```math
m^{6/5}\sum_{t=2}^s t(\lambda k/m)^t
=O(m^{1/5}(\log m)^4)=o(k), \qquad (14)
```

since $`\lambda=O((\log m)^2)`$ and $`s\le c`$ eventually. The constants can depend on the stage.

Suppose an edge passed on $P$ but failed on $N$. Then $`G(Z')=1`$. By (13) the final label has a term contained in $`Z'`$. A term avoiding $M$ would make $`\widehat G(V\cup(Z'\setminus M))=1`$, hence the original edge would pass by (13) and positivity. Every term of size at least two there avoids $M$ by (14) and the rule for $`B_*`$. Thus there must be a singleton $`j\in M`$ and (13) on $`V+j`$ implies

```math
j\in Z'\subseteq Y',\quad
g(S')=1,\quad g(R'_u+j)=1,\quad g(R'_v)=0,\quad
g_{e\ell}(O_\ell)=0\ \ (\ell\ne i). \qquad (15)
```

Only the first equality $`g(S')=1`$ uses the original sparse probe. The last two failures follow since the corresponding isolated inputs are below $N$.

## Classifying the singletons on one physical edge

Apply [(6)–(8)](pivots.md) at these $`u,v,z`$ to every $`g_{ei}`$ for $`e\in\mathcal E`$, $`i\in I`$ with $`e\in E_i`$. Use common $`\epsilon,\alpha,C,\eta,\rho`$ as there. Define $`F_e`$ to be the union across these words of the strong positions (7), keeping each word index. Since $`s_e=\sum_\ell q_{e\ell}\le10\ln m`$ and only words with $`q_{ei}\ge\alpha`$ have a nonempty $`D_g`$,

```math
|F_e|\le C s_e/\alpha . \qquad (16)
```

For a fixed $i$ we enlarge $`B_*`$ as follows, counting repetitions for upper bounds. The proof uses the original product law of transformed masks and $`Y'`$ for estimates independent of $`S'`$. We use uniformity of $`\phi`$ conditional on the original experiment only for a separate pair estimate.

**Outside the bounded set.** Include every $`j\in Z'\setminus D_g`$ satisfying (15). Since $`Y'`$ is independent of the transformed masks with inclusion probability at most $`k/m`$ per position, dropping $`g(S')=1`$ and using (6) gives expected cost per pair $`e,i`$ at most

```math
(k/m)\epsilon q_{ei}\exp(1-s_e).
```

The outside failure bound uses the independent other words. It holds without any independence between physical edges.

**Weak positions inside the bounded set.** Include each $`j\in Z'\cap D_g`$ failing (7) for which (15) holds. First count possible pairs of $j$ and a companion in $`L_{gj}`$ that both lie in $`S'`$. Conditional on $S$, an ordered pair of distinct positions belongs to $`S'`$ with probability at most $`k(k-1)/(m(m-1))`$ by double transitivity. Over all $`e\in E_i`$ and all such pairs the expected cost is $`O(m^{6/5}k^2/m^2)=o(k)`$ since the set bounds are constant. This does not assume the minimizing support has the distribution of $Y$.

If there is no companion in $`S'`$, then $`g(S')=1`$ implies

```math
g(((R'_r\cup Y')\setminus L_{gj})+j)=1 .
```

The probability of this event **and** $`j\in Y'`$ is at most $`(k/m)(2\rho+n^{-\omega(1)})`$. Indeed sum over the $k$ possible evaluation arguments mapping to $j$, each with probability $`1/m`$. Conditional on that value, the other evaluations are still $`(c-1)`$-wise independent and uniform by interpolation. Use [(1)](density.md#an-estimate-with-a-multiplicative-constant) for their image with the displayed circuit on its free argument, forcing $j$ and fixing $`R'_r`$ first. The proof of (1) needs only the inclusion bound through width $`2a`$, so choose $`2a\le c-1`$. The product test at density $d$ together with $`R'_r`$ gives $`R'_u`$ upon averaging. Its acceptance is at most $`\rho`$ by (8). This proves the estimate. Multiply it by $`C\exp(1-s_e)`$ for the positions and other words, only for $`q_{ei}\ge\alpha`$.

**Strong positions.** For each $`j\in Z'`$ with $`(i,j)\in F_e`$, include $j$ if the outside failures in (15) hold and for **any** $`(\ell,a)\in F_e`$ the following test fails

```math
g_{e\ell}(H_\ell+a)=1,\qquad H_i=R'_v,\qquad H_\ell=O_\ell\ \ (\ell\ne i). \qquad (17)
```

The failure probability for the test alone is at most $`\eta`$, by (7) and $`z\ge v`$. Impose the outside failures only for words other than $`i,\ell`$. They are independent of this test and have joint probability at most $`\exp(2-s_e)`$. Membership of $j$ in $`Y'`$ is independent of all these tests. Thus the expected cost for this pair $`e,i`$ is at most $`(k/m)C|F_e|\eta\exp(2-s_e)`$, again only for $`q_{ei}\ge\alpha`$.

## Summing and restoring the edge

For any fixed edge sum first over $`i\in I`$ with $`e\in E_i`$. Use $`\sum_i q_{ei}\le s_e`$, at most $`s_e/\alpha`$ indices with $`q_{ei}\ge\alpha`$, and (16). The three costs apart from (14) and the pair estimate sum to at most

```math
\frac{k}{m}\left(
\epsilon s_e \exp(1-s_e)
+\frac{C}{\alpha}(2\rho+n^{-\omega(1)})s_e \exp(1-s_e)
+\frac{C^2}{\alpha^2}\eta s_e^2 \exp(2-s_e)\right).
```

The first two factors involving $`s_e`$ are bounded by one and the third by four. Sum over at most $Q$ physical edges and divide by $`|I|\ge Q/(4m)`$. Choose $`\epsilon`$ small first, then $`\alpha,C`$ from (6), then $`\rho,\eta`$ small enough that $`4(\epsilon+2C\rho/\alpha+4C^2\eta/\alpha^2)\le\tau`$. This proves (12). The size bound on the companion sets can now be very large but is fixed before taking $n$ large.

If an edge of a passing clique were lost, (15) gives a deleted $j$. The first two exclusions force $`(i,j)\in F_e`$. By (11) some different member $`(\ell,a)`$ of that same physical set lies in $W$. All tests (17) for this edge hold by the last exclusion. Now $`H_\ell+a\subseteq N_\ell`$ since $`W_\ell\subseteq H_\ell`$ and $`a\in W_\ell`$. This forces the original edge on $N$, a contradiction. None of the error bounds was conditioned on a selected clique or deletion set.
