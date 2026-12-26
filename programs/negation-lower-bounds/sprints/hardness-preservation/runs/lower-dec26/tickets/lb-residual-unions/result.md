# Two incomparable conjunctions cannot buy a second charge

**RESIDUAL · candidate.** The $`D+o(D)`$ ceiling survives at the K3 crossing lengths. The same result holds for **any fixed number** of positive conjunctions per graph edge, with arbitrary supports, intersections and shared circuitry. It also holds for unlimited numbers of pairs. At all sufficiently large lengths the upper bound and a legal one-response placement by wires agree to within $`o(D)`$ words.

## What a physical edge can supply

The [earlier swap argument](https://github.com/amcnamara/research-complexity/blob/27a0ed9d174b4f045d634b5c5621c76ae491f3fa/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-threshold/capacity.md) fails on $`(x_1\land x_2)\lor(x_3\land x_4)`$. Each direction of exchange between $1$ and $3$ can destroy a different winning pair. The replacement argument is now needed only for singleton terms.

[The main proof](unions.md) makes one common restriction, counts physical edges across all permitted cliques and charges at most one singleton per usable edge. In the comparison, a sparse positive loses one position and gains a random background. Choose the position and its relabelling so every singleton that could turn off has a surviving alternative and **no** longer term witnessing a passing edge uses that position. All comparisons use the same two inputs and preserve the same clique. Counting the two conjunctions as two physical locations would miss the bound.

The proof gives three extensions and a test of where direct avoidance fails.

* [Shared supports](shared.md) can be used at arbitrarily many edges. One may include an ordered test per edge, including any increasing threshold of a subset, plus $`o(Qk/\log m)`$ distinct additional supports of sizes two through $k$ internal to one surviving word, counted across the entire graph. Terms spanning several words are unrestricted.
* [Shortening on an entire upper interval](width.md) also permits unlimited extra terms up to width $`\lfloor\log_2 m/(8\log_2\log_2 m)\rfloor`$. Only the physical edges relevant to one chosen word need the stronger error guarantee. We count cliques on the original graph before shortening.
* [Different orders](orders.md) can coexist on one edge. Even an OR of a fixed number of nonnegative weighted thresholds of arbitrary support has the same limit. When the lost position comes first in one order, a different component can restore the physical edge. This can be combined with both extensions above.
* [A cyclic example](pairs.md) defeats direct avoidance of pairs on an entire affine orbit. This separates failure of an intermediate step from a successful correction. Shortening still rules out a gain for these labels.

## Same target, prefix and gate budget

Use [the fixed comparison](../../../../../../../negation-bounds.md) from [Kardeş v1, §3, Theorem 3.2 and (6)](https://arxiv.org/pdf/2612.00464v1#page=7). All logs here are binary. Take

```math
\begin{aligned}
w&=\lfloor\sqrt{n/8}\rfloor,\quad Q=\binom w2,\quad K=\lceil w/2\rceil,\\[0pt]
m&=\min\{p\text{ prime}:p\ge(\log n)^2(\log\log n)^3\},\\[0pt]
j&=\lfloor\log(Q/m)\rfloor,\quad D=2^{j-1},\quad U=\lceil\sqrt D\rceil.
\end{aligned}
```

Each tree is $`T_{j-1}`$ with $`T_0=h`$, $`T_i=\mathrm{Maj}(T_{i-1},T_{i-1},h)`$ on fresh arguments. The same $h$ tests containment of an image of $`1,\ldots,k`$ of size at least $`k/2`$ under a polynomial over $`\mathbb F_m`$ of degree below $c$, with $`k=\Theta(\sqrt m)`$ and $`c=\Theta(k/\log m)`$ fixed as in K3. The root takes majority of the two trees and the graph's $K$-clique predicate.

Request the exact OR of $`r\le2D`$ free bottom seeds. Zero the other bottoms and set all fresh internal seeds to the identity image. Take a fixed $K$-clique with all other edges absent. This fixes $`(4D-2-r)m`$ tree bits, $Q$ graph bits and $`n-(4D-2)m-Q`$ padding bits, with zero padding. The query may change all pins. Each physical tree word receives a constant or one whole free word, with repetitions and seed-preserving permutations allowed.

Keep [the same prefix and wrapper](https://github.com/amcnamara/research-complexity/blob/27a0ed9d174b4f045d634b5c5621c76ae491f3fa/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-threshold/prefix.md#one-response-and-the-precise-budget). Start each leaf score at $`[2|y|\ge k]`$ and propagate $`\max(0,s_1+s_2+s_3-1)`$. Let $S$ be the sum at the two trees, $Z$ the supplied graph and $u$ the full physical input. Define

```math
\begin{aligned}
W&=QS+U|Z|,\qquad P_0=Q(D/2+U),\\[0pt]
a(u)&=[W\ge2P_0],\\[0pt]
b(u,z)&=[W\ge3P_0]\lor(z\land[W\ge P_0]).
\end{aligned}
```

The proposals $`z,z'`$ replace the first two NOT outputs at **every** consumer. In particular the second input uses $z$. Use the single response

```math
\mathrm{Maj}(a(u),z,\mathrm{Maj}(b(u,z),z',C(u,z,z'))).
```

For any continuation $C$ correct on legal proposals, the wrapper agrees everywhere with this expression with the actual K3 answer on $u$ in place of $C$. The first illegal bit overrides the rest, and otherwise the continuation is correct. This identity is used only for analysis. A universal recovery must handle the wrapper. No cheap completion at a specified budget is presumed.

The positive decoder sees the source and one reply. The encoder, proposals, exposed prefix work and decoder together use a fixed polynomial in $n$ additional binary AND and OR gates. Allow nonuniform design after seeing the implementation, arbitrary sharing and unrestricted depth. Starting with $`B_0`$ binary gates before wrapping and $`q\ge2`$ NOTs, retain at most $`B_0+8`$ binary gates plus this outside work, and at most $`q-2`$ NOTs. The wrapper uses eight binary gates, the suffix is present once, and every later NOT including an input negation is charged. Wires, constants and fan-out are free. The DNF descriptions, permutations and auxiliary graphs in the proof give no uncharged gates to the circuit.

## Inequality and matching comparison

[The tree charge](https://github.com/amcnamara/research-complexity/blob/27a0ed9d174b4f045d634b5c5621c76ae491f3fa/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-threshold/prefix.md#charging-the-trees) uses only the placement rule, positivity and the full range $`0\le |Z|\le Q`$. It bounds the number $f$ of words whose isolated threshold activations can raise a tree by $`D/2+2U+10`$. Briefly, a common losing word above the leaf threshold makes any subset of those activations raise the total score by at least the subset size. If the bound failed, some charged word would have at most seven occurrences. Vary it with all others zero and then with the other charged words at that losing value. A common cut of the two NOT transcript would replace the reply by a positive AND, wire or OR and yield a polynomial positive circuit for $h$, contradicting [the seed separation](https://github.com/amcnamara/research-complexity/blob/afb24aa47598bb40fcb46b32885434e721aea98c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-one/essential.md#separation-estimate).

Pin the charged words to zero. With all but at most one of the $`b=r-f`$ remaining words losing, both trees have their fixed base answers. Freezing the graph answer to zero or one in the positive expression for the wrapper and decoder yields the two cheap global cofactors of [equation (1)](unions.md#claim-and-first-failed-step). Their construction for the proof at most doubles polynomial costs, with no copy of the physical suffix. Thus $`bm\le Q/4+o(Q)`$ and

```math
rm\le (D/2+2U+10)m+Q/4+o(Q). \qquad (11)
```

Since $`2Dm\le Q\lt4Dm`$, the leading count is $`D/2+Q/(4m)`$. At the first length with $`Q/m\ge2^j`$, the ratio overshoots by a vanishing relative amount because $m$ never decreases and $Q$ grows by at most $`w-1`$ in a step. Thus $`Q=(2+o(1))Dm`$ there. In particular no fixed fractional gain over $D$ is possible at all large lengths.

[The matching construction](https://github.com/amcnamara/research-complexity/blob/27a0ed9d174b4f045d634b5c5621c76ae491f3fa/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-threshold/attain.md) is still admissible. It uses $`D/2-1`$ free tree words, $`2U`$ spare false threshold activations and $g$ graph words with $`gm=(1/4-o(1))Q`$. The first tree computes the live OR and the second passes. The query pins $`(4D-2-(D/2-1))m`$ tree bits, $`Q-gm`$ edges and the padding. Its weight satisfies $`2P_0\le W\le3P_0-Q`$, so $`(z,z')=(0,1)`$ is always legal. It needs only wires and constants outside a single copy. No new positive gates are needed for this placement.

## Scope and next decision

This rules out a class of one-response recovery methods. It leaves the unrestricted K3 negation budget unchanged. The recovered OR has no new independent graph input for iteration. Arbitrary mixing inside tree words and access to continuation internals remain outside the proof.

A distinct next test would allow arbitrary polynomial positive edge circuits, still with whole tree words. The first missing implication is to find a small list of relevant edges per sparse word together with one usable alternative per physical edge. Polynomial gate count alone supplies neither the short support description in (7) nor the bounded number of orders. The present arguments give no bound for that general case. [Verification and prior work](checks.md) separate Lean coverage, finite controls and unresolved priority.
