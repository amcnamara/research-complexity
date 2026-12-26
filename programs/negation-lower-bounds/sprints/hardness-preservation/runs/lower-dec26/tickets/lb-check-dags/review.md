# CHECK of one half-clique query with shared positive edge circuits

**Confirmed.** The graph implication [from (18) to (19)](https://github.com/amcnamara/research-complexity/blob/4475defccf1b6128917550d171ef41bea599ae3b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-dags/stages.md) in `lb-residual-dags` holds at `4475defccf1b6128917550d171ef41bea599ae3b`. The conclusion applies to arbitrary shared positive DAGs in the assigned model. The review stops at the graph statement. Whole-tree placements, the physical prefix and changes to a negation budget are outside this verdict.

The hard case is that different positive inputs can use different cliques and that a single edge can test many words. The proof counts one set of physical edges over all relevant cliques. It then keeps an entire passing clique on a single losing input. My independent check of the adaptive choice in (23) uses second moments over **all** positions of the original polynomial image. The finite tests below show why treating the selected positions as independent of the masks could give an incorrect answer.

## Statement and scale

Use $`w=\lfloor\sqrt{n/8}\rfloor`$, $`Q=\binom w2`$, $`K=\lceil w/2\rceil`$ and the least prime $m$ at least $`(\log_2 n)^2(\log_2\log_2 n)^3`$. Keep the assigned K3 choices and rounding fixed. On field-indexed bits, $h$ accepts iff the ones contain a qualifying image of $`1,\ldots,k`$ under a polynomial of degree below $c$ over $`\mathbb F_m`$. Qualification requires at least $`\lceil k/2\rceil`$ distinct values. Here $`k=\Theta(\sqrt m)`$, $`c=\Theta(k/\log m)`$ and $`c\log_2m\le(1/2-\gamma)k`$ for fixed $`\gamma\gt0`$.

Take $`b\ge1`$ independent words, $`bm\le Q`$. The DAG outputs the $Q$ edge bits and $`A\le B`$ on the whole cube. Charge each binary AND or OR once. Constants, wires and fan-out are free. Allow arbitrary depth, sharing and nonuniform redesign, with no NOTs. Only $J$, the test for a $K$-clique on these bits, is granted separately. For every fixed size exponent $a$ and $`\delta\gt0`$, eventually a DAG of size at most $`n^a`$ satisfies

```math
\left[\ \bigvee_{i=1}^{b} h(x_i)= A(x)\lor(B(x)\land J(x))
\ \text{whenever at most one word wins}\ \right]
\ \Longrightarrow\ bm\le(1/4+\delta)Q .
```

Suppose instead there is a subsequence with excess at least $`\delta Q`$. Bertrand's bound gives $`m=\Theta((\log n)^2(\log\log n)^3)`$, so $`k/\log m=\Theta(\log n\sqrt{\log\log n})`$. In particular $`b2^{-k}=o(1)`$, $`m^{6/5}=o(w)`$ and a fixed exponential decay in $`k/\log m`$ beats every fixed polynomial in $n$.

## From circuits to one set of edges

I checked [density.md](https://github.com/amcnamara/research-complexity/blob/4475defccf1b6128917550d171ef41bea599ae3b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-dags/density.md) against the [earlier sampling proof](https://github.com/amcnamara/research-complexity/blob/afb24aa47598bb40fcb46b32885434e721aea98c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-one/essential.md#separation-estimate). Use $Y$ for the image of a uniform polynomial before testing qualification and $`R_z`$ for an independent mask with independent bits of bias $z$. Couple increasing densities by a uniform arrival time per bit. Any specified $t$-set lies in $Y$ with probability at most $`(k/m)^t`$ through $`t=c`$ by assigning distinct preimages and interpolating. After fixing one evaluation the same bound holds for the other evaluations through $`c-1`$. The expected number of pair collisions is $`O(k^2/m)`$, hence $Y$ qualifies with probability $`1-o(1)`$.

### The uniform error in (1)–(3)

For one word and any fixed $`0\lt z\lt1`$, use width $`a_0=\lfloor\eta k/\lceil\log_2m\rceil\rfloor`$, $`T_0=16a_0\lceil\log_2m\rceil`$ and $`L=64T_0/z`$. Take $`\eta\gt0`$ small enough for $`2a_0\le c-1`$ and $`Lk/m\le\min(1/4,z/2)`$. The two places an error could accumulate are as follows.

1. **Closure.** For a law on sets of size at most $`2a_0`$ whose probability of containing any prescribed $t$-set is at most $`L^{-t}`$, the mask misses all members with probability at most $`4^{2a_0}2^{-T_0}\le m^{-8a_0}`$. I checked the loss calculation. At current width $u$, force a carried set into a fresh mask of density $`z/T_0`$. Failure to shorten requires a unique distinct carried set of size $u$ in the union. For each union its possible failing labels have original mass at most $`L^{-u}`$, since each still contains that carried subset in its original set. Forcing costs at most $`(T_0/z)^u`$, giving mean loss at most $`64^{-u}`$. With probability at least $`3/4`$ one can discard at most $`2^{-u-1}`$ and lower the width by one. The sum of allowed losses is at most one half. The induction bound $`4^u2^{-t}`$ with $t$ rounds left survives since $`2(1/4+1/4)=1`$. The union of the fresh masks is dominated by $`R_z`$.
2. **Gate labels.** Close the binary combination by adding each missing term $S$ of width at most $`2a_0`$ whose union with $`R_z`$ fails with probability at most $`m^{-8a_0}`$. At closure there are at most $`L^t`$ minimal terms of size $t$. Otherwise a uniform such term $D$ gives a maximizer of $`L^{|U|}\Pr[U\subseteq D]`$ strictly inside a term, since the empty set scores one and whole terms score below one. The conditional differences satisfy the preceding sampling bound, forcing acceptance of $U$ and contradicting minimality.

An addition can create an error anywhere above the mask only if the old function failed on $`R_z\cup S`$. Trimming widths above $`a_0`$ can lose an acceptance anywhere below $Y$ only when a deleted term lies in $Y$. The two error bounds per gate are $`(m+1)^{2a_0}m^{-8a_0}`$ and $`\sum_{t\gt a_0}4^{-t}`$. Induction along the DAG and a union bound charge gates once. This gives (2) on whole intervals, even when the probes are selected later.

For a shortest label term of width $`d\ge1`$, the label passes on $Y$ with probability at most $`\sum_{t\ge d}(z/2)^t\le2z^d`$, and on the mask with probability at least $`z^d`$. Constants work directly. Thus (1) holds with additive $`n^{-\omega(1)}`$ uniformly over restrictions. For (3), first fix a mask of density $p$ and apply (1) at density $p$. The resulting union of two masks has density at most $`2p\le z^{200}`$. Dominate it by the intersection of 200 independent masks of density $z$. Acceptance on the intersection implies acceptance on every mask.

### Counting while the witnessing clique changes

Let $`g_{ei}`$ be the predicate of edge $e$ on word $i$ alone, $`q_{ei}=\Pr[g_{ei}(R_z)=1]`$ and $`s_e=\sum_i q_{ei}`$. Dropping the words failing (4) from the sampling list costs at most $`10Q((\ln n)/m+(\ln m)/m^{1/10})=o(Q)`$ positions. Their input bits remain available. Write $I$ for the retained words. For $`i\in I`$ the sums of $`q_{ei}`$ over edges with $`s_e\le10\ln n`$ and $`s_e\le10\ln m`$ are at most $`m^2`$ and $`m^{11/10}`$ respectively. Consider an isolated positive inside an affine image of $`R_p\cup Y`$ on this word.

* If $`s_e\gt10\ln n`$, failure on independent outside masks of density $z$ has probability at most $`\exp(1-s_e)`$. This follows by testing each other word in isolation. Summing over $Q$ suffices.
* For $`s_e\le10\ln n`$ and $`q_{ei}\lt m^{-1/10}`$, (3) and (4) bound the probability of any passing edge by $`2m^4m^{-199/10}+Qm^2n^{-\omega(1)}=o(1)`$, including all affine maps. This yields admissibility.
* For the remaining edges with $`s_e\gt10\ln m`$ there are at most $`m^{21/10}`$ candidates. The outside failure bound suffices again. What remains is $`E_i=\{e:s_e\le10\ln m,\ q_{ei}\ge m^{-1/10}\}`$ of size at most $`m^{6/5}`$.

Take $`\mathcal E`$ to be the edges with $`s_e\le10\ln m`$ used by any passing clique on any admissible isolated probe. For each such edge choose its own witnessing clique. Inside that clique every edge of $`\mathcal E`$ lies in the corresponding $`E_i`$. Removing one endpoint of each other such edge can preserve both endpoints of $e$ by simplicity. The complement $`B_e`$ of the remaining vertices meets every other edge and misses $e$. If two edges both preceded their own complements in a permutation, the two cross-intersections would have to precede each other. Summing these disjoint probabilities $`1/\binom{|B_e|+2}{2}`$ gives

```math
|\mathcal E|\le\binom{w-K+\lceil m^{6/5}\rceil+2}{2}
=(1/4+o(1))Q,\qquad |I|m-|\mathcal E|\ge\delta Q/2 .
```

This argument uses one physical edge count even if all its positive certificates change between probes.

## Preserving the same clique

### Pivotal coordinates

I checked [(6)–(8)](https://github.com/amcnamara/research-complexity/blob/4475defccf1b6128917550d171ef41bea599ae3b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-dags/pivots.md) for an arbitrary increasing function $g$, with $`0\lt u\lt v\le z^2`$ and $`q=\Pr[g(R_z)=1]`$. The external analytic input is [Friedgut's theorem](https://doi.org/10.1007/PL00009809) on the unbiased cube, in [O'Donnell, section 9.6 following Theorem 9.28](https://arxiv.org/pdf/2105.10386v1#page=269). Bounded total influence gives approximation to fixed error by a Boolean function of a bounded number of coordinates, independently of dimension.

Differentiating the acceptance polynomial gives the sum of the pivotal probabilities. Its integral over a density interval is at most one. Continuity gives a dyadic density inside the interval with sum at most twice the reciprocal length. In each independent digit block the chance that digit $j$ is decisive is at most $`2^{1-j}`$ by the preceding digits, independently of pivotality determined by other blocks. Thus total influence increases by at most a factor two. Given the outcomes of the chosen blocks, their digits supply no further information about the remaining bits. Taking the conditional majority therefore incurs no greater error. This justifies the intermediate predictor on a bounded set $D$ of original positions.

Let $`d=(v-u)/3`$. Use a predictor of error $`\xi`$ at an intermediate density in the middle third. Count $l$ positions outside $D$ that turn on $g$ when added to $`R_u`$. Condition on $`R_u`$ and the predictor bits. When $`l\gt0`$, at least one activation has conditional probability at least $d$ by the intermediate time. If the predictor says zero this charges a disagreement with factor $`1/d`$. If it says one, later rejection already forces a disagreement. Also later rejection requires every activating position to stay out whenever the low mask fails. Hence for any positive integer $M$,

```math
\mathbb E[l\,\mathbf 1_{\{g(R_v)=0\}}]
\le M\xi(1+1/d)+\sup_{j\gt M}j(1-d)^j .
```

For small $q$ take $`D=\varnothing`$ instead. The midpoint acceptance is at most $`q^2`$ by mask intersection, so $`\Pr[l\gt0]\le q^2/d`$. Multiply by $`\sup_{j\ge1}j(1-d)^j`$ to obtain the required relative error for $`q\lt\alpha`$. For larger $q$ choose $M$ and then $`\xi`$ to make the display at most $`\epsilon\alpha`$. Thus $`|D|\le C`$ with $`C,\alpha`$ fixed **before** the next two tolerances.

For $`j\in D`$ call the coordinate strong if $`g(R_v+j)`$ passes with probability at least $`1-\eta`$. Otherwise apply the predictor to the function with $j$ forced, using a set $`L_j`$ excluding $j$. Its negative prediction has probability at least $`\eta-\xi'`$. Success after clearing $`L_j`$ is independent of this prediction and implies success before clearing. Therefore its probability at density $u$ is at most $`\xi'/(\eta-\xi')\le\rho`$ for sufficiently small $`\xi'`$. This verifies (8) even though the predictor itself need not be increasing.

### Simultaneous deletions

Fix $`0\lt r_0\le r\lt u\lt v\le p`$. The [two probes](https://github.com/amcnamara/research-complexity/blob/4475defccf1b6128917550d171ef41bea599ae3b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-dags/preserve.md#sampling-and-claim) use a word chosen uniformly in $I$, a support $`S\subseteq R_r\cup Y`$ of size at most $k$, and $`Z=S\setminus R_r`$. Choose $S$ using the active word samples alone. Primes denote the action of a fresh uniform invertible affine map on the entire word experiment. Allow any deletion set $`M\subseteq Z'`$. The positive $P$ has just $`S'`$ in that word. The proposed negative $N$ has $`R'_v\cup(Z'\setminus M)`$ there and independent outside masks $O$ of density $z$ elsewhere. The reserve $W$ uses $`R'_{r_0}`$ and $O$.

For each fixed map the transformed image and mask process have their original independent laws. The minimizer $S$ need not have that property. Conditional on $`R'_r`$, use (2) on $`G(X)=g_{ei}(R'_r\cup X)`$ at density $`d'=(u-r)/(1-r)`$. One can fill in fresh unused bits on $`R'_r`$ to realize $`R'_u=R'_r\cup V`$ with a fresh mask $V$ of that bias.

At the output shorten to $`s=\lceil10\log_2m\rceil`$ and repeat closure with $`\lambda=64\cdot16s\lceil\log_2m\rceil/d'`$. The error $`\sum_{t\gt s}4^{-t}+(m+1)^sm^{-8s}`$ suffices for the $`m^{6/5}`$ edges in the list. This gives both intervals in (13). Protect every position of $`Z'`$ in a final minimal term of size at least two contained in $`Y'`$. Expected cost is at most

```math
m^{6/5}\sum_{t=2}^s t(\lambda k/m)^t
=O(m^{1/5}\log^4 m)=o(k).
```

Require $M$ to avoid the protected positions. If a passing edge in $`\mathcal E\cap E_i`$ fails, a final term inside $`Z'`$ must intersect $M$. Otherwise adjoining it to $V$ restores the edge by the upper interval. The protection forces a singleton $`j\in M`$. Consequently (15) holds, including success on $`S'`$ and $`R'_u+j`$, failure on $`R'_v`$ and failure on every isolated outside mask. The argument works for every allowed $M$ on the same event.

For each $`e\in\mathcal E`$ take one fixed list $`F_e`$ of all strong positions over retained words whose lists contain $e$. Since nonempty predictor sets require $`q_{ei}\ge\alpha`$, $`|F_e|\le Cs_e/\alpha`$. I rechecked the three costs in [the exception argument](https://github.com/amcnamara/research-complexity/blob/4475defccf1b6128917550d171ef41bea599ae3b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-dags/preserve.md#classifying-the-singletons-on-one-physical-edge).

* **Outside the predictor**, drop the success condition on $`S'`$ and enlarge membership to $`Y'`$. Independence gives the factor $`k/m`$ times $`\epsilon q_{ei}\exp(1-s_e)`$.
* **Weak positions** with a companion from $`L_j`$ in $`S'`$ cost $`O(m^{6/5}k^2/m^2)=o(k)`$ in total by double transitivity conditional on $S$. Without a companion, force $j$ and clear $`L_j`$ in $`R'_r\cup Y'`$. Sum over the $k$ evaluation positions that might give $j$, each of probability $`1/m`$. For each such conditioning apply (1) to the remaining image after fixing the mask. Width $`2a_0\le c-1`$ suffices. Averaging with the fresh mask recovers density $u$, so the cost per position is at most $`(k/m)(2\rho+n^{-\omega(1)})\exp(1-s_e)`$.
* **Strong positions** must be protected when the outside failures hold but any substitution in (17) fails. For a substitute in word $`\ell`$, omit the outside failures for $i$ and $`\ell`$. The rest are independent of that test and cost at most $`\exp(2-s_e)`$. The test fails with probability at most $`\eta`$, also when the substitute is in the original word. Image membership is independent of these tests.

Summing first over words for a fixed edge, the factors $`s_e\exp(1-s_e)`$ and $`s_e^2\exp(2-s_e)`$ are at most one and four. Averaging over $`|I|\ge Q/(4m)`$ words now bounds the mean protected count by

```math
4k\left(\epsilon+2C\rho/\alpha+4C^2\eta/\alpha^2\right)+o(k).
```

Choose $`\epsilon`$ first, then $`\alpha,C`$, then $`\rho,\eta`$ to reach $`\tau k+o(k)`$. Constants in the companion count can grow at this last step. Call a position covered if each incident list has another member in $W$ as in (11). Restrict deletions to covered positions outside all three protection rules and the longer terms. Any lost edge of the clique would then give a strong singleton in the deletion set. All its substitution tests pass. Since that other member is already present in the relevant mask of $N$, positivity restores the edge. No estimate was conditioned on a chosen clique.

## Choosing a stage without a circular constant

Take $z$ small enough that $`m^cz^{k/2}\le2^{-k}`$, then $p$ small enough for $`2p\le z^{200}`$ and $`m^c2^kp^{k/4}\le2^{-k}`$. These are fixed choices by the seed inequality. Set $`r_0=p/2`$. For a fixed number $T$ of equal intervals from $`r_0`$ to $p$, let $`r,v`$ be the endpoints of interval $t$ and $u$ its midpoint.

As in [the minimum in (20)](https://github.com/amcnamara/research-complexity/blob/4475defccf1b6128917550d171ef41bea599ae3b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-dags/stages.md#minimizing-supports-in-nested-masks), minimize the number $`d_t`$ of positions outside $`R_r`$ over qualifying supports inside $`R_r\cup Y`$, using a fixed tie order. Use that minimizer as $S$, taking empty sets and zero minima if $Y$ fails to qualify. Feasibility persists and the minima decrease weakly. With probability $`1-o(1)`$ every support meets the last mask in fewer than $`k/4`$ positions by the union bound over $`m^c`$ supports and at most $`2^k`$ subsets each. Thus $`|Z|=d_t\ge k/4`$ with high probability. Under $`|M|\gt d_t-d_{t+1}`$, a support surviving in $`N_i`$ would pull back to a candidate with fewer than $`d_{t+1}`$ positions outside the next mask. Even reappearing deletions inside that mask cannot help.

### Independent check of (23)

Let $`L_t`$ count the covered positions of $`Z'`$ at stage $t$ before protection. Mark one position of each nonempty $`F_e`$. At least $`\delta Q/2`$ unmarked positions remain in the retained words. Each incident list of an unmarked position has size $`d\ge2`$. Put $`C_0=\sup_{d\ge2}-d\ln(1-(1-r_0)^{d-1})\lt\infty`$. For a position sum the costs $`-\ln(1-(1-r_0)^{d-1})`$ of its lists. Total cost is at most $`C_0Q`$. Removing costs above $`8C_0/\delta`$ leaves at least $`3\delta Q/8`$ candidates. The pinned proof further removes positions in more than $`(\ln m)^2`$ lists, using the $`O(Q\log m)`$ total incidences. I can retain them by summing the second moment estimate below.

Fix one candidate $`x=(i,j)`$ and its outside masks $O$. Let $`b_x(O)`$ be the conditional probability that all its lists meet the reserve away from $x$. Before conditioning on $O$, these are increasing events on independent bits. Conditioning on one bit at a time proves positive association since both conditional means increase with that bit. Thus $`\mathbb E b_x(O)\ge\beta=\exp(-8C_0/\delta)`$.

For this calculation condition also on the full untransformed image $Y$. The original reserve in word $i$ is still a product mask. Let $`H_x`$ be the coordinates it must inspect after transformation, excluding $j$. For each $`a\in Y`$ write $`U_a`$ for the fraction of maps $`y\mapsto j+s(y-a)`$, $`s\ne0`$, giving coverage. Its conditional mean is $`b_x(O)`$. For fixed $s$ two preimages of $`H_x`$ under slopes $s$ and $`s'`$ can overlap only if $`s'/s=(h'-j)/(h-j)`$ for some $`h,h'\in H_x`$. At most $`|H_x|^2`$ slopes contribute covariance, each at most one. Therefore

```math
\mathbb E\!\left[(U_a-b_x(O))^2\mid Y,O\right]
\le |H_x|^2/(m-1).
```

The pointwise deficit of a selected subset is bounded by the sum of absolute deviations over the **entire** image. Cauchy–Schwarz then gives

```math
\mathbb E\!\left[ |Z|b_x(O)-\sum_{a\in Z}U_a\ \middle|\ Y,O\right]
\le\sum_{a\in Y}\mathbb E[|U_a-b_x(O)|\mid Y,O]
\le k|H_x|/\sqrt{m-1}.
```

Here $Z$ may use the reserve in its selection. It is fixed before the affine map and independent of $O$. The chance of hitting $j$ and covering it is $`m^{-1}\mathbb E\sum_{a\in Z}U_a`$, since the preimage of $j$ is unique. This identity sums marginal probabilities for **one** common map. Moreover $`\sum_x |H_x|\le\sum_e |F_e|^2=O(Q\log^2 m)`$. After averaging over the sampled word the total deficit costs $`O(k\log^2m/\sqrt m)=o(k)`$. With $`|I|m\le Q`$, even using only $`\delta Q/4`$ candidates gives

```math
\mathbb E L_t\ge\delta\beta k/16-o(k)\ge\kappa k,\qquad
\kappa=\delta\beta/32 .
```

The leading constant depends only on the original reserve density and excess. The threshold in $n$ can depend on the fixed stage parameters.

### Forcing opposite graph answers

Choose $`T\gt4/\kappa`$ and then $`\tau=\kappa/4`$. Delete every covered position outside the protected set. A uniform independent stage has expected deletions at least $`3\kappa k/4-o(k)`$ and expected drop at most $`k/T`$ by telescoping. The difference is bounded above by $k$, so strict gain occurs with probability bounded away from zero.

All other words lose with probability $`1-o(1)`$ by $`b2^{-k}=o(1)`$. On an isolated word $`A\le h`$. Apply (1) at density $p$ after fixing the mask in $`R'_p\cup Y'`$ to bound $`\Pr[A(P)=1]`$ by $`2m^c(2p)^{k/2}+n^{-\omega(1)}`$. For each fixed losing outside assignment, $`B\ge h`$ on the active word because $`A\le B`$. For this direction the factor two in (1) alone would be insufficient. Use (2) at density $`r_0`$. The output label accepts the random image with probability $`1-o(1)`$. Any label lacking the empty term accepts with probability at most $`\sum_{t\ge1}4^{-t}=1/3`$. Thus the label is constant one, so $B$ accepts the reserve with high probability uniformly over the outside assignment. This implies $`B(N)=1`$ for every deletion choice by monotonicity.

Only finitely many fixed stages are involved. The simultaneous good events therefore intersect strict gain. The positive probe has one winning word and $`A(P)=0`$, forcing $`J(P)=1`$. The negative probe has none and $`B(N)=1`$, forcing $`J(N)=0`$. Preservation gives the same passing clique at $N$, a contradiction within the promise.

## Verification coverage

I used `git show` at the assigned revision and checked all nine SHA-256 digests. The [review record](../../results/lb-check-dags.json) includes these and the frozen test. This is a mathematical review with partial formal and finite checks.

* [Selection.lean](Selection.lean) proves `energy`, the second moment bound from row sums of products, and `adaptive`, the selected deficit bound for arbitrary choices observing the sample. Both report `propext` and `Quot.sound`. For fixed $`Y,O,a`$ use one row per multiplier with entry $`L(b_x(O)-I_s)/(m-1)`$, where $`I_s`$ is the success indicator. Here $L$ clears denominators. The overlap count above bounds the sum of products in each row by the sample count times $`|H_x|^2(L/(m-1))^2`$. Use the sum of rows as the signed deficit in `adaptive` with integer tolerance at least $`L|H_x|/\sqrt{m-1}`$. Choose rational mask densities, list atoms with multiplicity and take arbitrarily large multiples $L$ to remove rounding. The overlap argument and passage to probability are hand steps.
* [stress.py](stress.py) allows a different minimizing witness for every edge in every edge family on five and six vertices. With at most one live edge per witness the maxima for $`(w,K)=(5,3),(6,3),(6,4)`$ are 6, 10 and 6. The last is an additional rounding control. At load two the maxima are 8, 12 and 8. The affine test uses cyclic pairs with shared outside bits. After seeing the initial mask it chooses a subset of the unmasked image to maximize the deficit averaged over all future maps and outside bits. On fields of size 7 and 11 the mean deficits are $`3/32`$ and $`1083/11264`$. Direct enumeration with one common map gives the same counts as the sum over preimages and satisfies the moment bound. These tests isolate the dependencies and make no estimate of the asymptotic threshold.
* I reran the pinned [Stages.lean](https://github.com/amcnamara/research-complexity/blob/4475defccf1b6128917550d171ef41bea599ae3b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-dags/Stages.lean) and [audit.py](https://github.com/amcnamara/research-complexity/blob/4475defccf1b6128917550d171ef41bea599ae3b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-dags/audit.py). The four deterministic lemmas report `propext`, `Classical.choice` and `Quot.sound`. The audit reproduced 2,688 predictor cases and 15,610 strict deletion tests. At equality 4,801 of 12,534 tests still passed the seed. The general circuit approximation, pivot estimates, graph geometry, sampling laws and asymptotic argument remain hand proofs.

Replay the independent checks from the checkout root with Lean 4.19.0.

```sh
ticket=programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-dags
python3 -B "$ticket/stress.py"
(cd lean && LEAN_PATH='' "$HOME/.elan/bin/lean" -t0 --trust=0 -DwarningAsError=true "../$ticket/Selection.lean")
```

## Prior exposure

I was a returning reviewer of the partition, native, large-block, width, orbit, matching, odd-cut, density, arity, redesign and signed matching claims. I already knew the program materials, seed, related packing arguments and work by Nunley and Sheshadri. Prior summaries or index results may have mentioned related capacity claims. I had not reviewed this precise statement. I froze the test and history before opening new state, searches or evidence for this ticket.

## Comparisons and remaining scope

The earlier [ordered edge argument](https://github.com/amcnamara/research-complexity/blob/27a0ed9d174b4f045d634b5c5621c76ae491f3fa/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-threshold/capacity.md), [unions](https://github.com/amcnamara/research-complexity/blob/0de9602a3d3bf9b0dcc0ce1ff3bfea925599402d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-unions/unions.md#common-restriction-and-physical-count) and [fixed collections of orders](https://github.com/amcnamara/research-complexity/blob/0de9602a3d3bf9b0dcc0ce1ff3bfea925599402d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-unions/orders.md) give controls for the physical count. The [earlier affine estimate](https://github.com/amcnamara/research-complexity/blob/27a0ed9d174b4f045d634b5c5621c76ae491f3fa/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-threshold/compensation.md#small-sets) handles bounded sets. Here the estimate must survive a mask-dependent minimizer and the edge circuit has no prescribed order or list of terms.

[Kardeş v1, Theorem 3.2](https://arxiv.org/pdf/2612.00464v1#page=7) supplies the family conventions. The graph proof uses the seed definition directly. [Cavalar, Kumar and Rossman v2, section 2](https://arxiv.org/pdf/2012.03883v2#page=8) supplies the closure and trimming method. [Nunley v1, section 3](https://hexagonmath.org/pdf/2612.04373v1#page=6) gives the product sampling comparison. I checked the parameters and interval form above. [Nunley, section 14](https://hexagonmath.org/pdf/2612.04373v1#page=23) treats shared circuits via difficult edges and spread. [Sheshadri v2, Lemma 18](https://arxiv.org/pdf/2608.07611v2#page=31) packs disjoint tests with separate variable edges. These comparisons do not supply the present upper bound for one graph and two global cofactors.

Priority is open. I checked program, local and public searches on clique projections, physical capacity, polynomial images and junta approximation, and scholar links for the above arXiv records and available journal identifiers. The index uses partial S2AG CS data from 10 November 2026, Crossref-to-arXiv links through July 2026 and arXiv metadata through 25 December 2026. Some vectors were stale. The local Sheshadri identifier also returned a conflicting title, so I used the versioned paper. The Friedgut reference list was missing locally and the original journal link did not resolve here. I checked the theorem in the cited analysis text.

For `residual` the conclusion is an obstruction for **one** half-clique answer. An extension to multiple answers would need a joint preservation argument or a different counting bound.
