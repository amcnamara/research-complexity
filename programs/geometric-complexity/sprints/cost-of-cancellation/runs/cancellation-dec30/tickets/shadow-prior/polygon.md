# The polygon constant is already explicit

The [shadow estimate](../negative-winners/polarity.md) at `4cb5ab3928c775cc0931806366a393e3fc04393d` has a close antecedent. **An earlier public proof gives the same base, a sharper polynomial factor and the same use of two coupled dimensions for regular polygons.** A second source supplies the step to arbitrary polygons. Neither attribution requires accepting a computer-assisted exclusion.

## Where to find the bound

Sidney Holden's [13 September 2026 submission, §1](https://github.com/ajt60gaibb/OpenProblemsInNLA/blob/55163265143e2f2b180268b2693ea7d582065806/references/holden-nr01-2026-09-13/report.tex#L58-L66) points to the [prior round](https://github.com/ajt60gaibb/OpenProblemsInNLA/blob/55163265143e2f2b180268b2693ea7d582065806/references/holden-nr01-2026-09-13/submitted/prior_round/NR01_rank_balance_partial.zip). Inside that ZIP, open `NR01_rank_balance_partial/report/nr01_rank_balance.pdf`, *Rank-balance bounds for regular-polygon slack matrices*. The earlier report has no printed byline. The [later manuscript, §2](https://github.com/ajt60gaibb/OpenProblemsInNLA/blob/55163265143e2f2b180268b2693ea7d582065806/references/holden-nr01-2026-09-13/report.tex#L68-L111) repeats the two-lift argument for eight facets. The [review scope](https://github.com/ajt60gaibb/OpenProblemsInNLA/blob/55163265143e2f2b180268b2693ea7d582065806/references/holden-nr01-2026-09-13/README.md) excludes the prior round. Cite the earlier report for the asymptotic claim.

Write $s$ for real nonnegative rank of the regular $n$-gon slack matrix, and $`V(s,h)`$ for the maximum number of vertices of an $h$-polytope with at most $s$ facets. In the report this function is $F$. Theorem 4.2, equation (15) and Corollary 6.1 give, in binary logs,

```math
\begin{aligned}
n &\le B(s)=V\left(s,\left\lfloor (s+1)/2\right\rfloor\right),\\[0pt]
B(s)&=\Theta\left(s^{-1/2}(27/4)^{s/4}\right),\\[0pt]
s&\ge \frac{\log n}{\gamma}+\frac{\log\log n}{2\gamma}-O(1),
\qquad \gamma=\tfrac14\log(27/4).
\end{aligned}
```

The proof applies Lemma 3.1 to **one** minimum factorization $`S=WH`$ and $`S^\top=H^\top W^\top`$. The two bounded lifts have at most $s$ facets each and dimensions $`\mathrm{rank}(H)-1`$ and $`\mathrm{rank}(W)-1`$. Sylvester's inequality bounds their sum by $`s+1`$ in (12)–(13). Both images have $n$ vertices. The smaller dimension suffices. Lemma 4.1 proves monotonicity of $V$ up to the indicated cutoff. Global monotonicity would be false.

## Arbitrary polygon shadows

[Petkov, Hexagon v1, 15 December 2026](https://hexagonmath.org/2612.02365v1), [Lemma 2.1 and Proposition 2.2](https://hexagonmath.org/pdf/2612.02365v1#page=4) give the weighted bounded-lift lemma and the regular case. Crucially, the [end of the proof of Theorem 1.3](https://hexagonmath.org/pdf/2612.02365v1#page=12), pp. 12–13, applies the lemma to both factors for an **arbitrary convex 30-gon**. Translate an interior point to zero. Its canonical slack matrix and the transpose are the slack matrices of the polygon and its polar. Each has positive weights on the rows giving constant weighted column sums. Each column affine hull intersected with the nonnegative orthant equals the hull of those columns. These hypotheses replace the constant unweighted sums used for regular polygons.

**Deduction.** The preceding properties hold for every convex $n$-gon, since the vertices and the normalized facet normals each have zero in the interior of their hull. Both hulls admit strictly positive barycentric weights for zero. The inequalities cut out precisely the polygon in its affine slack coordinates, and likewise for the polar. The two polygons have the same number of vertices. Thus the same pair of lifts and Lemma 4.1 give $`n\le B(s)`$ for any polygon of nonnegative slack rank $s$. By [Yannakakis's factorization theorem](https://doi.org/10.1016/0022-0000(91)90024-Y) in [the exact inequality-count formulation of Fiorini et al., Theorem 2.6](https://arxiv.org/pdf/1111.0444v2#page=7) and monotonicity of $B$, every polygon image of a lift with $a$ inequalities satisfies

```math
\log n\le\gamma a-\tfrac12\log a+O(1).
```

This is an upper bound on the size of the shadow. Existence of shadows attaining this rate remains a separate question. Ordinary matrix rank three alone fails the orthant hypothesis in general, as the prior round warns in Remark 4.3.

## Two discriminating budgets

* At $`a=10`$, [Goucha, Gouveia and Silva, v2, Definition 2.2 and Corollary 2.7](https://arxiv.org/pdf/1610.09868v2#page=4) maximize over all dimensions, with asymptotic base $`\varphi=(1+\sqrt5)/2`$. The unrestricted maximum is $`V(10,6)=50`$. The prior round, §5, gives $`B(10)=V(10,5)=42`$. Indeed, two dimensions of six cannot sum to at most eleven.
* At $`a=9`$, $`B(9)=30`$. Petkov's [Theorem 1.3](https://hexagonmath.org/pdf/2612.02365v1#page=2) gives the stronger finite bound of 29 vertices in a planar image of a bounded five-dimensional polytope with at most nine facets. His reduction also excludes every convex 30-gon at that budget. This extra exclusion uses computational evidence that was not replayed here. It supplies no uniform asymptotic improvement.

The first obstruction to importing the polygon proof literally into higher dimension is the number of vertices of the polar. Those vertices count facets of the original polytope. A bound on the smaller lift's vertex count alone can therefore miss the desired count. This comparison concerns attribution and does not give an independent verdict on the shadow estimate.
