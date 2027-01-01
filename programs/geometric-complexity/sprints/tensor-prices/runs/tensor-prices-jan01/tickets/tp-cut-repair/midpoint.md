# The exact half mixture still carries the expensive face

CUT · [transfer](../../../../../../OBLIGATIONS.md) · author candidate. Let $P$ be the supplied body in pair coordinates, $E(P)$ its vertices winning at any genuine price including ties, $`H=\mathrm{conv}(E(P))`$. For $`0\lt\delta\le1`$ write

```math
                    M_\delta=(1-\delta)P+\delta H .
```

For the [guarded sum over any prior](../tp-cut-ever/hull.md#an-arbitrary-preexisting-body) at `c886368ac340aaaa403fbbc04b8fa62933dd536a`, **every one of these exact bodies**, including the midpoint, still costs $`2^{\Omega(D/\log D)}`$ on the hard sequence. The conclusion is uniform even if the positive weight tends to zero arbitrarily quickly. It also applies to the [simultaneous conflict version](guards.md#simultaneous-conflicting-endpoints) at `529207bdf758af98c31ecf78b1581a59fb29e9a7`. On those very inputs there can be an inexpensive repair containing the entire midpoint and retaining every legal winner. The repair is allowed to exceed $`M_{1/2}`$ while staying inside $P$.

## Expose two different faces by the same reading

Use $`P=Q+\lambda Z`$, with $Q$ arbitrary, the guarded $Z$ of the linked proof, graph on $`\ell`$ nodes, $`\lambda`$ above the stated oscillation and the same generic center $c$ on the legal wall $p=0$. This includes the unsheared construction with the uniform reference. It also works for both choices in [the two-section comparison](sections.md#why-the-earlier-adverse-case-survives) at `6b6ab1bedafe2feaee620284e6835295dee5276e`. Write $`z_0`$ for the sum of all nonzero guard and edge endpoints before scaling. Use the functional $L$ reading $-1$ on $e,h$ and zero on all tangential forms $`t_j`$. It gives one on each guard and edge.

On $H$ the old proof gives the following whole exposed face, with $K$ the convex hull of incidence vectors of independent sets in the chosen graph and $`T x=\sum_{j=1}^\ell x_j t_j`$,

```math
                    q_*+\lambda z_0+\lambda T K .
```

Here $`q_*`$ is the unique $L$ maximizer of the old face at $c$. The guard box freezes this prior face whenever all guards are selected and the lower pair endpoint is used at a legal price. The selected nodes must form an independent set by the weak edge inequalities. Conversely every such set occurs, so the whole face has the stated form.

On $P$ alone there is no legality condition in taking the $L$ maximum. It uses the same guards, edges and lower pair endpoint, with the nodes free and the prior component anywhere in $`F_Q(L)`$. To use a unique prior point **simultaneously**, perturb to $`L'=L+\epsilon c`$ for a sufficiently small $`\epsilon\gt0`$. Each node still scores zero. All of the displayed face of $H$ has the same $c$ reading since $`t_j(c)=0`$, so it remains exactly the maximizing face by finiteness of vertices. No strict interval sign changes. Distinct prior vertices tied at $L$ have different scores at $c$. Indeed the generic center avoids every vertex tie except differences parallel to $e$, and a nonzero multiple of $e$ does not tie at $L$. Thus for small enough $`\epsilon`$ the prior maximizer $`q_0`$ is unique and

```math
                    F_P(L')=q_0+\lambda z_0+\lambda T[0,1]^\ell .
```

In the conflict version take the enlarged prior $`Q+\sum_i[0,f_i]`$, with $`f_i=t_i+5m`$. For this extra summand every interval scores positively in the legal box, so its maximizing point there is fixed. At $L$ all these intervals score strictly negatively, since $`m=h+e/p_0`$ with $`p_0`$ the reference pair probability. The tilt only has to break ties of the original $Q$. Use the oscillation bound for the enlarged prior.

## A slice of the midpoint

At $`L'`$ the exposed face of $`M_\delta`$, after subtracting $`(1-\delta)q_0+\delta q_*+\lambda z_0`$, dividing by $`\lambda`$ and reading the independent node coefficients, is exactly

```math
                         (1-\delta)[0,1]^\ell+\delta K .
```

Take the slice with each coefficient at least $`1-\delta`$ and change variables to $z$ by writing the point as $`(1-\delta)\mathbf1+\delta z`$. The image is **exactly $K$**. Inclusion of $K$ uses the all-ones cube point. In reverse, any representation by $x$ in the cube and $`y\in K`$ gives $`0\le z\le y`$. Downward closure gives $`z\in K`$. For instance, in a distribution of independent sets with marginals $y$, keep a present node with probability $`z_i/y_i`$ for $`y_i\gt0`$, discarding all zero marginals. The resulting subset has marginals $z$.

A face and an affine image add no lift inequalities. The slice adds at most $`\ell`$. Consequently

```math
                 \mathrm{xc}(M_\delta)\ge\mathrm{xc}(K)-\ell .          \qquad (14)
```

Use [Göös, Jain and Watson, v1, Theorem 1 and the following sentence, p. 3](https://arxiv.org/pdf/1604.07062v1#page=3) ([journal](https://doi.org/10.1137/16M109884X)) for the bounded-degree family with $`\mathrm{xc}(K)\ge 2^{\Omega(\ell/\log\ell)}`$. Take the first $r$ with $`\binom{3r}2-2\ge\ell`$ and $n=12r$, so $`\ell=\Theta(D)`$. The [previous comparison](../tp-cut-ever/hull.md#why-just-the-boundary-can-be-expensive) also explains the allowance of unbounded fibers. A physical lift projecting onto the same midpoint pays this lower bound as well.

## Three different ways to use the half weight

1. The exact $`M_\delta`$ always preserves genuine support and misses all faces disjoint from $E(P)$. Any maximizing combination on such a face would have to use a point of $H$ there. Its high cost in (14) concerns taking this exact image.
2. Requiring $`H\subseteq R\subseteq M_{1/2}`$ can be cheaper. The [earlier relaxation (9)–(11)](../tp-cut-ever/half.md#a-linear-lift-suffices-on-the-expensive-example) at `0c6b20b2948260dc454261616e110d5b131a9c1d` does this on the unguarded example. For a point prior the same proof of (14) applies there with the guard list empty. Thus the cost of the exact midpoint is insufficient even to lower bound that sandwich problem.
3. For the actual fixed-cone question let $R$ be **any** repair of cost $u$. Then $`(1-\delta)P+\delta R`$ is again a repair, of cost at most $a+u$. Each deficit at a bad contact is a convex combination of a nonnegative and a strictly positive deficit with positive weight on the latter. Support on genuine prices is unchanged. This also gives cheap repairs arbitrarily close to $P$ in Hausdorff distance whenever a cheap repair exists. No inclusion in $`M_\delta`$ is needed.

For a simultaneous example take the conflict version, starting with an **exact** prior and its full graph cone. Retain the full pair interval and add just the inequalities $`\alpha_i\le\beta_i`$ comparing the node coefficient to the extra prior interval coefficient. At every genuine price each of its maximizing tuples satisfies them, including all ties. At every bad contact with a nonzero second price, one forced pair of coefficients is $(1,0)$ by the [conflict calculation](guards.md#repairing-that-whole-cone). The first contributor alone has no bad contact, by exactness of the prior. This gives a repair $R$ containing $H$ even though exponentially many forbidden faces occur at once. The cost of $R$ beyond the physical prior is $O(D)$. Hence $(P+R)/2$ **contains** the expensive exact midpoint, has a cheap lift and is a repair. Exact payment on the fixed cone for the enlarged inner body follows after [one finite dilation](guards.md#fixed-cone-requirement) for all laws, words and vertices including ties and losers.

For a concrete scale take the prior to be a point and the old cone the epigraph over the genuine price cone. Its lift costs at most $`1+\binom{3r}r`$. The new total input cost is $`2^{O(n)}`$ and the repair costs $O(D)$, whereas (14) exceeds every polynomial in that input cost and $n$ along the sequence. Starting with a minimizer for the exact price instead gives the same separation with combined supplied cost $O(B(n)+D)$ and repair cost at most the prior physical cost plus $O(D)$.

## Checks and limits

[Corner.lean](Corner.lean) verifies the two directions of the upper-corner slice for a downward closed set and strict deficit retention for every positive weight. Both trust-zero reports use only `propext`, `Classical.choice` and `Quot.sound`. The exposed faces, downward closure of $K$ and size comparisons are hand arguments. I searched the program index for downward closure, cubes and Minkowski sums, rechecked the external theorem and used the [previous citation searches and their coverage limits](../tp-cut-ever/hull.md#sources-and-verification). No independent verification or priority claim. The unrestricted repair price for a general mixed input remains open.

```sh
d=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-cut-repair
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Corner.lean")
```
