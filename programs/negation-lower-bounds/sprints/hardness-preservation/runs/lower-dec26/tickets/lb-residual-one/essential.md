# A single Boolean response must use every seed coordinate

**Claim.** Let $h$ be the full fixed K3 seed at length $n$. Suppose $J$ is an arbitrary single bit on that seed cube and

```math
h(x)=A(x)\lor(B(x)\land J(x)),
\qquad A\le B, \qquad (4)
```

where $`A,B`$ have polynomial positive size in $n$. For all sufficiently large $n$, **every** one of the $m$ positions is essential for $J$. In particular each position has a comparable adjacent pair on which $J$ goes from zero to one. No size or monotonicity condition on $J$ is needed. Any positive postprocessing of one reply has form (4) by taking its zero and one cofactors, at most doubling the outside cost.

Here is the stronger fact used in the proof. For **any** polynomial list of pairs of cheap positive functions $`A_i\le h\le B_i`$, there exist sets $`N\subset X`$ with $`h(N)=0`$, $`h(X)=1`$ such that throughout the entire interval

```math
N\subseteq y\subseteq X
\quad\Longrightarrow\quad
(\forall i)\quad A_i(y)=0,\quad B_i(y)=1 . \qquad (5)
```

This asserts existence on a common interval. It requires no classification of which minterms the decoder might handle for free.

## Separation estimate

Use the [fixed seed](graph.md#face-and-cost-model). Let $Y$ be the image of $`1,\ldots,k`$ under a uniform polynomial of degree below $c$. For distinct evaluation arguments any $c$ values are independent uniform by interpolation. Thus a specified $t$-set is contained in $Y$ with probability at most $`(k/m)^t`$ for $`t\le c`$, by choosing a preimage for each element. Expected pair collisions are at most $`\binom k2/m=O(1)`$, so $`h(Y)=1`$ with probability $`1-o(1)`$.

Take $p$ fixed and small enough that $`m^c(2p)^{k/2}\le2^{-k}`$ eventually. This is possible since $`c\log_2 m=O(k)`$. Write $R$ for a product set of independent density $p$. For any polynomial positive circuit $G$,

```math
\Pr[G(Y)=1]=1-o(1)
\quad\Longrightarrow\quad \Pr[G(R)=1]=1-o(1). \qquad (6)
```

For clarity we give the details for the small constant density, adapting [Cavalar, Kumar and Rossman v2, Lemmas 2.10–2.18](https://arxiv.org/pdf/2012.03883v2#page=7) and the [product sampling calculation](https://github.com/amcnamara/research-complexity/blob/fb7aa3d63777f89809b4401c09ad84d33b91a18e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy/sampling.md#product-sampling). The latter credits [Nunley v1, §3](https://hexagonmath.org/pdf/2612.04373v1#page=6). Only binary positive gates are needed here.

Let $`a=\lfloor\eta k/\lceil\log_2 m\rceil\rfloor`$ for a sufficiently small fixed $`\eta\gt0`$, $`T=16a\lceil\log_2 m\rceil`$ and $`L=64T/p`$. Ensure $`2a\le c`$ and $`Lk/m\le1/4`$ by the choice of $`\eta`$. In particular $`a=\Theta(c)=\omega(\log n)`$.

**Product sampling.** Suppose a probability law on sets of size at most $`2a`$ assigns probability at most $`L^{-t}`$ to containing each given nonempty $t$-set. Then $R$ contains a member of its support except with probability at most $`4^{2a}2^{-T}\le m^{-8a}`$. To see this, draw $T$ independent masks of density $`p/T`$. Their union is dominated by $R$. Start each label of the law with its original set. At current size bound $u$ each surviving label carries a subset of its original set that, together with masks used so far, contains some original support member. Keep at least $`1-2^{-u-1}`$ total original mass.

For a new mask $Z$ and carried set $S$, seek any carried $`S'\subseteq Z\cup S`$ with $`|S'\cap S|\lt u`$. Replace $S$ by $`S'\cap S`$ simultaneously for successful labels. A loss requires $`|S|=u`$ and $S$ to be the only distinct carried set inside $`Z\cup S`$. For fixed $S$ the law of $`Z\cup S`$ is the mask law conditioned to contain $S$, with likelihood ratio at most $`(T/p)^u`$. At each image the total potentially lost mass is at most $`L^{-u}`$, since all those original labels contain that unique $S$. Thus expected lost mass is at most $`64^{-u}`$. For $`u\ge1`$ the loss is at most $`2^{-u-1}`$ with probability at least $`3/4`$. On that event discard lost labels and reduce $u$ by one. Otherwise keep all carried sets unchanged. The mass invariant survives, and at zero there is a hit. With $t$ masks left the failure probability is at most $`4^u2^{-t}`$ by induction, charging $`1/4`$ times the bound for no reduction and the full bound for a reduction.

**Approximating one gate.** Combine the two child labels with the given AND or OR. Initially the labels are the raw inputs or constants. Close the resulting function by repeatedly adding the conjunction on a set $S$ of size at most $`2a`$ if it currently rejects $S$ but rejects $`R\cup S`$ with probability at most $`m^{-8a}`$. Each addition creates at most that much positive error on $R$. There are at most $`(m+1)^{2a}`$ additions.

At closure there are at most $`L^t`$ minterms of each size $`1\le t\le2a`$. If there were more, take a uniform such minterm $M$. Maximize $`L^{|U|}\Pr[U\subseteq M]`$ over $`|U|\le t`$. The empty set scores one, while every full minterm scores less. A maximizing $U$ is therefore a proper subset of a minterm. Conditional on containing $U$, the law of $`M\setminus U`$ satisfies the sampling hypothesis by maximality. Hence the rejection probability on $`R\cup U`$ is at most $`m^{-8a}`$. Closure forces acceptance of $U$, contradicting minimality.

Keep only minterms of size at most $a$ for the new label. Each minterm before shortening has size at most $`2a`$, since both the binary combination and the closure additions admit such witnesses. The extra negative error on $Y$ is at most $`\sum_{t=a+1}^{2a}(Lk/m)^t`$. The union of all local errors of each sign bounds the corresponding final error by monotonicity. At polynomial cost both sums over gates are $`o(1)`$. Unless the output label is constant one it accepts $Y$ with probability at most $`\sum_{t=1}^a4^{-t}\le1/3`$. Under the premise of (6) the label must therefore be constant one. The error estimate on $R$ proves (6).

## A common interval and a pivotal edge

Take $`A_*=\bigvee_i A_i`$ and $`B_*=\bigwedge_i B_i`$. The latter dominates $h$. By (6) it accepts $R$ with probability $`1-o(1)`$. For an independent copy $`R'`$ the union bound gives

```math
\Pr[h(R\cup R')=1]\le m^c(2p)^{k/2}=o(1) .
```

Choose a fixed $N$ accepted by $`B_*`$ with $`\Pr[h(N\cup R')=1]=o(1)`$ by averaging over the accepting choices. In particular $`h(N)=0`$. If $`A_*(N\cup x)`$ accepted all $h$-positives, (6) would make it accept $`R'`$ with probability $`1-o(1)`$. But $`A_*(N\cup R')\le h(N\cup R')`$. Thus some positive $x$ has $`A_*(N\cup x)=0`$. Set $`X=N\cup x`$. Monotonicity proves (5).

In (4) translate the inputs by **all** additive shifts of the prime field. The seed is invariant since adding a constant to a witnessing polynomial translates its image and preserves degree bound and cardinality. Thus the $m$ translated equations still compute $h$. Apply (5) to their cofactors. On a chain from $N$ to $X$ choose a step where $h$ changes. All translated replies must change upwards at this very step. Translating the step back covers every coordinate. The conclusion also holds simultaneously for a polynomial list of such one-bit representations by including all their cofactors.

**Limit.** For a single response with a positive encoder this concerns dependence of the response on the **original bits**. It does not by itself count different physical input locations. One positive gate can depend essentially on many bits. Also, multiple replies to the decoder would leave cofactors involving the other replies. The cost premise of (5) would need a new proof.
