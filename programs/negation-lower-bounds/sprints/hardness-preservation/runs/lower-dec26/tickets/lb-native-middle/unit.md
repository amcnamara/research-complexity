# How much the intervening link alone can force

The [ordered step](switch.md) always costs exactly one edge. Here is a more general lower bound, an example sharp in the error term, and a limitation on extending the lower bound to completely unrestricted mixtures.

Let $Q$ be the first native no law and $P$ the second native yes law. Use $`N=\binom v2`$, $`k=\lceil v/2\rceil`$ and
```math
L=\binom k2,\qquad U=N-(v-k+1),\qquad \mu=\mathbb E|P|-\mathbb E|Q| .
```
Every yes word has weight at least $L$. A graph with at most $`v-k`$ missing edges has a clique of size $k$ by removing one endpoint per missing edge. Thus every no has weight at most $U$.

## Testing a signed distinction through positive gates

Suppose $`\Delta_s(Q,P)\le\epsilon`$. For every ordinary Boolean DAG $F$ of price $r$ in binary AND, OR and unary NOT, if $`s\ge2r+2N^3+2N^2+2`$, then
```math
\mu\ge \left|\mathbb E_Q F-\mathbb E_P F\right|-(U+1-L)\epsilon . \qquad (12)
```
Replace $F$ by its other output polarity if necessary. Both output rails can be made available within the stated positive cost. For each $`1\le t\le N+1`$ use
```math
G_t(x)=[|x|\ge t]\lor([|x|\ge t-1]\land F_{t-1}(x)),
```
where the positive circuit $`F_w`$ agrees with $F$ at weight $w$. In a dual-rail copy of $F$ each binary gate costs at most two gates and negation swaps rails. On this exact layer replace the negative occurrence of each input by the threshold of at least $w$ **other** ones. Unary counting tables cost at most $`2N^3`$ for all inputs at this cut, with another $`2N^2`$ for the guards. Compare the [earlier single-weight calculation](https://github.com/amcnamara/research-complexity/blob/d780ea26554ac68537ce405ca4f6ac5433af9634/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-ranks/comparison.md#a-local-test-on-many-disjoint-intervals).

Summing the cut values gives $`|x|+F(x)`$ exactly. At $`t\le L`$ every $P$ word passes, and at $`t\gt U+1`$ every $Q$ word fails. Only $`U+1-L`$ cuts can cost positive drop. Summing the separate inequalities proves (12) on the original shared laws.

In particular a polynomial-size ordinary separator between these supports forces
```math
\mu\ge 1-(U+1-L)\epsilon . \qquad (13)
```
At $`\epsilon=1/N`$ the lower bound tends to $`1/4`$. At $`\epsilon=N^{-J}`$ for fixed $`J\gt1`$ it tends to one. If $`Q,P`$ each have one weight and $`\epsilon\lt1`$, the separator proves $`\mu\ge1`$ directly. Were $P$ at a lower weight, a weight threshold would distinguish. At equality take the cut just above the common weight with $F$ oriented to accept $Q$.

This applies to a fixed matching projection and to any polynomial menu covering either side by exact images. On a given projection, read a representative for each flag, test every pin and equality with every occurrence, and check the matching answer by an ordinary polynomial-size circuit. The latter is the standard nonuniform consequence of [polynomial matching complexity](https://doi.org/10.1137/0202019). A word certified in a sign's image has that native sign by the full-cube property. OR the certifiers for that sign. Even a menu covering only mass $`\rho`$ of one sign gives (13) with $`\rho`$ replacing one. At every price the menu and its gates must fit the budget in (12).

## Sharpness with just two projections

At all sufficiently large native orders and any fixed $`A\gt0,J\ge1`$ there are four laws with componentwise forward gaps at price $`s=\lfloor N^A\rfloor`$ at most $`\epsilon=N^{-J}`$, middle gap at most $`\epsilon`$, and
```math
\mu=1-(3/4+o(1))N\epsilon . \qquad (14)
```
Only two projections are needed in total. For large enough fixed $A$ the elementary menu test above applies. This concerns sharpness of the intervening increment. The two forward increases need not be small.

We use [the fixed experiment](fixed.md) on a cubic host of side $H$ with $`M=3H=o(v)`$ and adequate forward hardness. The size choice is justified below. Embed that experiment by a single selector with $M$ leaves and $`b=k-H-1`$ fillers as usual. In the **sparse** layout all remaining vertices are isolated. The fixed ones number
```math
C_{\rm lo}=\binom b2+b(M+1)+c=L+o(N),
```
with $c$ the compatible leaf pairs. In the **dense** layout spread every vertex outside the selector and leaves over $b$ balanced nonempty independent parts. Keep all edges between distinct parts and to the selector and leaves. The clique contribution of these parts is exactly $b$ at maximum, so the very same full-cube matching projection works. Part sizes are bounded since $`b\sim v/2`$. Only $`O(v+M^2)`$ pairs can be missing from the fixed ones, hence $`C_{\rm hi}=N-o(N)`$. In both layouts each flag occurs once at the same position.

Take the same experiment for the four matching-flag words. Independently with probability $`\epsilon`$ use the dense layout on both positions of the first forward pair. Otherwise use the sparse layout there. Always use the sparse layout on the second pair. Each forward component retains its gap. On the ordinary branch the middle is an ordered one-edge step. On the rare branch the drop of any Boolean test is at most one. This proves the required middle comparison, and exactly
```math
\mu=1-\epsilon(C_{\rm hi}-C_{\rm lo}).
```
This gives (14), including the limiting quarter at $`J=1`$. The two versions of each forward pair have the same weight difference. All positions use the marginals from this experiment.
**Source size for (14).** Use the established [Razborov logical permanent lower bound, 1985](https://doi.org/10.1007/BF01157687), also stated on [p. 1 of the matching comparison](https://arxiv.org/pdf/2507.16105v2#page=1). We need only that matching on the full bipartite board of side $t$ requires superpolynomial positive size in $t$ for all large $t$. By the [linear restriction in the number of flags](https://github.com/amcnamara/research-complexity/blob/2f96ed89f1c5a3b22b2af637fe89772e3ea0d565/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-core/lift.md), the same holds on the cubic host of $`m=180t^2+9t`$ essential flags. A whole-cube test pulls back to the whole old cube with the same cost.

Take $`t=\lfloor v^{1/8}\rfloor`$. The elementary fixed construction at $`K=2`$ uses $`M=O(m^2)=o(v)`$ flags. Its proof allows the larger prescribed $v$ here, with the indicated filler count and $N$ actual edges. Choose the source price and accuracy as in [the converse leading to (11)](gain.md#recovering-positive-separators) for these **actual** $s$ and $`\epsilon`$, increasing the source price to at least $`2m^2`$ if needed. Both the price and inverse tolerance are polynomial in $t$. There must be some pair of weights with hard laws at these parameters. Otherwise (11) on every pair and the AND and OR assembly there give a polynomial positive test on the whole cubic host. A decreasing weight pair is excluded by a weight threshold. The fixed experiment therefore meets the required componentwise bounds. This argument uses no quantitative assertion about the gap between those two weights.
