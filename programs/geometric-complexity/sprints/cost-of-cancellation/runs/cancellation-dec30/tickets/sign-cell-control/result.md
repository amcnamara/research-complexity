# The signs alone can pay for all translated losses

**Candidate for the slack obligation.** The [proof and exact budget (11)](proof.md) at `bd1bd4a02e622d70f1cfa200eddbc886edd15cab` give a single nonnegative factorization of width $`O(n^{\log_2 7}\log(2n))`$ with a prescribed addition costing $2pq$ inequalities. Here $n=t+p+q$. Take one complete bipartite allocation split, every repeated left subset tuple, all signs at fixed contrast $0\lt\delta\lt1$, and a common penalty $P\gt pq(1+\delta)$. The column fixes one word and **any** point of the box before seeing the row. The row knows only its prices. Equality is exact with all ties and no extra side information, randomness or error.

The addition is the centered payload box with evaluations $`\pm(X_{aj}-\lambda)`$ per segment, dilated by $`2(1+tN+N^2 7^d)`$ for power-of-two padding $`N=2^d`$. Its winning point reads only the signs. In the proof, the word loss at the column signs is cheap. Replacing those signs by the true signs leaves a signed matrix product among the errors. The middle column of the proof's equation (7) alone gives incorrect squared losses. The completion in (8) supplies the missing squares without recursing on them. This allows the actual Hamming deficit to pay for the signed errors through separate nonnegative row and column factors.

## Which inference fails

* In [the contrast bound (20)](../dense-mixtures/contrast.md) at `25079de5effcb086fa39e8cff71314ca447e56bd` one point per tuple must maximize on at least $`2^{0.99pq}`$ sign matrices. For this box **every** point maximizes on at most one sign matrix for a given tuple. The conditional lower bound stands. The proposed near-cubic extension to arbitrary cheap additions on this list fails, even counting the negative inequalities. The distinct experiment with optimizers constant across signs but varying by tuple is untouched.
* The [narrow threshold control (14)](../dense-mixtures/thresholds.md) at `6c63fb57d7c69e854b2e503dfeb0f703787daea7` treats all fractional assignments on a finite menu in $[1,1+1/(8n)]$, and a specified continuum. Its degree estimate uses an additive excess at most $1/8$ on any incident subset. Even normalizing the low weight to one gives excess $2\delta q/(1-\delta)$ on an all-high left star here. This eventually exceeds $1/8$. The present proof uses the repeated structure and the integer sign alphabet instead. It imposes no margin on observed totals.
* The closest unrestricted-addition ceiling is [the continuous control (32)](../dense-mixtures/repeated.md) at `045ae13d5bd828b1c537374acf54b7b4b91db15c`. It already gives the same exponent at all bounded positive weights on repeated tuples, and covers neighborhoods. It pays up to the same order for a summand built from gate constraints. The [fractional extension (28)](../dense-mixtures/contraction.md) at the same revision also enlarges the earlier finite-menu comparison at small constant contrast. The distinction here is the prescribed sign-only summand with exactly $2pq$ defining inequalities in its box lift and explicit factors for every column. There is no claim of a better unrestricted exponent.

### Residual after the permitted offsets

Here is a direct check against [the later mean test (25)](../dense-mixtures/mean.md) at `6923d129f0cf85dc85e0b27ac484df5516e790a1`. For the factors as displayed, its mean residual is at least $\delta pq/4$. This is a statement about these coordinates. A recombination can change the statistic.

Fix a tuple and pair $i,j$, and a translation before seeing the uniform signs. The mean test takes selector $i$, right set missing $j$ and variable left subset $S$. Its nonnegative offsets from the column vector must be valid lower bounds on at least three quarters of these subsets. Suppose $`A_i`$ is empty, an event of probability at least half under that test. In the row-sum term of (6) for each left label $a$, we have $x=0$, $`y=S_a`$ and $L=T=1$ in (3). Every coordinate with $\eta=-1$ has column weight $`(1-S_a)/2`$. These coordinates vanish when $`S_a=1`$, including for interior translations. Their offsets must be zero.

At the tested tie $`S=A_i=\varnothing`$, summing just those coordinates over $\epsilon$ and folds gives at corner $\tau$

```math
 \frac{\delta}{2}\left(\sum_l\sigma_{al}-\sum_l\tau_{al}\right)^2 .
```

Indeed the two linear terms in (3) cancel. For an interior point average this expression with the fixed corner weights. In either case its expectation over the row signs is at least $\delta q/2$, since the row sum has mean zero and second moment $q$. Sum over $a$, include the probability of the empty row and average over pairs. This proves the claim even when the translation depends on tuple and pair, and explains why the small-mean hypothesis fails for growing balanced sizes.

## Checks and scope

**Adverse pair.** Set $t=p=q=2$, $\delta=3/5$, $A=0$. Select the first selector, first left label and second right label. At the all-minus corner the word loses $2/5$ on the all-minus row. Flip only the sign at the first edge on the row, keeping the entire column fixed. The word now loses $8/5$ and the added deficit is $4B\delta$ with $B=33$. The two dot products scaled by $20$ are $8$ and $1616$. Replacing the true weights by the corner weights without the signed correction misses the second value.

**Replay.** Run the [exact check](checks.py) from this directory with `python3 -B checks.py` under Python 3.12 or later. Exact integer comparisons of independently built vectors give all $256$ rows against $1024$ corner columns, at width $606$. Among the $262144$ entries are $3328$ ties and $52224$ original losers at distance one from the translation signs. The same rows give $32768$ checks at the box center with two different decompositions. The script also checks weighted mixtures on three shapes, every scalar input with integral tags in range and every entry of the completed Gram matrix at sides $1,2,4,8$. The general argument for real contrasts and all points is in the proof.

**Formal coverage.** [SignCell.lean](SignCell.lean) at the proof revision checks the cut and corner identities, the two-product fold, interpolation, seven-product expansion, seven-square completion and the count recurrence. Use the repository's Lean 4.19 toolchain from the root with the built mathlib dependency tree available. The seven `#print axioms` outputs each list `propext`, `Classical.choice` and `Quot.sound`. The recursive matrix argument, factor separation and bounds, column mixtures, tie claims and mean comparison are paper arguments outside these lemmas.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/sign-cell-control
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/SignCell.lean")
```

## Prior art and next decision

The reusable ingredients are established. [Strassen, 1969, pages 354–355](https://doi.org/10.1007/BF02165411) gives the seven products. [Hrubeš, Theorem 1 and Section 4](https://users.math.cas.cz/~hrubes/PDFs/mrank.pdf#page=6) ([2012 publication](https://doi.org/10.1016/j.ipl.2012.02.009)) treats squared distances of consecutive integers. [Bogomolov and coauthors, v2, Lemma 1](https://arxiv.org/pdf/1401.8138v2#page=3) ([journal](https://doi.org/10.1007/s00454-015-9682-1)) gives the logarithmic polygon lift underlying the shifted slacks. None of these statements specifies a common centered addition for the allocation table. The deduction here is the exact square completion and its use with the same column throughout. External priority is open.

I checked the program and history indexes, lexical and semantic search, the academic graph and primary texts on 30 December 2026 UTC. Terms included paired slack, sign translations, Strassen products, integer squared distance, nonnegative rank, parabola folds and tight frames. The snapshots were S2AG CS v2 of 10 November 2026 with citing years from 2020, arXiv 316 updated through 29 December and Crossref to arXiv July 2026. I sampled references and citations by all three DOIs above and by arXiv `1401.8138`. The graph had no Strassen DOI match and sparse older references. A broader title lookup hit a local temporary storage limit. Public copies and the narrower index searches supplied the statements. Requests for OpenAlex records for Strassen and Hrubeš went to the shared literature queue. I did not identify separate arXiv editions for those two or reconcile all journal revisions.

**First gap.** The budget uses polynomial dilation. Simply rescaling the factors would also rescale the original word loss, whose coefficient must remain one. For general continuous weights a corner sign no longer specifies the weights in (5), and for unrepeated orientations the common left matrix in (6) disappears. The unrestricted positive lift and the full family of objectives remain open.

**Distinct next test.** On the same repeated sign rows prescribe exactly the undilated centered box. Determine whether its fixed deficit of $2\delta$ per mismatch still allows width $`o(n^3/\log^c n)`$ for every fixed $c$, or instead forces near-cubic width. This isolates the cost of the dilation while keeping sign information, box inequalities and all column choices fixed.
