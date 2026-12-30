# Separate readings of the same price

**TENSOR · signed · author candidate.** For $`0\lt\delta\le1`$ and $D=n(n+1)/2$, three free finite affine/max networks on fixed linear readings each of rank at most $`(1-\delta)D`$ still leave $`\Omega_\delta(D\log D)`$ paid maxima for correlation support. This part already follows from the concurrent [BRIDGE slope theorem](https://github.com/amcnamara/research-complexity/blob/4912abeb9d7a7895ca7728534c7d49556113ffff/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/scalar-records/simultaneous.md). Put the row spaces of the readings on its list. Every slot difference internal to a free network has all its slopes in its own row space, including after taking the ray limit. None can be one of the comparisons charged there. There is no restriction on the number of local slopes.

Here is a different transfer. On **two** readings allow completely arbitrary features at exact output. On all others allow locally Lipschitz features, including ones with infinitely many slopes and no finite network implementation. The same order of joint work survives. Below, one exceptional reading can remain completely arbitrary even with error. The proof uses a common set of prices where the other feature derivatives change very little. It never differentiates an exceptional feature.

## Model

Use a finite, deterministic, real acyclic graph. Before the input price $w$ is supplied, fix $`r\ge 2`$ linear maps $`L_i`$ and the graph together. Each supplies any finite list of separate scalar features of $`L_iw`$ for free. One joint graph sees the lists and the raw prices, with arbitrary signed affine operations for free. Count $G$ physical binary maxima once each, regardless of depth, skip wires, fan-out, sign, sharing or further redesign. No bit, uniformity, precision or dimension budget is imposed. Only the final scalar is required. All ties of the target matter.

Write $h$ for the support of a fixed polytope. Either of these guarantees on all real prices suffices.

* **Exact.** Lists 1 and 2 may be arbitrary real-valued functions, without measurability. All others are locally Lipschitz.
* **With error.** The output at $kw$ differs from $`k h(w)`$ by $`o(k)`$ for each fixed $w$ as positive integers $k$ grow. In particular any fixed absolute bound suffices. List 1 may be arbitrary. For each feature $f$ of list 2 require $`f(kx)-f(ky)=O_{x,y}(k)`$ on every two fixed inputs in its reading space. For each remaining feature assume $`|f(x)-f(y)|\le C(1+\|x-y\|)`$ there, with its own finite $C$. This allows bounded disturbances of Lipschitz functions. All finite real affine/max networks satisfy the growth and increment conditions.

The two exceptional indices may be chosen in advance in either order. The maps may coincide and their kernels can have zero pairwise intersections. One does not receive arbitrary features of their concatenation.

## A local representation that suffices

Let $P$ be a nonempty polytope in $`\mathbb R^d`$ and $`N(P)`$ its number of nonempty faces, including $P$. Suppose there is a base price $u$ and linear maps $`A_i`$ into $`\ker L_i`$ such that on a product neighborhood of zero,

```math
 h\left(u+\sum_{i=1}^r A_i x_i\right)
       = h(u)+h_P\left(\sum_{i=1}^r x_i\right),
 \qquad x_i\in\mathbb R^d.                                                   \qquad (1)
```

Then in either regime

```math
                                  3^G\ge N(P).                               \qquad (2)
```

On this neighborhood a feature from list $i$ misses variable $`x_i`$. The proof works even if it can read the entire tuple of the other variables. For the error case the growth conditions apply before rescaling the actual prices. No uniformity in $u$, $`A_i`$ or the neighborhood is needed.

For each nonempty face $F$ fix $`v_F`$ exposing it exactly, allowing zero for the whole polytope. At every $`\epsilon v_F`$ with $`\epsilon\gt0`$ the one-sided directional derivative of $`h_P`$ in direction $z$ is $`h_F(z)`$. Strictly losing vertices stay out for small steps, and maximizing over all tied ones gives this formula. It still holds for steps $`s z_s`$ with $`s\downarrow0`$ and $`z_s\to z`$ by Lipschitz continuity. Distinct faces have distinct support functions, so for $`N(P)\gt1`$,

```math
 \gamma=\min_{F\ne F'}\ \max_{\|z\|=1}|h_F(z)-h_{F'}(z)|\gt0.
```

The one-face case is immediate.

## Variation of one argument

Put $`a=x_1`$, $`b=x_2`$, $`c=(x_3,\ldots,x_r)`$. Fix $`b,c`$ while varying $a$. List 1 stays fixed. List 2 gives an arbitrary finite vector $`X(a,c)`$ independent of $b$. Let $`Y(a,b,c)`$ collect the remaining lists and the raw affine inputs. Each component is locally Lipschitz and, except for raw inputs, misses its own block among $c$. Raw terms have constant derivatives.

At a base, record the left, right or tied status of every joint maximum. Compare two bases with the same $`a,c`$ but different $b$ and **equal records**. For the same change in $a$, whenever the two input increments are sufficiently small, the output increments differ by at most

```math
                   M\|\Delta Y-\Delta Y'\|.                                  \qquad (3)
```

Indeed the increment of $X$ agrees exactly. Each strict gate keeps its winner by continuity in feature space. At a tie the increment is the maximum of the two increments, a 1-Lipschitz operation in the maximum norm. Thus both computations of increments use the same graph, with fixed winners at strict gates. A constant $`M\ge1`$ works for all records by propagating sums with absolute coefficients at affine gates and taking the larger bound at binary maxima. The allowed radius can depend on both bases, including strict gaps. The statement imposes no continuity on $X$ and no bound on the absolute terms fixed by $`b,c`$.

## Choosing one simultaneous test

The fiber $S$ given by $`\sum_i x_i=0`$ projects isomorphically onto the tuple omitting any one block. Use Lebesgue measure in these coordinates. For each ordinary list $`i\ge3`$ its derivatives in $a$ exist almost everywhere on $S$, by [Rademacher's theorem, Theorem 2.1](https://intfxdx.com/downloads/rademacher-thm-2015.pdf#page=1) in its visible variables. This works even if the original linear reading has smaller rank. Apply the theorem to the composite in those variables. All the derivative matrices are measurable where defined, for instance by coordinate difference quotients.

Take a bounded open patch of $S$ well inside (1). Divide the joint derivative matrices $`D_aY`$ into countably many sets of diameter less than $`\gamma/(2M)`$ in the operator norm from Euclidean inputs to maximum-norm outputs. One bin gives a measurable subset $B$ of positive measure where all derivatives exist. For each $`i\ge3`$ and face $F$ translate the patch by

```math
                    \epsilon(e_2-e_i)v_F,
```

meaning add $`\epsilon v_F`$ in block 2 and subtract it in block $i$. This stays in $S$. There is a common $`\epsilon\gt0`$ arbitrarily small for which a positive measure set of points $`p\in B`$ have **all** these translates in $B$. In fact, at a density point of $B$ use a ball of radius $`\epsilon`$ and its translates. In a fixed multiple of that ball the missing volume is $`o(\epsilon^{\dim S})`$. There are only finitely many tests for the given graph and dimension. For $`r=2`$ there are no such translations to impose.

At such a point consider the actual profiles

```math
                  p_F=(a,b+\epsilon v_F,c),\qquad b=-a-\sum_{i\ge3}x_i .
```

Each ordinary list sees its own compensated translate since it misses block $i$. Hence $`D_aY`$ exists at every profile. Our matrix norm is the maximum of the row Euclidean norms. Each row then differs by less than $`\gamma/(2M)`$ between any two profiles, even though different rows can use different translates. Take $`\epsilon`$ small enough that all profiles lie in (1).

### Handling a discontinuous second list

By Fubini in coordinates $`(a,c)`$ of $S$, fix $c$ leaving a positive measure set of good $a$. When $c$ is empty just use that set. For this fixed $c$, almost every $a$ in the box has the following property for the arbitrary function $`X(\cdot,c)`$. Given a neighborhood of $`X(a,c)`$ and a unit direction $z$, there are steps $`s z_s`$ with $`s\downarrow0`$, $`z_s\to z`$ and $`X(a+s z_s,c)`$ in that neighborhood.

For each rational basis ball in feature space take the **closure** of its preimage in the box. Remove the null set of points of that closed set where its density is less than one, by the [Lebesgue density theorem](https://math.uchicago.edu/~chonoles/expository-notes/courses/2012/312/math312notes.pdf#page=20). There are only countably many such removals. For a remaining $a$ and a basis ball containing $`X(a,c)`$, the open ball of radius $`\eta s`$ around $`a+s z`$ meets that closure for all sufficiently small $s$ at fixed $`\eta\gt0`$, since otherwise a fixed fraction of a ball about $a$ is missing. By openness it meets the preimage itself. Let $`\eta`$ tend to zero. This needs no measurability of the preimages.

Choose one such good $a$. If profiles of two different faces have equal records, use these steps with a neighborhood small enough for (3) at both profiles. The ordinary inputs vary continuously. Divide (3) by $s$ and pass to the limit along the steps. By (1) this gives $`|h_F(z)-h_{F'}(z)|\le\gamma/2`$ for every unit $z$, a contradiction. This proves (2) for exact values, without requiring a common positive radius across graphs.

## Pointwise error and unbounded offsets

This extends the [centered two-reading argument](https://github.com/amcnamara/research-complexity/blob/8105de776fbdeb0ca268e95da2e03e6bb97df0aa/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/rank-cuts/error.md). At scale $k$, divide every signal by $k$ and subtract its value at the reference $`a=0`$ with the **same** $`b,c`$. The resulting output converges to the difference of the two exact supports, pointwise by hypothesis. The first list cancels. The centered second list is pointwise bounded by its growth assumption. For the ordinary lists take normalized values relative to the single reference $u$ first. These are bounded at every tuple. Their limiting increments are Lipschitz, because normalization turns the additive part of the bound into $C/k$ and the maps in (1) are fixed.

For a binary maximum with centered slot changes $`p,q`$ and normalized reference gap $s$ (first minus second), the centered value is

```math
              q+[s+p-q]_+-[s]_+,\qquad [v]_+=\max(0,v).
```

Take simultaneous limits of the bounded input differences and the reference gaps, the latter in the extended real line. For precision, take a cluster point common to the closures of all tails in the product of the respective compact intervals, by compactness of products. One can equivalently use a common free ultrafilter on the integers. No assertion of sequential compactness of an uncountable product is needed.

With finite limiting $s$ the displayed rule is continuous in the three finite arguments. At $`+\infty`$ it tends to $p$, at $`-\infty`$ to $q$ for convergent $`p,q`$. Centered affine gates use linear combinations. Induction therefore gives one exact centered computation at all tuples, with each gate offset fixed by $`b,c`$. The centered second list still misses $b$. Each ordinary list still misses its original block since taking $`a=0`$ does not introduce it. Each is Lipschitz as a difference of the limits just described. For increments in $a$ the subtracted output reference cancels. Record an infinite offset as the corresponding fixed winner. At finite offsets strict and tied increments obey exactly the same rules as in (3). Thus the entire simultaneous test applies. In general the limiting records need not occur literally in a biased approximating graph.

## If all lists are regular

For locally Lipschitz lists with exact output, almost every point in the patch of $S$ works for **all** lists at once, by the same omitted-block projections. Differentiate there in the first block. The free derivatives are linear. Strict maxima become wires and ties remain binary maxima. This gives an exact homogeneous signed graph for $`h_P`$ with at most $G$ maxima. For the error case with the coarse increment bound on **all** lists, first pass to limits after subtracting references at the single tuple zero, using the preceding compactness argument. The offsets are then independent of all blocks and the same conclusion holds.

Thus the usual stronger [record count](https://github.com/amcnamara/research-complexity/blob/4912abeb9d7a7895ca7728534c7d49556113ffff/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/scalar-records/records.md#3-signed-scalar-work) applies here. Resolve each maximum by a binary winner, allowing either at equality. For a fixed resolution the actual ternary record is determined by a basis of the tight comparison rows, since precisely the rows in their span vanish. Equal records give the same directional function by the gate rule, hence the same exposed face. This gives

```math
                       N(P)\le 2^G\sum_{\ell=0}^{\min(G,d)}\binom G\ell .      \qquad (4)
```

In contrast, the proof of (2) uses changes of a common possibly discontinuous input. It does not substitute derivatives for the two exceptional lists or assume their graph has dimension $d$.
