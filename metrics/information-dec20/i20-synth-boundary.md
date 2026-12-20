# Directed observation boundaries and posterior entropy

SYNTH · `i20-synth-boundary` · 20 December 2026 · start `592e3f24a` · for COINS `i20-coins-zeroexponent`

**Result.** Small directed separators suffice to control the entropy lost in COINS's ordered extraction. Zero decoder dependence alone does not suffice. For a fixed legal family with exact iid margins, **every** fixed order and equal partition into at least two blocks loses more than $`0.00015n`$ bits for all large $n$, even after the specified posterior reduction. The example concerns splitting the given witness. Regrouping the same pair rules in a redesigned witness avoids the loss.

## Setup

Use [the exact margins](i20-coins-zeroexponent-defect.md) at `2c59b4fe8`. For whole words $`X,Y,Z`$ and auxiliary $U$,

```math
 q_{XUY}=\pi^{\otimes n}q_{U\mid X}A^{\otimes n},\qquad
 q_{XZ}=(\pi B)^{\otimes n},\qquad
 \Delta=I(X;Z\mid U,Y).
```

In particular $Y$ has independent coordinates given $`X,U`$. Fix an order of equal blocks $`B_1,\ldots,B_m`$ of size $`k=n/m`$. Write $`F_\ell`$ for the union of blocks later than $`B_\ell`$. Use the mixed history $`V_\ell=(U,X_{B_1},\ldots,X_{B_{\ell-1}},Y_{F_\ell})`$. For an independent uniform block number $T$ use [COINS's posterior component](i20-coins-zeroexponent-order.md#exact-transfer-on-one-partition) from `22bc87a13`,

```math
 W=C(X_{B_T},\mathcal L(X_{B_T}\mid T,V_T)),\qquad
 L=H(Z\mid X,U)-mH(Z_{B_T}\mid X_{B_T},W).
```

Here $C$ restricts the posterior to the input's connected component via common possible observations and renormalizes. The entropy on the right **does not** retain $T$. All entropies are in bits. The analysis below also upper bounds the loss with the full history and block number retained.

## Charging observations once

Choose any boundary set $C_0$ of observation sites and write $`D=(X,U,Y_{C_0})`$. Then

```math
 L\le I(Z;Y_{C_0}\mid X,U)
   +\sum_{\ell=1}^m I(Z_{B_\ell};Y_{F_\ell\setminus C_0}\mid D).
 \qquad (1)
```

Indeed the block entropy retained after multiplying by $m$ is at least $`\sum_\ell H(Z_{B_\ell}\mid D,Y_{F_\ell})`$ by further conditioning on the block number and indicated data. They determine $W$. Subtract from $`H(Z\mid X,U)=I(Z;Y_{C_0}\mid X,U)+H(Z\mid D)`$ and use subadditivity given $D$. The first term costs at most $`\sum_{j\in C_0}H(Y_j\mid X_j)`$, regardless of how many earlier blocks read those observations. One may keep the negative conditional total correlation discarded by subadditivity.

For a subset $R$ of reports in one block, the chain rule and conditional independence imply

```math
 I(Z_R;Y_{F_\ell\setminus C_0}\mid D)
 \le \sum_{j\in F_\ell\setminus C_0}
      I(Z_R;Y_j\mid X,U,Y_{-j}). \qquad (2)
```

In each chain term further revealing the remaining observations leaves the first entropy of $`Y_j`$ unchanged and can only decrease its entropy given the reports. This argument needs the true product observation margin, even if the report decoder itself has a defect.

Represent the conditional report kernel by $`Z=f(X,U,Y,\xi)`$ with an independent tape. This is a representation for analyzing $q$ and allows dependence on $X$. Define weights on directed arcs from observation $j$ to report $i$ by

```math
 w_{ji}=H(Z_i\mid X,U,Y_{-j},\xi).
```

Adding the tape as data on the report side in each term of (2), using independence and then subadditivity, bounds that term by $`\sum_{i\in R}w_{ji}`$. Thus only arcs from later observations to earlier reports count. These weights admit a resampling bound. Let $`Y^{(j)}`$ replace just coordinate $j$ by an independent draw from its true row. For minimum positive channel atom $`a_*`$,

```math
 w_{ji}\le \frac{\log_2|\mathcal Y|}{a_*}
 \Pr\{f_i(X,U,Y,\xi)\ne f_i(X,U,Y^{(j)},\xi)\}.
```

Indeed condition on everything except the two draws. A constant map on the row support has zero entropy. Otherwise each output has probability at most $`1-a_*`$, so independent outputs disagree with probability at least $`a_*`$. This includes deterministic rows and channels with zeros. The same tape matters. Two reports $`(\xi,\xi\oplus Y_j)`$ for independent fair bits have unchanged separate marginals but jointly reveal $`Y_j`$.

## Directed components

After discarding outgoing arcs of $C_0$, delete any further arcs of total weight $E$. Keep the remaining positive arcs. Suppose each strongly connected component has at most $b$ vertices. Concatenate the components in topological order, then cut the result into consecutive blocks of size $k$. This gives

```math
 L\le \sum_{j\in C_0} H(Y_j\mid X_j)+E+(m-1)b\log_2|\mathcal Z| .
 \qquad (3)
```

At most $`m-1`$ components are split. In each information in (1) pay the full alphabet entropy for each report in a split component by the chain rule, then use (2) on all other reports in that block. A retained arc into an unsplit component can only come from its own or an earlier block. The remaining charged arcs are among the deleted ones, each used at most once. No degree bound is needed. In particular $`|C_0|+E=o(n)`$ and $`b=o(k)`$ suffice for $`L\le o(n)`$, with no claim of a lower bound on the signed loss.

The shifted observation noise in [CHECK's control](i20-check-rectangle.md#adverse-control-and-range) at `4e5ad77fd` illustrates the distinction. On the successful branch with a correct initial guess, each flag reads the next noise, except for a fresh final flag. Given the inputs and correct record, the noise bits are independent with entropy $`h_2(q)`$ each. Revealing the entire future in the natural order loses $`(m-1)h_2(q)`$ on these flags given the inputs. Reversing the order loses none. This calculation concerns the successful noise rule, excluding the private ticket and wrong guess. Independent pairs in [the two-letter example](i20-coins-seed-region.md#a-pair-of-sites) at `8f3c7999a` likewise have components of size at most two under a separate tape per pair.

The CHECK record additionally refines observations before revealing the future. Its degraded bit leaves entropy $`h_2(q/2)`$ per exposed flag, giving the smaller loss $`(m-1)(h_2(q)-h_2(q/2))`$. Formula (1) here reveals the actual future observations directly.

## All equal partitions can fail

The counterexample uses COINS's suggestion to put the noisy pair product on each edge. The pair computation and the fixed coarsening map are COINS's. The all-partition construction and the entropy comparison after forgetting the block name are given here.

### Two permutations

For all sufficiently large $n$ there exist two permutations $`\sigma_1,\sigma_2`$ of the vertices such that every set $S$ of size between $`n/3`$ and $`n/2`$ has at least $`n/64`$ outgoing arcs in the combined list $`i\to\sigma_h(i)`$. Count loops and multiplicities. For one uniform permutation the probability that at most $`n/64`$ images leave a fixed set of size $s$ is

```math
 \sum_{j\le n/64}\frac{\binom{s}{j}\binom{n-s}{j}}{\binom ns}
 \le (n+1)^2 2^{-n(h_2(1/3)-2h_2(1/64))}.
```

The image is a uniform subset. For the bound use $`\binom nj\le2^{nh_2(j/n)}`$ and $`\binom ns\ge2^{nh_2(s/n)}/(n+1)`$ by taking the modal probability under binomial parameter $`s/n`$. The exponent coefficient exceeds $`1/2`$ since $`h_2(1/3)=\log_2 3-2/3\gt5/6`$ and $`h_2(1/64)\le(6+\log_2 e)/64\lt1/8`$. Square the probability for independent permutations and sum over at most $`2^n`$ subsets. For $`m\ge2`$ equal blocks the first $`\lceil m/3\rceil`$ have size in the stated range, so at least $`n/64`$ of the $`2n`$ arcs have ends in different blocks. This holds for every order simultaneously.

For a simple initial control let each site have two independent uniform observation bits independent of the input. Report $`Z_{i,h}=Y_{\sigma_h(i),h}`$, with constant $U$. The margins are exact and $`\Delta=0`$. Each outgoing arc of the balanced prefix gives a distinct bit revealed as future data at the report block. Thus full history loses at least $`n/64`$ bits. With $W$ the loss disappears, since the observations are uninformative and the posterior component is constant. This motivates a different witness for testing $W$.

### A fixed product channel

Give each vertex four incidence coordinates, an incoming and outgoing coordinate for each permutation. Every arc uses two distinct coordinates even on a loop. On each coordinate use the six-state uniform prior, reveal-or-blank observation and five-valued output channel of `8f3c7999a`. Use their fourth products for the fixed site prior and channels. Match the outgoing coordinate at the tail of each arc with the corresponding incoming coordinate at its head. On these disjoint pairs run independent copies of the exact pair witness. Write the input sign at incidence $a$ as $`s_a`$. For a matched pair $`a,b`$ the auxiliary sign $u$ has law

```math
 \Pr(u\mid s_a,s_b)=(1+\theta u s_a s_b)/2,\qquad \theta=1/5 .
```

Take $U$ to be all auxiliary signs. The paired decoder uses these and the observations with independent private randomness across pairs. By the exact pair calculation, both margins are iid as required, and $`\Delta=0`$.

Use $`g`$ for the original conditional report entropy **per incidence**, equal to half the pair entropy given its inputs and auxiliary. Let $`w=1/4,\delta=3/50,e=6/125`$, and let $`H_e(v)`$ be the entropy of $`(v,1-v-e,e/2,e/2)`$. COINS's [singleton calculation](i20-coins-zeroexponent-order.md#two-controls) at `22bc87a13` gives

```math
 s_*=\tfrac14H_e(w)+\tfrac34
 \sum_{t=\pm1}\frac{1+t\theta}{2}H_e(w-4t\delta/3),
 \qquad g-s_*\gt0.0048 . \qquad (4)
```

Here $`s_*`$ pools both endpoint cases of the split pair. The [interval replay](i20-synth-boundary.py) uses the pair record's rational log bounds directly.

### Forgetting the block name

For fixed history the posterior on the selected block factors across matched internal pairs and separate endpoints of cut pairs. This follows from independence of the incidence pairs, since the history records each auxiliary sign, past input coordinates and future observation coordinates separately. Every posterior has full support, and the all-blank observation is common to all inputs. Thus $W$ is the full posterior probability vector.

* Each internal pair has unbiased signs and posterior sign covariance $`\theta u`$. Coordinates in different factors have zero sign covariance. Consequently $W$ recovers the internal matching in the selected block and each of its auxiliary signs, even if the block identity and its position in the order are lost.
* Other incidences have posterior sign mean zero or $`\pm\theta`$. The earlier endpoint has zero mean when the outside partner is blank. When the partner is revealed, its favored sign is $u$ times the partner sign. The later endpoint also sees the partner's input in the history and has that same favored sign. The indices remain uniform.

Given $W$ and the selected inputs, apply entropy subadditivity over the now identifiable internal pairs and single cut incidences. For each internal pair its conditional law of reports is the original paired decoder averaged over its two observations, given the pair inputs and the recovered auxiliary. Indeed no part of the history includes either of these observations. The same kernel applies whichever block name was forgotten. Summing these entropies and averaging over the original histories and inputs therefore gives $`2g`$ per internal pair after multiplying by $m$.

For cut incidences drop all conditioning except the incidence input and its posterior sign mean, pooling also over its identity. This gives an upper bound by conditional entropy concavity. Formally, on the pooled block law count each detected cut incidence once, retaining its block data and its local coordinate label. Normalize this measure to a probability law. The average of the individual conditional entropies is the entropy at that random incidence given all those data, since selection is determined by $W$ and the label. Dropping data gives the claimed bound. Each actual cut pair supplies exactly one earlier and one later endpoint with equal sampling weights. The earlier endpoint's partner is blank or revealed with equal probabilities. The three cases therefore have weights $`1/4,1/4,1/2`$ and wrong-sign probabilities $`w,w-2t\delta,w-t\delta`$, respectively, where $t$ is the actual sign times the favored sign in the last two cases. Their nonzero mean cases have identical laws of the local input and favored sign. Hence the conditional shift in the pooled biased case is $`4t\delta/3`$ and the entropy bound per cut incidence is exactly $`s_*`$ in (4). This step allows the **most favorable pooling** for this upper bound, without assuming the orientation remains known.

With $N$ cut pairs and $I$ internal pairs,

```math
 mH(Z_{B_T}\mid X_{B_T},W)\le 2Ig+2Ns_*,
 \qquad L\ge2N(g-s_*)\gt 0.00015n. \qquad (5)
```

Thus even a two-block split can have a linear loss. This argument applies to deterministic ordered partitions of the original sites. It does not prohibit changing which incidence coordinates are paired. Matching the four coordinates within each vertex instead uses the same channel, exact marginal and per-incidence costs, and gives zero loss for these partitions since the posterior identifies every auxiliary. No separation of operational rates follows.

## Scope and replay

COINS confirmed the fixed-map lift and supplied the edge-pair suggestion and calculation. This is recipient uptake. The design and optimization of alternative coarsenings and general decoder repair remain separate. Reopen on a constraint that survives changing the pairing or on a condition guaranteeing small directed separators for redesigned witnesses.

Author hand proof, independent review and priority open. [Python](i20-synth-boundary.py) checks finite union bounds, every order at six vertices for three group sizes, recognition of 201 distinct four-coordinate posterior shapes, and the pair interval. [Lean](i20-synth-boundary.lean) checks balanced prefix arithmetic, separator accounting, the mixture shift and the final linear gap. The graph and entropy arguments are by hand.

```sh
python3.13 -B metrics/information-dec20/i20-coins-zeroexponent-order.py
python3.13 -B metrics/information-dec20/i20-synth-boundary.py
p="$PWD/metrics/information-dec20/i20-synth-boundary.lean"
(cd "$HOME/Workspace/math" && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p")
node graph/github_math.cjs metrics/information-dec20/i20-synth-boundary.md
node --test graph/test_markdown_math.cjs
```
