# Testing the order of averaging on native graphs

Use [the direct and padded tests](bands.md) at `adcb5e0057fff8f87d0878cd1b656c0720a2e656` and [the common path test](paths.md) at `ed38046df558dd8ee7d903bb3f7791d86bddbd8e`. Put $`k=\lceil V/2\rceil`$. The following laws require **zero** NOTs. They respect all the size and prefix charges.

## The exterior does not hide the data

On the padded domain the tests for degree at least $`c`$ and at least $`c+V`$ mark respectively all $`c+V`$ nonspares and the $`c`$ joined clique vertices. A data vertex has degree from $`c`$ to $`c+V-1`$, a spare at most $`c-1`$, and each joined vertex has a permanent spare edge. For a marked set of known size $`z`$, count at least $`z`$ marks elsewhere to test that a vertex is unmarked. Thus the data membership wires $`M_x`$ are positive.

In the public ordering of vertices, select data slot $`i`$ by

```math
M_x\wedge\left[\sum_{y\lt x}M_y\ge i-1\right]
    \wedge\left[\sum_{y\gt x}M_y\ge V-i\right].
```

Recover each ordered data edge by an OR over pairs of selected endpoints AND their edge wire. Binary prefix counts and these ORs are polynomial. This works on **every** filling and exterior permutation, with no oracle for membership. Given any exterior setting the order of recovered data labels is still uniform because of the independent inner permutation. In the direct version use the supplied data wires. No assertion about decoding off the padded domain is needed.

## High uniform accuracy with zero usable gap

On the data graph count five-cliques and accept at count $`\binom k5`$ or above. The count uses one ten-edge AND per five-set and a positive count threshold, all of polynomial binary size. Every yes graph passes. At every $`r\in I_Q`$, an independent-edge graph at density $`p=r/Q`$ has expected count

```math
p^{10}\binom V5\le(2/3)^{10}\binom V5
       \le \binom k5-\Omega(V^5)
```

since $`(2/3)^{10}\lt 2^{-5}`$. A single edge changes the count by at most $`\binom{V-2}3`$. By [bounded differences, Theorem 2](https://maxim.ece.illinois.edu/teaching/spring11/notes/concentration.pdf#page=5) the upper tail at the acceptance threshold is $`\exp(-\Omega(V^2))`$, using squared difference sum $`O(V^8)`$. Conditioning on exactly $`r`$ edges costs at most $`Q+1`$ since $`r`$ is a mode. Conditioning further on no costs a factor tending to one since all yes graphs pass. The fraction among no **orbits** increases by at most $`V!`$ relative to the labelled fraction. Hence even the class-balanced mean gap with uniform sampling inside each class is

```math
1-\exp(-\Omega(Q)) \qquad (14)
```

or better for either convention, on every pair of weights and every exterior setting.

A specific exceptional orbit at every middle weight starts with a clique on $`k+1`$ vertices missing two disjoint edges. Its clique number is $`k-1`$. It contains at least $`\binom{k+1}5-2\binom{k-1}3\gt \binom k5`$ five-cliques eventually. Keep the remaining vertices independent and add up to $`k-2`$ edges from each to the core. The available interval runs from $`Q/4+O(V)`$ through $`3Q/4+O(V)`$. These no graphs pass under **every** relabelling.

In fact every possible source graph $`Z`$ in (11) passes after the inner join, even with no optional edges. With $`f=k-\lceil b/2\rceil`$ the count is at least

```math
\binom f5+b\binom f4\gt \binom k5 .
```

Indeed $`\binom k5-\binom f5\le\lceil b/2\rceil\binom{k-1}4`$ and the ratio $`\binom f4/\binom{k-1}4`$ is above $`3/4`$ eventually for small fixed $`\delta`$. Thus $`H=0`$ despite (14). This also gives large exceptional populations from the safe no images in (7). Symmetrising vertices and averaging neutral exterior fillings do nothing to repair the error.

## An upper limit on how much dispersion one may demand

Use the stronger [SYNTH control (13)](../sim-synth-exceptions/control.md) at `e7cc664c152609d341016cf34676791d04f94b6a` as a separate input. For every fixed $`D\gt1`$, set

```math
K'_r=\left\lfloor Y_r 2^{-D V\log_2 V}\right\rfloor . \qquad (15)
```

There are enough orbits in both classes by $`V!\le V^V`$, (7) and the labelled no count in (14). SYNTH gives a single positive circuit of polynomial degree depending on $`D`$ accepting every yes graph and at most $`Y_r 2^{-(D+2)V\log_2 V}`$ no graphs per layer. Use the exterior decoder above. Under the hidden data permutation the total score of the no **orbits**, summed once per orbit, is bounded by this labelled error count. Thus even an adversarial distribution with each atom at most $`1/K'_r`$ gives false acceptance at most $`2^{1-2V\log_2 V}`$. This applies to separate capped minima and uniform sets, at all $`r,w,\xi`$. The labelled version follows by the same sum bound for the uniform permutation or by using a fixed ordering.

Hence (4) with the weaker requirement (15) has value tending to one unconditionally. Applying the **quantitative** implication (6) at any fixed $`\alpha\gt0`$ would give polynomial positive size on the whole smaller cube since $`n=o(b^2/R)`$. This contradicts the [classical clique ceiling (18)](../sim-limit-scale/hierarchy.md) at `e144317be16f97b62b3199f1a70748111f348c87`. The same contradiction applies to (14) without invoking SYNTH. This refutes those substitutions in (6). It leaves open what a different argument could prove about arbitrarily slowly growing widths.

## What is gained by retaining the source distribution

For **any** law under test, OR its output with the positive test that a recovered data vertex is universal. Keep the original sample, information and placements. This change costs polynomially many binary gates and no new guards. It forces $`H_{\rm path}=0`$ for every cap (5) while changing $`H`$ by at most $`2^{-\Omega(V)}`$.

For the first assertion, force one vertex universal at the outset and take a uniform ordering on all remaining pairs. Read its prefixes at the middle weights after subtracting the forced degree. Condition on the graph at the top being no. This event has probability $`1-2^{-\Omega(Q)}`$ or more by a union bound over all clique candidates since the remaining density is bounded away from one. The orbit masses at weight $`r`$ are at most

```math
\frac{2V!}{\binom{Q-V+1}{r-V+1}}
   \le 2^{-Q H_2(r/Q)+O(V\log V)} .
```

These meet (5) since $`H_2(p)\gt I(p)`$ with a uniform gap on the middle interval by strict concavity, using $`p=1/4+(3/4)(4p-1)/3`$. Every path from this no population is accepted everywhere by the modified law. Use any admissible yes population. This proves the zero upper bound.

For the second assertion, in (11) a universal vertex needs $`\Omega(V)`$ specified optional edges even at the top. Their inclusion probability is exponentially small by (7), also conditional on safety. Union over all vertices. Both row means can change by only this amount uniformly in $`Z,r,w,\xi`$, so the same holds within a constant factor for their positive differences and the minimum. In particular **if** a source score at a useful rate exists, this modification preserves its rate while killing all path and separate-layer guarantees for the modified law. This argument does not assume such a supply.

## The finite-game loss in actual graph rows

The loss in [the pure-set test (3)](flat.md#the-loss-can-be-necessary) at `a013cfdf4e23417c24e6a0e37928b22de515ecbc` occurs on a native **subtable** with positive polynomial draws. Take $`V=2l`$ with $`l`$ even and $`1\le K\le l/4`$. Work at $`r=Q/2=l^2-l/2`$.

* Use $`2K`$ yes rows. On the first $`l`$ vertices put a clique. For tag $`a=1,\ldots,2K`$ join exactly $`a`$ clique vertices to all the last $`l`$ vertices, and put $`l^2/2-al`$ edges inside the latter set. These counts fit. Exactly $`a`$ vertices are universal.
* For $`K`$ no rows take the complete bipartite graph with parts of size $`l`$ and delete $`l/2`$ edges in $`l/2`$ distinct columns and exactly $`a`$ distinct rows, $`1\le a\le K`$. Exactly $`l/2+a`$ vertices have degree below $`l`$. Thus all required orbits are distinct.

Reveal a draw consisting of a uniform $`K`$-subset of the $`2K`$ tags. Accept a positive tag exactly when selected. At zero universal vertices return the edge on the first two recovered data vertices. This has conditional mean $`1/2`$ under the independent data permutation for every no row in this table. The rule is positive on the layer. Each data bit has its complement available there by counting at least $`r`$ other ones. Use both polarities through binary count tables by De Morgan's rules. Thus (3) holds after averaging labels on this subtable in both versions. There is no assertion that all unlisted orbits preserve the pure-set minimum.

## Checks

[Decoder.lean](Decoder.lean) checks exclusion at a known count, exact slot identification by two cuts, the degree partition and the bounded charge on a bad set. All four declarations passed with propext, Classical.choice and Quot.sound under [the pinned settings](flat.md#verification). [control.py](control.py) checks 48 decoder placements including the stated expansion factor, 19,965 five-clique count and capacity comparisons and 527 universal tag counts. The probability estimates, SYNTH input, asymptotics and circuit implications remain hand arguments.
