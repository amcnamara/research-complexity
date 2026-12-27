# One winner and one loser for all increasing readers

**Confirmed for [comparison (19)–(20)](https://github.com/amcnamara/research-complexity/blob/cbd4ec67a8a76535e53845d64e0587b5f46802d1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-quadratic/comparison.md) at `cbd4ec67a8a76535e53845d64e0587b5f46802d1`.** No gap found under the inputs identified below. The difficult case is a quota at which deleting one point loses several large monomials simultaneously. A single point per slot can be withheld from deletion. For the others, one must still account for labels **below** the root and choose all deletion lists independently of the sample.

## Statement and boundary

Keep the [specified seed](https://github.com/amcnamara/research-complexity/blob/164066a6f4476ae4c0beee22177d8315e4620adf/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-triples/result.md#the-physical-model) with $m$ the least prime at least $`(\log_2 n)^2(\log_2\log_2 n)^3`$. Use the same admissible constants and rounding throughout for $`k=\Theta(\sqrt m)`$ and $`c=\Theta(k/\log m)`$. The predicate $`h(X)`$ on subsets of $`\mathbb F_m`$ accepts iff $X$ contains all values at $`1,\ldots,k`$ of a polynomial of degree below $c$ with at least $`\lceil k/2\rceil`$ distinct values there.

Fix integers $`r,t\ge1`$ and constants $`\sigma,A\gt0`$. A separate positive nonuniform circuit with at most $`n^A`$ binary AND and OR gates computes $`g\le h`$ on the entire cube. Depth and sharing are unrestricted, and wires, fan-out and constants are free. Each increasing Boolean reader $`F_j`$ uses at most $`m-\sigma k`$ bits, each constant or of the form

```math
\left[\sum_{1\le |e|\le r} w_e [e\subseteq X]\ge b\right],
\qquad w_e\in\mathbb R_{\ge0},\quad b\in\mathbb R.
```

No size charge on these bits or readouts, no common coefficient system and no precision bound are needed. Supports may overlap arbitrarily, even within one bit. All data may depend on length. At every sufficiently large length **one pair** satisfies

```math
h(P_*)=1,\qquad h(N_*)=g(P_*)=g(N_*)=0,\qquad
F_j(P_*)\le F_j(N_*)\quad (1\le j\le t).
```

The order concerns final answers. Different witnesses can supply the individual slot comparisons. This review covers neither the physical application nor a general preservation theorem. The proof uses nonnegativity and fixed $`r,t`$ essentially in its bounds. All seven pinned files still matched main at review. Later additions `audit.py`, `checks.md` and `result.md` in the parent directory are outside this verdict.

## What I checked and what I imported

I proved the weight split independently over the reals, checked the pinned construction, derived the uniform witness and background tails and checked both deletion rules including equality at quota. See [estimates.md](estimates.md) for (2)–(18). I rechecked the counting, quantifier order and common-pair argument below. [checks.md](checks.md) records exposure, adverse controls, prior art and the limits of the Lean replay.

I use these earlier results as inputs. I checked their hypotheses here and have not re-proved their full statements in this review.

* The polynomial [overlap bound](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/overlap.md) and [joint minimization](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/rows.md) in the [background version](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/controls.md) supply private sets for fixed many independent images.
* The [affine embedding (5)–(7)](https://github.com/amcnamara/research-complexity/blob/bd5d61b1c8e2339ef3d33c1a06221582cefdad72/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-full/embedding.md) supplies simultaneous hits for fixed disjoint lists, tests away from the point and all large subsets of successful rows.
* The [positive transfer (11)–(12)](https://github.com/amcnamara/research-complexity/blob/bd5d61b1c8e2339ef3d33c1a06221582cefdad72/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-full/transfer.md) compares a circuit on a fixed union of random images with the same circuit on a product mask.
* [Stevens and de Zeeuw, Theorem 4](https://arxiv.org/pdf/1609.06284v4#page=3) is the external grid incidence theorem used to derive the rich-prefix bound. I also use the standard bounded differences inequality. No separation or hardness conjecture is an input.

## Candidate and test budgets

Argue along an infinite sequence of counterexamples. First choose a constant $`0\lt\rho\lt1/2`$ so small that $`m^c2^k\rho^{k/12}=o(1)`$ and $`m^c(2\rho)^{\lceil k/2\rceil}=o(1)`$. This is possible because $`c\log m=O(k)`$. Use the tree, chain, $D$, $K$ and fixed lower scale cutoff $`T_0`$ of [the estimates](estimates.md).

At cutoff $T$, let $`q_j(T)`$ count positions outside the distinct protected first labels for reader $j$. At least $`m-q_j(T)`$ slots are needed to protect that many distinct labels. Consequently $`q_j(T)\ge\sigma k`$ and there are at most $`q_j(T)-\sigma k`$ unprotected slots, even with duplicates. Ignore constant answers at the slot level.

Pass to subsequences one reader at a time. If for some **fixed** $`T_j\ge T_0`$ the available fraction has positive limsup, keep a subsequence where $`q_j(T_j)\ge\delta_j m`$ with $`\delta_j\gt0`$. Use the local rule on all its slots. Otherwise $`q_j(T)=o(m)`$ for every fixed $`T\ge T_0`$. Set $`T_j=T_0`$, reserve the slots then protected and use the local rule on the remainder. Further subsequences preserve both alternatives. In either case with $`q_j=q_j(T_j)`$ the number of local slots is at most $`C_j q_j`$ for fixed $`C_j\ge1`$.

Charge a candidate $`1/l^2`$ for each rank $l$ at a local root. The total per reader is at most $`2C_jq_j`$. At least half the candidates have charge at most $`4C_j`$. For these eligible points, conjoin the local tests. At rank $`l\ge2`$ the passing probability is $`1-(1-\rho)^{l-1}`$. Its negative logarithm times $`l^2`$ is bounded because of exponential decay. At rank one the fixed-scale test has constant success probability or is unnecessary. Positive association thus gives a common lower bound $`v\gt0`$ for each conjunction. Since $`l\le rD`$, each eligible point pays for only $`O(D^2)`$ occurrences, each reading $`O(D)`$ bits excluding itself. Descendants enter $Z$, but incur no extra test charge.

Draw lists $`H_j`$ of length $`h_0=\lfloor\sigma k/(4t)\rfloor`$ sequentially, uniformly from still unused eligible points for that reader, independently of all row, background and map data. There are at least $`q_j/2-t h_0\ge q_j/4`$ choices at every draw, so each inclusion probability is at most $`4h_0/q_j`$. For any fixed lists, each passing fraction in the product background is in $`[0,1]`$ with mean at least $v$. It reaches $`v/2`$ with probability at least $`v/2`$. These events are increasing, so the joint probability is at least $`(v/2)^t`$. Overlap of test supports causes no loss in this bound.

## One experiment before excluding exceptions

Take $`a=(t-1)2^t+1`$. For large enough fixed $L$, draw the images $`Y_i`$ of $L$ independent uniform polynomials of degree below $c$, their union $U$ and an independent density-$`\rho`$ background $R$. By the private row input, with probability $`1-o(1)`$ there are $`R\subseteq X\subseteq R\cup U`$, winning supports $`W_i\subseteq X`$ of size at most $k$ and sets

```math
K_i\subseteq (Y_i\cap W_i)\setminus R,\qquad
|K_i|\ge k/3,\qquad K_i\cap W_j=\varnothing\quad(i\ne j).
```

Varying only these private sets inside $X$, acceptance means some set is full. Choose these data before seeing the lists or the map, using empty placeholders on failure. Repetitions in an image cause no problem. The expected number of equal evaluation pairs is $`\binom{k}{2}/m=O(1)`$ by pairwise independence, and the imported construction counts **distinct** private positions.

Use one independent uniform invertible affine permutation, with primes denoting its action. Postcomposition preserves $h$. The lists have length $`\Theta(k)`$, the required constant passing fractions and polylogarithmic test supports excluding the point. The uniformity over subsets in the embedding allows $`K_i`$ to depend on $R$ and all the images. With probability at least a constant $`\kappa\gt0`$ there are $a$ retained rows each having, for every $j$, a point $`x_{ij}\in K'_i\cap H_j`$ whose test passes on $`R'`$. This bound for each fixed list system survives averaging.

Exclude the following events in the original experiment, **before** conditioning on these hits.

1. **Control accepts.** Given the permutation, $`R',U'`$ retain their independent original laws. For each $`R'`$, wiring its ones into $`z\mapsto g(R'\cup z)`$ preserves the gate bound. With $`e=\lceil\log_2 m\rceil`$ and $`w=\lceil\log_2(n^A+2)\rceil+4e`$, the transfer requires $`C_L\max(w/c,\sqrt{e/c})\le\rho`$. This holds since $`\log n=o(c)`$ at the specified length scale. Integrate the bound for a fresh mask. Its union with $`R'`$ has density at most $`2\rho`$. The full-cube premise $`g\le h`$ and a union bound over polynomials give $`\Pr[g(R'\cup U')=1]\le m^c(2\rho)^{\lceil k/2\rceil}+O(m^{-2})=o(1)`$. This checks the use of the [earlier control comparison](https://github.com/amcnamara/research-complexity/blob/66e5a839b37631e1df797e034d21fffae1f71cb0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-thresholds/thresholds.md).
2. **Deficient levels.** The simultaneous tree comparisons fail with probability $`o(1)`$. At most one fixed chain per local slot is needed for first-label activation. The joint failure of an activated test and its lower level costs at most $`O(mr m^{-32})`$ in total.
3. **Collision at a local deletion.** A failure of (17) at a listed witness point requires both a list hit in $Z$ and two distinct witness hits in $Z$. The former costs at most $`4Kh_0/q_j`$. Conditional on the original witnesses, the latter costs at most $`\binom K2 k(k-1)/(m(m-1))`$ by the two-point law of an affine permutation. The events are independent because both $Z$ and the list experiment are independent of the row data and map, with $Z$ deterministic. Multiplying and summing over all $L$ rows and $`C_j q_j`$ local slots per reader costs $`O(K^3h_0/m)=O(K^3/k)=o(1)`$ for fixed $r$. No independence between lists or between rows is used.
4. **Reserved pass without the first label.** The event concerns the original reserved slots at $`T_0`$. Fix an auxiliary integer $`T\ge T_0`$. Among them, at most $`q_j(T)-\sigma k=o(m)`$ lose protection by $T$. Use the tail at $`T_0`$ for those slots, costing $`o(1)`$. For the others the tail at $T$ costs $`O(1/T)`$ over all rows and slots. Its constant is uniform by the dyadic estimate. The sampled lists, levels of the growing tree, $L$, $`\kappa`$ and the event being bounded stay fixed as $T$ varies. Take the limsup in length first, then send $T$ to infinity. No success guarantee at a growing activation scale is needed.

## Why the loser is common

Choose a successful outcome after these exclusions. For any assignment $`f:[a]\to[t]`$, remove from $`X'`$ the private sets of all unretained rows and one point $`x_{i,f(i)}`$ per retained row. The result $`N_f`$ loses by the private-set property. For each retained row $i$ it contains $`R'\cup(W'_i\setminus\{x_{i,f(i)}\})`$. The slot rules thus order every input of reader $`f(i)`$ from $`W'_i`$ to this same $`N_f`$. Increasingness implies $`F_{f(i)}(W'_i)\le F_{f(i)}(N_f)`$. The control is zero on these words by monotonicity.

By [answer coloring](https://github.com/amcnamara/research-complexity/blob/66e5a839b37631e1df797e034d21fffae1f71cb0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-thresholds/colors.md), among $a$ witnesses there are $t$ distinct rows with identical vectors of all $t$ answers. Assign one of those rows to each reader and complete $f$ arbitrarily. Take any one witness of that color for $`P_*`$ and take $`N_*=N_f`$. This proves (20), contradicting the assumed sequence. The argument also works for $`t=1`$. It never requires a single witness to order all the intermediate slots.
