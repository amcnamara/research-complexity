# A common set of physical edges for arbitrary positive circuits

Use the [graph comparison after the tree charge](https://github.com/amcnamara/research-complexity/blob/27a0ed9d174b4f045d634b5c5621c76ae491f3fa/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-threshold/prefix.md#charging-the-trees) with the edge restriction removed. There are $b$ words of $m$ bits, $`bm\le Q=\binom w2`$, $`w=\lfloor\sqrt{n/8}\rfloor`$ and $`K=\lceil w/2\rceil`$. Every edge of the supplied graph is computed in one joint positive circuit of polynomial size in $n$. Sharing and depth are unrestricted. We count physical input edges to the clique predicate, once each. We need no orders or descriptions of the minterms.

We prove a reduction for comparing positives supported on **one** word with negatives containing a random mask on the **other** words. All lists below are determined by the circuit and a density, before the test inputs are chosen. Use $m$ and the polynomial-image seed of [K3](https://github.com/amcnamara/research-complexity/blob/27a0ed9d174b4f045d634b5c5621c76ae491f3fa/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-threshold/compare.md). In particular $m$ is polylogarithmic in $n$, $`k=\Theta(\sqrt m)`$, $`c=\Theta(k/\log m)=\omega(\log n)`$. Let $Y$ be the image of $`1,\ldots,k`$ under a uniform polynomial over $`\mathbb F_m`$ of degree below $c$. Write $`R_p`$ for an independent product mask of density $p$ on one word.

## An estimate with a multiplicative constant

For every fixed $`0\lt z\lt1`$ and any polynomial-size positive circuit $G$ on one word,

```math
\Pr[G(Y)=1]\le 2\Pr[G(R_z)=1]+n^{-\omega(1)} . \qquad (1)
```

The error is uniform at each fixed size exponent, including all restrictions. Here and below a polynomial factor times this error is still negligible. We record the details because an additive $`o(1)`$ per edge would be insufficient.

Use the [closure and trimming proof](https://github.com/amcnamara/research-complexity/blob/afb24aa47598bb40fcb46b32885434e721aea98c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-one/essential.md#separation-estimate) adapting [Cavalar, Kumar and Rossman v2, Lemmas 2.10–2.18](https://arxiv.org/pdf/2012.03883v2#page=7). Set

```math
a=\lfloor\eta k/\lceil\log_2 m\rceil\rfloor,\quad
T=16a\lceil\log_2 m\rceil,\quad L=64T/z .
```

Choose the fixed $`\eta\gt0`$ small enough that $`2a\le c`$ and $`Lk/m\le\min(1/4,z/2)`$. Still $`a=\omega(\log n)`$. At each binary gate combine the two labels and add terms of width at most $`2a`$ whenever the current function rejects the term's support $S$ but accepts $`R_z\cup S`$ except with probability $`m^{-8a}`$ or less. At closure keep just the minterms of width at most $a$. The cited product sampling argument gives at most $`L^t`$ minterms at each positive width $t$ before trimming. A given $`t`$-set lies in $Y$ with probability at most $`(k/m)^t`$ for $`t\le c`$, by choosing distinct preimages and interpolating.

Write $H$ for the output label. Each addition can introduce a false positive **anywhere above** $`R_z`$ only if the current function rejected $`R_z\cup S`$. Likewise a trim can introduce a false negative **anywhere below** $Y$ only if $Y$ contained a discarded term. These events cost at most $`(m+1)^{2a}m^{-8a}`$ and $`\sum_{t=a+1}^{2a}(Lk/m)^t`$ per gate respectively. By induction through the shared circuit and a union bound, each of the following holds outside an event of probability $`n^{-\omega(1)}`$ for the indicated sample.

```math
\begin{aligned}
& G(X)\le H(X) &&\text{for every } X\subseteq Y,\\[0pt]
& H(X)\le G(X) &&\text{for every } X\supseteq R_z .
\end{aligned} \qquad (2)
```

If the shortest term in $H$ has width $`d\ge1`$, its acceptance probability on $`R_z`$ is at least $`z^d`$. On $Y$ the probability is at most $`\sum_{t\ge d}(z/2)^t\le 2z^d`$. Constant labels satisfy the same comparison directly. This proves (1).

For a fixed positive integer $l$, take $p$ constant with $`2p\le z^l`$. Applying (1) at density $p$ after fixing a fresh $`R_p`$ gives

```math
\Pr[G(R_p\cup Y)=1]\le 2\Pr[G(R_z)=1]^l+n^{-\omega(1)} . \qquad (3)
```

Indeed the union of two independent density-$`p`$ masks is dominated in law by the intersection of $l$ independent density-$`z`$ masks. If the intersection passes, all $l$ masks pass. This also works at any smaller density for the first mask. The two densities in (3) can be arbitrarily far apart by a constant factor.

## Two successive cutoffs

Take $z$ small enough that all $b$ words of a density-$`z`$ mask lose under the seed with probability $`1-o(1)`$. It suffices that $`m^c z^{k/2}\le 2^{-k}`$. In (3) use $`l=200`$. For each edge $e$ let $`g_{ei}`$ be its restriction to word $i$ alone with every other word zero. Put

```math
q_{ei}=\Pr[g_{ei}(R_z)=1],\qquad s_e=\sum_i q_{ei}.
```

For fixed $i$, if the negative contains independent density-$`z`$ masks in all other words, the probability that $e$ fails there is at most $`\exp(1-s_e)`$. In fact failure requires all those isolated restrictions to fail, by positivity, with at most one unit missing from $`s_e`$. This estimate holds for every possible setting of word $i$ simultaneously.

Omit from the choice of positive word the indices failing either inequality

```math
\sum_{e:s_e\le 10\ln n} q_{ei}\le m^2,\qquad
\sum_{e:s_e\le 10\ln m} q_{ei}\le m^{11/10}. \qquad (4)
```

The total number of positions omitted is at most $`10Q((\ln n)/m+(\ln m)/m^{1/10})=o(Q)`$ by summing first over words. No bits are fixed by this omission. Each remaining word $i$ has a list

```math
E_i=\{e:s_e\le10\ln m,\ q_{ei}\ge m^{-1/10}\},\qquad |E_i|\le m^{6/5}.
```

For any fixed such $i$, except with probability $`o(1)`$, **all** the following comparisons hold.

* Every edge with $`s_e\gt10\ln n`$ passes on the negative just by the other words. Sum the outside failure bound over $Q$ edges.
* No edge with $`s_e\le10\ln n`$ and $`q_{ei}\lt m^{-1/10}`$ passes on any isolated positive subset of $`\phi(R_p\cup Y)`$, for any invertible affine map $`\phi`$ of the word. The two samples are independent and each transformed pair has the same law. By (3), (4) and monotonicity the total failure probability is at most $`2m^2m^2m^{-199/10}+Qm^2 n^{-\omega(1)}=o(1)`$.
* For $`10\ln m\lt s_e\le10\ln n`$ with $`q_{ei}\ge m^{-1/10}`$ there are at most $`m^{21/10}`$ edges for this word by (4). Summing the outside failure bound just over these edges shows that all pass on the negative.

Consequently every passing edge on those positives outside $`E_i`$ already passes on the negative. This is a simultaneous statement about supersets of the outside masks and subsets of the displayed positive envelopes. It allows the final probes to depend on the samples.

## A single physical count

Call a positive probe admissible if it is isolated on a remaining word $i$ and no edge with $`s_e\le10\ln n`$ and $`q_{ei}\lt m^{-1/10}`$ passes. Let $`\mathcal E`$ contain every physical edge with $`s_e\le10\ln m`$ belonging to a passing $`K`$-clique on **any** admissible probe. On such a probe all passing edges with this bound on $`s_e`$ belong to $`E_i`$. Hence

```math
|\mathcal E|\le \binom{w-K+\lceil m^{6/5}\rceil+2}{2}=(1/4+o(1))Q. \qquad (5)
```

Indeed take a witnessing clique for each $`e\in\mathcal E`$. Delete one endpoint of each other edge of $`\mathcal E`$ inside it, always preserving $e$. The complement $`B_e`$ of what remains has size at most $`w-K+\lceil m^{6/5}\rceil`$, is disjoint from $e$, and meets every other edge of $`\mathcal E`$. In a random permutation the events that both endpoints of $e$ precede $`B_e`$ are pairwise disjoint, since each pair of events would require opposite orders on the two cross-intersections. Their probabilities are $`1/\binom{2+|B_e|}2`$. Summing proves (5), as in [the earlier set-pair argument](https://github.com/amcnamara/research-complexity/blob/0de9602a3d3bf9b0dcc0ce1ff3bfea925599402d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-unions/unions.md#common-restriction-and-physical-count).

The count applies to the original graph. To preserve a passing clique it remains to handle its edges in $`\mathcal E\cap E_i`$. That step must explain why the same physical edge cannot protect several positions against the chosen change. The count alone gives no such conclusion.
