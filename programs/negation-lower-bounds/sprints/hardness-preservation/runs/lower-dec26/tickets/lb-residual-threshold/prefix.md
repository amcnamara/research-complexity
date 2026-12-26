# Applying the graph capacity to the first two negations

## Family and requested output

Use [the fixed K3 comparison](../../../../../../../negation-bounds.md) from [Kardeş v1, Theorem 3.2 and (6)](https://arxiv.org/pdf/2612.00464v1#page=7) with $`\varepsilon=1`$. For large $n$ write

```math
\begin{aligned}
w&=\lfloor\sqrt{n/8}\rfloor,\quad K=\lceil w/2\rceil,\quad Q=\binom w2,\\[0pt]
m&=\min\{p\text{ prime}:p\ge(\log_2 n)^2(\log_2\log_2 n)^3\},\\[0pt]
j&=\lfloor\log_2(Q/m)\rfloor,\quad D=2^{j-1},\quad U=\lceil\sqrt D\rceil .
\end{aligned}
```

Thus $`2Dm\le Q\lt 4Dm`$. Let $h$ be the [same fixed seed](compare.md), $`T_0=h`$ and $`T_\ell=\mathrm{Maj}(T_{\ell-1},T_{\ell-1},h)`$ on disjoint arguments. The exact function is

```math
F(X,Y,Z)=\mathrm{Maj}(T_{j-1}(X),T_{j-1}(Y),\mathrm{HC}_w(Z)).
```

The face requests $`G(x)=\bigvee_{i=1}^r h(x_i)`$ for any $`r\le 2D`$ free bottom words. The remaining bottoms are zero, all internal fresh words are the image of the identity polynomial, and the graph is a fixed $K$-clique with no other edges. Thus every internal majority and the root become OR. The face fixes exactly $`(4D-2-r)m`$ tree bits, all $Q$ graph bits and the $`n-(4D-2)m-Q`$ padding bits, the last to zero. The encoder may change **every** pin.

## One response and the precise budget

Take [the same prefix (7)](https://github.com/amcnamara/research-complexity/blob/afb24aa47598bb40fcb46b32885434e721aea98c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-one/tree.md#physical-model-and-the-new-prefix) as in the control. On the physical data $u$ give each seed word $y$ score $`[2|y|\ge k]`$, and at a majority node use $`\max(0,s_1+s_2+s_3-1)`$. A true subtree has positive score. Each tree has maximum $D$. For the sum $S$ of their two scores and the supplied graph $Z$ put

```math
W=QS+U|Z|,\quad P_0=Q(D/2+U),\quad V=\lfloor W/P_0\rfloor,\quad 0\le V\le 3 .
```

The two NOT inputs in order are

```math
a(u)=[W\ge 2P_0],\qquad
b(u,z)=[W\ge3P_0]\lor(z\land [W\ge P_0]).
```

The second input is computed with the **supplied** first output $z$. On legal inputs $`2a(u)+b(u,1-a(u))=V`$. Unary scores, with one unit dropped after summing three children, use polynomial positive size. A threshold table for a list updates each entry by OR with the AND of the next input and the preceding lower entry. Lists of length $`O(n^2)`$ suffice even for the final repeated contributions.

Cut the two outputs and supply one value to every consumer of each. For an arbitrary continuation $C$ correct on legal proposals, take [the wrapper](https://github.com/amcnamara/research-complexity/blob/8928213bed210f821d12bb3dc70302391b323371/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual/cuts.md#a-converse-for-adaptive-calls)

```math
R(u,z,z')=\mathrm{Maj}(a(u),z,\mathrm{Maj}(b(u,z),z',C(u,z,z'))).
```

This costs eight binary gates and no NOTs. Either a proposed output equals its NOT input, so the first such majority overrides the continuation, or both are legal and $C$ gives $`F(u)`$. Hence replacing $C$ by $`F(u)`$ in this expression is valid on **all** proposals. It gives a positive expression around a single answer for purposes of the proof. It incurs no physical second evaluation.

The encoder supplies one shared tuple $`u=\pi(x)`$ and two shared proposals. Each physical tree word is a constant or any whole source word, with repetitions and seed-preserving position permutations allowed. Each physical edge is an arbitrary threshold of a subset of source bits, or more generally satisfies the [order condition](capacity.md) after the tree charge below. The condition concerns the resulting function on source bits. Charge every binary AND and OR in the positive encoding, padding, proposals, exposed computations and positive decoding once, allowing arbitrary fan-out, depth and sharing. Assume a fixed polynomial bound in $n$ on this outside work. Ordinary subset thresholds satisfy this bound even built separately by tables. No threshold gates are free primitives.

The decoder sees $x$ and the **one** wrapped response. Designs may depend on the entire implementation. A universal rule for all completions must handle this wrapper. A circuit with this prefix, $`B_0`$ binary gates before wrapping and $`q\ge2`$ NOTs becomes a one-query circuit with at most $`B_0+8`$ plus the outside binary gates, and at most $`q-2`$ NOTs. Later NOTs, including input negations, are counted wherever retained. No copying, independent proposals for different consumers or positive access to internal continuation outputs is allowed. The upper obstruction even grants the wrapped reply at unit cost. It makes no assumption of a cheap completion at a chosen budget.

## Charging the trees

We include the [tree argument](https://github.com/amcnamara/research-complexity/blob/afb24aa47598bb40fcb46b32885434e721aea98c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-one/tree.md#how-many-words-can-use-the-trees) to specify how much of the upper bound uses the placement hypothesis. At zero let $`S_0`$ be the total score. At every copy of a free source in the trees temporarily replace its seed answer by its threshold indicator, keeping all constant answers exact. Let $I$ consist of sources for which some tree rises from zero to one in this calculation when only this one source is activated. Each activation can use the **same losing word** of weight at least $`k/2`$, by [the product bound](compare.md#a-sparse-positive-against-many-negatives) and $`pm\gg k`$. A whole copy reaches the threshold at that word.

Simultaneously activating any subset of $I$ raises $S$ by at least the subset size. At a node count the number of those sources causing that node to rise in the isolated calculations. The score increase dominates the count at a leaf since at most one source can activate it. At a majority every counted source causes at least one child rise. If the sum of base child scores is positive, all child increments contribute. If it is zero, all base child answers are zero and each counted source causes at least two child rises. The subtraction then leaves at least $`2t-1\ge t`$ units for a positive count $t$. Monotonicity handles count zero. Summing at the roots proves the charge.

If $`f=|I|\gt D/2+2U+10`$, some $`i\in I`$ occurs at most seven times among $`4D-2`$ leaves. Vary source $i$ freely, first with the others all zero, then with the sources of $`I\setminus\{i\}`$ set to the chosen losing word. The two installations are ordered, and both targets equal $`h(x_i)`$. A leaf increase can contribute at most one to the root score. Hence

```math
W_{\rm low}\le Q(S_0+7+U),\qquad W_{\rm high}\ge Q(S_0+f-1).
```

The bounds differ by at least $`P_0`$, so some common cut $`d\in\{1,2,3\}`$ has $`V_{\rm low}\lt d\le V_{\rm high}`$ throughout. Replace the reply by $`[2z+z'\ge 4-d]`$, respectively $`z\land z'`$, $z$ or $`z\lor z'`$. Below the legal proposal $`3-V`$ the wrapper gives zero and above it one, by the first incorrect bit rule. Thus the replacement preserves acceptance on the low installation and rejection on the high one. Positivity transfers the latter rejections to the low installation as well. This computes $h$ in polynomial positive size, impossible by the [seed separation](https://github.com/amcnamara/research-complexity/blob/afb24aa47598bb40fcb46b32885434e721aea98c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-one/essential.md#separation-estimate). Therefore $`f\le D/2+2U+10`$.

Pin $I$ to zero, retaining $`b=r-f`$ words. On every input with all but possibly one of these words losing, both tree answers are constant at their base values. Losing words do not affect any copy's answer, and even the threshold upper bound for the remaining isolated word gives no rise. Freeze these two answers in the expression with $F$ substituted. Its zero and one cofactors in the graph answer are global polynomial positive functions, giving exactly [equation (1)](compare.md). All encoder, proposal and prefix dependencies remain present. The cofactors are mathematical comparisons, with at most twice the polynomial cost. No replication of the continuation is used. Fixing some source bits preserves an edge's order property by restricting its order.

## Limit and attainment

The [graph bound (8)](capacity.md) now yields the [control inequality (9)](https://github.com/amcnamara/research-complexity/blob/afb24aa47598bb40fcb46b32885434e721aea98c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-one/pooling.md) in the extended model

```math
rm\le(D/2+2U+10)m+Q/4+o(Q).
```

All error estimates are uniform for a fixed polynomial outside cost. [The legal construction](attain.md) attains $`D/2+Q/(4m)-o(D)`$ with constants and wires alone. Thus the leading count is determined at every large length.

For increasing integers $j$ take the first lengths $`n_j`$ with $`Q/m\ge2^j`$. They exist since $`Q=\Theta(n)`$ and $m$ is polylogarithmic. From the preceding length $m$ cannot decrease and $Q$ grows by at most $`w-1=o(Q)`$. Therefore $`Q=(2+o(1))Dm`$ there and these lengths really have the stated integer $j$. Every polynomial family of these recoveries satisfies $`r\le D+o(D)`$ on that sequence. In particular $`D+\lfloor D/8192\rfloor`$ cannot be guaranteed at all large lengths. The attainable count is $`D+o(D)`$ on the same sequence. This compares with $`D-1`$ surviving seeds in the independent two-step recursion, whose output function need not be the requested OR.
