# Positive separation near an arbitrary reference word

Let $f$ be increasing on $m$ bits with an ordinary Boolean circuit of size $r$ in binary AND, OR and unary NOT. Choose any reference word, writing $H$ for the positions of its ones and $L$ for its zeros. For any nonnegative integer $t$ there is a **positive** circuit of size at most
```math
2^{6t}(m+2)^2(2r+4m^2+4) \qquad (5)
```
that accepts every yes word missing at most $t$ bits of $H$ and rejects every no word with at most $t$ bits of $L$ high.

No sparsity on the other half of either word is required. The reference may have middle weight. In particular the conclusion applies on a Hamming ball, with unknown error positions on both sides. If the reference is chosen after the two laws, the hypothesis still costs only one test on that pair.

This uses the color argument of [Artsemyeu, SparseWindow.lean, lines 727–804](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/SparseWindow.lean#L727-L804) and [the one-sided protocol](https://github.com/amcnamara/research-complexity/blob/efdd66423cd8cb3116d5beb979471a0c4153a591/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-protocol/colors.md). We use **two simultaneous color sets of opposite polarities**, one for missing positions of the yes word, the other for present positions of the no word.

## The two masks

**Correction at $`t=0`$.** If the reference passes $f$, use the conjunction of $H$. Every promised yes contains $H$, and every no omits some bit of $H$ by monotonicity. If the reference fails $f$, use the **OR of the low positions** $L$. A promised yes contains all of $H$ and must add a one in $L$. Every promised no has all $L$ low. This costs at most $m$ gates. The earlier constant-zero rule in the failing case was incorrect even for $`f(x)=x_1`$ at the zero reference. The direct correction and this counterexample were supplied at alignment.

Suppose $`t\ge1`$. Choose a family of at most $`(m+2)2^t`$ maps from $H$ to $`2t`$ colors such that each subset of size at most $t$ has a map injective on it. Take as many independent uniform maps, since one succeeds with probability at least $`2^{-t}`$ by sequential exposure and the union bound over $`2^m`$ sets is strict. Do the same on $L$ with separate colors.

Fix one map on each side. Work on yes words for which the first map is injective on their missing $H$ entries and no words for which the second is injective on their present $L$ entries. At a state $`(A,B)`$ of two color subsets, override the $H$ positions of colors in $A$ to one and the $L$ positions of colors in $B$ to zero. Build a positive circuit with these guarantees.

* On a promised yes word it accepts if **all** $L$ positions of colors in $B$ are zero.
* On a promised no word it rejects if **all** $H$ positions of colors in $A$ are one.

The overridden word therefore remains a yes or a no respectively, by monotonicity. Implement both output polarities of the ordinary circuit with two gates per binary gate, swapping polarities for NOT, and use its true output. Masked bits and their opposites are constants. Use the raw positive rails for unmasked bits. For each unmasked $u$, write $`C_u`$ for the set of **other** positions in its own part with its color $`c_u`$. Substitute for its negative rail the following expression using larger states.
```math
\begin{aligned}
u\in H:\quad &\left(\bigwedge_{w\in C_u} x_w\right)\land G_{A\cup\{c_u\},B}(x),\\[0pt]
u\in L:\quad &\left(\bigvee_{w\in C_u} x_w\right)\lor G_{A,B\cup\{c_u\}}(x).
\end{aligned} \qquad (6)
```
Empty conjunctions and disjunctions have their usual values. The new state adds exactly one color. This orders the circuits acyclically, starting with both sets full.

For a yes word, whenever an unmasked $u$ is low the replacement must be high. In $H$ every other position of the same color is high by injectivity. The enlarged $A$ preserves the yes guarantee. In $L$, either another bit is high or the enlarged $B$ is all low and the next state accepts. Conversely for a no word a high unmasked $u$ requires a low replacement. In $H$, either another bit is low or the enlarged $A$ is all high and the next state rejects. In $L$, every other bit of that color is low by injectivity, and the enlarged $B$ preserves the no guarantee. Thus the substituted rails only help on yes and only hinder on no, as required by the positive circuit in the rails. Induction proves both assertions.

Use the empty state, take the AND over second maps inside the OR over first maps. A yes word has a first map working for every second map. A no word has a second map working for every first map. No circuit checks injectivity on the input. The map pairs, $`2^{4t}`$ states per pair and at most $`2r+4m^2`$ gates per state fit (5), including the final combinations by the spare four gates in its expression. Repeated state references have free fan-out.

## Consequence on laws

For a yes law $Y$, no law $Z$ and reference word $u$, if their directed gap at (5) is at most $`\epsilon`$, then
```math
\mathbb E\,\#\{j:u_j=1,\ Y_j=0\}+
\mathbb E\,\#\{j:u_j=0,\ Z_j=1\}\ \ge (t+1)(1-\epsilon). \qquad (7)
```
Indeed the two exceptional probabilities sum to at least $`1-\epsilon`$ and each exception requires at least $`t+1`$ deviations. Choosing $u$ coordinatewise gives the sum of $`\min\{\Pr[Y_j=0],\Pr[Z_j=1]\}`$ as the left side. The rule also holds on the signs of any one forward component in the native question, using matching for $f$ and one native wire per flag. The ordinary polynomial bound used here is the standard nonuniform consequence of [Hopcroft and Karp](https://doi.org/10.1137/0202019). This use of ordinary computation incurs no actual NOT in the positive test.
