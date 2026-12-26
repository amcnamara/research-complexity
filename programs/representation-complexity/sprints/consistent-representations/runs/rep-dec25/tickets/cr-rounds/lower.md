# A cost for each batch, including rare follow-up lists

Use the [early model](moments.md#model-and-physical-inputs), with $`x,y`$ upper bounds for worst expected duration in batches one and two respectively. They need not be maximized at the same input. Set

```math
 u=\varepsilon/n,\qquad
 B=\frac{d}{T^2u^3},\qquad H=\frac{d}{T u^2},\qquad L=\frac{d}{n} B,
 \qquad H^2=Bd/u .
```

Even giving the partition before both batches, I obtain the necessary conditions

```math
 1\le C\left(\frac{x}{B}+\frac{y}{L}\right),\qquad
 1\le C\left(\frac{x+y}{B}+\frac{xy}{H^2}\right). \qquad (10)
```

In particular a single batch costs $`\Omega(B)`$. Two batches cost $`\Omega(\max(H,L))`$. For this last inference use $`H,L\le B`$, $`xy\le(x+y)^2/4`$ and bound each of $`x,y`$ by the worst expected **total** duration. When $`T=n`$, $`d=10`$ and $`\varepsilon=n^{-1/4}`$ the orders are respectively $`n^{7/4}`$ and $`n^{3/2}`$. At total cost $`O(n^{3/2})`$, the product constraint implies **each** worst expected batch duration has order $`n^{3/2}`$.

The difference from [the blind prefix bound](../cr-prefix/lower.md) at `2d92bf5c04abe4c683dd634ecc43c1cff679d7fe` is essential. The first masks can use the partition here. The information relevant to second-batch selection is only that in the first record. There is no $`y^2`$ contribution to (10).

## A fixed partition with concealed heterogeneous blocks

Fix any allowed partition. Use [the scaled prior](../cr-tolerance/threshold.md#uniform-obstruction) at `99afeba443294d34dc34bfcc07d6c536cbbfe5c1` without physical swaps. Pair the cells and choose independent fair signs $`\sigma_j`$ for $`g=d/2`$ pairs. The sign determines which cell has type A and which has type B. Each cell contains $`b=\lfloor n/(18d)\rfloor`$ blocks of nine active sites with damping $`3/2`$. In each block choose an independent uniform five-subset. Denote the collection by $S$ and its part for cell pair $j$ by $`S_j`$. In units of $`a/(99db)`$ for mass, with $`a=4096\varepsilon`$, use

| Type | Five selected positions, mass and efficiency | Four remaining positions, mass and efficiency |
|---|---|---|
| A | $`(12,1/2)`$ | $`(10,3/4)`$ |
| B | $`(10,3/5)`$ | $`(12,5/8)`$ |

The remaining sites share $`1-a`$ uniformly with fixed nuisances. This fits all cells, sums to one and obeys the cap for large $n$. Reveal filler counts separately to strengthen observation. Their conditional laws agree in every comparison.

At time $t$ put $`v=tu`$. Active probabilities are of order $v$ and at most $`1/2`$, with absolute constants absorbing 4096. Indeed $`p\asymp u`$ on active sites, $`tp`$ is bounded and the [integrated response](../cr-late/exposure.md#physical-experiment) gives $`q_t\asymp tp`$. At each position reversal preserves $`\eta p`$, so probabilities change by $`O(v^2)`$. At each of the two masses the sums of efficiencies over the block agree under reversal, so the expected count of the entire block agrees for every duration.

In a pool of $k$ active sites, $`k_j`$ in pair $j$, put $`w_j=k_j/k`$. Omit zero denominators and zero contributions. Let $`V_j`$ sum scores $4$ on the five positions and $`-5`$ on the other four within this pair's pool positions, negating the second cell's scores. For squared Hellinger distance $`h^2(P,Q)=\sum_l(\sqrt{P_l}-\sqrt{Q_l})^2`$, the local bounds for flipping sign $j$ at fixed assignments are

```math
 h^2\le C v^3 k_j^2/k,\qquad
 h^2\le C v^3 w_j(1+V_j^2/k_j). \qquad (11)
```

Here we use the [one- and two-deletion calculation](../cr-early/converse.md#the-cost-of-one-and-two-deletions) at `f811b73867047803d167a13f3fec04392fc4fefd`. In brief, along a linear interpolation of the Bernoulli parameters, the derivative density for one position has squared norm $`O(1/(kv))`$ under the current count law. The second difference from deleting two distinct positions has squared norm $`O(1/(kv)^2)`$. Summing first derivatives gives the first bound. Subtracting an anchor derivative leaves a mean change of size $`O(v^2)|V_j|`$ plus second differences each with an extra multiplier $`O(v)`$. The squared remainder $`O(v^4 w_j^2)`$ is absorbed in (11). These estimates control the whole count law. The two pools contribute additively as an upper bound because their bits are independent.

## First record

Include independent tapes in the record $X$ available at the batch boundary. For the testing distance include $S$ at both endpoints, leaving it hidden from the policy. Conditional on the tape the first list is independent of $S$. For a fixed mask, each block score is centered and has range at most nine times its number of selected sites. By independence and bounded block size, $`\mathbb E V_j^2\le C k_j`$. Thus the second bound in (11) summed over pairs and the two pools is $`O(v^3)`$ in expectation. Products of fixed shots cost at most their summed squared distances. Averaging over signs and a uniform reversed pair gives

```math
 \overline h_1^2\le C T^2 u^3 x/g\le C' x/B . \qquad (12)
```

The calculation uses that $`\sum_j w_j=1`$ in every nonempty pool, even a pool tailored to the known cells.

Separately, fix the signs. Without adding $S$ to the observation, the information in nats satisfies

```math
 I(S;X)\le C u x. \qquad (13)
```

As in [the assignment argument](../cr-timing/lower.md#adaptive-choice-with-a-single-information-budget) at `ad669091d733719af0f0b925e857553f11587bcf`, independence bounds this by the sum of single-block informations given all other blocks. By convexity in the reference law compare to an independent replacement. In one pool at most nine probabilities change by $`O(v)`$. The first-deletion estimate bounds each chi-square cost by $`O(v/k)`$. Likelihood ratios on the changed positions are bounded in both directions by absolute constants, so telescoping in the final denominator preserves this order for the block, also bounding KL. At most $k$ blocks touch the pool. Summing over the shots yields (13). The tape is independent of the prior.

## Second record

At a common first record the two endpoints have the same second list. Its conditional squared distance is bounded by the sum of local bounds, and also by two. The chain rule for affinity weights it by the geometric mean of the two first-record probabilities. Use their arithmetic mean as an upper bound and average over signs, relabeling the reversed sign at the second endpoint. Thus it suffices to average the conditional bounds under the original endpoint. Infinite tapes can be integrated out after conditioning, and finite expected duration ensures finite lists almost surely.

Using $`\sum_j k_j^2/k\le18b\le n/d`$ in the first bound of (11) gives $`\overline h^2\le C(x/B+y/L)`$. For the other estimate charge second-batch occurrence of a pool to pair $j$ by $`t w_j`$, and write $`C_j(X)`$ for that pair's total charge. These totals are fixed by $X$. Across pairs they sum to at most twice the planned additional duration. For $`y\gt0`$ let $`R=Ky/g`$ with $K$ a large constant. On $`C_j(X)\gt R`$ use two for the **entire** conditional distance. Averaged over pairs this costs at most $`4/K`$. This is a proof bound, without changing or interrupting any list.

For the other pairs, fix $X$ and consider a fresh prior draw of $`S_j`$. In each selected pool, Hoeffding's inequality for the independent block scores gives $`\mathbb E_{\rm prior}\exp(V_j^2/(C k_j))\le3`$ for an absolute $C$. By the entropy inequality its posterior expectation of $`V_j^2/k_j`$ is at most $`C'(1+D_j(X))`$, where $`D_j`$ is the posterior divergence of $`S_j`$ from its prior at the fixed signs. The same scalar bound applies to every planned occurrence. Multiply by the charges summing to at most $R$ and use $`\sum_j\mathbb E D_j\le I(S;X)`$ by initial independence. Crucially, every second mask is already known at this conditioning step. Using (12), (13) and $`v^3\le tT^2u^3`$,

```math
 \begin{aligned}
 \overline h^2
 &\le C x/B+4/K+C T^2u^3 R(1+ux/g)\\[0pt]
 &\le 4/K+C_K\big((x+y)/B+xy/H^2\big).
 \end{aligned}
```

For $`y=0`$ use (12) directly. Conditioning only on typical records without the charge bound would not control the product of posterior divergence and a random list length.

## From tests to duration

The two block masses in integer units are 100 and 98. At Hamming fraction $f$ of changed signs the true cell lists are $`af/99`$ apart in maximum union distance, equal to TV. On simultaneous success choosing a nearest candidate list in this metric makes at most $`198\varepsilon/a`$ fractional sign errors. Even with arbitrary errors on failure the expected fraction is at most $`1/3+198/4096\lt7/16`$. On the other hand $`\overline h^2\le1/64`$ would imply mean neighbor TV at most $`1/8`$ and hence at least $`7/16`$ fractional error by fair binary testing. This contradiction applies also to private or public randomized joint answers. Choose $K$ sufficiently large. The two bounds on the full distance separately give (10).
