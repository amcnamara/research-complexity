# What full matching soundness buys in a signed proof exchange

SIGN · neg-dec25 · 26 December 2026 · [reuse](../../../../../../OBLIGATIONS.md) · [matching circuit and obstruction](obstruction.md)

**Result.** Full soundness lets us ignore **all positive overlap on private rows** and pay only an exponential factor in the number of repeated core rows, without recording their identities. For one complemented gate we can also replace all its negative rows by the distinct tests that obstruct recombination. But the obstruction can still have exponential cost at a single gate, even with zero row overlap and only one NOT.

## Model and bound

Use the [board and switch words](obstruction.md#inputs-and-switches) with $n$ core labels and $N$ input bits. Use a core of maximum degree four with at least $`n/20`$ crossing edges at every cut with between $`n/3`$ and $`2n/3`$ core labels on one side. The two private labels on each edge are separate from the core. The construction below gives bipartite cores satisfying this assumption. Use the [parent law and gate convention](https://github.com/amcnamara/research-complexity/blob/afe0a2195debf4deb4561b6d858189b0908a9134/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign/proof.md#one-distribution-for-unrelated-trees). Mark each edge independently with probability one half, keep only the isolated marks to form a matching $M$, then switch a uniform subset of $M$. Denote the law by $`\mu`$.

Take any deterministic total perfect matching DAG of size $s$ on this board with one gate $`z=\neg G`$, two-input AND and OR, free constants, arbitrary sharing and depth. Take any subset of the switch words of mass $`\eta`$. For each word $X$ in this subset choose one accepting proof and mark one occurrence whose positive input leaves inside use between $`n/3`$ and $`2n/3`$ distinct core rows. The notation $X$ here denotes the actual board, without the hidden marks used to sample it.

View each occurrence of $z$ as a demand for the same bit, stopping there for now. The rest of the proof uses only positive gates. All selected entries of $X$ occur positively, since a missing entry could be deleted without spoiling any positive leaf or any demand for $`G=0`$. Thus such a mark exists by descending through children with more than $`2n/3`$ positive core rows and finally taking a largest child. Its subtree cannot be inside the negative justification, which has no positive leaves. Write $`I_X,O_X`$ for the **sets** of positive entries inside and outside the mark. Count a core row once if both sets use it. Suppose each chosen proof has at most $t$ such rows. Allow unlimited positive overlap on private rows and arbitrary multiplicities everywhere.

For each original marked gate label, form a graph on the words using that label. Include input and constant labels if necessary. In the direction from $X$ to $Y$ the hybrid board is $`I_X\cup O_Y`$. Call this direction blocked if at least one retained piece demands $z$ and

```math
G(I_X\cup O_Y)=1.
```

Add an undirected edge if either direction is blocked. Let $K$ be the sum of the chromatic numbers of these graphs. **One class** below is an independent set at one original label. In such a class every positive hybrid contains a perfect matching. Indeed, replace the marked occurrence in the context from $Y$ by the proof piece from $X$. Every positive leaf survives. If required, there is a single valid value $`z=1`$ on the hybrid, with a fresh justification of $`G=0`$ available to all consumers. Induction gives acceptance and full soundness gives a perfect matching. Proof substitution never treats two occurrences of the same Boolean signal as independently assignable.

The resulting inequality is

```math
\eta\le K\,4^t\exp(-\gamma n),
\qquad \gamma=\frac{3}{8\cdot128\cdot43\cdot20}. \qquad (1)
```

A concrete upper bound on $K$ uses **distinct input addresses**. For each proof demanding $z$ fix one proof of $`G=0`$ on its board and reuse it for every demand. A blocked direction must set at least one of the tested zero bits of a demanding piece to one. Otherwise the chosen false proof would remain valid. Assign the direction to one such demanding endpoint and record one such address there. It lies among the other endpoint's positives. If at most $w$ distinct addresses per word suffice over all these choices, then

```math
K\le(s+N+2)\sum_{j=0}^{\min(w,N)}\binom Nj. \qquad (2)
```

Indeed, the sets of recorded addresses color each graph. On an edge the chosen address is absent at its owner and present at the other word. It cannot be recorded at that other word. This counts only conflicts that block a direction. Keeping the entire distinct negative proof support is also valid. A large proof of absence may cost nothing here if all exchanged positive boards keep the signal off.

For polynomial size and inverse-polynomial mass, (1) and (2) force $`t+w=\Omega(n)`$, since $`N\le13n`$ and the binomial sum for $`w=o(n)`$ is $`\exp(o(n))`$. This does not price $w$ by the number of NOT gates. The [obstruction](obstruction.md#proof-pieces-and-all-crossed-pairs) has $`t=0`$ and a complete conflict graph on the entire support at one named mark. The size of that graph is at least $`2^{n/2}`$ for the cores constructed below because they contain a perfect core matching, and every subset has positive probability. The conclusion is about exchange at the indicated mark, with no claim that all choices of mark cost the same.

## Counting one class

Fix a nonempty class and a representative word $Z$. Cut the core at the set $S$ of inside positive core rows of $Z$. This cut is balanced and is fixed **before** sampling $M$. Each row outside $S$ must occur outside on every word $X$ of the class, since $`I_Z\cup O_X`$ must cover it. Each row in $S$ that was not repeated at $Z$ must occur inside on every $X$, by $`I_X\cup O_Z`$.

Condition on $M$ and on all noncrossing switches. Let $q$ be the number of crossing edges in $M$. The remaining $`2^q`$ equiprobable words are indexed by $q$ bits. For a word $X$ in the class and such an edge $e$, let $`b_X(e)`$ be the number of its two pieces that each contain **all four** selected entries on that cycle. There are two constraints.

* **Budget.** An inside completion uses the endpoint outside $S$, which is therefore repeated on $X$. An outside completion uses the endpoint in $S$, which must be repeated on $X$ or on $Z$. The crossing edges are disjoint and opposite completions charge opposite endpoints. Thus $`\sum_e b_X(e)\le2t`$. No location of a repeat is written into the record.
* **Opposite bits.** If $X$ and $Y$ differ at $e$, their hybrid is confined on those four labels to loops and arcs of this cycle. No external edge is supplied there by either word, because $M$ is a matching and the words switch subsets of $M$. A perfect matching on this isolated block must choose all four loops or all four arcs. Each of these orientations is available only from its respective word. Thus the inside of $X$ or outside of $Y$ completes the cycle. The reverse exchange gives another completion, so $`b_X(e)+b_Y(e)\ge2`$. Extra positive bits and arbitrary overload elsewhere cannot repair failure on this block.

Let $W$ be the set of retained bit strings in the class. For each coordinate, if some string pays zero there, give its bit weight four and the opposite bit weight one. All strings with the opposite bit pay at least two. If no string pays zero give both bits weight two. The sum of the two weights is at most five. Each string in $W$ has product weight at least $`4^q/4^t`$, by multiplying the bounds $`4/2^{b_X(e)}`$. The sum over the whole cube is at most $`5^q`$ by distributivity. Thus

```math
|W|\,4^q\le4^t5^q,\qquad
\Pr[X\text{ in class}\mid M,\text{ noncrossing choices}]\le4^t(5/8)^q .
```

To remove the conditioning, greedily pick crossing core edges pairwise at distance at least three in the line graph. Its maximum degree is at most six. Removing a radius-two ball costs at most $`1+6+36=43`$ edges, leaving a list of at least $`n/(20\cdot43)`$ picks. The isolation events of the picks involve disjoint marks, with each probability at least $`2^{-7}`$. Each contributes an expected factor at most $`1-(3/8)2^{-7}`$ to the discount. Ignoring all other retained edges can only increase it. This bounds the class mass by $`4^t\exp(-\gamma n)`$. Summing over colors and gate labels proves (1).

## Why full soundness enters

On the same boards, consider just coverage of every row and every column. This agrees with matching through weight $m$ and has a linear monotone circuit. Form an inside product of the tests for left rows, left columns and $`U_e`$ columns. Put the right rows, right columns and $`V_e`$ columns outside. Conjoin all **private row** tests to both sides. Meet these two products at AND, marking the inside product.

On each switch word every positive entry of a core row is read only on its designated side, since the columns it can reach are tested there too. Thus $`t=0`$. There are no negative conflicts. On one crossing switch, keep the inside from loops and the outside from arcs, with loops elsewhere. The resulting board has every loop except $`R_j`$ and in addition $`r_e,a_e,b_e`$. It has $`m+2`$ ones and covers all rows and columns, but $`l_e`$ is missing, so no matching can use the forced $`a_e`$ to cover column $j$. The opposite-bit constraint fails. Applying (1) here would give exponentially small mass for a class of mass one. This separates (1) from the minimum-layer bound, which charged all those duplicated private rows.

## Existence of suitable bipartite cores

Here is a short nonuniform check for every sufficiently large even $`n=2k`$. Superpose four independent uniform perfect matchings of the two $k$-element shores. Deleting parallel copies loses at most six edges in expectation, by counting coincidences across pairs of matchings. With probability tending to one the loss is at most $`n/20`$.

A failed balanced cut after deletion would then have at most $`n/10`$ crossings counting multiplicity before deletion. For a fixed candidate cut write $A,B$ for its sets on the two shores, of sizes $a,b$. Each matching has at least $`|a-b|`$ crossings. Thus $`|a-b|\le n/40=k/20`$, and balance implies $`3/10\le a/k\le7/10`$. The image of $A$ in each matching is an independent uniform $a$-subset. Its symmetric difference with $B$ records exactly the crossing count by its size. All four images are specified by a set of at most $`n/10=4k/20`$ positions in four copies of the right shore. With binary entropy $`H_2`$, the failure probability for this cut before deletion is bounded by

```math
\frac{2^{4kH_2(1/20)}}{\binom{k}{a}^{4}}
\le (k+1)^4\,2^{-4k(H_2(3/10)-H_2(1/20))}.
```

The entropy difference exceeds one half. A union bound over at most $`2^{2k}`$ cuts proves existence. Deleting duplicate edges preserves the first perfect matching. The argument supplies no uniform host generator.

## Comparisons and verification

* [Parent, equation (3)](https://github.com/amcnamara/research-complexity/blob/afe0a2195debf4deb4561b6d858189b0908a9134/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign/proof.md#a-size-inequality-for-boolean-dags) needed soundness only through minimum weight, allowed multiple NOTs and recorded all positive overlap and all negative rows. Equations (1) and (2) here use the full predicate and the common bit. The [counterexample](obstruction.md) precludes dropping the conflict term at a specified gate, even if the two signed pieces within each proof share no row. On the expanding hosts its monotone matching copies have no asserted polynomial bound, so this is a per-class obstruction there.
* [Jukna and Lingas, JCSS 2022, Theorems 1–2](https://doi.org/10.1016/j.jcss.2022.05.003) reduce bounded negation width to monotone computation. Their width counts distinct negative variables in formal terms witnessing prime implicants. The address charge here may use a subset selected for a particular mark and class of words. The graph definition depends on the actual gate function and permitted hybrid inputs.
* [Kadri, v1.1, 22 December 2026, Theorems 3 and 4, pp. 9–12](https://zenodo.org/records/25533898) uses proof-piece exchange. For dense side $d$, a fraction $`\eta`$ of all permutations with a monotone proof of length at most $`\kappa d`$ implies $`\log((s+1)/\eta)=\Omega_{\kappa}(d)`$ for fixed $`\kappa`$ under matching soundness. The signed version for exact matching with at most $`w'`$ negative variables and the same positive length cap gives $`\Omega_{\kappa}(d^2/(d+w'))`$, with a separate weaker estimate without that cap. Here (1) imposes no total length cap. It needs a suitable **single** marked occurrence, a bound on its repeated core rows and control of conflicts, on a different law. We do not deduce any of those bounds from a proof length of order $d$. Neither result directly subsumes the other. Kadri's deposited text was read via the [pinned local ledger](https://github.com/amcnamara/research-complexity/blob/8a38be06a53dfe79cdd0849087f42779dbc6d9fc/metrics/2026-12-25-circuits/documents.tsv) and is an external preprint, with no dependence on its theorems.
* **Search limits.** The program and local graph were checked for exchange and overlap, along with the semantic paper index, Lean declarations and public searches by negation width and matching proof length. The S2AG CS v2 snapshot of 10 November 2026 listed 13 references and no incoming citations at the JCSS DOI. The parent DOI screen had no bulk match for the Kadri deposit. The arXiv window ends on 23 December, Crossref-to-arXiv in July, with selective updates. These searches do not settle priority.
* **Formal scope.** [Weighted.lean](Weighted.lean) proves the two-point weights and finite count $`|W|4^q\le4^t5^q`$ assuming the sum and opposite-bit constraints. Run `lake env lean --trust=0 -DwarningAsError=true` on the absolute file path in a Lean 4.19.0 Lake project with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. `Crossing.bit_weights` prints `propext` and `Quot.sound`. `Crossing.weighted` additionally prints `Classical.choice`. See [the companion checks](obstruction.md#checks) for the guarded projection and the controls. The extraction from marked proofs, conditional law and expander argument are hand derivations. There is no independent review here.

**Decision.** Close the gate-only exchange proposal. The surviving inequality makes an alternative test precise. Permit the proof to choose among balanced cuts, then ask whether **all** cheap marks can be blocked by the same gate on a matching family. The construction establishes the obstruction at a specified mark only. A lower bound on the NOT budget needs a further link to gate count.
