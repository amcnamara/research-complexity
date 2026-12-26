# Two occurrences per flag still force the area loss

**Yes. Candidate for [copies](../../../../../../OBLIGATIONS.md).** Allowing two physical occurrences per flag preserves the area bound, even when every lift of some logical matching has to use a flag twice. The proof uses exact Boolean agreement on the whole cube. It requires no agreement of physical witnesses across inputs.

## Statement

Fix the [same three-slot bipartite matching sequence](https://github.com/amcnamara/research-complexity/blob/74d685c58e31624a46f45dc356dffe8ad86e27b7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-matching/matching.md#the-same-graphs-in-three-slots) and count vertices per shore. Assign each physical slot zero, one or a positive wire from one of $t$ independent $`3b`$-bit words. Every name occurs at most twice in total. Simultaneous flags in a row are unrestricted. Unused positions stay irrelevant. If on every tuple of words

```math
F_h\big(\pi(x_1,\ldots,x_t)\big)=\bigwedge_{i=1}^t F_b(x_i),
```

then for $`t,h\ge1`$ and sufficiently large $b$,

```math
t b\min\!\left\{\log_2 b,\frac{\log_2 h}{\log_2 b}\right\}=O(h).
\qquad (2)
```

The constant is independent of $`h,b,t`$ and of the projection. A name need not be used if irrelevant. The proof also works if all unused positions are required to have their own wires. Pinned edges may be shared among witnesses. The proof never changes a graph in the designated sequence.

In particular, at $`t=\lfloor h/\log_2 h\rfloor`$ the common side is at most order $`\log h/\log\log h`$. Indeed the distinct site names first give $`b=O(h/t)`$, then (2) gives $`b\log b=O(\log h)`$. More generally, for $`b\to\infty`$ with $`(\log b)^2=O(\log h)`$ at most order $`h/(b\log b)`$ whole copies fit. The [prior sufficient construction](https://github.com/amcnamara/research-complexity/blob/d27e2651e3d7db751f03dacee85a8d8081a2fddd/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-area/upper.md) uses only one occurrence and supplies the matching order if accepted. Its verification is separate from necessity.

## What replaces the lost minimum face

1. [Keep a fixed name at each site](switches.md). By changing only logical pins, a connected region can request an OR of any chosen site names. Use many disjoint regions at once. Every physical matching on this test must touch every group.
2. [First allow clean lifts](clean.md). If each logical matching has some lift using just one occurrence of every required name, then among groups of eight choices random deletion of one occurrence per name retains enough words to extract many simultaneous binary choices. Contracting the optimum high edges yields pairs of parallel edges. Their forest gives disjoint connections.
3. [Allow unavoidable double uses](thinning.md). On larger groups either a sufficient collection of single uses already gives the connections or a narrowing to two names per group makes singleton use rare in **every** physical matching. This includes matchings that mix different names.
4. [Use incidence columns modulo three](rank.md). In the latter case a list of at most 258 pure matchings leaves at most one differing row per four groups after contraction. A dependence among the columns for the first choices lifts to a circulation with integer coefficients bounded by two. Perturbing the list average in both directions charges the support of the dependence to the few singleton groups. A large common rank then gives distinct connected components linking the two choices for many groups.
5. [Repeat on groups with no previous link](assembly.md). Even allowing two possible locations at each site, a bounded number of tests forces expanding subgraphs in at least half the smaller copies. The tests may use different pins. Their paths all lie in the same physical graph and have bounded total congestion. This is enough for the earlier local partition and space charge.

For example the local path condition in step 5 holds with $`l=2^{32}`$ choices, $`\eta=2^{-19}`$ and congestion four. In the first case of step 3 the fraction is at least $`\lceil 2^{-16}m\rceil/(8m)`$ for $m$ groups. In the second case it is at least half. The constants are only for existence.

## Range and consequences

The [separate extension](bounded.md) proves (2) for each fixed occurrence cap, with a cap-dependent constant. Even with **unrestricted** repetitions the occupied fraction $`tb/h`$ must tend to zero whenever $`b\to\infty`$ and $`\log b=o(\log h)`$. Otherwise the slot budget would leave a positive fraction of copies with bounded average use. Taking twice as many walk samples supplies enough bounded-use sites there. The rate in (2) for arbitrary growing multiplicity remains open.

For [the earlier reader comparison](https://github.com/amcnamara/research-complexity/blob/d27e2651e3d7db751f03dacee85a8d8081a2fddd/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-area/readers.md#where-this-extraction-stops), let $`h=N^{\Theta(1)}`$ in its selector regime and $`h/2^q=O(\log N\log\log N)`$. Using $`t=\Omega(2^q)`$ independent whole seeds with bounded repetition still forces $`b=O(\log N)`$ by the same substitution as above. A positive DNF listing at most $`3^b`$ matchings is polynomial in $N$ on this block. This limits the method of extracting a single hard block. It supplies no recovery circuit in the gap and makes no change to ordinary NOT budgets for HC or K3.

[CHECK of the injective case](https://github.com/amcnamara/research-complexity/blob/fcb3ba7ccbf2d71a80574444733766cc9d0935e3/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-area/review.md) covers the original equal-side necessity at its pin. [CHECK of the earlier signed result](https://github.com/amcnamara/research-complexity/blob/d01d25898d7fe809037b934fecd1343c11f7f01c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-signed/review.md) covers the earlier packing and signed implication for ordinary repeated gate lists under the exact smaller-side positive premise. Those gate lists and repeated physical slot assignments are separate operations. Neither verdict covers this result.

## Next decision

The first independent checks should target the all-matchings quantifier in [the thinning step](thinning.md#narrowing-the-choices-without-separating-duplicates) and the bounded list and nullity argument in [the modular proof](rank.md). The obstruction does not address positive preprocessing by arbitrary gates, approximations, or collective lower bounds across many blocks. [Verification](verification.md) identifies the finite controls and partial Lean coverage. [Source comparisons](comparison.md) give provenance and search limitations. Priority remains open.
