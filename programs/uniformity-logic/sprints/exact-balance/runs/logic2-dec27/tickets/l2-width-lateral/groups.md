# Keeping small components away from the exceptional marks

WIDTH · [realization](../../../../../../OBLIGATIONS.md) · candidate hand proof

Here is a stronger alternative to imposing a bound on the **number** of relevant roots in each connected component. Work with either of the following two questions.

* **Simultaneous.** Preserve each degree, all ordinary rank-four singleton votes and the lateral bit on the same vertices. Let $A$ consist of all true marks with **no** nonsimple witness.
* **Signed.** For a fixed Boolean combination take a balanced input. Seek any unrestricted simple subcubic balanced output of that exact order. Take $`A=A_*`$ of [the localization](localized.md), so only negative risks on seven-cycles near a leaf or triangle count, still excluding nonsimple witnesses. Use the orientation by the live edge at the given cap.

There is an absolute effective $b$ with the following property. Join two distinct members of $A$ when their distance in the input is at most $b$. For fixed $k$, let $s$ be the fewest vertices to remove from **this graph on the marks** to make each of its components have order at most $k$.

**Result.** There is a constant $C$ effective in $k$ and, for the signed case, the formula. The requested output can be taken to have all but at most $`C(s+1)`$ of its vertices in components of order at most $C$. In particular no component needs more than $`C(s+1)`$ vertices. For $s=0$ this bounds component sizes even if one input component contains arbitrarily many groups of marks.

In the signed case either $`n\le C(s+1)`$ or there exist $`0\lt a\le C(s+1)`$ and $`1\le d\le C`$ such that $`n\in a+d\mathbb N`$ and **every** order in that progression is balanced with the same output bounds. Here $`\mathbb N`$ includes zero. All conclusions allow isolates.

## Projection and nearby traces

Use the particular [ordinary projection](deletion.md#a-test-on-the-original-graph-alone) in the simultaneous case. For signed inputs use the [localization proof](localized.md), including its two-sign alternative which already gives bounded components and bounded-start progressions at all large accepted sizes. For this last fact take the finitely many admissible size residues from [the lattice proof](balance.md#both-signs-among-bounded-components) with their least representatives above the cutoff.

There is a useful simplification for the closed unions in that localization proof. Keep their four-exit projection as constructed, without switching to identity. When an overlap union has **no** free incidence it covers every edge of a whole component in the preliminary multigraph. Its covered edges map into a path, so **every** old return there cancels. This remains true after low-degree passes and further substitutions on the target, since inverse steps still retrace. Reinstated leaf edges cannot add any cycles. No final edits on original edges are needed there since all representatives in those components already cancel. Omit those components' marks from consideration.

On the rest, common or adjacent target blocks have preimages at original distance at most an effective $D$ as in the localization proof. The projections have nonempty blocks and uniformly bounded degree, fibre size and edge lengths, the last at most $L$. Take $`b=2(7L+1)D`$, increasing it for the other projection if needed. All these geometric bounds are independent of the chosen formula and cap.

For each remaining mark choose one witness and take its target trace of length at most $7L$. Any two traces sharing a target vertex have marks at distance at most $b$, by walking back along the traces and applying the inverse distance bound. More precisely, one may even work in the intersection graph of the chosen traces in place of the distance graph. For a given set of $s$ deletions, contract together all target vertices along traces of **undeleted** marks, taking transitive closure. A resulting block involves at most $`k(7L+1)`$ old target vertices or is a singleton. Retain edge identities between blocks and delete all internal edges. This is still a bounded projection and now all desired bits except possibly at $s$ marks survive by cancellation. Previous cancellations remain valid by substitution. In the simultaneous case nonsimple witnesses were covered by shorter comparisons.

## A bounded number of roots can cost just one larger group

In the signed case use the [finite sign test](balance.md#a-finite-test-for-the-other-case) with the new bounds. If both signs occur use the same lattice proof. Otherwise let $w$ be the old live total, $m$ the number of negative scores turning positive on passing to cancelling witnesses alone, and $j$ the number changing in reverse. The auxiliary cover inequality gives

```math
  0\le w+2m-2j,\qquad w\le2,\qquad
  m\le s,\qquad j\le s+1.
```

Here $w$ can be negative, and at cap three the additional isolate generator has positive sign. Select one old witness for each changed score, hence at most $`2s+1`$ witnesses. In the simultaneous case simply select one for each of the at most $s$ outstanding marks.

Partition the current target into the [bounded groups of the restoration](proof.md#a-sufficient-test-on-the-cover) using all edges in the class balances. Merge just the groups containing target vertices of the newly selected traces, including their starting blocks. This single union has order $`O(s+1)`$. Keep the actual target edges of those traces matched, counting an edge just once. Both signs of each such edge are in the union and in the same class. Thus after removing these matched ports all remaining counts still balance within the union, and also within each other group. Pair there as usual.

All old cancelling requirements survive by the walk-tree proof. Each additional witness now follows its actual target trace and ends at the old slot. This preserves every requested score in the signed case and every specified individual output in the simultaneous case. The original vertex set is used in this construction. The slots in the merged group cost just $`O(s+1)`$ vertices in total. The other groups have bounded order. With fewer than 23 live vertices simply keep the input.

## Returning both down and up the progression

Consider the signed construction after the lattice and small cases. Keep the components over the merged group. Outside it all live components are bounded by the ordinary restoration bound, so their totals at the frozen cap are nonnegative by the sign test. Keep the reserved isolates. The rest of the isolates, if any, also have positive sign. Hence there are just $`O(s+1)`$ positive-total components and extra isolates in this outside part, by balance. Set them aside as well. Keep enough remaining zero-total live components to ensure at least 23 live vertices in what is set aside, adding at most 23 such components.

If this accounts for the whole graph its size is $`O(s+1)`$. Otherwise choose one still unused zero-total component of order $d$. Among all unused components keep just the multiplicity modulo $d$ of each isomorphism type. This adds only bounded order and leaves the order $a$ kept congruent to $n$ modulo $d$. Every $`a+jd`$, $`j\ge0`$, works by appending copies of the chosen component. Scores at the original cap are genuine throughout. This proves the stated progression with a bounded initial order relative to $s+1$.

The same starting-order refinement applies to the [pathwidth estimate with deletions](deletion.md). In its grammar proof, keep the enlarged base and enough actual remaining rounds to attain the fixed lower bounds. A bounded number suffices, since all those contributions are nonnegative integers. If a positive-size round remains, take its size as $d$ and keep the remaining multiplicities of round templates modulo $d$, using the same insertion sites for each template as permitted in that proof. Otherwise the order is linear in the base size. Counts of each round template can be pooled across parts that use the same linear sets. Only finitely many templates occur, since a round is a bounded multiset of periods from a fixed finite list. This gives the same congruence, with all the completed witnesses of pathwidth $`O(s+1)`$. For that estimate one may take $s$ to delete to **treewidth** at most $k$ in the graph on the marks. Expand a bag of surviving marks by all target vertices of their chosen traces. Intersections give connected bag sets, edges are covered, and adding the deleted traces costs at most $`(7L+1)s`$ vertices to delete. Use the signed projection above before contracting traces.

None of these arguments bounds $s$ on arbitrary balanced inputs. The proximity graph can have large connected components, even when the original graph has bounded pathwidth.
