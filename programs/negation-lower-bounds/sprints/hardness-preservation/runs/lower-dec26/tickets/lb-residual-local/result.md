# An exact fixed projected K3 subtree must change score on some loser

**RESIDUAL · candidate obstruction.** For each fixed $`B=2^\ell`$, at **every sufficiently large length**, no full K3 subtree with $B$ bottoms computes the seed of a single source word exactly while its score is constant on all losing words. All $`2B-1`$ physical words, including the fresh words, may use arbitrary coordinate projections, repetitions and constants. The choices may be made anew and jointly at each length.

This rules out the projection hypothesis of [the earlier sufficient condition (15)](https://github.com/amcnamara/research-complexity/blob/32c46314a1a243d4820e21451c49dafd7e1e00d9/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-mixed/local.md#what-a-successful-local-construction-would-buy). The earlier [upper and lower estimate argument](https://github.com/amcnamara/research-complexity/blob/32c46314a1a243d4820e21451c49dafd7e1e00d9/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-mixed/local.md#a-mixture-of-upper-and-lower-estimates-of-one-seed) left incomparable high leaves open. Here **one minimal winner and one maximal loser** work against all the high leaves simultaneously. No decomposition into conjunctions or classification by comparison with the seed is needed. The general question of recovering many sources by a single query remains open.

## The claim and its witnesses

Use the [same K3 family](https://github.com/amcnamara/research-complexity/blob/32c46314a1a243d4820e21451c49dafd7e1e00d9/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-mixed/result.md#fixed-family-and-cost) at $`\varepsilon=1`$. Logs are binary. The prime $m$ is the least one at least $`(\log n)^2(\log\log n)^3`$. A source word is a subset of $`\mathbb F_m`$. The seed $h$ accepts if the word contains a polynomial image of $`\{1,\ldots,k\}`$ with at least $`s=\lceil k/2\rceil`$ distinct points, using degree below $c$. Keep the specified $`k=\Theta(\sqrt m)`$ and $`c=\Theta(k/\log m)=\omega(\log n)`$. On a supplied word $y$ the leaf gives answer $`h(y)`$ and score $`[|y|\ge s]`$. The internal rule takes majority of the two children and a fresh leaf, with score $`\max(0,s_1+s_2+s_3-1)`$.

Let $`T,S`$ be the subtree answer and score, and $`d=S(0)`$. Call a leaf high if its score at zero is one. Write $`F_j`$ for the answers of all such leaves. Assume $`S(x)=d`$ whenever $`h(x)=0`$. The [simultaneous test](line.md) yields an inclusion-minimal winner $`P_*`$ and inclusion-maximal loser $`N_*`$ such that

```math
S(P_*)=S(N_*)=d,\qquad
F_j(P_*)\le F_j(N_*)\quad\text{for every high leaf }j. \qquad (14)
```

With root score at base, the answer is unchanged by setting all low answers to zero. Monotonicity of the remaining majorities gives $`T(P_*)\le T(N_*)`$, contradicting exactness. This includes $`B=1`$.

### How to obtain the same pair for all the alternatives

1. [Bound overlap](overlap.md). For two independent uniform polynomial images the probability of at least $`\delta k`$ common points, for fixed $`\delta\gt0`$, is at most $`m^{-3c/5+o(c)}`$. A large matching of preimages either has many ways to choose independent equations or forces a fractional linear relation between the polynomials. The exponent strictly beyond $`c/2`$ pays for the next union bound.
2. [Extract private positions](rows.md). In a union of any fixed number of random images, with high probability every qualifying support lies within fewer than $c$ exceptions of a unique row. Minimize **one** subset of the union retaining a witness per row. Each row now has at least $`k/3`$ private positions required by every witness of that row. On a restriction the seed is exactly an OR of the resulting disjoint conjunctions.
3. [Meet the omitted coordinates](hits.md). Each high projection spends at least $s$ slots on ones, so its answer ignores at least $s$ source positions. The affine hitting estimate holds uniformly for every large subset of a sampled row. Consequently a single relabelling can make sufficiently many private sets hit every omission set, even though the private sets were chosen jointly.
4. [Use one line](line.md#a-line-of-losing-words). For every retained row delete one private position, chosen by a letter naming a leaf that ignores it. All these words lose. Color by the entire vector of high answers. On a monochromatic combinatorial line, filling its variable rows makes a winner with the same vector as each losing endpoint. For each leaf compare with its own endpoint and then use monochromaticity. This equality even holds for arbitrary Boolean observers with the specified omissions.
5. [Control the low scores](line.md#applying-it-to-an-arbitrary-fixed-projected-subtree). Thresholds with small total normalized weight fail on the sparse union except with vanishing probability. One product mask that loses raises all remaining thresholds together. Thus the winning word from the line has base score. Minimize that winner and extend any losing endpoint to a maximal loser, giving (14).

The sampled objects only prove existence. There is no randomness or error in the circuit model. The [finite controls and replay](checks.md) include an actual incomparable pair whose conjunction always implies the seed and a counterexample to using disjoint planted rows alone. Lean checks the deterministic extraction, line and score implications. The estimates for finding the restriction remain hand proofs. Independent verification and priority are open.

## Positive circuitry around the local answers

A [separate extension](controls.md) allows any fixed number of arbitrary Boolean observers, each ignoring at least $`\alpha k`$ positions for some fixed $`\alpha\gt0`$, together with any fixed number of positive outputs on the full word of joint size at most $`2^{\epsilon c}`$ for sufficiently small fixed $`\epsilon\gt0`$. One winner and one loser agree on **all** of them. The output rule on these bits can be arbitrary. A polynomial positive decoder that sees the raw word and the observers is covered by taking the positive cofactor for each fixed observer vector.

For example, allow polynomial positive preprocessing of all the physical leaf inputs, with arbitrary sharing. If every high answer still has such an omission set, exactness and constant losing score would imply

```math
h(x)=T_0(x)\lor [S(x)\gt d],
```

where $`T_0`$ is the majority expression on the high answers with low answers zero. This follows from (11) and the losing-score requirement. The final threshold is a polynomial positive output by unary addition. The extended test contradicts the displayed identity. This argument charges each actual shared binary gate once. Forming a constant number of cofactors for the proof has constant factor overhead.

## Consequence for the two proposals

Use [the fixed prefix and target face](https://github.com/amcnamara/research-complexity/blob/27a0ed9d174b4f045d634b5c5621c76ae491f3fa/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-threshold/prefix.md#one-response-and-the-precise-budget). Put

```math
w=\lfloor\sqrt{n/8}\rfloor,\quad Q=\binom w2,\quad
j=\lfloor\log(Q/m)\rfloor,\quad D=2^{j-1},\quad U=\lceil\sqrt D\rceil .
```

The target keeps $`r\le2D`$ bottom words free, pins the other bottoms to zero and the fresh leaves to identity images, and fixes the graph to a single $`\lceil w/2\rceil`$-clique with all other edges absent. It asks for the OR of those seeds. This fixes $`(4D-2-r)m`$ tree bits, $Q$ graph bits and the $`n-(4D-2)m-Q`$ ignored bits, the latter to zero. A query can change every pin.

The conditional construction in (15) would combine $`\lfloor D/(4B)\rfloor`$ local copies, $`D/2-1`$ raw words and [the graph projection](https://github.com/amcnamara/research-complexity/blob/27a0ed9d174b4f045d634b5c5621c76ae491f3fa/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-threshold/attain.md) for $g$ more words with $`gm=(1/4-o(1))Q`$. Since $`2Dm\le Q\lt4Dm`$, it would recover at least $`D+D/(4B)-o(D)`$ words. For clarity, let $`S_{\rm sum}`$ denote the sum of both physical root scores and $Z$ the supplied graph. The inputs of the two NOT gates are

```math
\begin{aligned}
W&=QS_{\rm sum}+U|Z|,\qquad P_0=Q(D/2+U),\\[0pt]
a(u)&=[W\ge2P_0],\\[0pt]
b(u,z)&=[W\ge3P_0]\lor (z\land[W\ge P_0]).
\end{aligned}
```

To see the bounds, write $`t=\lfloor D/(4B)\rfloor`$ and $`d_*=\max(td,2U)`$. Put the copies and raw words into the first tree. Add $`d_*-td`$ fixed losing bottoms of score one and zero the other unused bottoms. This fits since $`Bt\le D/4`$ and $`U=o(D)`$. Use identity images at every fresh word outside the copies. An identity image passes and cancels the score subtraction, so the first tree has score at least $`d_*`$ everywhere and at most $`d_*+D/2-1`$ on total rejection. Make the second tree pass at score $`D+2U-d_*`$ by using that many identity bottoms and zero elsewhere. This is feasible since $`d\le B`$ and $`2U\le d_*\le D/4`$ eventually. The overall majority computes the desired OR. With $`0\le |Z|\le Q`$ these placements give $`W\ge2P_0`$ everywhere and $`W\le3P_0-Q`$ on total rejection.

Supplying $`(z,z')=(0,1)`$ consistently gives $`a=1`$ and $`b(u,0)=[W\ge3P_0]`$. Both proposals are legal below $`3P_0`$. At or above that bound the second is illegal and the [wrapper](https://github.com/amcnamara/research-complexity/blob/4475defccf1b6128917550d171ef41bea599ae3b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-dags/result.md#family-pins-and-cost) returns one, which would be correct there. An everywhere constant local score would ensure legality throughout. The obstruction precedes this step. It excludes the required local copies even if overflow on winners is permitted.

There is one physical continuation. Starting with $`B_0`$ binary gates and $`q\ge2`$ NOT gates, the wrapper uses at most $`B_0+8`$ binary gates plus the joint outside work and at most $`q-2`$ NOT gates, including input negations. Allow any fixed polynomial in $n$ for the joint positive preparation, exposed prefix work, proposals and decoding, free wires and constants, unrestricted depth, fan-out, sharing and redesign. The local contradiction is independent of this outside allowance. It imposes no form on a general encoder or continuation.

## Boundary and next decision

No improved negation budget or general crossing bound follows. A growing subtree need not admit a fixed line length. Mixing different sources need not yield any exact single-source subtree. Even on one source, positive preprocessing can use the remaining $`m-s`$ slots of a high word to read all $m$ positions. The slot count then gives no large omission set for its answer. The next distinct test is whether high answers depending on every bit can realize a fixed exact subtree with constant losing score, or whether the positive preprocessing cost itself forces a common failure. No conclusion about those answers is assumed here.
