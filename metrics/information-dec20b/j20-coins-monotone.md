# Exact simulation of monotone structured Boolean circuits

**COINS · j20-coins-monotone · 20 December 2026.** [Loconte, Mengel and Vergari v3, Section 6](https://arxiv.org/pdf/2408.11778v3#page=6) distinguish two growth rates. The subexponential question immediately before Open Question 1 admits a direct upper bound for polynomial-size Boolean sources. The **polynomial** question remains open here.

* A source of $S$ edges on $d$ bits has an exact sum of compatible squares (SOCS) with $`2^{O(\sqrt{d\log(S+2)})}`$ edges, using even the original variable tree. This is an application of standard tree operations.
* There is a cost to distributing squares over paths and then trying to combine their amplitudes. A chain of length $n$ and width $q$ can force $`((q-1)/4)^{\log_2 n}`$ or more squares when amplitudes have bounded degree in each transition layer. This holds with **arbitrary** common target tree and even without circuit-size restrictions on individual amplitudes. Width logarithmic in $n$ already gives superpolynomial growth. The obstruction uses orthogonality constraints on intervals of many lengths at once.
* One polynomial-size square of higher degree passes every sparse test used in the lower bound. Thus dropping the degree hypothesis in that argument fails, even for the very same chain. No bound on the size of unrestricted SOCS follows from the restricted lower bound.

The required comparison is pointwise equality of nonnegative real functions of Boolean arguments. Normalization is optional and any positive global factor rescales the squares. The source has nonnegative local tables and sum weights. The target has an explicit sum of real squares, with signed amplitudes permitted and all terms counted. A leaf is a function on one bit. Smooth sums preserve scope and decomposable products split it. Equal-scope products have a common split, giving a binary variable tree. See Definitions 1–4 and the `Multiply` convention in [the paper](https://arxiv.org/pdf/2408.11778v3). Costs count edges with real weights, including the compiled squares. There is no sampling, communication or approximation assumption.

## A general subexponential upper bound

Use $`1\le k\le d`$. The source has a nonnegative tree representation with bond dimensions at most $`S+1`$. To see this directly, take one index per scope for the reachable gates there. At singleton scope store each gate's actual two values. At an internal scope expand same-scope sums until reaching products. Each is a pair of child gates. Accumulate nonnegative coefficients for each such pair, separately for each choice of the current gate. This uses at most a cubic table per internal node, including when the original sums shared subcircuits. Contract from the leaves and select the root output. There is no need to normalize these tables.

Cut at most $`d/k`$ tree edges so that each remaining component contains at most $`2k`$ original leaves. Process bottom up, cutting the edge above any nonroot node as soon as its remaining subtree has at least $k$ original leaves. Each cut extracts at least $k$ disjoint leaves and at most $`2k`$, since both remaining children have fewer than $k$. A singleton leaf also obeys the bound. The root remainder can contain zero original leaves.

Fix a tuple of indices on the cut edges. The contraction then factors as a product over components, with one nonnegative table per component on its remaining observed leaves. The original function is the sum of these products over all tuples, numbering at most $`(S+1)^{d/k}`$. For each tuple use **one** amplitude, the product over components of the pointwise square roots of the tables.

For clarity, even components with many holes fit the original tree. Build each amplitude bottom up. At the root of a component, sum over assignments to the original leaves **inside** it, with coefficients the square roots of the table entries. For each such assignment use the product on the component's tree of the chosen singleton indicators and the already constructed child amplitudes at the holes. These child outputs are shared across assignments. The product covers the full original subtree, so all the sums are smooth. At any argument exactly one local assignment is selected. If there are no assigned leaves the table consists of one scalar. A zero entry or table needs no division. All amplitudes have the same splits and each costs $`O(d2^{2k})`$ edges by summing the component costs. Quadratic compilation of the squares and the root sum give the explicit bound

```math
O\left((S+1)^{d/k}d^2 2^{4k}\right).\qquad (1)
```

Choosing $`k=\min(d,\lceil\sqrt{d\log_2(S+2)}\rceil)`$ gives the claimed order when $`\log_2(S+2)\le d`$. For larger $S$ simply use a deterministic table of all $`2^d`$ pointwise square roots. Thus every polynomial-size family has an upper bound $`2^{O(\sqrt{d\log d})}`$. This addresses the statement after Proposition 3 for those sources. The product of cut dimensions is still potentially superpolynomial.

### Provenance of (1)

This is a short composition. [Quist et al., Section 2 and Theorem 4](https://arxiv.org/pdf/2605.00106v1#page=7) give the structured circuit to tree network conversion over semirings. [Janson and Thomason, Lemma 2](https://www2.math.uu.se/~svantejs/papers/sj206.pdf#page=2) bound the vertices to remove from a forest to leave small components. Here the leaf-count argument directly controls edges. [Gray and Kourtis, Section 4.7.1](https://arxiv.org/pdf/2002.01935v4#page=16) describe slicing indices. [Vergari et al., Theorem 3.5](https://starai.cs.ucla.edu/papers/VergariNeurIPS21.pdf#page=21) treat real powers on deterministic circuits. The local table construction uses the half-power only after the cut. The general source can have overlapping summands. See also [TIMING's primary comparisons](j20-timing-monotone-status.md).

## Why simultaneous squares are harder than a single cut

The [signed-source obstruction](j20-coins-socs.md) is unavailable. On a tree edge the source itself gives a nonnegative factorization of order at most $`S+1`$, hence a PSD factorization of at most that order by diagonal matrices. We instead test a common list of amplitudes against many pairs of inputs.

Let $`n=2^h`$ and $`q\ge 2`$. A path $`p\in[q]^n`$ has $n$ internal positions between a fixed initial and final state, with all possible transitions allowed. The $`n+1`$ transition layers are distinct. Each possible edge $e$ in a layer has $K$ private Boolean flags, and is active when all are one. Let $`P_p`$ be the set of flags on path $p$, and for any set $A$ write $`x_A=\prod_{i\in A}x_i`$. Use the path count

```math
F(x)=\sum_{p\in[q]^n}x_{P_p},\qquad d=K(2q+(n-1)q^2).\qquad (2)
```

There is a monotone structured chain. For each pair of states multiply the $K$ flags of its edge and pad by constant ones on the rest of the layer, using the same layer tree. Update each of the $q$ counts by summing old counts times the appropriate edge functions. Attach the next layer at a new binary parent. The size is $`O((n+1)K q^4)`$ even with fresh padding per edge. This is polynomial in the number of visible bits. Every path is a monomial of degree $K$ in each layer, and the straightforward path expansion uses one square per path since indicators square to themselves.

**Restricted lower bound.** Suppose $`F=\sum_{a=1}^R g_a^2`$ on the Boolean cube. The degree in a layer means the maximum number of that layer's variables appearing together in a monomial of the unique multilinear representative of $`g_a`$. Assume that each amplitude has degree at most $`K+b`$ in every layer for a nonnegative integer $b$ with $`2b\lt K`$. Then

```math
R\ge \frac{q-1}{2}\left(\frac{q-1}{4}\right)^h .\qquad (3)
```

In particular $`K=1,b=0`$ handles all amplitudes linear in each layer. One may take $`K=2b+1`$ with $b$ growing polynomially. There is no common-tree hypothesis in (3). The result applies to compatible targets after every reordering or regrouping of the bits.

### From Boolean inputs to orthogonality

Write $`g=(g_a)_{a=1}^R`$. If a flag set contains no full path, $g$ vanishes there by (2), and also on all subsets. Boolean inversion shows the corresponding monomial coefficient of $g$ is zero. A remaining monomial contains exactly one full path since two distinct paths would require at least $`2K`$ bits in some layer. Grouping by that path gives

```math
g(x)=\sum_p x_{P_p}u_p(x),
```

where each vector polynomial $`u_p`$ has degree at most $b$ per layer. Define $`v_p=u_p(\mathbf 1)`$.

First turn on just $`P_p`$, then any set of at most $`2b`$ additional flags **in each layer**. No other edge can become active, so $`\|u_p\|^2=1`$. After fixing the base flags to one, the multilinear representative of this identity has degree at most $`2b`$ per layer. Its values on the stated grid determine it everywhere by Boolean inversion, as the grid contains all subsets of each possible monomial. In particular $`\|v_p\|=1`$.

Next suppose $p$ and $s$ differ at all sites of one nonempty interval and nowhere else. The union of their two edge sets supports exactly those two paths. Once the paths diverge there is no common internal state until they merge, so a path cannot switch between them in the differing interval. Turn on $`P_p\cup P_s`$ and again up to $`2b`$ extra flags per layer. There are still just two paths. Hence $`\|u_p+u_s\|^2=2`$ on the whole grid, and by the same inversion at all ones. It follows that

```math
v_p^\top v_s=0\quad\text{whenever the disagreement set is one interval} .\qquad (4)
```

This uses only Boolean equality. Arbitrary path phases, branching histories and cancellations across disconnected disagreement sets are allowed.

### A weighted interval bound

Consider matrices on the $`D=q^n`$ paths. For a dyadic node $I$ of the complete binary interval tree, $`A_I`$ changes every state of $I$ independently to a uniformly random **different** letter and fixes all other states. Write $`t=1/(q-1)`$, and let $J$ have every entry $`1/D`$. With root depth zero define

```math
A=\sum_I (2t)^{\mathrm{depth}(I)}A_I,\qquad \epsilon=2t(4t)^h.
```

We claim $`A+\epsilon\,\mathrm{Id}\succeq J`$. Use a tensor basis with one constant and $`q-1`$ mean-zero directions at each site. A change at one site acts by one on the constant and $`-t`$ on each mean-zero direction. Thus $`A_I`$ has eigenvalue $`(-t)^r`$ for a basis element with $r$ marked (mean-zero) sites in $I$.

For a subtree of height $j$, sum its contributions using depths relative to its own root. The eigenvalue is at least

```math
\phi(r)-2t(4t)^j,\qquad \phi(0)=1,\qquad \phi(r)=t^{2r-1}\ \text{for }r\ge1 .\qquad (5)
```

At a leaf the two possibilities are $1$ and $`-t`$. At an internal node the sum is $`(-t)^r`$ plus $`2t`$ times the sum of the two child values. When $`r\gt0`$ the smaller child count $a$ is at most $`r/2`$. Hence $`t\phi(a)\ge t^r`$, including when $`a=0`$. This pays the possible loss $`t^r`$ and the parent credit $`\phi(r)\le t^r`$. When $`r=0`$ the parent term alone pays the credit. The two child errors contribute exactly $`2t(4t)^j`$ in total. This proves (5). At the root the constant mode has credit one and all other modes have nonnegative credit, proving the claim.

Let $B$ be the Gram matrix of the unit vectors in (4), and $C$ the Gram matrix of their outer products, so $`C_{ps}=B_{ps}^2`$. Then $`\mathrm{tr}(AC)=0`$ by (4). Pair the matrix inequality with the PSD matrix $C$ and use Cauchy–Schwarz on the nonzero eigenvalues of $B$ to get

```math
\epsilon D\ge\mathrm{tr}(JC)=\frac{\mathrm{tr}(B^2)}D \ge\frac{\mathrm{tr}(B)^2}{D\,\mathrm{rank}(B)} \ge\frac{D}{R}.
```

This gives (3). For instance $`q=\max(6,\lceil\log_2 n\rceil)`$ and $`K=3`$ already exclude polynomially many squares under the cap. The interval test itself cannot give an arbitrary exponential bound. Color each position $i$ from $1$ to $n$ by the exponent of two dividing $i$. Every interval contains a unique position of maximal color, since between two equal maxima there would be a multiple of a higher power. Use the tuple of sums of the state labels modulo $q$ in each color class to index a coordinate vector. It satisfies (4) in dimension $`q^{h+1}`$. This upper bound is on the orthogonality test alone.

### Many layers must break the degree cap

If the common cap holds only on $m$ chosen transition layers, $`m\ge2`$, retain $`2^{\lfloor\log_2(m-1)\rfloor}+1`$ of them in order. Pin each intervening layer to identity transitions. Before the first retained layer pin a unique prefix ending at a fixed state. After the last one pin a unique suffix beginning at a fixed state. If a retained layer is at an original endpoint, use the existing endpoint. Disable all incompatible edges of the first and last retained layers. This realizes the smaller complete chain with $`2^{\lfloor\log_2(m-1)\rfloor}`$ internal positions along each path. Pinning cannot raise the degrees of retained variables. Thus (3) applies with that reduced height. If $`q=n`$, $K$ is polynomially bounded in $n$ and $R$ is polynomial, only boundedly many layers can have all amplitudes within the cap. Which amplitude exceeds it can vary by layer.

### Exact failure on the unrestricted test set

Form one amplitude

```math
P(F)=F+(\sqrt 2-2)\frac{F(F-1)}2.
```

It has a polynomial-size structured circuit using the source, its compatible self-product and a signed sum. Its own square also has polynomial size. Its layer degrees are at most $`2K`$. On **every** input with at most two active paths its square is correct, including every grid point used for (4). With three paths $`P(3)^2=27-18\sqrt2\ne3`$. Three paths can be isolated for $`q\ge3`$ by using three disjoint constant-state chains. More generally interpolation at a fixed finite list $`0,1,\ldots,k`$ of counts uses degree at most $k$ and polynomial-size compatible powers for fixed $k$. Thus the sparse tests alone cannot eliminate higher-degree targets.

A second failed route is dropping positivity of the Gram matrix. The matrix equal to one minus the number of disagreement intervals has diagonal one and satisfies the zeros in (4). Its ordinary rank is at most $`1+nq^2`$ since each start of an interval is a function of only two consecutive sites of the two paths. It need not be positive semidefinite. The outer-product Gram argument above is essential.

### A more restrictive path compression fails at fixed width

Consider an explicit recipe for (2) with $`K=1`$ and $`q=2^p`$. Write a path $y$ as $n$ blocks of $p$ bits. Its proposed coefficient vector is $`(-1)^{Q(y)}e_{Hy}`$ in a sum of path monomials. Here $H$ is linear on the bits over the two-element field, $Q$ is quadratic or lower, and $`e_z`$ are unit coordinate vectors. This includes grouping paths with the same linear label and adding them with fixed quadratic signs. **Even at width eight** this recipe needs exponentially many occupied labels.

Indeed, fix a nonzero difference $`v\in\ker H`$ and a pair $`y,y+v`$. In the Boolean multilinear identity for the sum of squared amplitudes compare the coefficient of the union of their edges. The target coefficient vanishes. The ordered pairs with this same union are exactly the independent swaps of the two paths on the maximal runs of nonzero blocks of $v$. Within each run a path cannot switch to the other, and the union requires both traversals. Between runs the paths coincide. All swapped pairs still have difference $v$, hence matching labels. Write $B$ for the polar bilinear form of $Q$. A swap on a run $I$ adds the restriction $`v_I`$ to both words and changes their sign product by $`(-1)^{B(v,v_I)}`$. Consequently cancellation requires at least one run with $`B(v,v_I)=1`$.

In particular the equations $`Hv=0`$ and $`B(v,v_{\{i\}})=0`$ for all sites $i$ have just the all-zero solution. By linearity in the second argument, simultaneous vanishing at sites implies vanishing on every run. Take independent rows for the first equations and multiply one plus each left side over all equations in the two-element field. This is the indicator of zero, with multilinear degree at most $`\mathrm{rank}(H)+2n`$. But the unique multilinear polynomial for this indicator is the product of one plus each of the $`pn`$ individual bits. Thus $`\mathrm{rank}(H)\ge(p-2)n`$. All $`2^{\mathrm{rank}(H)}`$ labels occur. Each gives a nonzero amplitude since a single path can be activated in isolation. The restrictions on labels and signs are necessary hypotheses of this test.

## Status and checks

[Wang and Van den Broeck, Definition 5 and Theorem 3](https://arxiv.org/pdf/2408.00876#page=4) materialize an Inception PC as a structured circuit, with a latent sum outside a square. The number of latent assignments can be exponential. [Loconte, Mengel and Vergari, Definition 5](https://arxiv.org/pdf/2408.11778v3#page=4) allow a separate compatible monotone factor in $`\mu\mathrm{SOCS}`$. A constant square suffices there. Neither operation supplies the required explicit list of polynomially many compatible squares. I found no prior resolution in the archive and primary searches, including TIMING's separate [status review](j20-timing-monotone-status.md) at `aa88222a0`. Priority is unresolved. The interval test is a deduction here. It does not rely on an unproved hypothesis about low-degree normal forms.

The remaining question is whether a small sum of compatible squares can organize the necessary high-degree corrections on inputs with many simultaneously active paths. Reopen with a constraint on such corrections derived from total circuit size, or with a polynomial construction that avoids the product of exposed dimensions in (1). A bound just on the number of active paths tested, an ordinary rank constraint or a fixed decomposition alone misses the unrestricted question.

[Python](j20-coins-monotone.py) checks 4,707 ordered tree and threshold pairs, 4,096 nonnegative contractions with holes and empty remainders, 2,106 unique path pairs, 9,676 interpolation grid points, 2,104 spectral minima, 1,872 nontrivial swap classes and the exact first failure of the sparse interpolation polynomial. [Lean](j20-coins-monotone.lean) proves the scalar recurrence and the full induction (5), with only `propext`, `Classical.choice` and `Quot.sound` reported at trust zero. The tree construction, Boolean inversion, tensor eigenspaces, matrix pairing and transfer to degree bounds are human arguments. Independent verification remains open.

```sh
python3.13 -B metrics/information-dec20b/j20-coins-monotone.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-coins-monotone.lean)
node graph/github_math.cjs metrics/information-dec20b/j20-coins-monotone.md
node --test graph/test_markdown_math.cjs
```
