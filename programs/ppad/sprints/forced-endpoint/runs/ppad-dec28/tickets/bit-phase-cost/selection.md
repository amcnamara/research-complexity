# How expensive is selecting the switch list?

Use the [product of transpositions](alternatives.md#restricted-prints-and-the-bound). Two sharp tests distinguish the number of possible lists, the information used to choose one and the number of physical phases. The first allows full nondeterminism. The second applies if a separate procedure can narrow the alternatives using a bounded number of wiring answers.

## Few physical phases on sparse changes

Let $`1\le d\le k^{1/2-\delta}`$ with fixed $`0\lt\delta\lt1/2`$. Use $d$ disjoint groups of $`u=\lfloor k/d\rfloor`$ rows and one swap in each group. Take $`Y=\overline X`$. At polynomial size, **$`\Theta(d)`$ phases suffice and are necessary** in the worst case on this family. Linear length in the printed array size is simultaneous. Both bounds use a single permutation. The lower bound survives the literal projection to actual prints, and the upper bound is for these array inputs.

For the upper bound check the data format on one side. For each group use one wiring phase scanning its names to check the transposition format and save the two moved addresses, then one data phase to test equality of the two bits. Check remaining rows fixed in a final wiring phase. This uses $`O(k\log k)`$ length and polynomial states and arcs indexed by the stage, loop indices and a constant number of addresses. A bypass to the ordinary scan handles general matchings. The shortcut makes no assumption about unverified guessed bits.

Here is a counting argument for the lower bound. A fixed library of $`s\ge2`$ predicates gives at most $`(2s)^p`$ lists of length at most $`p\ge1`$. For each list take the entire family of tuples satisfying it, without conditioning on $X$. Project onto each of its $d$ coordinates to obtain a graph of possible pairs. For a fixed graph with a spanning forest of $v$ edges the probability all its edges are internal is at most $`(k+1)2^{-v}`$ by independent fair bits and conditioning. A graph with that forest has at most $`\binom{v+1}{2}`$ edges, by combining the component sizes. Take

```math
 h=\lceil p\log_2(2s)+4\log_2 k\rceil .
```

By a union bound, with probability tending to one over balanced $X$, any such list accepting only internal tuples has at most $`h^2`$ possible pairs in **each** coordinate. Indeed any projection with more pairs and all edges internal would require $`v\ge h`$. Thus the number $M$ of different lists needed on that datum satisfies

```math
 (2s)^p\ge M\ge \left(\frac{m}{4h^2}\right)^d,
 \qquad m=\binom{u}{2}.
 \qquad (1)
```

For $`p\le d`$ the ratio is $`\Omega(k^{4\delta}/\log^2 k)`$. Taking logs proves the lower bound, and $`p\gt d`$ already suffices. In particular when $d$ is a positive constant times $`\log k`$ and $`p=O(d)`$, (1) requires $`2^{\Omega((\log k)^2)}`$ different lists for a single datum. The scan achieves this order in the exponent with its shared control states. For the much larger $`p=O(k/\log k)`$ budget, [one guessed colour per group](alternatives.md#why-alternatives-cannot-be-charged-as-copies) allows just $`2^d`$ lists.

## Selecting even a small menu costs more than naming it

Set $`d=\lfloor(\log_2 k)/16\rfloor`$ and $`T=\lfloor d/2\rfloor`$. Suppose that one procedure, given **all the data**, adaptively asks at most $a$ binary questions about the wiring. Each question is any predicate in a polynomial library fixed before the data are chosen. The tree of questions itself can vary arbitrarily with the data. On reaching a leaf it offers up to $T$ lists of at most $p$ wiring predicates each. These are intersections from a second polynomial library, and it is enough for **one** of them to accept each positive reaching the leaf. None may accept a negative reaching that leaf. The procedure may always choose an arbitrary tree for each distinct datum and pays no other costs in this test.

Even with $`p=O(k)`$, **$`a=\Omega((\log k)^2)`$** is necessary in the worst case. In particular a logarithmic number of ordinary bits naming a successful alternative need not suffice to find it with such questions. This conclusion allows arbitrary wiring functions among the questions. If the entire libraries are fixed, one may take their union and its complements so $s$ is still polynomial.

For the proof suppose $`a\le(\log_2 k)^2`$. A leaf restricts the domain by an intersection of at most $a$ question outcomes. For each such intersection run the [two-scale argument](alternatives.md#fixed-families-of-tuples) with that restriction imposed from the start. There are at most $`(2s)^{a+1}`$ possibilities. Include this factor in $W$ before defining $L$. The constructions of the batches and the probability bound are unchanged and simultaneous for all leaves of all trees. Now $`\log_2 W=O((\log k)^3)`$, so the bound on $K$ there becomes $`O(p\,4^d(\log k)^{11})`$. In [the induction](alternatives.md#induction-on-the-alternatives-and-the-coordinates) the starting family is already restricted to the leaf. Fixing a pair or adding another failure set preserves that restriction. Thus each leaf covers at most $`(C p\,4^d(\log_2 k)^{11})^{d+T-1}`$ internal tuples. A selected tree has at most $`2^a`$ leaves. It follows that

```math
 a\ \ge\ d\log_2(m/4)
   -(d+T-1)\log_2(C p\,4^d(\log_2 k)^{11}).
 \qquad (2)
```

For $`p=O(k)`$ the right side is at least $`(5/16-o(1))d\log_2 k`$. This proves the claim. Matching order is possible. In each group ask for the bits of the first moved address, using arbitrary fixed Boolean questions about the permutation. The answers and the data determine the moved colour on a positive, so just one list in the colour construction suffices. One can also ask for both moved addresses per group and use the short scan. There are only $`O(d\log k)`$ queries of either kind in the library. Each bit of a moved address can be computed by a polynomial wiring-only program, for example by a scan. The question cost in (2) counts bits, with **no charge** for computing the answer. The actual short scan above obtains the whole address during one scan per group.

The selector is an additional condition. Ordinary nondeterministic paths need no efficient selector. They can test guessed colours directly, and an internal computation need not expose each bit as a new switch. Applying (2) as a count of the number of phases would miss that distinction.
