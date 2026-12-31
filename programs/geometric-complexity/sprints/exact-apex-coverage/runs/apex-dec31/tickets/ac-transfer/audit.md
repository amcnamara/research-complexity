# The output summand forces exact apex coverage

This is the TRANSFER author's audit of [part A and the coordinate assertion in part B](../../../../TRANSFER.md), with the [sprint controls](../../../../SPRINT.md). The source revision throughout is `bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699`. Both geometric statements hold under their stated hypotheses. The compiler is a separate conditional input. No independent verdict or priority claim is made here.

## One fixed face suffices

Use the singles and unordered distinct products $`p(x)`$ on $k\ge 2$ bits. Write $`e=(1,0)`$, $`c_x=(0,p(x))`$, $`C=\mathrm{conv}\{c_x\}`$ and $`K=\mathrm{conv}(C\cup\{e\})`$. In both models the inputs are the price coordinates and zero. All additions and maxima are binary, with arbitrary reuse. Count physical gates once.

Suppose the designated output of a graph counted by $`S(k+1)`$ has polytope $`D+2T`$, where $D$ is the correlation hull on the payload and one extra bit $z$, and $T$ is a nonempty lattice polytope. This is the given implication from parity on **all signed integer prices**. Only the existence of a nonempty polytopal summand alongside $D$ is used below.

Write $`F_u`$ for the face exposed by maximizing at $u$. Put $-1$ on each cross product $`zx_i`$ and zero elsewhere to define one fixed $u$. Write $\pi$ for coordinate projection deleting those cross products and placing the $z$ coordinate first. Then

```math
 \pi F_u(D)=K,\qquad \pi F_u(D+2T)=K+2\pi F_u(T).
```

Indeed, the exposing score on a word is $`-z\sum_i x_i`$. Its zero set consists of the entire base and the single extra apex. Faces of Minkowski sums add since the separate support bounds must both be attained. The extra face need not be a point.

For each original wire with polytope $W$ take $`\pi F_u(W)`$. Inputs become coordinate points or zero. Addition uses the two restricted inputs. A maximum with unequal child supports at $u$ becomes a reference to the larger child after restriction. At equality take the hull of the two restricted faces. This follows by testing equality in the support bound on a convex combination. Thus each original gate contributes at most one gate shared by all its users. The fixed price $u$ is used to justify a face, never as a new graph input.

On **every** open apex wall $`a=p(x)^\top y\gt p(v)^\top y`$ for all $`v\ne x`$, the face of $K$ at $`(a,y)`$ is $`[c_x,e]`$. Its endpoints differ in first coordinate. The projected output face contains a translate of this segment even if projection collapsed other faces or introduced ties. At this price, the first nonpoint maximizing face in topological order cannot be an input, a sum of points or a strict maximum of point faces. It is a tied physical maximum with two distinct points. At a price generic for the **restricted graph**, its direction is parallel to $`e-c_x`$ by the within-wire condition. The argument needs no genericity upstairs and no uniform positive margin. Forget the designated output. This proves $`L(k)\le S(k+1)`$.

## Heights on one line

Fix **any** real $y$. For wire $W$ let $`\ell_W,u_W`$ be the minimum and maximum first coordinates of its vertices. They are nonnegative integers because the input points are, and both polytope operations preserve that property. On the height line the wire is an upper envelope of affine functions with those integer first coordinates as slopes. At a genuine slope change the slope increases by at least one. Equal slopes cannot give a change. At either end of the line the extremal slope prevails. Thus the sum of jumps is exactly $`u_W-\ell_W`$.

An addition cannot be the first wire changing slope at any given height. Let $M$ include **all** physical maxima, including discarded ones. If $`u_W\le H`$ throughout a graph of size $s$, then

```math
 \#\{\text{distinct change heights on all wires}\}
 \le \sum_{W\in M}(u_W-\ell_W)
 \le |M|H\le sH .
```

This includes the regular rational lines of the question. Overlapping breaks are counted at most once on the left. The bound needs no coverage hypothesis, output, generator or prescription for what happens at a break.

## Compiler boundary

The [published premise](../../../../../parity-of-optimization/TRANSFER.md) cites V3, Kolman, Koreček and Tiwary, [v1, 13 December 2026, p. 3 and Theorem 1.1, Corollary 1.5, items 1 and 4](https://arxiv.org/pdf/2612.21167v1#page=4), an external preprint. For a nonempty integral family of polynomial dimension it assumes a deterministic exact value procedure for signed integer objectives, polynomial in $n$ and the full binary objective length. The uniform construction uses that procedure and a polynomial time bound. The stated conclusion supplies a single polynomial-size binary signed circuit per $n$, constructible in time polynomial in $n$, exact on all real objectives. The indexed hulls have dimension at most $`n(n+1)/2`$ and binary vertices, so the integral clause applies without a separate coordinate encoding hypothesis. The price-independent graph and bit-length quantifier matter.

The separate published conversion to unsigned parity has a budget of at most $`4t+1`$ gates for $t$ signed gates, sharing each pair once. Its parity premise needs integral wire values at integral prices after any fixed biases are removed. Neither V3 nor that conversion supplies a polynomial bound on the heights of arbitrary intermediate slopes. No compilation theorem, complexity-class hypothesis or algorithmic conclusion enters either geometric proof above.

## First missing implication

For every constant $`b\gt 0`$ and every threshold $N$, the size target requires some $`k\ge N`$ with $`L(k)\gt k^b`$. The comparison would pass such a bound on to $S$ up to the index shift. Even a lower bound on $S$ gives no such estimate on $L$ by this argument.

* **Exact subtraction.** Let $P$ sum the polytopes at all physical maxima once. The sprint's identity $`P+C=Q+K`$ with $`Q=P\cap(P+C-e)`$ leaves the cost of $Q$ open. It does not supply a designated output with a correlation summand. Replacing exact contact by arbitrarily fine prescribed accuracy can miss the generic walls of weight at least two. In particular the proof uses equality even as the separation from other words tends to zero.
* **Last maximum.** The first nonpoint gate at a price need not be different at a second price. Shared suppliers can feed the same final comparison and several maxima may witness one wall. Neither the face argument nor the union bound sums a cost per word or per witness.
* **Irrelevant breaks.** Part B's padding has $`2^j-1`$ interior changes in a difference of two wires at linear cost in $j$. Each change requires a bend of at least one component. Thus the sum of the two component widths is at least $`2^j-1`$ on the stated line. Appending this work cannot remove coverage, since it only shrinks the set of generic prices and keeps all old witnesses. This gives no lower bound on a minimum graph. A polynomial gate count alone bounds individual slope coordinates by $`2^s`$ by doubling, leaving room for this example.

The unproved step is an obstruction applying to **every** shared output-free graph of size at most $`k^b`$ at such a length, even when intermediate widths are unrestricted. The two scoped statements decide neither that obstruction nor a converse to the comparison.

## Attribution

The argument uses the published sprint deductions above. Face restriction by retaining the extreme terms of each wire is classical. See Grochow, Mulmuley and Qiao, [Theorem 16, full version, §7.2](https://arxiv.org/pdf/1605.02815v1#page=27) for monotone arithmetic circuits, whose Newton polytopes follow the same two operations. The scalar count is the univariate tropical root multiplicity rule in Noferini, Sharify and Tisseur, [§2.1](https://eprints.maths.manchester.ac.uk/2126/1/#page=4), [journal edition](https://doi.org/10.1137/14096637X). The proofs above are direct. These antecedents do not by themselves settle priority for the particular apex comparison.
