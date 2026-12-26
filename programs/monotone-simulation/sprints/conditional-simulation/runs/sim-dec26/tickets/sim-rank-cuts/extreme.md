# A hard completion test inside an all-no face

**The polynomial hypothesis for all no-side tests in [the layer-name construction](names.md#when-only-one-side-of-each-test-is-available) fails on both fixed benchmarks.** At one weight $J$ per length, every positive circuit agreeing on just the no inputs with

```math
A_J(x)=\neg[\exists y\ge x,\ |y|=J,\ f(y)=0]
```

has superpolynomial size. This holds without any ordinary size hypothesis. The hard face itself has one fixed legal layer name and one fixed valid completion. This rules out pricing the entire family of tests as preliminary positive gates. It leaves selective queries, other ranks and the scalar simulation open.

## Native HC

Take $v$ vertices, $`h=\lceil v/2\rceil`$, and $`n=\binom v2`$ edge bits. Put

```math
Z=2v-3(h-1),\qquad J=n-Z.
```

The no graphs with $J$ edges are precisely the complements of disjoint pairs and triples partitioning the vertices into $h-1$ parts. This is the equality case of Turán's theorem at this threshold. Here is a direct proof for all sufficiently large $v$.

If $W$ is the graph of missing edges of a no input, then its independence number satisfies

```math
h-1\ \ge\ \alpha(W)\ \ge\space
\sum_i\frac{1}{1+d_i}\ \ge\space
\sum_i\frac{4-d_i}{6}=\frac{2v-|E(W)|}{3}.
```

For the middle inequality take vertices preceding all their neighbors in a random order, the [Caro–Wei argument, (2)](https://arxiv.org/pdf/1803.00786v1#page=2). The last inequality uses $`(d_i-1)(d_i-2)\ge0`$ for integer degrees. Hence at least $Z$ edges must be missing. At equality all degrees are one or two, and every order gives a maximum independent set by the expectation bound. If there is an induced path of three vertices, put them first in path order. The last of the three is absent from the set but can be added, since none of its neighbors is selected. Thus every component is complete, hence a pair or a triple. Their count is $h-1$ and conversely any such partition attains equality. Even $v$ uses two triples and odd $v$ uses one.

**A face where the answer never changes.** Take any $m\ge1$ with $2m+1\lt h$ and $c=v-2m\ge6$. For the asymptotic comparison take $`m=\lfloor(v-5)/4\rfloor`$. Divide the vertices into a block of $c$ and two shores of $m$ each. On the original edge input, the block is independent, all block-to-shore edges and within-shore edges are present, and the cross edges are the unrestricted matrix $P$. Every input on this face has clique size at most $2m+1$ and is a no. The missing graph is a disjoint union of a complete block and the bipartite graph $G$ with matrix $`\bar P`$.

An extension to a no graph of weight $J$ exists exactly when $G$ has a perfect matching. Indeed the missing graph of an extension is a subgraph of the original missing graph. At equality the bipartite part must be tiled by pairs. In the other direction keep a perfect matching and partition the complete block into $`h-1-m=\lceil c/2\rceil-1`$ parts of size two or three. The required number of triples is two for even $c$ and one for odd $c$, feasible for $c\ge6$. This proves on **every** matrix

```math
A_J(x(P))=1-\mathrm{PM}_m(\bar P).
```

Substitute constants and the original positive cross wires into a proposed no-side circuit, then interchange AND with OR and zero with one. Induction on gates gives ordinary bipartite perfect matching on $P$ with at most the same positive size. No complemented input is supplied.

The established [Razborov lower bound, 1985](https://doi.org/10.1007/BF01157687) is $`m^{\Omega(\log m)}`$ for monotone bipartite perfect matching. See also the statement and exact matrix convention in [Cavalar et al. v2, §1, p. 1](https://arxiv.org/pdf/2507.16105v2#page=1), whose Theorem 1 gives a stronger bound than needed here. Thus the no-side test costs $`n^{\Omega(\log n)}`$ on every sufficiently large triangular length.

## Fixed K3

Use the pinned seed and the fixed [Kardeş v1, (6)](https://arxiv.org/pdf/2612.00464v1#page=7) majority. In length $n$ let $`v=\lfloor\sqrt{n/8}\rfloor`$ and use the HC construction in that root block with its own $J$. Fix the left recursive child to the all-ones input. Fix the right child to **a no of greatest weight**. This exists since the seed and the recursive children are nonconstant increasing bits. Set ignored bits to one. Let $s$ be the number of ones fixed outside HC.

On any no extension of any point of this face the left child stays yes. Both the right child and HC must stay no. The right child's word cannot strictly increase by greatest weight. Therefore the entire problem of a no extension to weight $J+s$ is exactly the HC problem at weight $J$, with no promise on $P$. Conversely keep the fixed inputs and use any such HC extension. The same lower bound holds at $J+s$ since $`m=\Theta(\sqrt n)`$. Selecting a greatest-weight no word here is an existential restriction. No uniform claim or different seed is used.

[Shift.lean](Shift.lean) checks the weight shift after pinning the high and ignored blocks. The graph extremum, substitutions and monotone lower bound are separate from this formalization.

**Scope control.** On either face take the single word with all cross edges present and all pins unchanged. It is a no above every point. Its weight is always a legal choice, even where reaching $J$ in HC or $J+s$ in K3 is impossible. Requiring every reachability cut, including the extremal one, is stronger than supplying any legal answer. The [semantic dyadic bound](names.md) survives, as does the need to pay for genuine whole-cube positive cuts if using that rule.

## Comparison

[Andrades v1, Lemma 5.1](https://arxiv.org/pdf/2611.41792v1#page=9) already dualizes a clique versus Turán separator to a matching-gap separator, with the relevant complements formed from pairs and singletons. The [archived HALF-CLIQUE restriction](https://github.com/amcnamara/research-complexity/blob/956d99050bf7caac34831782a8f2c2a006a9749d/branches/half-clique-on-the-complement-of-a-bipartite-matching-input.md) puts dual perfect matching in the **answer** using two shores and isolates. Here an independent block joined to both shores keeps the answer constant while the maximum possible no weight carries the matching bit. The extra K3 pin ensures extensions cannot spend weight in the other active child. This is a transfer to a specific auxiliary predicate. Priority remains open.
