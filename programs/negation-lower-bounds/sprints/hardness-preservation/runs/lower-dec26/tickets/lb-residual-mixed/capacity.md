# Simultaneous preservation of tree and graph answers

**Theorem.** Under [the isolation condition (6)](charge.md#a-sufficient-condition-on-the-tree-data), every one-response recovery of the requested seed OR in the fixed model satisfies

```math
rm\le (D/2+2U)m+Q/4+o(Q). \qquad (9)
```

This includes arbitrary coordinate projections with repetitions and zero constants at variable tree leaves, arbitrary constant words, and unrestricted fixed ones in $`o(D)`$ exceptional leaves. More generally the nonexceptional variable leaves may each have up to $`(1/2-\delta)\lceil k/2\rceil`$ fixed ones for any fixed $`\delta\gt0`$. The data on graph edges are arbitrary jointly polynomial positive circuits throughout. The [wire construction](https://github.com/amcnamara/research-complexity/blob/27a0ed9d174b4f045d634b5c5621c76ae491f3fa/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-threshold/attain.md) still matches (9) to $`o(D)`$ words.

## One response throughout

After pinning $`I_0`$ as in [the charge argument](charge.md), let $`b=r-f`$ be the number of remaining words. Denote their OR by $G$. Substitution in the [wrapper identity](https://github.com/amcnamara/research-complexity/blob/4475defccf1b6128917550d171ef41bea599ae3b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-dags/result.md#family-pins-and-cost) gives

```math
G(x)=A(x)\lor(B(x)\land F(\pi(x))),\qquad A\le B, \qquad (10)
```

where $F$ is **all of K3**, and $`A,B`$ are the polynomial positive zero and one cofactors in this one bit. The identity holds on the full cube. All dependence of the proposals, their two NOT inputs and the decoder on the source remains present. The cofactors are analytical comparisons. There is no second physical evaluation.

With fixed height $`h_0`$, write $`L=2(D/2^{h_0}-1)`$ and let $`N_*`$ count the extra physical positions of dirty subtrees and upper fresh leaves in [the decomposition](charge.md#separating-exceptional-leaves), so $`N_*\le(L+o(D))m`$. We prove

```math
bm\le Q/4+N_*+o(Q). \qquad (11)
```

Suppose instead there is an excess of $`\xi Q`$ along a subsequence for some fixed $`\xi\gt0`$. We have $`bm\le2Dm\le Q`$, and the total number $`Q+N_*`$ of positive outputs to consider is $`O(Q)`$. We work with the original graph and these individual extra positions.

## Accounting for the extra positions

Here are the changes to the proof at [the DAG checkpoint](https://github.com/amcnamara/research-complexity/blob/4475defccf1b6128917550d171ef41bea599ae3b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-dags/result.md). Its four arguments are used separately, since the graph alone need not compute (10).

1. In [the density estimate and two cutoffs](https://github.com/amcnamara/research-complexity/blob/4475defccf1b6128917550d171ef41bea599ae3b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-dags/density.md) include the $`N_*`$ extra positions as additional output indices $e$ along with the physical edges. On the isolated restriction $`g_{ei}`$ to word $i$, give each output weight $`q_{ei}=\Pr[g_{ei}(R_z)=1]`$ for the same fixed small outside density $z$, and let $`s_e=\sum_i q_{ei}`$. Use $p$ with $`2p\le z^{200}`$. Take the symmetric image $Y$ of [the sampling estimate](sparse.md), **unconditioned**, for all comparisons with product inputs from above. The proof of the multiplicative estimate and both uniform intervals uses only inclusion probabilities through width $`2a`$, bounded here by $`(s/m)^t`$ at width $t$ when $`2a\le\lceil c/2\rceil-1`$. We take the approximation width constant small enough. Thus the intersection argument and both cutoffs still work. Replacing $Q$ by $`Q+N_*`$ in the union and weight bounds still excludes $`o(Q)`$ source positions. The list $`E_i`$ with $`s_e\le10\ln m`$ and $`q_{ei}\ge m^{-1/10}`$ has size at most $`m^{6/5}`$ on each eligible word.

2. Omit further words from the choice of positive probe so that each remaining word has total weight in (6) at most $`Cm`$, with fixed $`C\ge1`$ so large that this omits at most $`\xi Q/8`$ positions. This follows from $`C_0 Dm\le C_0 Q/2`$. Call the resulting word set $I$. Do not pin the omitted words. In particular $`|I|m\ge Q/4`$. Choose $`\epsilon,\theta`$ in (2) of [the sampling estimate](sparse.md#one-weighted-word) for this $`C,\lambda`$, then $`\nu`$ as in its (4). Decrease $p$ if necessary to ensure its support intersection bound and $`m^c(2p)^s\le 2^{-k}`$. The eligibility tests used only $z$ and deterministic weights.

3. For physical edges alone use [the set-pair argument](https://github.com/amcnamara/research-complexity/blob/4475defccf1b6128917550d171ef41bea599ae3b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-dags/density.md#a-single-physical-count) on the admissible isolated positives in $I$. It gives one set $`\mathcal E`$ of at most $`(1/4+o(1))Q`$ physical edges. In each witnessing clique at most $`m^{6/5}`$ of these edges occur, since all belong to the corresponding list. Enlarge this set to $`\mathcal E^+`$ by adding every extra output with $`s_e\le10\ln m`$, paying at most $`N_*`$. Thus $`|I|m-|\mathcal E^+|\ge\xi Q/2`$ eventually. Except with probability $`o(1)`$ the positive is admissible and every passing extra output or passing clique edge outside $`\mathcal E^+\cap E_i`$ already passes on the negative by the other words. In particular the set-pair inequality was never applied to nonedges.

4. At each fixed stage apply [the simultaneous deletion proof](https://github.com/amcnamara/research-complexity/blob/4475defccf1b6128917550d171ef41bea599ae3b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-dags/preserve.md) with $`\mathcal E^+`$ in place of $`\mathcal E`$. The proof handles each output on the list separately up to its final use on a clique. Its second closure, on the output label only, charges $`O(m^{1/5}(\log m)^4)=o(k)`$ for terms of size at least two. The [two-density pivotal estimate](https://github.com/amcnamara/research-complexity/blob/4475defccf1b6128917550d171ef41bea599ae3b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-dags/pivots.md) is independent of the image law. The weak-position test now sums over $`s\le k`$ possible preimages. After one evaluation is fixed the others are still $`(\lceil c/2\rceil-1)`$-wise independent, as required by the width choice. In the pair estimate use the uniform affine map on the originally selected support without conditioning on row success. All remaining estimates only need independence of the transformed mask and image, their laws being invariant. In the sum over outputs replace $Q$ by $`O(Q)`$ and shrink the three fixed error tolerances accordingly.

Consequently, for any fixed $`\tau\gt0`$ there are deterministic sets $`F_e`$ of $`O(\log m)`$ source positions and an exception set of expected size at most $`\tau k+o(k)`$ on a uniformly chosen word of $I$. A position $x$ is covered if for every $`e\in\mathcal E^+`$ with $`x\in F_e`$ the reserve hits another member of $`F_e`$. Simultaneously for every deletion of covered, nonexceptional fresh bits, every originally passing clique is preserved and every passing extra bit stays on, except on an event of probability $`o(1)`$. The sizes and errors above are unconditional. Neither row success nor distinctness of the sampled evaluations has been imposed in these estimates.

## One stage satisfying all requirements

Use the nested stages of [the graph proof](https://github.com/amcnamara/research-complexity/blob/4475defccf1b6128917550d171ef41bea599ae3b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-dags/stages.md#minimizing-supports-in-nested-masks) with initial reserve $`r_0=p/2`$ and final density $p$. For each stage $t$ form $`S_t,Z_t`$ as in [the sparse experiment](sparse.md#combining-with-deletions-paid-for-by-a-reserve). Put $`d_t=|Z_t|`$. On collisions every $`d_t`$ is zero by convention. Otherwise the support minima decrease weakly, starting at most at $s$. Use the isolated positive $P$ with $`P_i=S'_t`$, and the negative candidate $N$ containing on word $i$ the next transformed mask together with $`Z'_t\setminus M`$. The other words of $N$ are independent masks of density $z$. The reserve is the initial transformed mask on $i$ and those other masks elsewhere. Use the same map for all positions.

Mark one member of each nonempty $`F_e`$. Among the unmarked positions charge each incidence with a set of size $`d\ge2`$ the cost $`-\ln(1-(1-r_0)^{d-1})`$. The cost per output summed over its positions is bounded by a constant depending only on $`r_0`$. Total incidences are $`O(Q\log m)`$. Thus by [the reserve count](https://github.com/amcnamara/research-complexity/blob/4475defccf1b6128917550d171ef41bea599ae3b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-dags/stages.md#a-constant-fraction-of-covered-positions), discarding positions of cost above a sufficiently large fixed constant depending on $`\xi,r_0`$, and those with more than $`(\ln m)^2`$ incidences, leaves at least $`\xi Q/4`$ candidates before removing the heavy positions of (2). The latter cost $`o(Q)`$ more. Every remaining candidate has coverage probability at least some $`\beta\gt0`$ by positive association, depending only on $`\xi,r_0`$ and the fixed bound on $`(Q+N_*)/Q`$. Its within-word reserve requirement excludes itself and involves $`O((\log m)^3)`$ bits. The constants in the size bound may depend on the stage. The probability bound does not.

By (4) of [the sparse estimate](sparse.md#combining-with-deletions-paid-for-by-a-reserve), conditional on choosing its word, each of at least $`\xi Q/8`$ candidates has probability at least $`\beta\theta s/(8m)`$ of being in $`Z'_t`$, covered, and having all the word's row caps satisfied on $`S'_t`$. These are the rows (6) off the designated isolations. Sum and divide by $`|I|\le Q/m`$. Since $`s\ge k/2`$, the expected number on this **one** experiment is at least $`\gamma k`$ for $`\gamma=\xi\beta\theta/128`$.

Choose the fixed number of stages $`T\gt4/\gamma`$ and $`\tau=\gamma/4`$. At a uniformly random stage let $M$ consist of all these successful candidates outside the exception set. Then

```math
\mathbb E|M|\ge 3\gamma k/4-o(k),\qquad
\mathbb E[d_t-d_{t+1}]\le k/T .
```

The second bound telescopes. Thus $`|M|\gt d_t-d_{t+1}`$ with probability bounded away from zero. This event requires distinct evaluations and all row caps. A qualifying support on word $i$ in $N$ would use at most $`d_t-|M|`$ points outside the next mask, contradicting its minimum after pulling back by the affine map. The other words of $N$ all lose with probability $`1-o(1)`$. Therefore $`G(P)=1`$ and $`G(N)=0`$ on the joint successful event.

Finally $`A(P)=0`$ with probability $`1-o(1)`$ by the multiplicative comparison below the seed after fixing $`R'_p`$, as in [the tree argument](charge.md#the-remaining-probes). Also $`B(N)=1`$ with probability $`1-o(1)`$. For this last test fix losing outside words and use the **original** uniform polynomial of degree below $c$ on all $k$ arguments. This separate distribution qualifies with probability $`1-o(1)`$, so the [seed comparison](https://github.com/amcnamara/research-complexity/blob/afb24aa47598bb40fcb46b32885434e721aea98c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-one/essential.md#separation-estimate) forces the cheap upper cofactor to accept a mask of density $`r_0`$ with probability $`1-o(1)`$. The same argument need not hold on a symmetric image with collisions.

All required high probability events can be imposed together. Now (10) forces $`F(\pi(P))=1`$ and $`F(\pi(N))=0`$. But the extra bits persist, so [the clean subtree comparison](charge.md#the-remaining-probes) preserves both true tree answers. The original graph answer is also preserved. Their majority cannot fall. This proves (11).

Combining (8) with (11) gives $`rm\le (D/2+2U+3L)m+Q/4+o(Q)`$ for every fixed height. Since $`Lm/Q\le 2^{-h_0}`$, we can take the limsup for each fixed height and then let the height grow. This proves (9). No polynomial bound, sampling error estimate or exceptional-leaf rate was assumed uniform in the height.
