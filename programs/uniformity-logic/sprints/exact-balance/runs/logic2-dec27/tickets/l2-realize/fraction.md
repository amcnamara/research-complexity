# A uniform lower bound for legal port pairings

REALIZE · [assembly](assembly.md) · [checks](fraction.py)

Fix an integer $`g\ge3`$ and at most $M$ classes of labeled ports. On a given simple graph allow any already fixed edges. Require degree plus number of ports at each vertex to be at most three. In each class draw independently a uniform bijection between two lists of equal length, or a uniform perfect matching of one even list. A pairing is legal when it creates no cycle of length at most $g$ using **any** new edge. Count a loop as length one and a parallel pair as length two. Cycles made entirely of fixed edges are allowed.

**Claim.** The probability is either zero or at least $`\epsilon(g,M)\gt0`$, uniformly in the number of vertices, background graph and class sizes. No convergence hypothesis or positive limiting class density is needed. For the [side labels](assembly.md) take $`g=2R+1`$ and one class per unordered pair of side types. Under the local checks, every legal completion realizes the entire proposed histogram. The probability refers to port matchings, which can give repeated copies of the same graph.

## One large class

Set $`V_i=3\cdot2^i-2`$, $`C=3V_{g-1}`$, $`K=6V_g`$, $`B=4C`$ and $`m_0=2(K+B)`$. First treat one bijection of size $`m\ge m_0`$ over any fixed simple background satisfying the stated degree-plus-ports bound. Call a new pair bad if its edge belongs to a short cycle, and let $b$ count bad pairs.

**Few defects in expectation.** Fix a left port at $x$. Start exploring from $x$ through distance $`g-1`$, leaving its edge out. Reveal previously unexposed mates one at a time at reached vertices, except for the chosen left port. Query right ports even at the outer layer. Stop on finding the chosen port's mate. Until that happens these are ordinary deferred decisions, with the unexplored bijection uniform. Each query has conditional hit probability at most $`1/(m-C+1)`$, since there are at most $C$ queries in total by the degree bound. A query at a different left port cannot hit. If the edge is bad, deleting it still leaves its mate vertex within reach and the search must hit. This also detects a loop. Thus

```math
 \mathbb E b\le \frac{m C}{m-C+1}\le 2C,\qquad
 \Pr(b\le B)\ge \tfrac12 .
```

**Compare counts.** Let $`N_b`$ be the number of bijections with $b$ defects. For $`1\le b\le B`$ choose a bad pair $xy$ (left to right), then a clean pair $uv$ whose right endpoint is outside both closed radius-$g$ balls at $x,y$. There are at least $`b(m-K-b)\ge bm/2`$ ordered choices. Switch to $xv,uy$. The distance argument of [assembly](assembly.md) works in this multigraph too. Each crossing is long in the remaining graph, and any remaining path bypassing the clean edge $uv$ has length at least $g$. No new short cycle arises. At least the chosen defect disappears.

In the resulting bijection the old right port at $y$ is within distance $`g-1`$ of $x$. The rest of a cycle witnessing the chosen defect survived, since it could not use the clean donor. To specify an incoming switch it suffices to give the original left port at $x$ and that right port. Exchange the two current pairs at those ports. This gives at most $mC$ incoming switches per target, with multiplicities of ports already included. Consequently

```math
 \frac{bm}{2} N_b\le mC\sum_{a\lt b}N_a,\qquad
 \frac{m!}{2}\le \sum_{a=0}^{B}N_a
 \le N_0\prod_{b=1}^{B}(1+2C/b)
 = N_0\binom{B+2C}{B}.
```

Write $`\eta=(2\binom{B+2C}{B})^{-1}`$. This proves the one-class lower bound $`\eta`$. A uniform perfect matching of $2m$ ports is obtained by a uniform equal bipartition followed by a uniform cross-bijection, since every matching admits $`2^m`$ oriented splits. The bound holds for every fixed split.

## Small classes and conditioning

If a legal pairing exists, fix its restriction to all classes with fewer than $`m_0`$ pairs. The probability of drawing each of these particular restrictions is at least $`\frac{1}{(2m_0)!}`$. Their union with the prescribed background is simple and has no forbidden cycle. Now reveal large classes one by one. Conditional on **any** legal prefix, the next class still has its original uniform law and the preceding proof gives success probability at least $`\eta`$. It suffices to take

```math
 \epsilon(g,M)=\min\left\{\eta,\frac{1}{(2m_0)!}\right\}^{M}.
```

Thus the obstruction to positivity, for supplied ports and fixed edges, lies entirely in the bounded classes. The deterministic criterion in [assembly](assembly.md) uses a smaller threshold. The probability statement does not give a way to find the retained graph from the size.

## Why an empirical degree limit alone is insufficient

Compare [Bordenave and Caputo v2, Section 4.2 and Theorem 4.5](https://arxiv.org/pdf/1308.5725v2#page=21), [Delgosha and Anantharam v1, Theorem 5](https://arxiv.org/pdf/1908.00964v1#page=23) and [Baldasso, Pereira and Reis, Theorem 3.7](https://alea.impa.br/articles/v23/23-05.pdf#page=16). The following tests concern the stated bounded entries and convergent empirical law with symmetric total matrix and even diagonal. Do not infer a positive limit for **every** such sequence.

Use two diagonal colors and forbid lengths through three. Give exactly $r$ vertices two red stubs each and every other vertex one blue stub, with $`n-r`$ even. The blue edges always give a matching. The empirical degree-matrix distribution tends to the point mass on one blue stub for any bounded $r$. All the sums are admissible.

* For $`r=3`$ on odd sizes no red matching works. Either simplicity fails or the three vertices form a triangle.
* Even when **every** sufficiently large size is feasible the probabilities need not converge. Take $`r=4`$ at even sizes and $`r=5`$ at odd sizes. Exactly a single simple red cycle works. For $r$ labeled vertices there are $`(r-1)!/2`$ such cycles and $`2^r`$ assignments of the labeled ports per cycle. Out of $`(2r-1)!!`$ pairings the two probabilities are $`48/105`$ and $`384/945`$, different positive constants.

This identifies a missing qualification in that unrestricted transfer. It does not audit other uses of the papers or sequences where all active colors have positive limiting densities. The estimate above gives a uniform lower bound conditional on feasibility, without claiming a limit. Compare also [Lu and Székely, Theorems 1, 3 and 9](https://arxiv.org/pdf/0905.3983v4) on avoiding prescribed partial matchings and on girth. The switch count is a direct argument for the bounded background and mixed classes here. The PRIOR lane flagged the colored-configuration sources during this run. No priority claim is made.

## Verification

Run `python3 -B fraction.py`. The red pairings are counted directly at sizes three, four and five. Four bipartite port fixtures give respectively 720, 48, 128 and 324 legal outcomes among 5,040, 5,040, 720 and 720 bijections. The replay verifies strict defect decrease, persistence of a short bypass and the incoming count on every allowed switch in these fixtures, including repeated endpoints and fixed triangles. The small tests are below the sufficient large-class threshold. The general probability inequalities are hand arguments.
