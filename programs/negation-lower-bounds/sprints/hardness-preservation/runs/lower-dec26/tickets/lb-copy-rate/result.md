# Unrestricted wire repetitions still cost nearly a logarithm per copy

**Candidate for [copies](../../../../../../OBLIGATIONS.md).** The number of whole copies can exceed the earlier sufficient order by at most a factor $`O((\log\log b)^3)`$ in the requested range. Whether it can exceed that order by **any** growing factor remains open. This gives a uniform power of the logarithmic loss for every fixed exponent below one.

## Exact claim

Use the [same designated three-slot bipartite matching sequence](https://github.com/amcnamara/research-complexity/blob/74d685c58e31624a46f45dc356dffe8ad86e27b7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-matching/matching.md#the-same-graphs-in-three-slots), counting vertices per shore. Take $`t,h\ge1`$ and sufficiently large $b$. One substitution $`\pi`$ assigns each of the $`3h`$ physical slots a constant zero or one or a single positive wire from the $t$ independent $`3b`$-bit words. Multiplicities are arbitrary. Ignored slots impose no conditions. Require

```math
F_h(\pi(x_1,\ldots,x_t))=\bigwedge_{j=1}^t F_b(x_j)
\qquad\text{for every simultaneous tuple}.
```

Multiple flags in a row may be high. There is no consistency condition on the physical matchings witnessing acceptance. Use binary logarithms. Then

```math
L=\min\{\log b,(\log h)/\log b\},
\qquad
tbL=O\!\left(h\log^3(2+L)\right).
\qquad (10)
```

In particular when $`(\log b)^2=O(\log h)`$ and $`b\to\infty`$,

```math
t=O\!\left(\frac{h(\log\log b)^3}{b\log b}\right).
\qquad (11)
```

Thus $`tb(\log b)^{1-\epsilon}=O_\epsilon(h)`$ for each fixed $`0\lt\epsilon\lt1`$ in this range. The constants in (11) can depend on the scale bound. The [previous fixed-cap theorem](https://github.com/amcnamara/research-complexity/blob/8a2525724f08ee13f43a2150bc692458259e28ba/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-repeated/bounded.md) remains stronger for a fixed cap. Its unrestricted conclusion was $`tb=o(h)`$ for growing $b$ with $`\log b=o(\log h)`$.

## Proof

1. [Hall cuts](distance.md) for an AND of binary disjunctions constrain the number of matched edges leaving **and entering** the cut of a group. This gives (1) directly, with a linear cost for repetitions.
2. [Distance layers](layers.md) improve this to (3). Suppose the sets of physical ends of the two names in each group are at distance at least $D$. The record of used crossings determines the word. Inside a block, two words still differing at a group bound every used entrance to a middle band by the available edges on two layers. This allows recursive refinement with a sparse record. For $m$ groups the resulting bound is $`D=O((h/m)\log^2(2+h/m))`$, independent of the maximum multiplicity.
3. [One common test](assembly.md) uses a designated flag per smaller point, hence $`N=\Theta(tb)`$ distinct sites in all and $`w=2+h/N`$. Count every occurrence and omit high-use or exceptional sites as endpoints. Partition the physical ends of each retained copy and use expansion of the residual logical grid. At nontrivial scales this yields $`\Omega(N/\log w)`$ disjoint regions with prescribed binary choices at distance $`\Omega(L)`$ in one substitution. Substitution into (3) gives $`L=O(w\log^3 w)`$.
4. The count $`N\le3h`$ gives $`w\le7h/N`$. If $`w\ge L`$ this already implies (10). Otherwise use $`\log w\le\log(2+L)`$ in step 3. Under the requested scale $`L=\Theta(\log b)`$, giving (11).

## The discriminating scale

For $`t=\lfloor h/\log h\rfloor`$ the new necessary bound is

```math
b=O\!\left(\frac{\log h\,(\log\log\log h)^3}{\log\log h}\right).
\qquad (12)
```

First $`b=O(\log h)`$ by the site count. The conclusion holds immediately for $`b\le\sqrt{\log h}`$. Otherwise $`\log b=\Theta(\log\log h)`$, and (11) implies (12). Thus even $`b=\lfloor\log h/(\log\log h)^{1-\epsilon}\rfloor`$ is excluded for every fixed $`0\lt\epsilon\lt1`$. This family already has $`tb=o(h)`$, so the earlier qualitative result alone could not exclude it.

The [prior sufficient construction](https://github.com/amcnamara/research-complexity/blob/d27e2651e3d7db751f03dacee85a8d8081a2fddd/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-area/upper.md) would allow $b$ of order $`\log h/\log\log h`$ at this scale using one occurrence. The remaining gap in (12) is at most cubic in the third logarithm of $h$. The [control with extra usable occurrences](limit.md) shows why counting disjoint regions by distances between **all** occurrences can already lose one factor $`\log w`$. That example relies on the earlier construction. Neither (10) nor (12) does.

## Status and next decision

* [Transfer and primary comparisons](comparison.md) record the two-witness obstruction, uptake of the sparse price argument and the later prescribed-pair result at cap two. Priority is open.
* [Verification](verification.md) includes eight supporting Lean declarations, the two-orientation table test and full replay of changing witness records on a finite example. The complete proof is a hand argument awaiting independent review. The earlier independent verdicts on [injective necessity](https://github.com/amcnamara/research-complexity/blob/fcb3ba7ccbf2d71a80574444733766cc9d0935e3/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-area/review.md) and [bounded bundles](https://github.com/amcnamara/research-complexity/blob/d6d928fb0d993530ea3df9e411b4938fde3f4982/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-bundles/review.md) apply only at their respective pins.
* First test the adaptive retirement step in (5)–(6) and the sampling order in (9). To pursue the full loss, test which occurrences can be discarded without changing the simultaneous identity and whether the local distance inequality can be linear in $`h/m`$ for arbitrary repetitions.

This is a structural bound for positive wires. It leaves arbitrary preprocessing gates, approximations, joint circuit lower bounds and the ordinary NOT budgets for HC and K3 unchanged.
