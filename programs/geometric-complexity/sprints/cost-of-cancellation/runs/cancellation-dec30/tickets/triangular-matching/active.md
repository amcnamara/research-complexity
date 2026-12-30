# Which ancestors have nonzero net coefficient at the opponent?

[The product test (47)](product.md) concerns high rank across **all** pieces of each counted gate. On the actual opposing cell one can add a different guarantee. For that construction, each hit comparison has $`\Omega_a(\log^2 N)`$ distinct proper ancestors contributing with nonzero signed coefficient to its preactivation at that opponent. More generally use any integer $`1\le q\le N/\log^4 N`$ in the same product. Then the simultaneous requirements become

```math
\begin{aligned}
&\Omega_a\left(\max\left\{1,\frac{q\log\log N}{\log^2 N}\right\}\right)
&&\text{contracting comparisons hit at one opponent},\\[0pt]
&\Omega_a\left(\frac{N}{q\log^2 N}\right)
&&\text{proper ancestors contributing at that opponent per hit}.
\end{aligned}\qquad (52)
```

The open-cell and vertex quantifiers are as in (47). In particular $q=1$ forces a single such gate with $`\Omega_a(N/\log^2 N)`$ contributing ancestors. The row count in (52) is after summing signed path coefficients from each raw comparison row, and counts it just once for that destination. These contributions concern the preactivation at the opponent. Its negative backward coefficient is required at the **source**. No lower bound on passage to the final output at the opponent is claimed.

## A support calculation for the random face

Keep $b,p,l$ as in [the product](product.md#a-single-neighborhood-for-many-independent-blocks), so $`p=q\binom b2`$, $`l=\lfloor N/(128p)\rfloor`$. With probability tending to one, simultaneously for all nonzero vectors in the direction space of the random face, a vector touching $h$ paths requires at least $`c_a hl`$ distinct raw comparison rows in **any** linear representation, for some constant $`c_a\gt0`$.

Indeed the support of such a vector is the union of $h$ whole paths, because the alternating path vectors have disjoint edge supports. In particular it contains a matching of $hl$ edges using private interiors. For any **fixed** support with such a matching, select one such matching before assigning labels. The probability of the random subdivision containing those prescribed edges is at most $`(4/N)^{hl}`$ for all large $N$. Reveal the positions of each prescribed pair in a uniform permutation of all labels in turn. There are at most $`p(4l+1)\le N`$ possible subdivision edges and at least $`N-2hl\ge N-N/64`$ remaining positions before each draw. Exterior pairs do not count as subdivision edges.

In the span of any $s$ raw rows, at most $`(D+1)^s`$ different supports can occur. For each vector choose a basis among the coordinate functionals vanishing on it, restricted to this span. Their span determines the whole zero set, and the basis has at most $s$ indices. Allowing all choices of at most $s$ raw rows multiplies the bound by at most $`(G+1)^s`$. For $`s=\lfloor c_a hl\rfloor`$ the product of the two counts times $`(4/N)^{hl}`$ is at most $`N^{-hl/2}`$ for small enough $c_a$. Sum over $`1\le h\le p`$. This estimate is additional to the high-rank condition (19).

## Why hits read such vectors on the opposing cell

Choose the base price $w_0$ in the normal cone of the face as in the product proof, generically avoiding the zero hyperplanes of **all** preactivation gradients outside the face direction space. There are only finitely many. Shrink the neighborhood so that every open cell meeting it has $w_0$ in its closure, and all signs strict at $w_0$ persist. No strict sign at the base can give a hit between two terminal prices in this neighborhood. For a hit, the preactivation therefore vanishes at $w_0$ and is strict at the opponent. Its linear gradient on that opposing cell is nonzero, annihilates $w_0$ and hence lies in the face direction space.

Forward substitution gives this gradient as one copy of its own raw row plus a real combination of raw rows of proper ancestors. Each coefficient collects all paths from its own raw input term. On the opposing open cell one can use **any** compatible fractions at the persistent ties since their resolved linear forms are zero there. Taking fraction zero at each such tie uses only strictly active internal comparisons on contributing paths. The support calculation gives at least $`c_a l-1`$ proper contributing ancestors. If a set of hit gradients together touches $h$ paths, a generic linear combination touches all of them, so the union of their raw origins including themselves has size at least $`c_a hl`$.

The argument [(48)–(49)](product.md#bounding-sets-with-no-opposing-factor) applies unchanged for the indicated range of $q$. The bound for zero hits is at most $`(C/b)^q=o(1)`$ even for a single block. This gives (52). It does not force different gates hit at one opponent to touch different paths.

## Allowing different probe prices

There is a complementary guarantee for the same product. Outside another vanishing fraction of vertices, on each source mask one can take one hit per block **with possibly different opponents** so their combined gradients touch all $q$ blocks. Indeed for one block use every prescribed $t$-set as a row on the first edges of its paths, perturbed from $w_0$ by a common small positive scale. Take as columns the block matchings for which some terminal extension and mask has no high-rank hit at any such row. Clip using that extension on every row. Low-rank signs are stable, and after division by the scale the slack of that one block is exact. With every row available, [(15)](simultaneous.md#the-rank-test-for-a-dense-row-set) gives column density at most $`(5/4)Gt\,2^{-\delta_0 m}`$. Choose the original constant in $m$ large enough to union bound over $q$ blocks.

For the remaining vertices, each block has a hit on one probe under each source mask. Move to an incident open cell at that probe. Its gradient still pairs nontrivially with that block since the linear form vanishes at $w_0$ and takes a nonzero value at the probe. The support calculation gives $`\Omega_a(ql)=\Omega_a(N/\log^2 N)`$ distinct raw origins across these tests, allowing repetitions of a destination gate. One cannot count the same origin anew at each probe.

This is a hand argument. The closest local comparisons are [signed contributions on one execution](../scalar-records/execution.md) at `4912abeb9d7a7895ca7728534c7d49556113ffff` and the [bipartite matching image](../slope-cover-control/result.md) at `313f12ec151661a8ce254f1ff16ca50295ec2b94`. Here the destination must contract in a specified resolution on a source cell and have an opposing sign on another actual cell of the same complete perfect matching graph. The previous simultaneous independence of many destination slopes is not inferred here.
