# One outside bit at an exact MCSP cut

**Candidate for locality.** At the exact $`s=n^2`$ decision threshold, suppose every contribution from a packed block passes through a local message that can also read **one arbitrary bit of its complement**. Under the physical interface below, sublinear total message width forces $`(3-o(1))N`$ ordinary gates. The bound counts shared gates once, even if some selectors are gates inside other blocks. It also holds in the full binary outer basis. The first step is stronger than joint injectivity. Each live pattern must be individually identifiable for **at least one** selector value. The successful value may depend on the pattern.

## Interface

Let $`N=2^n`$ and let $Y$ be the complete tables representable by at most $`n^2`$ charged De Morgan gates. Charge constants, NOT, binary AND and binary OR. Input references, output designations and fan-out are free. Put $`H=\log_2|Y|=O(n^2\log n)`$ by counting descriptions. The outer circuit decides $`1_Y`$ exactly on all tables. It may share gates freely.

Fix $h$ address coordinates. Partition the table into subcubes of length $`B=2^m`$, $`m=n-h`$, by their common prefix on these coordinates. A block qualifies if its prefix $p$ satisfies $`\binom{h}{|p|}\gt H`$, with $`|p|`$ the Hamming weight. For each qualifying block $i$ write $x$ for its data and $y$ for the rest of the table. Require the following.

1. A list of $`D_i`$ physical signals gives $`M_i(x,z_i(y))`$. In the backward cone of this list, stop at the designated selector wire $`z_i`$ if present. The remaining raw sources must belong to block $i$. A free external port may serve as the selector. If the circuit supplies it, its value on full inputs must depend only on the complement. Two blocks may name the same wire.
2. For every fixed $y$, equal actual messages imply equal decisions. In particular all bypasses needed for this implication must be in the list. This holds if the decision factors through the message and $y$. It imposes no efficiency requirement on the factorization.

We do not assume the stopped cones disjoint or that the gate inputs are statistically independent. The physical restriction in item 1 matters. An identity between functions alone need not expose the proposed local computations in the circuit.

## From repeated patterns to a choice of singleton fibers

Call $a$ live if it occurs in $Y$ on this block. Then

```math
\forall a\ \mathrm{live}\quad \exists z\in\{0,1\}\quad
\{a': M_i(a',z)=M_i(a,z)\}=\{a\}.
\qquad (1)
```

Use the repetition in the [supervisor's prefix argument](../../reports/2026-12-27-035444-prefix.md), revision `a9cd91032731962ef6b95e59ead42905e0f9f3d1`. Fixing the prefix inputs of a witness for $a$ and propagating constants produces an accepted table repeating $a$ at every prefix. A constant result needs at most one paid gate. Permutations of the $h$ coordinates carry the decision to itself. Hence for each equal-weight copy we may use the original implication in item 2 after the inverse permutation, regardless of the actual physical summaries used elsewhere.

Suppose both fibers in (1) contain alternatives $`a'_0,a'_1`$ different from $a$. For any subset of equal-weight copies, process its members in a fixed order. At a chosen copy the pattern is still $a$. In the permuted coordinates read the selector on the **current** complement and install the corresponding alternative. The selector is unchanged by that replacement and the decision is preserved. Other replacements may change the selector later. This does not undo membership. The final table records the chosen subset exactly by the positions at which the pattern differs from $a$. This gives more than $`2^H`$ accepted tables, a contradiction.

In fact an attainable setting suffices, by the same proof with alternatives only for attainable settings. For any set $A$ of live patterns, restriction of (1) gives

```math
|A|\le \sum_{z=0}^1 |M_i(A,z)|.
\qquad (2)
```

Choose a successful setting for each pattern. The pair consisting of that setting and its message identifies the pattern. Merely knowing that the **pair of messages** is injective would give a product of image sizes instead of the sum. A selector returning one of two data bits illustrates the difference on the two-bit cube.

## A common face for every choice of constants

Use Yifan Zhang, [Sparse Injection and the 2N-to-3N Phase Transition in Boolean Circuit Complexity, v1, Theorem 4.6, p. 12](https://zenodo.org/api/records/25438060/files/paper_cc_journal_zenodo.pdf/content#page=12), [deposit](https://zenodo.org/records/25438060), 20 December 2026, external preprint. The source PDF has SHA-256 `16a6d92edea237a47eb31c4714e008c741de3417b4556b814847c7fe3c560f24`. Section 3 allows arbitrary binary gates, shared wires, free constants and output designations. Ordinary De Morgan gates embed at unit cost or less.

For a fixed topology on $`B=2^m`$ inputs, $D$ outputs and $S$ gates, let $`0\lt \delta\le1`$, $`0\le t\le B`$ an integer, and suppose

```math
S\le(3-\delta)B,\qquad
\delta B\ge100(D+t+1),\qquad
l=\lceil64m/\delta\rceil,\qquad
K=\lfloor t/(12l)\rfloor .
```

Take $`m\ge1`$. There is a set of $t$ inputs such that every fixing of the other data leaves at most $`2^{t-K}`$ outputs on the face. We need this **uniformly under changing constant pins**. This quantifier follows from the proof, beyond the statement for a fixed circuit. Prune only gates with no output path. Keep the wires and do no simplification using values. The unused and private input sets, contraction, auxiliary graph, extracted edges and padding to $t$ coordinates in Section 4.4 all depend only on the topology. The output count in each case follows from a cut of the selected inputs. Constants can be kept as separate fixed pins, with the same incidences at every setting, as they are excluded from the private-input count. Neither the cut nor the coordinates change when these values change. No graph argument about arbitrary high fan-in is being used.

For an isolated circuit with just its selector, there is also a reduction to the theorem **as stated**. Fix one data bit to zero and use its input position for the selector, retaining $B$ sources. The face has at least $`t-1`$ data coordinates. With all other data zero its data subface works at both selector values, whether the selector lies on the face or off it. If all data of weight at most $t$ are live, (2) gives $`2^{t-1}\le 2^{1+t-K}`$, so $`K\le2`$.

## Count shared gates and boundary bits once

In the original graph let $Z$ be the set of all designated selector vertices of qualifying blocks, including selectors which are themselves raw inputs. For each stopped cone $i$ mark all vertices reachable in it from raw data of block $i$ without touching $Z$, even at the starting vertex. Charge only the marked gates, $`S_i`$ in number. Also record the **first** vertices in $Z$ reached from those raw data within the cone, with no previous vertex in $Z$, excluding the block's own selector. Allow a path of length zero. Call this set $`F_i`$ and put $`k_i=|F_i|`$.

* A marked vertex in cone $i$ cannot lie in another stopped cone $j$. Follow the witnessing path backward there. No vertex on it is a selector, so the path would reach foreign raw data in cone $j$.
* A vertex in $`F_i\cap F_j`$ would be neither block's own selector. The same backward argument applies to the path from block $i$ to this vertex, since only its endpoint is in $Z$. Thus the sets $`F_i`$ are pairwise disjoint. A first vertex for one block may be the designated stop of many other blocks.

Consequently, for $L$ qualifying blocks and total circuit size $S$,

```math
\sum_i S_i\le S,\qquad \sum_i k_i\le |Z|\le L .
\qquad (3)
```

Fix the local selector and the $`k_i`$ recorded values as parameters. Every unmarked signal needed by the marked gates or outputs now has a fixed value. Indeed any raw-data path to such a signal must have met a first recorded vertex or the local stop. Equivalently, propagate constants in topological order only to identify the parameter values, keeping every marked gate in place. The resulting marked graph has a fixed topology on $B$ data inputs with arbitrary parameter-dependent constant pins, and at most $`D_i`$ outputs. The recorded values may depend on the very data we vary. Taking the union over all choices only enlarges the output range.

Apply the common-face bound to these $`S_i`$ gates with $`D=D_i`$. Fix the remaining data to zero so the entire face is live whenever the ball of radius $t$ consists of live patterns. At each local selector value its image has size at most $`2^{k_i+t-K}`$. By (2),

```math
2^t\le2^{1+k_i+t-K},\qquad K\le 1+k_i.
```

For $`0\lt t\le B`$ this yields the convenient finite inequality

```math
S_i\ge 3B-300(D_i+t+1)-2340(k_i+2)\,\frac{Bm}{t}.
\qquad (4)
```

Indeed if $`S_i\lt 3B`$ set $`\delta=\min(1,3-S_i/B)`$, so $`3B-S_i\le3\delta B`$. If the width condition fails use the first correction. Otherwise $`l\le65m/\delta`$ and $`t/(12l)\lt k_i+2`$ give the second correction. Summing (4) uses (3), with no gate charge for any decoder and no additional charge for another setting or tree level.

## Packed blocks and a raw selector control

For $`s=n^2`$, choose $`w=\Theta(s\log s)`$ large enough for the projection label and a failure code. Use $`d=2^{\lfloor\log_2 s\rfloor}`$ and $B$ the largest power of two at most $dw$, as in [MERGE's comparison](../mag-merge/decision.md#smaller-oracle-interface) at `17cd902514466798689f3623a3d6b2ea475cf952`. Here $`m=\Theta(\log n)`$, $`B=\Theta(n^4\log n)`$. Put $`t=\lfloor n^2/(2(m+1))\rfloor`$. Any suffix pattern of weight at most $t$ has a witness ignoring the prefix. Share at most $m$ negations, conjoin the literals for each marked suffix, and OR the results, at cost at most $`m+tm`$ for positive weight or one for zero. Hence the required ball is live. The number of nonqualifying blocks is at most $`(h+1)H`$, leaving only polynomially many uncovered rows. By (3) and (4),

```math
S\ge 3N-300\sum_i D_i-O\!\left(N\frac{\log^2 n}{n^2}\right).
\qquad (5)
```

Thus total width $`o(N)`$ suffices. With width $`O(w)`$ per block the width term is itself $`O(N/n^2)`$. Free raw bypasses for nonqualifying blocks do not affect the lower bound. Neither an ordinary decision circuit nor an arbitrary change of representation has been shown to require this interface.

If the selector is one outside **raw** bit, there is a stronger conclusion on all but polynomially many blocks. The outside address differs in some prefix coordinate. Keep that coordinate fixed and permute only the other $`h-1`$. At least $`\binom{h}{|p|}/h`$ copies remain. Require $`\binom{h}{|p|}\gt hH`$, discarding at most $`(h+1)hH`$ exceptional prefixes. Repeat a sparse pattern on that half and put the desired selector value on the opposite half. This needs only a constant number of extra gates using the reserved coordinate and the slack above. The raw bit stays fixed under every replacement since it lies in the opposite half. The subset argument now proves singleton fibers at **each** setting on the sparse ball. For an arbitrary complement bit the selector can change after a replacement on another copy, so the argument for (1) chooses afresh. For example a selector can indicate that an exterior subcube has a pattern with no extension to $Y$ and allow a constant message on that setting. Such exterior patterns exist by counting. The other setting may send the usual local projection code.

## Matched local oracles

For an explicit recoding let $`c_i(x)`$ be the $w$-bit projection label or failure word. Transmit the selector itself and $`c_i(x)\oplus z_i^w`$, complementing the entire word when selected. Here $`z_i^w`$ denotes repetition. The next merge incorporates unmasking in its Boolean functions. A raw complementary bit can be forwarded for free. For a computed example, use the AND of two raw bits outside the block, at most one gate per block. This realizes the same exact decision with the stated one-port interface, without an unpriced assumption about computing an arbitrary selector.

At most $`Nw/B`$ one-bit queries make the bottom payloads on $`B+1`$ data and selector pins each. Join at most $d$ child words at a time and ask just the validity bit at the root. The total number of nodes is at most $`2N/B`$ and a header of $`O(n+\log w)`$ fixed pins specifies the length, position, type and bit to a single oracle language. Thus the whole tree has $`O(N/s)`$ queries, arity $`O(s^2\log s)`$, at most $`1+\lceil\log_d(N/B)\rceil`$ queries on a path and $`O(Ns\log s)`$ wires including repeated pins. The two header constants are charged. This is the [bit-query convention](../mag-oracle/comparison.md) of the previous comparison, at MERGE's block width.

The singleton argument survives oracle substitution. Zhang's face bound uses binary gates, specifically the incoming-edge inequality in Section 4.1 before Lemma 4.2. An oracle with $r$ pins contributes $r$ incoming wires instead of the allowance of two. Paying one per answer invalidates that step. The stated wire budget gives no wire separation. The earlier [joint degree bound](../mag-oracle/degree.md) remains valid but is capped at $`N-1`$.
