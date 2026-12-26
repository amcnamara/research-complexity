# One mark for several different orders

The two conjunctions can themselves be replaced by **any fixed number of ordered tests**. The orders can disagree arbitrarily. In particular each physical edge can be an OR of two nonnegative weighted thresholds of unrestricted support. A conjunction on a subset is the special case where the quota is the size of the subset. The edge as a whole need not admit any order.

In [the graph problem (1)](unions.md) let each edge be $`\bigvee_{\ell=1}^d f_{e,\ell}`$ for fixed $d$. Each component is increasing and has its own order of the $`bm`$ positions in which moving a one to an earlier vacancy never destroys acceptance. Pad with zero components if necessary. All original outside costs apply. Then $`bm\le Q/4+o(Q)`$.

## Counting the original edges

Assume the same fixed excess $`\delta Q`$ as in [the physical count](unions.md#common-restriction-and-physical-count). Use [the comparison probes](unions.md#the-comparison-used-here), with the same product density $p$. Let

```math
t_0=\lceil 64(\log_2 n)/p\rceil,\qquad L=\lceil4k/p\rceil .
```

Here $`t_0=o(k)`$, since $`k=\Theta(\sqrt m)=\omega(\log n)`$. In any one order let $`X(t)`$ count the ones of $X$ in the first $t$ positions. If $`X(t)\le N(t)`$ for every $t$, acceptance of $X$ implies acceptance of $N$ for that component. Indeed the $h$-th one of $N$ is at or before the $h$-th one of $X$. Move the ones of $X$ in sequence from first to last to these destinations. Each strict move has a vacant destination because the earlier destinations are strictly earlier and the later sources are still later. Add any leftover ones of $N$.

For a fixed word $i$ to be transformed, simultaneously in every order and under every affine map of that word, with probability $`1-o(1)`$,

```math
N(t)\ge R^\phi(t)\ge pt/2\qquad(t_0\le t\le bm). \qquad (12)
```

Each of at most $`dQ m^2 bm`$ comparisons has mask failure probability at most $`\exp(-pt_0/8)`$ by a binomial lower-tail bound. The estimate is uniform over the final choice of support and pivot.

Set aside an edge if **any** component accepts a set of size at most $k$ entirely after position $L$ of its order. It accepts $N$ by (12) and prefix dominance. For each remaining edge list all words touched by the first $L$ positions of any of its orders. Omit from consideration as positive probes the words on more than $`m^3`$ lists. This leaves all but at most $`mdQL/m^3=o(Q)`$ positions. On inputs with at most $k$ ones within one remaining word, a passing edge not set aside must be on that word's list. Thus at most $`m^3`$ such edges pass. Count as usable those occurring in a clique on any such input. The [same set-pair count](unions.md#common-restriction-and-physical-count) gives at most $`(1/4+o(1))Q`$ usable **physical edges**, however many of their components pass.

## When one first position suffices

In each component's own order consider the following class of settings

```math
X(t)\le 1\quad(1\le t\lt t_0),\qquad
X(t)\le pt/2\quad(t_0\le t\le bm). \qquad (13)
```

For a usable edge, if **any** component accepts any setting in (13), select one such component and mark its first position. Otherwise give the edge no mark. All choices are made before sampling. Under (12), having that one marked bit in $N$ guarantees acceptance of the selected component, by comparing all prefixes with its witness. In particular, this can supply an alternative to a *different* component that passed on $P$.

Exclude all marked positions from the candidate lost positions. At least $`\delta Q-o(Q)`$ candidates remain in eligible words. For any such candidate $x$ form a list of sets of other positions.

1. For each usable component in which $x$ is not first, include the positions earlier than $x$ in its order.
2. For each usable component in which $x$ is first, if the physical edge has a mark, include the singleton consisting of that mark. It differs from $x$ by construction.

For some candidate $`x=(i,j)`$ there are only $`O(1)`$ orders of usable components in which it is first, and the list satisfies [the earlier-set estimates (3)](https://github.com/amcnamara/research-complexity/blob/27a0ed9d174b4f045d634b5c5621c76ae491f3fa/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-threshold/compensation.md). To see this, the total number of first positions counted with multiplicity is at most $`dQ`$. The cost of the ordinary earlier sets summed over all candidates is $`O_p(dQ)`$ by [the rank count](https://github.com/amcnamara/research-complexity/blob/27a0ed9d174b4f045d634b5c5621c76ae491f3fa/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-threshold/capacity.md#choosing-one-lost-coordinate), normalizing the two incidence counts by their cutoffs. Each first position contributes at most one extra singleton, of bounded log cost and bounded normalized costs. Average the sum, including the count of first positions, over the candidates. The list for the chosen position has at most $`dQ`$ sets. The cited estimates allow this fixed factor, since only the large-set union bound uses the full list size and $`dQm^2\exp(-\Omega_p(c))=o(1)`$.

By [simultaneous compensation](https://github.com/amcnamara/research-complexity/blob/27a0ed9d174b4f045d634b5c5621c76ae491f3fa/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-threshold/compensation.md#joint-choice), with positive probability the mask and sampled image admit $`S,a`$ for which a constant fraction of multipliers in $`\phi_s(y)=j+s(y-a)`$ gain a member of every listed set in $`N\setminus P`$. Subtract the $`o(1)`$ failure probability of (12). This fixes $`S,a`$ before the last choice of multiplier.

## Handling a component that loses its first bit

For every usable component starting at $x$, the sparse positive $P$ itself satisfies (13) for all but $`o(1)`$ of the multipliers. The position $x$ is always present. Each other point of $S$ is uniform on the other $`m-1`$ positions of word $i$ under uniform $s$. In particular

```math
\mathbb E_s[P(t)-1]\le \frac{kt}{m-1}.
```

The chance of an extra hit before $`t_0`$ is at most $`kt_0/(m-1)=o(1)`$. Divide the longer prefixes into ranges $`T\le t\lt2T`$ with $`T=2^h t_0`$, truncating at $`bm`$. A violation in one range forces more than $`pT/2-1\ge pT/4`$ extra hits at the endpoint $`\min(2T,bm)`$. Markov's inequality bounds its probability by $`8k/(p(m-1))`$. The sum over $`O(\log n)`$ ranges is $`o(1)`$ because $`k\log n/m=o(1)`$. There are only $`O(1)`$ first-position components at $x$. Choose a multiplier satisfying these requirements and all earlier gains.

Now take a passing clique on $P$. The set-aside edges pass on $N$. Every other edge in it is usable. Choose any passing component of that edge.

* If $x$ is not first, move its one into a gained earlier position and use monotonicity.
* If $x$ is first, this component passes on a setting satisfying (13), namely $P$. Thus this physical edge has a mark. The singleton requirement puts that mark in $N$. The selected component passes there by (12) and prefix dominance.

In both cases the same physical edge passes on $N$. This contradicts the graph comparison. There is no need to preserve the identity of its accepting component.

## Combining the hypotheses

The extra disjunctions in [the shared-list bound](shared.md) and [the width bound](width.md) can still be included. Use all $d$ original orders in the first set-aside test, then include words of the original short terms in the lists exactly as there. Replace $`D_0`$ by $`m^2(dL+M)`$, still polynomial in $m$. Count the original cliques before shortening. Treat the OR of all extra singleton terms after shortening as one additional ordered component, and include any empty term as a constant. Use these updated components for (12), (13) and the marks. The original orders remain among them, so (12) still covers the original first set-aside rule. Discard the positions of too many short extra incidences as in the shared-list argument before averaging. Avoiding their chosen companions loses another $`o(1)`$ fraction of multipliers. The proof then restores the original clique as in [the interval argument](width.md#applying-the-shortened-lists-together).
