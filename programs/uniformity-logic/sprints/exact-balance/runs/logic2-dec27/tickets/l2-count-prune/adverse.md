# How much mass can the factorial list carry?

Even a longer polynomial factor in the list size cannot give an absolute constant in front of the deletion tolerance. This is a family of **laws** on all prescribed sets. The overlapping balls with the factorial number of arrangements come from [the earlier local matching](https://github.com/amcnamara/research-complexity/blob/84c3739a5147a3fcb6eeacae11141b6fa589efd6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-orbits/quotient.md#a-matching-that-survives-the-quotient). The distribution of the names after deletion matters.

## An honest base and an ordered set of templates

Take a sufficiently large accepting square at the prescribed size $`n=2cs^2`$. Use either the fixed universal scans on an accepting schedule or the [two-state wait](https://github.com/amcnamara/research-complexity/blob/5effaeeb320312b3b11237d596c534cdbcafc388/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-mass/precision.md#a-coarse-answer-on-the-same-fixed-sentence) on any large odd side with its own fixed compiler. For the wait the stationary head and alternating state permit a stop exactly at even times, hence the side test is arithmetic. Let $P$ be the restriction laws of the real square after uniform naming within the required three classes. Give it the true row comparisons.

Let $`k\to\infty`$ in the stated range, so $`k=o(s)`$, and $`m=\lfloor k/2\rfloor`$. Take $`2m`$ private copies of an interior root ball with neither flag, labelled by **classes** as in the square, and order the roots strictly. These losing centres have a losing site at distance $R$ with one incident edge in the ball. As in the linked construction, go from the root to the vertical hub and then up the vertical connections until reaching depth $R$. A shortest route to a vertical hub in row $i$ above uses one internal connection and $i$ vertical ones. At intermediate arm positions the possible leaf goes strictly farther. At a vertical hub the unused internal and upward edges also go farther. There is no short approach across the opposite side at these sizes. This proves the one-edge assertion at the actual radius, irrespective of the residue of $R$ within a connection.

For a permutation $`\sigma`$ of $`\{1,\ldots,m\}`$ identify the spare sites of copies $i$ and $`m+\sigma(i)`$ and nothing else. The merged vertex has degree two. The other copy beyond it is strictly out of range. Every induced ball stays unchanged, including its rim edges. No queried centres see one another, and no step between them is tested. All local and order tests hold. If $k$ is odd, add one disjoint losing **nonroot** ball. Add $k$ disjoint copies of a winning nonisolated ball and provide the isolate. Thus there are $k$ centre templates of each nonisolated class. These extra balls are also from the square. The whole arrangement uses $`O_R(k)`$ names, within capacity. Unused names may form a disjoint path. Any restrictions of this pattern have the required simultaneous extensions **as balls**.

To make a visible rank violation in every pattern, preserve each half of the $m$ indices, splitting at $`\lfloor m/2\rfloor`$. Take $`\sigma`$ uniform over these
```math
 F_m=\lfloor m/2\rfloor!\,\lceil m/2\rceil!
```
possibilities. The cyclic rank distance between mates is at least $`\lfloor m/2\rfloor`$, eventually greater than $`D=2(R+c)`$. Their balls intersect, so the rank filter of [the list](growth.md#quadratic-growth-and-ranks-in-the-full-tuple) rejects the complete pattern. Choose to apply that filter before closure. The edge bound survives restriction since deleting classes only shortens the arcs and deleting other balls does not change an intersection of two retained balls. This also excludes the patterns from the closure. The strict order on queried roots and their intersections distinguish all $`F_m`$ orbits even in the presence of the extra nonroot.

## A random law on every queried set

For each prescribed set $S$ of at most $k$ names, choose the pattern and then inject the nonisolated queried names uniformly into distinct centre templates of their respective classes. If one is queried give it the singleton. Retain just the balls at the selected centres and the induced comparisons. Give the remaining visible sites in each class distinct names uniformly from that class outside $S$. Call the resulting law $`Q_S`$. Only the names of queried templates have been fixed in advance. The rule is invariant under all within-class permutations.

For $`x\notin S`$ in nonisolated class $d$, sampling templates on $`S\cup\{x\}`$ and dropping one selection induces exactly the old template sampling by uniform injection. The added centre never occurred in another template's ball. Conditional on the retained template choices and pattern, the surviving noncentre labels have a uniform injection with the single extra exclusion of $x$. This follows by summing over the deleted ball's other private labels, also when a shared boundary name survives. If $v$ visible noncentre sites of class $d$ survive, the variation from the original injection is
```math
 \Pr_{Q_S}(x\text{ visible}\mid\text{retained templates and pattern})
 =\frac{v}{N_d-|S\cap d|}.
```
Here $`N_d`$ is the size of that name class. Conditioning a uniform injection on avoiding $x$ costs exactly the probability of hitting it. This event is visible in the named answer itself and impossible in the projection. Thus after averaging the equality of variation to this hitting probability still holds. Adding the isolate makes no change. This gives on every prescribed set
```math
 d_{\rm TV}(\pi Q_{S+x},Q_S)\le \frac{bk}{n/2-1-k}\le\frac{4bk}{n}
```
eventually. In particular deletion would look exact if the exposed names were forgotten.

## Perturbation

Use the same $`0\lt\lambda\le1`$ on every set and take
```math
 (1-\lambda)P+\lambda Q,\qquad \epsilon=4bk\lambda/n .
```
Every exact support test remains in force. On a specified top set of $k$ losers the second term uses every losing template, so it gives equal mass to the $`F_m`$ different orbits. For any list of size $N$ the omitted mass there is at least $`\lambda(1-N/F_m)`$. If $`N=2^{O_R(k)}\mathrm{poly}(n)`$ and $`k\ge A\log n`$, then $`N/F_m=o(1)`$. For the rank-filtered list the missed fraction of the second term is one. The honest law has zero omission by [the path bound](paths.md#two-requests-for-small-extensions) at zero error.

Hence any uniform coefficient multiplying $`\epsilon`$ in such a mass guarantee is at least $`(1-o(1))n/(4bk)`$ along these sizes. One may take $`\lambda`$ arbitrarily small. This lower bound concerns explicit lists, even those selected after seeing the laws. It leaves a gap to the upper amplification. The use of an accepting witness here and the odd waiting control give no cost obstruction to recognizing sizes.
