# The proof can change with a small challenge

This is the main sufficient test. The premise is local to each successful lift. It does **not** require one proof, or one distribution on proofs, to avoid every troublesome set. It still produces a single polynomial positive decision circuit. Use the standing ordinary hypothesis, [the fixed layout](reserve.md), [the block compiler](blocks.md) and [the menu and guards of the product test](product.md). As with the latter test, ordinary size by itself has not supplied the premise.

## Statement

Fix constants $`\eta,A,C,L_0\gt0`$ with $`\eta`$ independent of the order. Write

```math
m=\lceil(1+\eta)g\rceil,\qquad W=2^{A\sqrt L},\qquad L=\log_2 r .
\qquad (32)
```

Use one signed entry that rejects every required false graph at $q$. It and the polynomial menu of zero sets $J$ are fixed before drawing the old word and lift. Require an event of probability $`\rho\ge N^{-L_0}`$ on which the following holds.

For **each** challenge $I$ of at most $m$ old zero coordinates there are a proof and compatible choices of $`c\in x`$ and $`J\cap x=\varnothing`$. As in (21), $`z_i`$ is the number of distinct negative leaves in group $i$ of that proof. Put $`u_i=z_i/d`$ on $`i\notin x\cup J`$ and zero elsewhere. Require

```math
\sum_i u_i\le W,\qquad
\frac{\binom{d-1-z_c}{g}}{\binom{d-1}g}\ge N^{-C},\qquad
\prod_{i\in I}(1-u_i)\ge N^{-C}.
\qquad (33)
```

Equivalently one may challenge arbitrary indices, since high indices can be discarded. There can be many fully read zero groups **outside** the challenge. There is no price condition on the dummy or reserve negatives. All actual gates of the entry and any bypass rule count. The number of challenges stays out of the gate bill because no circuit implementing a proof selector is used.

**Conclusion.** A polynomial positive answer rejects every old false word through $`a+g`$ and accepts mass at least $`\rho/4`$ of the original old law. It lifts with zero negative price and accepts at least this mass on the same physical law, including with unrestricted use of the positive decoder. The polynomial degree depends on the fixed parameters and size bounds, never on the old weight or subfamily.

The single proof of (21)–(22) satisfies (33) after changing $C$ by a fixed factor. Use $`u_i\le-\ln(1-u_i)`$ and partition the challenge into constantly many sets of size at most $g$. In particular the test includes the supervisor's [high-group (3)](https://github.com/amcnamara/research-complexity/blob/dba267d51c68418f8320fc62b7e5bc662e732fc4/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/reports/high_group.md) whenever it is inverse polynomial with boundedly many exceptions on an inverse-polynomial event.

## A tree for the analysis only

Fix one successful lift and select one response to every challenge **before** the random partition. Write $`u_i(I)`$ for its fractions. Assign old indices independently to $B$ uniform blocks, where

```math
B=\left\lceil(8gW)^{\,2+3/\eta}\right\rceil .
\qquad (34)
```

This satisfies (14). Call an erasure $E$ of at most $g$ blocks bad for this lift if none of the chosen responses has

```math
\prod_{i\in E}(1-u_i(I))\ge N^{-C}/2.
\qquad (35)
```

If $E$ is bad then for **every** $`I\subseteq E`$ with $`|I|\le m`$ we have

```math
\sum_{i\in E\setminus I} 2u_i(I)\ge 1 .
\qquad (36)
```

Indeed on $I$ the product is already at least $`N^{-C}`$. On fresh positions the product is at least one minus the sum of the fractions. A sum at most half would suffice.

Build a weighted tree of depth $`m+1`$. A prefix records the set $I$ of labels used so far. Branch to each fresh label $i$ with weight $`2u_i(I)`$. A path has the product weight. Outgoing weight is at most $`2W`$, so total leaf weight is at most $`(2W)^{m+1}`$. For a bad erasure the paths lying wholly in it have total weight at least one by (36) and induction. Every path uses distinct labels. For any fixed set of at most $g$ block **indices**, a path lies entirely in their union with probability at most $`(g/B)^{m+1}`$. This uses the independence of the tree from the partition, with no independence required between paths. Thus

```math
\Pr[\text{some bad erasure}]
\le (B+1)^g (2gW/B)^{m+1}=o(1).
\qquad (37)
```

For example put $`t=m+1`$ and $`Z=8gW`$. The right side is at most $`2^g4^{-t} Z^{t-(2+3/\eta)(t-g)}`$, and $`t-g\ge\eta g`$. The degree stays fixed because $`\eta`$ is fixed. [Tree.lean](Tree.lean) verifies both path-weight inequalities and the fresh-position product bound.

## Turning the witnesses into gates

Fix one partition with success and no bad erasure on at least $`\rho/2`$ mass. As in (23), the set of old words on which this has conditional probability at least $`\rho/4`$ has mass at least $`\rho/4`$. At **each** erasure, for each such good lift, choose a response meeting (35). This choice can vary with the erasure and lift. It precedes the random marks and live positions of the copy.

Use exactly (24)–(25). For the selected pair of guesses, survival given this lift is at least $`N^{-2C}/2`$. Sum over the $P$ fixed compatible-or-incompatible pairs as in (26). Per retained word, at every erasure separately, a random copy accepts with probability at least

```math
\theta'=\rho N^{-2C}/(8P).
\qquad (38)
```

With $`Q=(B+1)^g`$, fix at most $`\lceil(r+1+\ln Q)/\theta'\rceil`$ copies per erasure. Every retained word passes every erasure OR for some joint choice, by the same union bound as (26). Each copy with honest outside signs rejects every required false word by the **same** clipped-weight and high-group completion. The copy uses the entire supplied DAG. There is no circuit branching over paths of the weighted tree. Pay (16) with these copy and guard costs, then the reverse lift. All exponents are fixed. This also permits an independently chosen entry from a fixed polynomial list in each response, multiplying the number of guess pairs and charging all selected copies.

In particular a family satisfying this premise for every nonempty adversarial subfamily would give the full matching condition of [TABLE at 09cc567bc](https://github.com/amcnamara/research-complexity/blob/09cc567bc1357a7ca59983b40f09c85052048c43/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-terminal/fiber.md) with the [corrected projection](reserve.md#correction-to-the-earlier-reserve-estimate). Conversely a positive band on the physical order gives the test trivially. This is a family implication involving a new sufficient proof condition. It does not derive the condition from ordinary size.

## Why changing proofs matters

Use the anchor family in [pairs.md](pairs.md#test-and-adverse-law). Set $`m=2g`$ in (32). Take $`4g`$ disjoint batches of $`b_0=\lceil L^2\rceil`$ choice pairs each. There is room since $`4g b_0=o(v)`$. Start with the sound positive decision there. AND into it the test that at least $`2g`$ of the batches pass. In a batch require for each pair that at least one of its two anchor links be certified absent. For an old link test this by the threshold of $d$ genuine negative leaves in its physical group. Pay all these thresholds and the batch gates, for example $`O(rD^2+r^2)`$ additional gates. The positive decision may still use the full count decoder.

On every low lift each pair has exactly one low link, with exactly $d$ available negatives there. Every proof of the new DAG has to request all $d$ in each such group in at least $`2g`$ batches. For a challenge of size $`2g`$ choose $`2g`$ untouched batches. This gives (33) with $`J=\varnothing`$, both probabilities one, and total normalized price $`2g b_0`$. No high negatives are used. By contrast no one proof meets the earlier product condition on inverse-polynomial mass, even with any polynomial menu of fixed zero sets. A compatible menu set covering the paid zero groups of even **one** batch predicts all $`b_0`$ independent choices there. Union over the menu and $`4g`$ batches gives at most $`\mathrm{poly}(N)2^{-b_0}`$ mass. All other menu choices leave a fully blocked zero, giving product zero.

In fact with $`J=\varnothing`$ every distribution on proofs has average full-read probability at least $`1/2`$ across the $`4g b_0`$ low links. Even the sum of the largest $g$ such probabilities is at least $`g/2`$. Replacing (33) by a small sum of the largest marginal risks would lose this example. The extra batch requirement is an intentional implementation control. The function on this family can dispense with it.

On the other adverse law (5), a response to the challenge of all $g$ missing host edges alone provides the survival factor needed in (27). The proof of (27) used the unguessed zero product only on those edges, so its obstruction for short lists representing all surviving origins remains valid also for (33).

## Why the excess over the gap appears

For the step from point challenges to a partition, the analogous statement with **exactly** $g$ challenged labels can fail with the *same menu and entry*. Take $`J=\varnothing`$ and large $g$. Here is a family of sets of blocked zero groups. Think of a hit as a fully requested group, so $`u_i`$ is its indicator. Let $A_0$ be a set of $`u=g^3`$ indices. For every $`(g-1)`$-subset $S$ of $`A_0`$ assign a different unordered pair $`\{b_S,c_S\}`$ of further indices outside $`A_0`$. Use all pairs on the largest set of size $l$ satisfying

```math
\binom l2\le\binom u{g-1}.
\qquad (39)
```

Give leftover subsets separate new pairs. The number of indices and edges below is $`2^{O(g\log g)}=r^{o(1)}`$, whereas $`\log l=\Omega(g\log g)`$ by $`\binom{u}{g-1}\ge(u/(g-1))^{g-1}`$. In particular $l$ exceeds every block count in (14) eventually.

Use the following possible blocked sets as responses.

* For each $S$, take both $`(A_0\setminus S)\cup\{b_S\}`$ and $`(A_0\setminus S)\cup\{c_S\}`$ as separate options.
* For every $g$-subset $T$ of $`A_0`$ take $`(A_0\setminus T)\cup\{b_S:S\subset T,\ |S|=g-1\}`$.

No $g$ indices hit all options. If all $g$ lie in $`A_0`$, their second-type option avoids them. If $`g-1`$ lie there, choose their pair and the first-type option avoiding the remaining index. If at most $`g-2`$ lie there, more than $`\binom g2`$ different sets $S$ extend those indices, since even one free choice gives at least $`u-g+2`$ extensions. The remaining indices cannot contain both endpoints of every distinct corresponding pair. Again a first-type option avoids the challenge.

On the other hand for every $S$, the $`g+1`$ indices $`S\cup\{b_S,c_S\}`$ hit all options. For the second type either $`S\setminus T`$ is nonempty or $`b_S`$ is included. In every partition with fewer than $l$ blocks, two of the $l$ pair vertices share a block. For their $S$, the hitting set thus lies in a union of at most $g$ blocks. All products (35) vanish on this erasure.

To realize these options on the same physical layout, take any fixed old true word with sufficiently many zero coordinates, for example one isolated clique. Assign the indices to distinct such zeros. Require the positive clique edges and the OR over options of the AND of their absence tests at threshold $d$. There are polynomially many paid gates. On the lifts of this word the normalized costs of each response are at most $u$, fitting (32) for a fixed $A$. No high negatives are used. This proves a barrier for the **partition lemma** with a fixed menu. Another menu could simply fix all the zeros in this example. This does not separate the family-level existence questions.

[Path and challenge checks](challenge.py)
