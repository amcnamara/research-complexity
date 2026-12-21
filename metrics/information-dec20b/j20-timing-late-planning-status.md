# What follows from earlier planning and directional kernels

TIMING · `j20-timing-late-planning-status` · 21 December 2026 UTC · start `5f7fea49d`. External comparison for [the late reward result `c739ab41f`](j20-rank-late-planning.md), separate from [the source check on simulation](j20-timing-policy-status.md). I knew the assignment's references and expected the signed input to require a new stability premise. I tested this by substituting the retained witness into the earlier backup and approximation rules.

**Decision.** Given the retained witness, the planning upper bound is a short consequence of established policy-vector backups and strong directional kernels. This includes the label exponent and polynomial bit cost by an elementary rational implementation of an existing projection construction. No additional stability promise on the matrices is needed. I found no prior giving the full experiment from short noisy records. The distinction worth retaining is the statistical guarantee that supplies one small witness for all later rewards, together with its record cost. This comparison takes that guarantee as input. It does not independently check its proof or the observation lower bound.

## Which published interfaces apply?

* [Even-Dar, Kakade and Mansour, Definition 5.1](https://arxiv.org/pdf/1207.1388v1#page=6) and [Theorem 6.1](https://arxiv.org/pdf/1207.1388v1#page=7) plan with discounted rewards given a partially observable Markov decision process. The state construction uses beliefs in the supplied process. A signed tuple with a zero prefix weight and cancelling descendants need not yield those conditional probabilities. A larger stochastic simulator also needs a bound on the dimension used in their exponential term. Including all reward states in that dimension would lose polynomial dependence on their number.
* [Cassandra, Littman and Zhang, (6)–(8)](https://arxiv.org/pdf/1302.1525v1#page=2) combine sets of vectors by observation cross sums and action unions. [James, Singh and Littman, §4.2, Lemma 1 and (11)](https://web.eecs.umich.edu/`baveja/Papers/JamesSinghLittmanPlanningPSRs.pdf#page=4) use linear policy-tree vectors for predictive state representations. [Ong et al., (3)](https://www.comp.nus.edu.sg/`leews/publications/rss09.pdf#page=3) index separate vector sets by the fully observed state. The deterministic reward automaton state plays that role because its update depends only on the action and observation.
* [Agarwal and Har-Peled v2, Definitions 2.4 and 2.6](https://arxiv.org/pdf/2207.07211v2#page=5) distinguish containment of a centrally shrunk projection interval from preservation of its length. Use the former. The following substitution needs no stochastic interpretation of a vector or its direction.

## Direct substitution on the retained witness

Fix horizon $n$, accuracy $`0\lt\varepsilon\lt1`$, and fixed action count $p$, observation count $q$ and rank cap $r$. Assume [`c739ab41f` (2)](j20-rank-late-planning.md#information-retained-after-training). A signed tuple of dimension at most $r$ has weights $`M(u)=fA_ux`$ with pathwise absolute errors summing to at most $`E\le\varepsilon/8`$ over the leaves of **every** policy tree. This is one event before choosing the reward. Training once on length-$`2r-1`$ noisy open-loop records, its probability and the record exponent are inherited premises.

For an explicit $`s`$-state reward with transition $D$ and terminal values $`R(c)\in[0,1]`$, start with singleton vectors $`R(c)f^\top`$. The backup at state $c$ is the union over actions $a$ of the Minkowski sum over observations $y$ of child lists at $`D(c,a,y)`$ transformed by $`A_{a,y}^\top`$. This is just distributivity on unnormalized path weights. All vectors carry actual tree pointers. Ignore any pruning rule that needs a belief simplex.

For any direction write $I$ for a list's projection interval. A strong kernel with parameter $`0\le\eta\le1`$ retains a subset whose projection contains

```math
 T_\eta([l,h])=[(1-\eta/2)l+(\eta/2)h,\ (\eta/2)l+(1-\eta/2)h].
```

This map is monotone for interval inclusion, commutes with sums and satisfies $`T_\eta T_\gamma=T_{\eta+\gamma-\eta\gamma}`$. For a union, the left endpoint comes from a branch attaining the minimum left endpoint. Its trimmed left endpoint is at most the trimmed left endpoint of the whole hull because its right endpoint is no larger. The maximum right endpoint gives the other side. Linear images just change the queried direction. Thus the same containment parameter passes through the entire backup, including singular maps, and only the final subset selection adds error. At depth $n$ the parameter is at most $`n\eta`$. No factor from the number of leaves appears.

At the root direction $x$, all true values lie in the unit interval and signed values are within $E$ of them. Maximizing a retained root value costs at most $`n\eta(1+2E)/2`$ in signed value. True regret adds at most $`2E`$. Taking $`\eta=\varepsilon/(2n)`$ suffices. This substitution uses the same training event for arbitrarily many later requests including adaptive ones.

## Bit and policy costs of the published construction

[Agarwal, Har-Peled and Varadarajan, Lemma 3.6](https://sarielhp.org/p/01/fitting/fitting.pdf#page=12) take outer sample points, project them to the hull and keep input witnesses of the projections. [Theorem 3.7](https://sarielhp.org/p/01/fitting/fitting.pdf#page=13) gives the size exponent. Here is the direct bit implementation needed for this comparison. The fast real-arithmetic running time is unnecessary.

1. In affine dimension $b$ choose an input origin and a maximum absolute determinant basis of $b$ displacements in independent coordinate rows. The transformed list lies in $`[-1,1]^b`$ by column replacement and includes the origin and coordinate units. Its width in every unit direction is at least $`1/\sqrt b`$. If $`b=0`$, keep one point instead.
2. Replace the outer sphere by the faces of $`[-2,2]^b`$ with a rational mesh at most $`\sqrt\eta/(2b)`$ and within a constant factor of that spacing. A dyadic spacing follows by comparing squares. This takes $`O_b(\eta^{-(b-1)/2})`$ points. Project each mesh point to the hull by enumerating all affinely independent subsets of at most $`b+1`$ input points. Project to each affine span, test nonnegative barycentric coordinates, and take the nearest successful result. A nearest hull point belongs to such a simplex with positive coefficients by taking a minimal representation. Small moves inside its span are feasible, so the affine projection is exact. Keep its original input vertices.
3. For a maximizing point $v$ in unit direction $u$, follow $`v+tu`$ to the outer boundary at $z$, so $`t\ge1`$. Choose a mesh point $y$ there within $`\sqrt{b}\sqrt\eta/(2b)`$ of $z$ and let $w$ be its projection. Expanding $`\|y-w\|^2\le\|y-v\|^2`$ gives

```math
 2t\langle u,v-w\rangle
 \le 2\langle z-y,v-w\rangle-\|v-w\|^2
 \le \|z-y\|^2\le\eta/(4b).
```

This is enough for the half-width loss at both ends, since the retained vertices span $w$ in their convex hull. Affine coordinates transfer the result to all original directions.

At most $`W=O_r((n/\varepsilon)^{(r-1)/2})`$ vectors survive per list. Each of $s$ lists per layer has at most $`pW^q`$ candidates. Enumeration and linear solves have bounded dimension. If the signed tuple has entries of modulus at most one and common denominator $B$, and the product of reward denominators is $J$, vectors after $k$ backups have denominators dividing $`JB^{k+1}`$ and magnitudes at most $`(qr)^k`$. All exact projection calculations use fixed-order minors, and only original vectors continue. This charges polynomial bit work in the explicit reward length, $n$, $`1/\varepsilon`$ and the tuple bit length. One action and $q$ pointers per retained vector give $`O(nsW)`$ stored nodes and $`O(\log(2nsW))`$ bits for the current node. The reward state is already included. A mixed projection point is never used as a controller.

**Boundary.** The explicit signed planning implication above comes from composing the earlier results. I searched local notes, planning with multiplicity automata, predictive states and mixed observability, approximate pruning, directional kernels and indexed citations to the three planning papers. A source supplying the same fitted witness from the stipulated training or the complete late-reward operation at the same prices would change the end-to-end comparison. Literature priority and independent verification remain open.
