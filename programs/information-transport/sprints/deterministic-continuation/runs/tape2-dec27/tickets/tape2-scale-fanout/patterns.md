# A two-sided count when each proof sees at most one free pin

Use the [fixed eligible pins](matching.md#which-pin-can-matter-at-which-address) of a minimum graph and one pair. A large matching between addresses and pins need not produce many answers. There is a second graph, this time on **pins only**, that isolates a case where polynomial growth has an exact structural test. The test permits arbitrarily many readers of a single primary input or internal wire. Both signs of a pin in the unfolded graph are allowed.

## Keeping interacting pins fixed

Choose a target bit for each address, necessarily one outside $T$ and arbitrary on $T$. Join two distinct eligible pins if a relaxed proof of the target at **some one address** visits both. This uses the same two flags as in [the block test](blocks.md), with separate pin labels. With a vertex cover $R$ of this graph, fix decisions on $R$ in all possible ways. There are $`2^{|R|}`$ branches. For instance one may take the endpoints of a maximal matching. Only a logarithmic cover will be needed for the polynomial equivalence.

In each branch, **every proof of a target visits at most one distinct remaining pin**. A repeated visit to the same pin is permitted. The following analysis also works directly on any subfamily obtained by fixing pins for which this proof condition holds. One can test it after the restrictions, allow different targets in different branches, or split on another interacting pair until it holds. An upper bound by a sum over branches requires covering all supported choices. Any single branch suffices for a lower bound.

At one address the event of attaining the target is now exactly a disjunction of constants and literals in the remaining pin decisions. Indeed every actual success has a proof. If none of the remaining pins is visited, this proof succeeds throughout the branch. Otherwise it still succeeds whenever its single free decision has that value. For an explicit description, test proofs using no free pins, then for each free pin and each decision test proofs that may use only that pin, **consistently** at the chosen value. A forbidden pin blocks the request through that pin. These are ordinary bottom-up gate rules on the two possible requested bits. This description does not assume that a relaxed proof with incompatible decisions can be replayed.

Support is therefore simple. Each off-slice disjunction must be false. A true constant or conflicting requirements make the branch empty. Otherwise these rows fix some more decisions, leaving a product of free binary choices. Every remaining point of that product gives a supported answer. Substitute the forced choices in the terminal tests and forget constant rows. Each remaining terminal row fails to attain its chosen target on a nonempty subcube $`B_w`$ of the free choices, given by setting **all** its literals false. Different rows may have opposite requirements on the same pin.

## Counting subcube membership patterns

Let $M$ be the number of distinct answers of a nonempty branch. For a free choice vector $x$ the answer is determined exactly by the set

```math
 P(x)=\{w:x\in B_w\}.
```

Make a graph on the remaining rows by joining intersecting subcubes. Write $`\mathcal Q`$ for its inclusion-maximal cliques, including just the empty clique if there are no remaining rows. For each $`Q\in\mathcal Q`$ make a bipartite graph between $Q$ and the free pins. Join $w$ to the pins fixed in $`B_w`$, ignoring which sign is required. Let $`H_Q`$ be the number of inclusion-maximal independent sets of this bipartite graph. Put $`p_*=\max\{|\mathcal Q|,\max_Q H_Q\}`$. Then

```math
 p_*\le M\le \sum_{Q\in\mathcal Q} H_Q\le p_*^2 . \qquad (21)
```

Here are both lower bounds and the covering argument.

1. Every $P(x)$ is a clique. Any clique has a common point, since pairwise compatibility prevents opposite requirements at each pin. This is the [Helly property for subcubes, Johnson and Markström, page 2](https://arxiv.org/pdf/1110.4283v1#page=2). A maximal clique $Q$ is therefore exactly some $`P(x_Q)`$, giving $`M\ge|\mathcal Q|`$.
2. On $Q$ all signs agree with $`x_Q`$. Relative to it, flipping an arbitrary set $J$ of the free decisions deletes exactly the union of their neighborhoods in $Q$. All these flips are legal because the surviving choices form a product. Thus the number of projections $`P(x)\cap Q`$ equals the number of different neighborhood unions.
3. That number is $`H_Q`$, the standard [neighborhood union identity, Vatshelle, Theorem 3.5.5](https://scispace.com/pdf/new-width-parameters-of-graphs-579q8o70bm.pdf). For a union $U$ take all pins whose neighborhoods are contained in $U$ and the rows in $`Q\setminus U`$. They are independent. Every omitted pin meets those rows, and every omitted row has a neighbor among the included pins, so this is maximal. Conversely in any maximal independent set the chosen rows are exactly the complement of the chosen pins' union and the pins are all those allowed by the rows. This proves the bijection and $`M\ge H_Q`$.
4. Every pattern is contained in some maximal clique $Q$. It is then equal to its own projection there. Counting those projections over all $Q$ proves the upper bound.

The cut in step 2 is specified by the actual rows and pins. There is no minimization over a graph decomposition as in [Boolean-width of graphs, Bui-Xuan, Telle and Vatshelle](https://www-npa.lip6.fr/~buixuan/files/BTV_boolw.pdf). No tractable computation of the graph counts is assumed.

## Consequences for one graph

Give empty branches parameter zero. With $`P_*`$ the largest $`p_*`$ over the branches and $`\mathcal V`$ the family of supported answers of this pair,

```math
 P_*\le |\mathcal V|\le 2^{|R|}P_*^2 . \qquad (22)
```

Thus for $`|R|=O(L)`$, polynomial growth of both graph counts throughout the branches is **necessary and sufficient** for polynomial growth of the distinct answers. When this holds uniformly across pairs there are only polynomially many pairs to combine. Equally, with any number of fixed pins, a single branch with either count superpolynomial certifies superpolynomial variation. For the completion implication use a common polarity for the original two groups.

This gives an alternative to assuming a cover. Fix the target convention and consider a pair with $`M'=|\mathcal V|\gt1`$. Either there are at least $`(\log_2 M')/4`$ **disjoint pairs of pins** each visited together in a relaxed target proof, or the endpoints of a maximal matching supply a cover with $`|R|\lt(\log_2 M')/2`$. In the latter case one branch has $`p_*\gt (M')^{1/4}`$ by (22). The proofs for the disjoint pairs may occur on different rows. No claim is made that large disjoint collections suffice. For superpolynomial variation one must also evade the [address matching and clique tests](matching.md).

For the [surviving high primary pair](scratch.md), fix just the $y$ decisions first. At each nonexceptional low terminal row the masks with all $`p_i`$ pins untouched and with all forced high both give one, before imposing support. Thus if a zero is possible there, every proof of that zero must visit **at least two distinct pins** of $`p_i`$. Otherwise one endpoint agrees on every pin it visits. Choosing one as the target can still work. In that case a nonempty zero subcube before imposing support has to require at least one pin of each decision, excluding both constant endpoint vectors. Subsequent off-slice restrictions can remove one of these requirements.

## Tests against overcounting

* In [the minimum graph (9)](comparison.md), keep the guard intact and $d$ clamped low. Every positive proof visits at most one of the remaining $l$ eligible term pins. All nonconstant exceptional subcubes are compatible with clamping them all. Private rows give $`H_Q=2^l`$ for the single maximal clique. With the guard pin clamped as well the count falls to one.
* In a signed row system on $r$ free pins, take the target predicate at row $i$ to be $`x_i\lor\bigvee_{j\ne i}\neg x_j`$. For $`r\ge2`$ the exceptional subcubes are disjoint single points. There are exactly $r+1$ patterns. Counting arbitrary unions of signed neighborhoods without respecting compatibility would give at least $`2^r`$, since each positive literal reaches its own row alone.
* Conversely split the pins into $b$ groups of $t$ bits. Have one exceptional subcube for each group and each of its $`2^t`$ values, specifying that value on that group alone. A pattern picks one row per group. There are $`2^{bt}`$ maximal cliques and exactly as many patterns, while every $`H_Q=2^b`$. For $`b=\lfloor\sqrt L\rfloor`$ and $`t=\lfloor L/2\rfloor`$ this is superpolynomial with only polynomially many rows and every within-clique count subpolynomial. Thus neither count in (21) subsumes the other at the scale in question.

The last two systems test the combinatorics. No embedding of either in a prescribed minimum core is claimed. The finite [checks](patterns.py) also compare (21) with direct membership patterns for small families of subcubes.
