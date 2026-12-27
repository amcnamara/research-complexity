# Where the characterization changes

The [partition theorem](proof.md) uses one law for **every** batch and one fixed exceptional set. The two choices matter separately. The examples here use odd primes $`p\to\infty`$, $D=p$, all singletons and the exact regularity and pair restrictions of the question.

## Local geometry

A layer consists of points $`(x,y)\in\mathbb F_p^2`$. The $`p^2`$ nonvertical lines $`y=ax+b`$ have size $p$, with each point on $p$ lines and no repeated pair. With one layer, the normalized incidence matrix $A$ has

```math
A^\top A=\frac{p I_{p^2}+(J_p-I_p)\otimes J_p}{p^2}
```

in order by first coordinate, with $J$ the all-ones matrix. The constant, centered fiber-constant and within-fiber centered spaces have eigenvalues $1$, $0$ and $1/p$, respectively. Thus [the spectral test](proof.md#consequences-for-incidence-graphs) gives a strict rate loss. With $p$ disjoint layers instead, $`h=p^3`$ and the layer partition captures every slot in a block of size $`p^2=o(h)`$. The optimal rate $`2^{-3/2}`$ follows with zero allowed errors even on batches.

Now retain only lines with $`a\ne0`$ within a layer. For a fixed partition let the color of a row be its block, and let

```math
m(S)=1-\max_C|S\cap C|/p
```

be the missing fraction counting all rows. Write $L$ for its mean over the retained lines of this layer. For two independent uniform points in the layer,

```math
\Pr(\text{colors differ})\le 2L+2/p .
\qquad (a)
```

In fact the chance the two points agree in either coordinate is at most $2/p$. Conditional on differing in both, they form a uniform ordered distinct pair on a uniform retained line. Each point separately is uniform on that line, so disagreement requires one to miss a chosen largest color. The same bound holds averaged over layers with $L$ the corresponding mean.

## A few batches can obstruct the optimum

Start with $p$ layers indexed by $`c\in\mathbb F_p`$. In all of them retain exactly the nonzero slopes. Replace the omitted horizontal lines by the $`p^2`$ transversal batches

```math
T_{x,y}=\{(c,x,y):c\in\mathbb F_p\}.
```

Each point gets one new incidence. Each new batch has at most one point per layer and the new batches partition all points. Thus the family still has $h$ distinct regular batches with no repeated pair. Removing only $`h=o(hD)`$ incidences, those in the transversals, leaves components with at most $`2p^2`$ vertices including batch vertices.

Suppose (1) of [the proof](proof.md) held. Write $L$ and $T$ for the mean of $`m(S)`$ on retained lines and transversals, respectively, for one partition. Both means tend to zero in expectation. Indeed each is bounded in expectation by the maximum expected missing fraction off $Z$ plus $`|Z|/h`$, because both subfamilies are separately regular on **all** rows.

For two independent uniform rows $`(c,x,y)`$ and $`(c',x',y')`$ pass through $`(c,x',y')`$. Inequality (a) controls the first comparison and the transversal mean controls the second. For every partition,

```math
1-\max_C |C|/h\le\Pr(\text{endpoint colors differ})\le 2L+2/p+2T .
\qquad (b)
```

This contradicts the uniform sublinear block bound after averaging. For any $`b=o(D)`$ we have $`\liminf q/h\gt2^{-3/2}`$, since the same contradiction applies along any subsequence with $`q/h\le2^{-3/2}+o(1)`$. Thus a small total incidence deletion or small mean loss alone does not suffice.

## A few rows really can be needed

Return to $p$ disjoint full layers and designate layer zero as $Z$. For each $`c\ne0`$ and each $`b\in\mathbb F_p`$, pair the horizontal line $`y=b`$ in layer $c$ with the line $`y=cx+b`$ in layer zero. Split each line at a fixed set of $`(p-1)/2`$ first coordinates. Exchange those two equal parts between the paired lines. Call the resulting two batches mixed.

Each original point keeps its degree and each batch keeps its size. Points from the same layer can only meet in subsets of original lines. For each nonzero layer $c$ each point in $Z$ occurs in exactly one mixed batch associated with $c$. Thus a pair from different layers also occurs at most once. This proves distinctness as well.

Counting $Z$ as captured, every batch is captured by the layer partition. Since $`|Z|=p^2=o(h)`$, the optimal rate follows with zero allowed errors. We show it is impossible to obtain (1) **with the exceptional set empty**.

For one partition let $L$ now average $`m(S)`$ over nonzero-slope lines in nonzero layers and let $M$ average it over all mixed slots. Choose $z$ uniformly in $Z$ and independently choose a uniform nonzero layer $c$. In their unique mixed slot sample $w$ uniformly among its points in layer $c$. Then independently of $z,w$ given $c$ choose a uniform point $v$ of layer $c$.

* The sampled slot has probability at most twice the uniform slot probability because it has $`(p\pm1)/2`$ points of $Z$. Conditional on the slot, $z$ and $w$ are each uniform in their own part. Both parts have size at least $`p/3`$. The probability that either point misses the largest color is at most $`3m(S)`$ by summing the two parts' outside counts. Hence the colors of $z,w$ differ with probability at most $6M$.
* Given $c$, the probability of any particular $w$ is its slot's count from $Z$ divided by $`p^2`$ times the reciprocal of the count from layer $c$. This is at most $`2/p^2`$. Thus (a) bounds disagreement of $w,v$ by $`4L+4/p`$ after averaging.
* The endpoints $z,v$ are independent and $v$ is uniform off $Z$. Their chance of matching is at most $`\max_C |C|/(h-|Z|)`$.

Consequently

```math
1-\frac{\max_C |C|}{h-|Z|}
\le 6M+4L+4/p .
\qquad (c)
```

Without exceptions, uniform expected capture would force both means to vanish in expectation. This contradicts (c). The example separates the two proposed versions of necessity within the same communication model.
