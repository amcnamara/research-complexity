# Mixed tree inputs can prevent freezing without gaining capacity

**RESIDUAL · candidate.** The common restriction in the [whole-word proof](https://github.com/amcnamara/research-complexity/blob/4475defccf1b6128917550d171ef41bea599ae3b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-dags/result.md#applying-the-graph-theorem) fails even with repeated projections and zero constants at variable leaves. Allowing arbitrary losing values on pinned source words does not repair it. With positive shared gates, exact recovery of $`D-o(D)`$ words can require pinning $`D-o(D)`$ words to make the trees constant on the probes with at most one winner. Both proposals in this latter example are legal on the entire cube.

The crossing ceiling nevertheless survives in two broad classes. In each the maximum number of free words for exact recovery is

```math
r_{\max}=\frac D2+\frac{Q}{4m}+o(D). \qquad (29)
```

* **All levels of both trees.** Mix arbitrary source positions with repetitions, zeros and up to $`(1/2-\delta)s`$ fixed ones per variable leaf for any fixed $`0\lt\delta\lt1/2`$, where $`s=\lceil k/2\rceil`$. Arbitrary constant words are allowed, as are $`o(D)`$ wholly unrestricted leaves. See [the charge](charge.md) and [the upper bound (9)](capacity.md).
* **Both trees with true constant fresh leaves.** Every assignment by coordinate projections, repetitions and constants is allowed on the bottoms, including any number of ones. See [the proof with omitted coordinates](panels.md). With one additional layer of arbitrary majorities, (28) gives the ceiling up to a count of sources that can activate two high leaves separately on losing inputs. That count requires an isolated map incomparable with the seed.

There are also [sufficient conditions for positive shared tree gates](#how-the-comparison-works). All these results allow arbitrary polynomial positive graph encoders and both shared proposals. The full question for projections with unrestricted ones at all levels, and for unrestricted positive tree gates, remains open. No construction here gives a fixed fractional gain at all large lengths.

## Fixed family and cost

Keep the [comparison family](../../../../../../../negation-bounds.md) of [Kardeş v1, §3 and equation (6)](https://arxiv.org/pdf/2612.00464v1#page=7) with $`\varepsilon=1`$. For sufficiently large lengths use binary logs and

```math
\begin{aligned}
w&=\lfloor\sqrt{n/8}\rfloor,\quad Q=\binom w2,\quad K=\lceil w/2\rceil,\\[0pt]
m&=\min\{p\text{ prime}:p\ge(\log n)^2(\log\log n)^3\},\\[0pt]
j&=\lfloor\log(Q/m)\rfloor,\quad D=2^{j-1},\quad U=\lceil\sqrt D\rceil.
\end{aligned}
```

The seed $h$ tests if the word contains the image of $`1,\ldots,k`$ under a polynomial of degree below $c$ over $`\mathbb F_m`$ with at least $s$ distinct image points. Keep the given $`k=\Theta(\sqrt m)`$ and $`c=\Theta(k/\log m)`$ throughout. Use disjoint inputs in

```math
T_0=h,\qquad T_l=\mathrm{Maj}(T_{l-1},T_{l-1},h),\qquad
F=\mathrm{Maj}(T_{j-1},T_{j-1},\mathrm{HC}_w).
```

The target face leaves $`r\le2D`$ bottom words free, puts all other bottoms at zero, each fresh word at the identity image and the graph at one fixed $K$-clique with other edges absent. Thus the target $G$ is the OR of those $r$ seeds. Fix $`(4D-2-r)m`$ tree bits, all $Q$ graph bits and the $`n-(4D-2)m-Q`$ ignored bits, the last to zero. The query can change **every** pin.

Use the [same prefix](https://github.com/amcnamara/research-complexity/blob/27a0ed9d174b4f045d634b5c5621c76ae491f3fa/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-threshold/prefix.md#one-response-and-the-precise-budget). On supplied data $u$ the score of a physical seed word $y$ is $`[|y|\ge s]`$. A tree majority scores $`\max(0,s_1+s_2+s_3-1)`$. Let $S$ be the sum at the two tree roots, $Z$ the supplied graph and

```math
\begin{aligned}
W&=QS+U|Z|,\qquad P_0=Q(D/2+U),\\[0pt]
a(u)&=[W\ge2P_0],\\[0pt]
b(u,z)&=[W\ge3P_0]\lor(z\land[W\ge P_0]).
\end{aligned}
```

Supply $`z,z'`$ in place of the first two NOT outputs consistently at all consumers, including the displayed dependence of the second input. For a continuation $C$ correct on legal proposals the one response is

```math
\mathrm{Maj}\big(a(u),z,\mathrm{Maj}(b(u,z),z',C(u,z,z'))\big).
```

By [the wrapper identity](https://github.com/amcnamara/research-complexity/blob/4475defccf1b6128917550d171ef41bea599ae3b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-dags/result.md#family-pins-and-cost), the expression is unchanged at every input and proposal if $C$ is replaced analytically by $`F(u)`$. The first illegal proposal equals its NOT input and overrides the remaining expression. The positive decoder sees the source and this one response. No other internal outputs are available.

The encoder supplies one bit per physical input. Each indicated restriction on tree data leaves the graph gates unrestricted within the outside budget. For each fixed size exponent allow arbitrary nonuniform positive circuits of polynomial size in $n$ for all data preparation, exposed prefix work, proposals and decoder together. Allow redesign, unrestricted fan-out, depth and sharing. Count each actual binary AND and OR once. Wires and constants are free. From $`B_0`$ binary gates and $`q\ge2`$ NOTs before wrapping use one copy with at most $`B_0+8`$ binary gates plus the outside work and at most $`q-2`$ NOTs, including any input negations. No cheap completion at a particular budget is assumed. The obstruction even grants the wrapped answer as a primitive.

## The failed implication

A source wins when its seed passes. A losing pin sets one source to any losing word and leaves the unpinned words free. Ask for one choice of these pins making both tree answers constant whenever at most one free source wins. In the [previous proof](https://github.com/amcnamara/research-complexity/blob/4475defccf1b6128917550d171ef41bea599ae3b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-dags/result.md#applying-the-graph-theorem) at most $`D/2+2U+10`$ zero pins sufficed. The [older bound (8)](https://github.com/amcnamara/research-complexity/blob/afb24aa47598bb40fcb46b32885434e721aea98c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-one/tree.md#two-quantities-for-unrestricted-encoders) instead allowed the exceptions

```math
rm\le(D/2+2U+10+E)m+\binom{w-K+m+1}{2}+M .
```

Here $E$ counts words removed so that on the remaining isolations a low leaf score can rise for at most one word and a high false leaf cannot become true. The edge term $M$ counts source coordinates in mixed isolated edge dependencies. All adverse examples below have $`M=0`$.

| Exact recovery | Earlier $E$ | What forcing the trees costs |
| --- | --- | --- |
| [Guard using a maximal loser](guard.md) | $`E=r`$ | All $r$ words for zero pins. One losing singleton already fixes the guard. |
| [Three incompatible selectors](triangle.md) | $`E=0`$ | Exactly $`D/2+\lfloor D/16\rfloor-1`$ arbitrary losing pins. |
| [Shared address tests](address.md) | $`E=0`$ or $`E=r`$ | At least $`D-o(D)`$ losing pins even for the first tree alone. |

In the triangle, isolated inputs cannot enable the mixed tests. Two losing selectors together can enable a test of a third, winning word. The projection version uses the specified behavior on illegal proposals only outside the probes. The positive version has legal proposals everywhere. The address tests use many incompatible maximal losing tags and a small family of separating maps. The graph already supplies the OR of the selected words. Thus the extra tests can force movement of a tree without increasing the number of recovered words. In particular the triangle lies **inside** the first class of (29) in its projection version.

## How the comparison works

It suffices to preserve every true tree answer in **one direction**, from one isolated positive to a common losing input. Take the two positive cofactors in the entire K3 answer to write

```math
G(x)=A(x)\lor(B(x)\land F(\pi(x))),\qquad A\le B.
```

These are comparisons in the proof. The physical decoder gets one reply. Under a putative excess, the [graph argument](https://github.com/amcnamara/research-complexity/blob/4475defccf1b6128917550d171ef41bea599ae3b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-dags/stages.md) supplies a positive where $A$ fails and a negative where $B$ passes, while keeping the original passing clique if any. [The extension (11)](capacity.md) allows further positive signals at one position of cost each. If the tree comparisons also hold, the required drop of $F$ is impossible.

1. [Weighted sparse probes](sparse.md) use a random polynomial composed with a quadratic map taking $s$ distinct values. The same affine map and mask give low repeated-wire counts and many permitted deletions. [The tree calculation](charge.md) charges losing activations on surrogate isolated tests, then compares the actual positive with the negative. Joint activations elsewhere need no restriction. Condition (6) permits arbitrary positive processing on one designated isolation per low leaf with bounded weight on the others. [The marked proof](high.md) also permits high answers that persist via a common $`o(Q)`$ positive signal vector as in (13).
2. [The joint score calculation](joint.md) instead bounds the maximum score over losing inputs. By (20) only thresholds individually likely to pass on a joint product mask need to be preserved on a typical isolated probe. The active subtree count (22) gives the bound (24) for arbitrary positive encoders. In particular (9) follows when the isolated score difference $`\Delta`$ and the count $`H_\eta`$ are $`o(D)`$ for every fixed small $`\eta`$, with $`o(Q)`$ high signals. The [hard mask (14)](high.md#a-high-projected-leaf-can-require-linear-information) shows that a universal leaf-by-leaf compression to so few signals is false.
3. [The fresh-hit argument](holes.md) makes every listed projection missing enough positions see a losing restriction of the **same** positive. [The layer calculation](panels.md) first pins at most four losing words, with their effects retained everywhere. In an OR tree any surviving high leaf then fails on the chosen probes. One layer deeper a passing pair has to read almost all the chosen word between its two leaves. A count of slots and a threshold test give (28).

The [matching placement](https://github.com/amcnamara/research-complexity/blob/27a0ed9d174b4f045d634b5c5621c76ae491f3fa/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-threshold/attain.md) uses $`D/2-1`$ raw tree words, $`2U`$ fixed losing bottoms above threshold and $g$ graph words with $`gm=(1/4-o(1))Q`$. It belongs to both classes in (29). The two proposals $`(0,1)`$ are legal on the whole cube. Since $`2Dm\le Q\lt4Dm`$, the error $`o(Q)`$ in bit capacity is $`o(D)`$ in words. At the first length with $`Q/m\ge2^j`$ for each successive $j$, the overshoot is relatively vanishing because $m$ is nondecreasing and $Q$ increases by at most $`w-1=o(Q)`$ in one step. Hence $`Q=(2+o(1))Dm`$ and (29) gives $`D+o(D)`$ on these lengths.

## Decision and next test

The **residual obligation stays open** and the lower negation budget is unchanged. Retire the requirement of freezing both actual answers on all one-winner probes at the old cost. For arbitrary projections the first concrete unresolved configuration in (28) consists of separately activatable high leaves with an incomparable isolated answer. In a deeper tree, many proof paths can use such leaves and can share score losses at majorities. Arbitrary positive tree gates also need control beyond (6), (13) or (24).

A distinct test is whether a **fixed** number of high projections incomparable with the seed can jointly compute it in a bounded subtree whose score is constant on losers. [The local implication (15)](local.md) would then give a fixed fractional gain at all large lengths. In the positive version the score can be made constant everywhere, with legal proposals. A bounded combination of upper and lower estimates each ignoring $`\Omega(k)`$ positions fails this test even with polynomial positive controls. This would suffice for a gain. Its necessity remains open.

[Checks and attribution](checks.md) separate the hand arguments, Lean implications, finite counterchecks and source comparisons. Independent verification and priority are open.
