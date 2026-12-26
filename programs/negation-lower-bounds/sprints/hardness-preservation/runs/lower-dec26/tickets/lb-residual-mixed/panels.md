# Arbitrary fixed ones under OR, and a layer of majorities

Use [the fixed response and costs](https://github.com/amcnamara/research-complexity/blob/4475defccf1b6128917550d171ef41bea599ae3b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-dags/result.md#family-pins-and-cost), allowing arbitrary coordinate projections at **every variable tree input**, including repetitions, zeros and ones. The graph and all proposals and decoding can still use shared polynomial positive gates.

**OR trees.** Suppose the fresh leaves of each tree are true constants. All assignments of the bottom positions by the projections above obey [(9)](capacity.md), including arbitrary prefilled leaves of score one with hard answers. No hypothesis on the count $E$ or the signal requirement (13) is needed.

**One more layer.** More generally allow the bottom pairs and their fresh leaves to be arbitrary projections, so each tree is an OR of disjoint three-leaf majorities. We give the same conclusion except for a counted set of sources. Across the entire layout the remaining exception requires two leaves of one majority, both of constant score one, that can pass separately on losing inputs of the **same** source but never together there. At least one must be incomparable with the seed on that isolation. The count below also requires that no active low leaf supply a unit of score at that majority. Thus in particular arbitrary repetitions and fixed ones anywhere below threshold in these triples are covered when each word feeds $`o(D)`$ leaves. This last occurrence condition is only to keep the few pins in the proof from preloading many triples.

## First make any easily forced trees true

As long as a tree with false base answer can pass by setting at most **two** of the remaining words to losing values and leaving all others zero, fix those words at those values. This makes that tree constant true by positivity. At most four words have been fixed at termination. This includes the case of a tree already true, which needs no pins. Retain all their effects on the physical scores, graph, proposals and decoder. We have restricted the requested OR by losing values, so the new target is still exactly the OR on the remaining $`r'`$ words. If $`r'\lt D/2`$ we are done. Recompute all base values after pinning. Every surviving false tree now fails on every installation with at most two nonzero losing words. It may pass on a larger losing installation.

Choose $`z,\eta`$ and the active low leaves as in [the joint score bound](joint.md#which-thresholds-need-preserving). A high leaf has base score one. A low leaf has base score zero. For a surviving triple let $b$ be the number of high leaves and $a$ the number of high or active low leaves. Its budget in units of $m$ signals is

```math
d=(a-1)_+-(b-1)_+. \qquad (27)
```

All higher fresh leaves are true constants, so these budgets sum over the surviving triples to at most $`S_a-S_0`$ over both trees. Ignoring an already forced tree can only decrease the sum. By [(19) and (21)](joint.md), applied after the pins,

```math
S_a-S_0\le D/2+2U+4\eta D+o(D).
```

Indeed the occurrence bound for $`\Delta`$ always applies to projections since $`r'\ge D/2`$. There is no bound on how many leaves an individual word can feed in this argument.

## Possible proofs on a single positive

For a leaf $l$ in a surviving tree and a remaining source $i$, let $`V_{li}`$ be the distinct positions of $i$ read there. Call the leaf available to $i$ if some **losing** isolation of $i$ turns its answer on. This includes leaves already true at zero. A high leaf not available to $i$ is a lower estimate of $h$ on this isolation, since it fails on every loser. It reads at most $`m-s`$ positions, where $`s=\lceil k/2\rceil`$.

Fix $`\alpha=1/32`$. We will use the comparison from [the fresh-hit estimate](holes.md#applying-the-count). For each selected word $i$ impose the following list for (25).

* For every high leaf unavailable to $i$, require a fresh hit outside $`V_{li}`$.
* For a pair $`l,l'`$ within one triple, require a fresh hit outside $`V_{li}\cup V_{l'i}`$ if this union has size at most $`m-\alpha k`$.

A set of reads of size zero needs no listing, since its restriction is the all-zero isolation. To check the other list sizes, given a putative excess $`\xi Q`$ in the signal comparison, omit from selection words feeding more than $`C m`$ physical positions. A large fixed $C$ leaves at most $`\xi Q/8`$ positions in omitted words by averaging, since the two trees have only $`(4D-2)m`$ positions. All listed read sets together have size sum at most $`3Cm`$, since a leaf is in two pairs and at most one single-leaf test. Thus only a bounded number exceed $`m/2`$ and only $`O(m)`$ are nonempty. The omitted sets have exactly the sizes required in (25).

On a successful probe an unavailable high leaf must now fail. Otherwise deleting all unread positions would keep it true on a loser. Also **every passing pair** must read more than $`m-\alpha k`$ distinct positions of the chosen source between them. Otherwise deleting the unread positions would make the pair pass on one losing isolation, contradicting the preliminary pins. Here a passing pair suffices since the triple passes its tree. We may also impose (20) on these probes. Its proof applies without change to the symmetric image by the inclusion bounds used in [the comparison](capacity.md#accounting-for-the-extra-positions). Thus every passing low leaf is active. These requirements need hold only on the sampled positive.

## Single leaves below OR

If a surviving triple contains a true constant or any leaf already true at zero, the two remaining leaves feed an OR. A high one among them must be unavailable to every word by the preliminary pins. Its passing has been excluded. Pay the $m$ physical bits of each active low leaf among them. This costs exactly $`a-b=d`$ units. A passing triple persists on the negative by positivity. This proves the required accounting for **all** triples in the OR case.

## No leaf already true

Discard triples with $`a\lt2`$, which cannot pass on our positive. For the others first list the indices which between the $a$ allowed leaves supply more than $`m-\alpha k`$ distinct positions. This is necessary for any passing pair.

If $`b\ge1`$ this list has size at most $`a-1`$, since even $a$ such sources would require more than $`am-a\alpha k`$ slots and at least $`s\gt a\alpha k`$ slots are fixed ones. Thus when $`b=1`$ the $`d=a-1`$ budget suffices. Pay all $m$ input bits of each listed source. If that source supplies the positive, preserving those bits preserves the whole positive by monotonicity.

For $`b=0`$ we have $`d=a-1`$ also. There can be at most $a$ listed sources for large lengths. The only difficulty is **exactly** $a$ listed sources. In that case among the $`am`$ slots of these leaves all constants, repeats and slots for other sources together number less than $`a\alpha k`$, counting a distinct position only once across the $a$ leaves. In particular there are fewer than $`a\alpha k`$ fixed ones plus repeated slots. For each leaf designate a single source supplying more than $`m/2`$ distinct positions to that leaf if one exists.

A listed source $i$ can pass the threshold on our probe only at leaves designating it, up to probability $`o(1)`$. Indeed for each other leaf the number of its distinct read positions of $i$ hit by the $s$ evaluations has mean at most $`s/2`$ and variance at most $s$ by pairwise independence. This counts draws, so also bounds distinct hits. With probability $`1-o(1)`$ the count is at most $`5s/8`$. The selected support adds at most $`\nu s`$ further positions by [(3)](sparse.md#combining-with-deletions-paid-for-by-a-reserve), taking $`\nu\lt1/16`$. Even adding all the fixed ones and repetitions gives at most

```math
5s/8+\nu s+3\alpha k \lt s.
```

For a selected word there are only a bounded number of triples listing it, by the same slot count $`Cm`$. These error estimates are unconditional and can all be imposed together. Keep only the listed sources designated at two or more of the $a$ leaves. Their number is at most $`\lfloor a/2\rfloor\le d`$. Pay their input bits as before. This completes the case $`b=0`$.

## Two or more high leaves

Suppose $`b\ge2`$. For each high leaf list the sources to which it is available. If two of these lists are nonempty, both must be the **same singleton**, and this holds for all nonempty lists. Otherwise two different losing words could be installed simultaneously to make two leaves pass by positivity, contrary to the preliminary pins.

If at most one list is nonempty then a passing pair needs an active low leaf and the one available high leaf. This requires $`b=2`$, $`a=3`$, $`d=1`$. Those two leaves together have at least $s$ fixed ones, so the pair can read more than $`m-\alpha k`$ positions of at most one source. Pay this single source if it exists. If at least two lists are nonempty, any passing pair uses at least one high leaf and must therefore use the unique index $i$ in the nonempty lists. When $`d=1`$ pay it from that budget.

It remains to account for the case of two or more nonempty lists and $`d=0`$. Both true leaves must then be high. Count in $`R_\eta`$ the **distinct** such singleton indices for which a pair of these high leaves reads more than $`m-\alpha k`$ positions of that index. Pay all their inputs as extra signals. One can further require that at least one member of the pair be incomparable with $h$ on that isolation. Both are available, so neither is below $h$. If both were above $h$, each would ignore at least $s$ positions. By [the maximal loser estimate (17)](local.md#maximal-losers-miss-many-positions), some affine translate of a maximal losing word would pass both. This contradicts the preliminary pins. In this remaining case the two tests can pass separately but their conjunction is below $h$ on the isolated word.

## Putting the costs together

The lists paid above are fixed before the probes. We can use the budget for all sources in each list even if some are omitted from random selection. The final number of extra signals is at most $`(S_a-S_0+R_\eta)m`$. For any fixed $`\eta`$ we get

```math
rm\le (D/2+2U+4\eta D+R_\eta)m+Q/4+o(Q). \qquad (28)
```

Indeed, a fixed fractional excess would still leave an excess after removing the at most four preliminary pins and applying the budget bound. Use [the simultaneous transfer with fresh hits](holes.md#applying-the-count) at this excess. Losing at most $`o(1)`$ in probability for the additional tests above, every true tree on the positive stays true on the negative. Each was either already forced or passed through some triple covered by our lists. The same clique is preserved if present. The whole K3 majority cannot fall, contrary to the two cofactor conclusions. This proves (28), including all shared proposals and all outside work in the original model.

For OR trees $`R_\eta=0`$. More generally if $`R_\eta=o(D)`$ for every fixed sufficiently small $`\eta`$, first take the limsup and then let $`\eta`$ decrease. This proves (9). For example this works when no triple before pinning has two variable leaves of base score one and false base answer, and each word occurs in only $`o(D)`$ leaves. Only $`o(D)`$ triples can then acquire a second such leaf during the pins. It also works without that occurrence hypothesis if the condition holds directly after pinning.

This excludes a gain even from arbitrary high projected leaves when the two trees are ORs. It isolates a different test when such leaves can work in pairs. A pair counted in (28) is a necessary configuration for excess in this layout, with no demonstration that it can compute the seed or achieve a gain. Deeper combinations are outside (28).
