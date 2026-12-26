# Force a graph comparison across different backgrounds

Use the [fixed K3 parameters](https://github.com/amcnamara/research-complexity/blob/afb24aa47598bb40fcb46b32885434e721aea98c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-one/graph.md#face-and-cost-model) and the graph problem extracted in [the pooling argument](https://github.com/amcnamara/research-complexity/blob/afb24aa47598bb40fcb46b32885434e721aea98c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-one/pooling.md#a-graph-problem-extracted-from-k3). There are $b$ free words of $m$ bits, $`bm\le Q`$, and $h$ is the same polynomial-image seed on every word. Coordinates of a word are elements of the prime field $`\mathbb F_m`$. Write $`\mathcal H`$ for the family of qualifying supports, images of $`1,\ldots,k`$ under polynomials of degree below $c$ with at least $`k/2`$ distinct values. Thus $`h(y)=1`$ exactly when $y$ contains a member of $`\mathcal H`$. We identify bit strings with their sets of ones. Here

```math
k=\Theta(\sqrt m),\quad c=\Theta(k/\log m),\quad
c/\log n\longrightarrow\infty,\quad ck/m=o(1).
```

Suppose that for every input $x$ with all words except possibly one losing under $h$ we have

```math
\bigvee_{\ell=1}^b h(x_\ell)= A(x)\lor(B(x)\land J(x)),\qquad A\le B . \qquad (1)
```

The functions $`A,B`$ are positive of polynomial cost in $n$. The single response $J$ may for now be arbitrary. The same two functions work on all probes. In the application they come from setting the two trees to their base values and freezing the graph answer to zero or one in the positive expression for the decoder. No behavior of (1) outside the probes is required.

## Why thinning can fail

On one word take the list of thresholds $`[|y|\ge d]`$ for $`1\le d\le \lfloor m/4\rfloor`$. On any increasing full chain these change on at most a quarter of the steps. But a step adding a fixed bit is invisible to the list only when at least $`\lfloor m/4\rfloor`$ other bits are present. At product density $`p\lt1/64`$ this has probability exponentially small in $m$, by the binomial tail bound. Even thinning the entire set of other bits to this density loses invisibility with probability tending to one. This example defeats the constant probability transfer of invisible steps in [the AND and OR proof](https://github.com/amcnamara/research-complexity/blob/afb24aa47598bb40fcb46b32885434e721aea98c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-one/pooling.md#any-mixture-of-and-and-or-edges-of-unlimited-support). It gives no correction. In fact the next comparison defeats even the full list of all weight thresholds on every word as the only variable graph data, since the losing input will have at least as many ones in each word.

## A sparse positive against many negatives

Choose a constant $`0\lt p\lt 1/64`$ so small that eventually

```math
m^c(2p)^{k/2}\le 2^{-k},\qquad m^c 2^k p^{k/4}\le 2^{-k}.
```

This is possible by $`c\log m=O(k)`$. Fix any one word $i$ in advance. Let $R$ be the independent product mask of density $p$ on **all** $`bm`$ bits. Independently sample $Y$ as the image of a uniform polynomial of degree below $c$ on the evaluation points. In one word we use the notation $`\phi(t)=st+d`$ with $`s\ne0`$, and $`R^\phi`$ acts by $`\phi`$ in word $i$ alone. Such maps preserve $`\mathcal H`$ by postcomposition.

Except on a set of masks of probability $`o(1)`$, the following holds with conditional probability at least $`2/3-o(1)`$ over $Y$. There exists $`S\in\mathcal H`$ contained in $`R_i\cup Y`$ with $`|S\setminus R_i|\ge k/4`$. For **every** $`a\in S\setminus R_i`$ and **every** such $`\phi`$, use these two probes

```math
\begin{aligned}
P_i&=\phi(S), & P_{-i}&=\varnothing,\\[0pt]
N_i&=\phi(R_i\cup(S\setminus\{a\})), & N_{-i}&=R_{-i}.
\end{aligned}
```

Then

```math
J(P)=1,\qquad J(N)=0,\qquad
P\setminus N=\{(i,\phi(a))\},\qquad N\setminus P=R^\phi\setminus P. \qquad (2)
```

In particular a positive graph computation needs a loss somewhere even though it receives a large number of extra ones. We may require $`|R_i|\gt k`$ by a binomial tail bound.

**Proof.** All words in $R$ lose with probability $`1-o(1)`$ by the first density inequality and $`b2^{-k}=o(1)`$. By the second, with the same probability every qualifying support meets $`R_i`$ in fewer than $`k/4`$ positions. Use the union bound over $`m^c`$ polynomials and at most $`2^k`$ subsets per support.

Fix any losing $`R_{-i}`$ and define two cheap functions on a single word by

```math
A_*(y)=\bigvee_{\phi} A(0_{-i},\phi(y)),\qquad
B_*(y)=\bigwedge_{\phi} B(R_{-i},\phi(y)).
```

The displayed arguments specify the other words first and word $i$ last. Equation (1) implies $`A_*\le h\le B_*`$. There are only $`m(m-1)`$ maps. Use [the output-label estimate in the proof of (6)](https://github.com/amcnamara/research-complexity/blob/afb24aa47598bb40fcb46b32885434e721aea98c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-one/essential.md#separation-estimate), uniform for a fixed polynomial size bound. For a cheap positive circuit, acceptance with probability $`1-o(1)`$ on $Y$ forces acceptance with probability $`1-o(1)`$ on a product mask. Also, acceptance with probability $`o(1)`$ on that mask forces acceptance with probability at most $`1/3+o(1)`$ on $Y$. Indeed the constant-one output label would violate the first error bound on masks, and every other label has the stated bound on images. The same proof takes any sufficiently small fixed $p$ by reducing the approximation width by a constant factor.

We have $`h(Y)=1`$ with probability $`1-o(1)`$ since the expected number of pair collisions is $`O(k^2/m)=O(1)`$. Thus $`B_*(R_i)=1`$ with probability $`1-o(1)`$. Also, for all but $`o(1)`$ of the masks, an independent copy $`R'_i`$ satisfies

```math
\Pr[h(R_i\cup R'_i)=1\mid R_i]\le 2^{-k/2}
```

by the first density inequality and Markov's inequality. Fix any such $`R_i`$ accepted by $`B_*`$. The positive circuit $`y\mapsto A_*(R_i\cup y)`$ accepts $`R'_i`$ with probability at most this bound. Consequently with probability at least $`2/3-o(1)`$ we have both $`h(Y)=1`$ and $`A_*(R_i\cup Y)=0`$.

Choose $S$ among qualifying supports in $`R_i\cup Y`$ minimizing $`|S\setminus R_i|`$. It has at least $`k/4`$ positions outside $`R_i`$ by the intersection bound. Deleting any one of these from $`R_i\cup S`$ makes the result lose, since a qualifying support left inside would improve the minimum. Thus $P$ wins and $N$ loses. By positivity $`A(P)=0`$ and $`B(N)=1`$ simultaneously for all stated choices. Equation (1) forces (2). The argument used the zero background for the lower cofactor and a losing random background for the upper cofactor. This freedom keeps $P$ sparse enough for a clique count.
