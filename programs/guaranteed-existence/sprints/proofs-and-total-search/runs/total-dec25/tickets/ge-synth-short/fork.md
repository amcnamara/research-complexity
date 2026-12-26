# Three signed terms per occupancy gate

**Candidate on the unchanged formulas.** I used the [definitions and projections](../ge-surplus-short/projection.md) at `4ff6560c024fdab7759817a3a2e27590f3c28360` and [the signed numerator and root reciprocal](../ge-surplus-short/prices.md) at `36184e3fa6577e02d6f9cb1c0a18405e9f702eee`. The alternative below replaces just the calculation of the occupancy discrepancy. It proves the following costs for one real list per formula, with $`n\ge3`$ and balanced trees as there. Degree includes the whole source. All inputs remain independent.

| Formula | Absolute mass | Degree at most | Support after merging |
| --- | --- | --- | --- |
| Dense with occupancy $`D^+`$ | $`3n^2+6n-3-2/(n+1)`$ | $`3n+1`$ | $`(6n^3+12n^2-9n)2^{n-1}`$ |
| Sparse with occupancy $`S^+`$ | $`38-2/(n+1)`$ | $`n+7`$ | $`73n2^{n-1}`$ |
| Same exact triples on $`42n`$ inputs | $`69-4/(n+1)`$ | $`n+8`$ | $`133n2^{n-1}`$ |

In particular the sparse unpadded list improves on the previous $`28+16n/(n+1)`$ and $`n+10`$ at the expense of greater support than $`67n2^{n-1}`$. The new minimum claim concerns a **local** identity only. The support lower bound and the graph choice are separate from this calculation.

## One hole with any binary tree

For a gate with independent output $z$ and child reports $a,b$, the three violations are $`a(1-z), b(1-z), z(1-a)(1-b)`$. Let $U,V$ denote the actual ORs of the leaves below its children, without reference to reports. With $`p\lor q=1-(1-p)(1-q)`$ use

```math
\begin{aligned}
 (U\lor V)-z
 &= (1-b)(U-a)+(1-U)(V-b)\\[0pt]
 &\quad +a(1-z)+(1-a)b(1-z)-(1-a)(1-b)z .
 \qquad (1)
\end{aligned}
```

This is a polynomial equality. The only actual subtree value multiplying a recursive call occurs as $`1-U`$, a **single conjunction of negative leaf literals**. The other multiplier is a single negative report literal. Each child call appears once. A leaf reports itself and costs zero. Every emitted term is a legal signed unit with its guards in disjoint sibling subtrees. There is no assumption that the parent, either child, or any ancestor reports honestly.

For $h$ leaves, $w$ marks, true occupancy $Q$ and root report $y$, this gives $`Q-y`$ in $`3(h-1)`$ terms. A term at a fork with $k$ leaves below it uses at most three local bits and $`h-k`$ outside bits from disjoint siblings. Hence degree is at most $`h+1`$. To compute $`w-y`$ add the $`\binom h2`$ first-mark terms for $`w-Q`$ from [Tripodo, Proposition 14](https://hexagonmath.org/pdf/2611.01187v1#page=6), also the line identity in [Braulov, Filmus and Smal, Lemma 2.8](https://arxiv.org/pdf/2612.37676v1#page=8). The latter paper's prefix encoding also has explicit local exclusions and a final positive unit. A hole here has neither a root unit nor a clause forbidding two true child reports.

**Local optimality.** Allow every refinement of any gate failure or leaf pair in this hole, with arbitrary real signs and degree. For each failure choose an input on which it is the only violation.

* For a pair, mark exactly its two leaves and report truthfully. Then $`w-y=1`$.
* For a child true and parent false, mark one leaf under the chosen child. Set the path up to that child true, all other reports and leaves false. Then $`w-y=Q-y=1`$.
* For a parent true and both children false, use no marks. Set precisely this parent and its ancestors true. Then $`w-y=Q-y=-1`$.

Each test needs at least one unit of mass and one term from its own violation. These groups of terms are disjoint, since one term cannot fire on two tests with distinct sole violations. This proves exact local minima $`3(h-1)`$ for $`Q-y`$ and $`\binom h2+3(h-1)`$ for $`w-y`$, for both support and absolute mass. A global proof of one can couple many holes and need not contain this local subidentity.

## Restoring the surplus identity

On $`2n`$ rows and $n$ holes let $`y_j`$ be the actual input bit at root $j$ and $`r=\sum_j y_j`$. Add the discrepancy terms to the usual signed count of empty rows plus hole excess minus row excess. It now equals $`2n-r`$ on **every** input. On dense rows keep the previous partition of the all-negative leaf test at the first true internal output in children-first order, with the all-zero case charged to the root unit. All row terms have degree at most $`2n-1`$. In the sparse case the empty triple is already a source. Before including the discrepancies the counts are $`3n^3`$ dense and $`23n`$ sparse.

Use the parent's reciprocal (11). It can also be obtained from the integral in Proposition 14 by setting the empty-hole factors to $`1-y_j`$ and collecting in the **positive** basis before charging anything.

```math
 \frac1{2n-r}
 =\int_0^1 u^{n-1}\prod_{j=1}^n \big(u+(1-u)y_j\big)\,du
 =\sum_{H\subseteq[n]} b_{|H|}\prod_{j\in H} y_j,
 \qquad b_k=\frac1{2n\binom{2n-1}k}.
 \qquad (2)
```

The sum of the nonnegative coefficients is $`1/n`$ by setting all reports to one. Restricting one report to zero gives $`1/(n+1)`$. These are coefficient sums for a multiplier, unrelated to positivity of the complete proof. One must first pay for $`Q-y`$. A single marked leaf under a false root already disproves the uncorrected substitution.

For the two plus formulas the new numerator count $P$ is the old base count plus $`3n(h-1)`$ with $`h=2n`$ or six. For the padded formula branch at the designated pad on every binary source in (1) or the pair terms. There are $`21n`$ pairs and $`10n`$ binary gate violations. This gives $`P=69n`$. The formula still has $`11n+31n`$ inputs and maximum occurrence eighteen. In particular the upper construction works for every choice of the $`31n`$ independent pad bits.

## Counting products

For one hole only the three terms emitted at its root test that root before multiplication. Of these, two require zero and one requires one. After padding there are four requiring zero and one requiring one. Each root-free term costs $`1/n`$ and uses $`2^n`$ products. The same price holds on a term fixing a positive root, since duplicate positive multiplications merge with the same sign. A term fixing a negative root costs $`1/(n+1)`$. Either kind with a root uses $`2^{n-1}`$ products after merging. Writing $`c=2`$ unpadded and $`c=4`$ padded gives

```math
 M=P/n-c/(n+1),\qquad J=(2P-(c+1)n)2^{n-1}.
```

To see there is no further merging, first remove all root literals of the **hole** trees. Within a hole every nonroot term and every pair term is unchanged and identifiable by the private tests above. For balanced trees here both children of the root are internal. The root terms have distinct patterns confined to these children, while every other hole term tests at least one descendant below them. Distinct holes use disjoint nonempty local tests. Row terms touch more than one hole, and within a row the marked pair or the empty case and its first true output identify the term. The new pad signs distinguish the two copies where applicable. Restoring roots now identifies exactly the remaining subset of (2). The displayed counts follow.

Degree grows by at most $n$ for (2) and one for padding. The maximum magnitude is $`b_0+b_1=1/(2n-1)`$, attained on a positive root multiple since $`b_k`$ is nonincreasing over the needed range. The common denominator divides $`\mathrm{lcm}(1,\ldots,2n)`$ by expanding the integral. The unmerged terms from a single leaf-pair numerator alone exhibit all $`b_k`$. Evaluating their multiplier at zero through $n$ true reports then forces divisibility by $`n,\ldots,2n`$, enough to give that entire least common multiple. Thus every rational coefficient needs at most $`O(n)`$ bits, with $`O(N)`$ bits per full mask on $N$ inputs. Direct multiplication, sorting and merging take $`2^{O(n)}`$ bit operations given the graph.

## Checks

[The implementation](fork.py) loads the pinned [parent generator](../ge-surplus-short/prices.py) after checking its digest. It retains the board, leaf numerator, reciprocal and exact squared-residual test. It replaces the hole correction and explicitly splits the selected binary sources. The local enumeration covers all 64 ordered shapes with two through six leaves and 93,896 assignments, including malformed reports and the private tests. On cyclic example boards it checks the three rows of the table from three through six holes. At three and four holes the cleared mean squared residual is zero on the full cube, including the padded instance with 168 inputs. This tests identities without asserting expansion of those examples.

[Fork.lean](Fork.lean) proves (1), recursion on arbitrary reported trees and its count. All three declarations report only `propext` and `Quot.sound`. Source containment, optimality, the final multiplication, counting and the analytic evaluation are hand arguments. No independent review is claimed.
