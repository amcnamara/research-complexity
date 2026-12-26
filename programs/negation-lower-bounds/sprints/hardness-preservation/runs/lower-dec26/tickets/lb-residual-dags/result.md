# Arbitrary positive graph circuits obey the one-response ceiling

**RESIDUAL · candidate.** For the fixed K3 prefix and wrapper, the maximum number $r$ of free bottom words whose exact seed OR can be recovered with one response and whole-word tree placements satisfies, to leading order,

```math
r=\frac D2+\frac{Q}{4m}+o(D).
```

Here the upper bound holds for every fixed polynomial outside size bound. The lower bound uses wires and constants. At the first lengths crossing the successive powers of two in $`Q/m`$ the count is $`D+o(D)`$. In particular no positive fixed fractional gain over $D$ works for all large lengths. **Every graph input may now be computed by an arbitrary joint polynomial-size positive DAG.** There is no description requirement on any edge. The [earlier proof](https://github.com/amcnamara/research-complexity/blob/0de9602a3d3bf9b0dcc0ce1ff3bfea925599402d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-unions/result.md) needed orders or control of conjunctions.

## Why sharing does not raise the count

The new graph statement is [(18)–(19)](stages.md). Even allowing two arbitrary polynomial positive cofactors around a single half-clique answer, correcting it to the seed OR on inputs with at most one winning word requires $`bm\le Q/4+o(Q)`$ for $b$ remaining words. The same physical graph and cofactors must work on all these probes.

* [Count original edges](density.md). Test the isolated dependence of each edge on a word under a product mask. A high sum over words makes the edge pass on the outside background. Tiny individual probabilities can be suppressed by comparing a sparse positive with the intersection of many masks. This gives a short list per word and one set of at most $`(1/4+o(1))Q`$ relevant physical edges by counting cliques.
* [Control persistent changes](pivots.md). At an intermediate density a bounded number of coordinates approximate one increasing function in probability. A gap between masks turns this into a bound on the expected number of other bits that can still change the edge. Within the bounded set each bit either forces the edge with high probability on a larger mask or loses its power when finitely many companions are absent.
* [Preserve a common clique](preserve.md). Approximate the actual circuit below a random polynomial image and above a fresh mask. A second closure just at the output leaves few higher-order terms hit by the image. After a random affine relabelling, only the strongly forcing single bits can account for many losses. Collect those bits **across words** for each physical edge. A hit on any other member restores that edge. Control exceptions in expectation, retaining the probability that all other words also failed to supply the edge.
* [Delete many bits at once](stages.md#choosing-the-stage-and-the-two-probes). A single reserve mask supplies enough alternatives even after marking one position per edge. Each stage permits a positive fraction of the fresh positions to be deleted on average. That fraction is independent of the number of stages. Meanwhile the minimum number of fresh positions needed by a winning support drops by at most $k$ in total. Some stage permits strictly more deletions than the drop. This makes the new word lose while the very same clique survives. No choice of stage or mask is performed by the physical circuit.

## Family, pins and cost

Use [the fixed K3 family](../../../../../../../negation-bounds.md) of [Kardeş v1, §3, Theorem 3.2 and (6)](https://arxiv.org/pdf/2612.00464v1#page=7) with $`\varepsilon=1`$. At sufficiently large input lengths $n$, using binary logs, take

```math
\begin{aligned}
w&=\lfloor\sqrt{n/8}\rfloor,\quad Q=\binom w2,\quad K=\lceil w/2\rceil,\\[0pt]
m&=\min\{p\text{ prime}:p\ge(\log n)^2(\log\log n)^3\},\\[0pt]
j&=\lfloor\log(Q/m)\rfloor,\quad D=2^{j-1},\quad U=\lceil\sqrt D\rceil.
\end{aligned}
```

Keep the same seed $h$ testing containment of a qualifying polynomial image as in [the graph theorem](stages.md#minimizing-supports-in-nested-masks), with $`k=\Theta(\sqrt m)`$ and $`c=\Theta(k/\log m)`$ fixed as in K3. Use disjoint arguments in

```math
T_0=h,\qquad T_i=\mathrm{Maj}(T_{i-1},T_{i-1},h),\qquad
F=\mathrm{Maj}(T_{j-1},T_{j-1},\mathrm{HC}_w).
```

The requested face leaves $`r\le2D`$ bottom words free. Put other bottoms at zero, each fresh internal word at the identity image, and the graph at a fixed clique on $K$ vertices with the other edges absent. This gives the OR of the $r$ free seeds. The pins are $`(4D-2-r)m`$ tree bits, all $Q$ graph bits and the $`n-(4D-2)m-Q`$ ignored bits, the last set to zero.

Use [the exact prefix and wrapper](https://github.com/amcnamara/research-complexity/blob/27a0ed9d174b4f045d634b5c5621c76ae491f3fa/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-threshold/prefix.md#one-response-and-the-precise-budget). Leaf scores are $`[2|y|\ge k]`$, and a majority node scores $`\max(0,s_1+s_2+s_3-1)`$. For the total score $S$ of the two trees and the graph $Z$ on supplied data $u$ put

```math
\begin{aligned}
W&=QS+U|Z|,\qquad P_0=Q(D/2+U),\\[0pt]
a(u)&=[W\ge 2P_0],\\[0pt]
b(u,z)&=[W\ge 3P_0]\lor(z\land[W\ge P_0]).
\end{aligned}
```

The encoder can change every pin. Each physical tree word receives a constant or one whole free word, with repetition and seed-preserving permutations allowed. Each physical edge receives one positive function of the sources. One proposal $z$ replaces the first NOT output at all consumers, including the second input $`b(u,z)`$. Another proposal $`z'`$ replaces the second output everywhere. For a continuation $C$ correct on legal proposals, the single wrapped response is

```math
\mathrm{Maj}(a(u),z,\mathrm{Maj}(b(u,z),z',C(u,z,z'))).
```

It agrees on **all** proposals with this expression using $`F(u)`$ in place of $C$. The first illegal proposal equals its NOT input and overrides what follows. If neither proposal is illegal, correctness applies. This substitution is for the proof alone.

A positive decoder sees the source and this one response. Charge all actual binary AND and OR gates in data preparation, both proposals, exposed prefix work and decoding once, jointly bounded by a fixed polynomial in $n$. Allow nonuniform redesign with knowledge of the implementation, arbitrary sharing, fan-out and depth. Wires and constants are free. Starting with $`B_0`$ binary gates before wrapping and $`q\ge2`$ NOTs, retain one copy with at most $`B_0+8`$ binary gates plus the outside work and at most $`q-2`$ NOTs. The wrapper costs eight binary gates. Every later NOT counts, including input negations. The upper obstruction even grants the one wrapped answer as a primitive. A universal rule for all completions would have to handle this wrapper. No cheap completion at a particular budget is presumed.

## Applying the graph theorem

Use [the tree charge](https://github.com/amcnamara/research-complexity/blob/27a0ed9d174b4f045d634b5c5621c76ae491f3fa/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-threshold/prefix.md#charging-the-trees), which needs only positivity of graph data and $`0\le |Z|\le Q`$. The number $f$ of sources whose isolated threshold activations can raise a tree satisfies $`f\le D/2+2U+10`$. In brief, any subset of those sources at a common losing word above threshold raises the combined score by at least the subset size. If there were too many, a source occurring at most seven times could be varied between two installations of the others separated by a full transcript step. A fixed AND, wire or OR of the proposals would then suffice to compute $h$ with polynomial positive cost, contradicting [the seed separation](https://github.com/amcnamara/research-complexity/blob/afb24aa47598bb40fcb46b32885434e721aea98c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-one/essential.md#separation-estimate).

Pin the charged sources to zero. There remain $`b=r-f`$ words, with $`bm\le2Dm\le Q`$. On every input with all but at most one word losing, both trees have their base answers. Take zero and one cofactors in the graph answer in the positive expression for the wrapper and decoder. They are global positive circuits at most doubling polynomial work for the proof. This gives exactly (18) with no new physical evaluation. Equation (19) now yields

```math
rm\le (D/2+2U+10)m+Q/4+o(Q). \qquad (24)
```

Since $`2Dm\le Q\lt4Dm`$, this gives the claimed upper bound. [The matching placement](https://github.com/amcnamara/research-complexity/blob/27a0ed9d174b4f045d634b5c5621c76ae491f3fa/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-threshold/attain.md) is admissible unchanged. It uses $`D/2-1`$ free tree words, $`2U`$ high-score losing bottoms and $g$ graph words with $`gm=(1/4-o(1))Q`$. The query pins $`(4D-2-(D/2-1))m`$ tree bits, $`Q-gm`$ edges and the padding. Its weight always satisfies $`2P_0\le W\le3P_0-Q`$, making $`(z,z')=(0,1)`$ legal throughout.

At the first length crossing $`Q/m\ge 2^j`$, the relative overshoot vanishes, since $m$ never decreases and the one-step increase in $Q$ is at most $`w-1=o(Q)`$. Thus $`Q=(2+o(1))Dm`$ on these lengths. The result excludes a fixed fractional improvement by this method over the $`D-1`$ independent seeds in the two-step control. That control need not itself produce the requested OR.

## Decision

Retire changes of the graph encoding alone within this model. The **residual obligation remains open** for unrestricted K3 and the lower negation budget is unchanged. The next distinct test is to allow positive mixing inside physical tree words. The first missing step there is the common tree restriction giving constant tree answers on the one-winning-word probes. In particular a losing source need no longer give losing encoded leaves. Internal continuation outputs and multiple responses also fall outside the proof.

[Replay, finite counterexamples, prior work and coverage](checks.md) distinguish the hand proof from the Lean implications. Independent verification and priority remain open.
