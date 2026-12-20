# Why coordinatewise report menus can overprice one message

**VALUE · i20-value-box · 20 December 2026.** Seat 3, starting at `e8823c9e3`. For arbitrary families of choice sequences, lotteries over coordinatewise subsets can cost strictly too much. This happens for a linear number of paths, even with pairwise Hamming distances linear in the length. We give an exact rate formula for independent regular reports without side data and a separate sharp example with free advance events and decoder erasures.

## Two tests of a path family

Use the separate marginal TV test of [switching choices](i20-value-switch.md) at `8bb598423`. At length $n$ fix a nonempty set $`W_n\subseteq[m]^n`$ of paths. Alice knows every state symbol at every site. A single fixed-length message precedes the choice of path. Bob then sees the whole path and returns one word. There are free private coins and unlimited independent shared randomness. The target for path $w$ is the product of the selected rows, one report from component $`w_i`$ per site. Require limsup TV at most $`1-\beta`$, maximized over input words and paths after averaging observations and randomness, where $`0\lt\beta\le1`$. Tests impose no joint law between paths. Rate $R$ allows $`nR+o(n)`$ bits. All logarithms use base two.

First take no side observation. Component $j$ at each site has a separate unrestricted input symbol and a finite regular incidence table. Each input admits fraction $`p_j\gt0`$ of reports and each report is valid for fraction $`p_j`$ of inputs. The target is uniform on valid reports. Components may have different alphabets. Put $`d_j=-\log p_j`$. A full simultaneous subset $S$ has cost $`\sum_{j\in S}d_j`$. Independent uniform inputs give the lower bound by conditional support sizes. Sampling valid reports independently given the state gives the upper bound at all priors by entropy. This uses [the finite-menu theorem](i20-value-union.md) at `2a42d260a`.

The proposed **box test** draws sets $`S_i\subseteq[m]`$, with cost $`\sum_i\sum_{j\in S_i}d_j`$ bounded by the wire budget on every draw. Each path must be contained in the box, meaning $`w_i\in S_i`$ for all $i$, with probability at least $`\beta-o(1)`$ uniformly. This is sufficient by the full simultaneous construction on the groups of sites with the same selected subset. Use the shared seed for the lottery. Send the inputs directly for groups shorter than $`\sqrt n`$ at sublinear cost, and use vanishing-error codes in the finitely many larger groups. The test counts only paths for which every selected label is served this way.

For the exact price instead let $`H_{ij}`$ be **independent** Bernoulli variables with means $`p_j`$. For a distribution $q$ on $`W_n`$ put

```math
Z_q=\sum_{w\in W_n} q_w \prod_{i=1}^n H_{i,w_i},\qquad
V_n(t)=\min_q\mathbb E[(Z_q-t)_+].
```

The minimum exists by continuity. It is positive for $`0\le t\lt1`$ by the all-ones event. Then the operational price is

```math
\boxed{R(\beta)=\sup_{0\le t\lt\beta}\limsup_{n\to\infty}
\frac{1}{n}\log\frac{1}{V_n(t)}.} \qquad (1)
```

This holds for arbitrary path counts. The independent variables define the numerical test. The decoders of a competing protocol can be fully correlated.

## A finite comparison

Let $`b_n(M)`$ be the supremum worst-row, worst-path overlap with $M$ messages. For $`0\le t\lt1`$,

```math
t(1-e^{-M V_n(t)})\le b_n(M)\le t+M V_n(t). \qquad (2)
```

**Upper bound.** Feed all components independent uniform inputs. Sample the shared and private coins for all possible decoder calls, including one call for each path and candidate message. Overlap is at most probability of returning a valid word. Hence the guaranteed overlap is at most the expected $q$-weighted fraction of valid paths for the actual message. For each candidate message let $G$ be that fraction if Bob were given this candidate, dropping the condition that Alice sent it. Pointwise the actual fraction is at most $t$ plus the sum of $`(G-t)_+`$ over the $M$ candidates.

For one candidate, freeze the coins. Vary just one input symbol $`(i,j)`$, holding all others fixed. Write $`G=b+z`$, where $b$ is the contribution from paths ignoring the symbol. Let $a$ be the total weight of paths using it and already valid everywhere else. Then $`0\le z\le a`$ and $`\mathbb E z=p_j a`$ by regularity, even though proposals at this symbol may vary by path. The chord bound for the convex positive part gives

```math
\mathbb E[(b+z-t)_+]\le (1-p_j)(b-t)_++p_j(b+a-t)_+.
```

This right side is achieved by assigning all paths using the symbol the **same** proposed report there. Choose that report independently of the fixed other inputs. Integrate and repeat for each symbol, leaving proposals at all other places unchanged. At the end the validities per symbol are independent with the specified Bernoulli laws. Thus $`\mathbb E[(G-t)_+]\le\mathbb E[(Z_q-t)_+]`$ for every candidate. Minimize over $q$ to finish. This chord calculation is the equal-probability case of maximizing convex losses by comonotone dependence, as in [Puccetti and Wang, v3, Theorem 2.1(d)](https://arxiv.org/pdf/1512.03232v3#page=8).

**Lower bound.** Share $M$ independent tables, each containing an independent uniform report at every site and component. Alice sees which entries are valid. She sends an index maximizing the $q$-weighted fraction of paths with every selected entry valid, breaking ties by index. Bob projects this table onto the requested path. At every input the table hit patterns have the identical independent law used in $`Z_q`$. The expected maximum is at least $`t(1-e^{-MV_n(t)})`$ since each table exceeds $t$ with probability at least $`\mathbb E[(Z_q-t)_+]\ge V_n(t)`$.

Apply finite minimax between the path and the rule mapping hit arrays to a table index. The preceding bound for every $q$ supplies one randomized rule with that validity guarantee on **every** path. It uses no information about the input beyond the hit array. Conditional on the entire array and selected index, on success the chosen reports on the path are independent uniform valid samples at the given input. Hence success contributes exactly its probability times the desired product row. This gives the overlap lower bound. All finite mixtures can be approximated by shared uniform bits, which suffices for the supremum.

For (1), fix $`t\lt\beta`$ in the upper bound of (2) and use $`M V_n(t)\ge\beta-t-o(1)`$. Conversely any rate strictly above the right side of (1) gives $`M V_n(t)\to\infty`$ for each fixed $`t\lt\beta`$. The lower bound yields liminf overlap at least every such $t$, as required. Approaching the infimum along length cutoffs allows vanishing rate overhead.

## A linear family with widely separated paths

Use two components indexed by bits zero and one. Write $`n=2L`$ or $`2L+1`$, using a final common label zero for any odd leftover. That site costs at most a constant and is ignored in lower bounds. There are $L$ paths. On the last $L$ sites of the even part, path $a$ uses the baseline zero everywhere except site $a$, where it asks for one.

On the first $L$ sites use $L$ distinct rows and $L$ distinct columns of the binary Walsh array of order $N$, the smallest power of two at least $L$. Entry $`(a,c)`$ is the parity of the dot product of the binary row and column indices. For $`N\ge8`$ include all columns with top two bits 00 and $`N/8`$ columns from each of 01 and 10. Fill out arbitrarily to $L$ distinct columns. Every nonzero row difference with a nonzero lower bit is balanced on the 00 columns. If only the top bits differ, at least one other included group gives a difference throughout. All path distances are therefore at least $`N/8`$.

Any set of $r$ paths has at most $`N/r`$ constant columns in the first part. Indeed sum the corresponding signed Walsh rows, replacing bit $b$ by $`(-1)^b`$. The squared norm on **all** columns is $`Nr`$ by orthogonality, and each constant column contributes $`r^2`$.

Suppose both components have cost $d$ and their costs add on the pair. Then the box price is

```math
R_{\rm box}(\beta)=\frac{3+\beta}{2}\,d . \qquad (3)
```

Some draw must contain $`r\ge(\beta-o(1))L`$ paths by averaging. This forces at least $`2L-N/r`$ labels on the first part, all $L$ baseline labels on the second since $`r\ge2`$, and $r$ exceptional labels. Conversely include all first-part labels and all baselines, then choose a uniform subset of $`\lceil\beta L\rceil`$ exceptional labels.

## Exact binary price

Take noiseless bit targets on independent components, so $`d=1`$. With $`D(t)=1-h_2(t)`$ the actual price is

```math
\boxed{R(\beta)=\frac{3+D(\max(\beta,1/2))}{2}.} \qquad (4)
```

For the converse use uniform path weights in (1) at $`0\lt t\lt\beta`$. On $`Z_q\gt t`$ more than $`tL`$ paths have all required hits. Thus among the first $`2L`$ labels and the $L$ baselines all but at most $`2/t`$ have hits. Their probability is at most $`2^{-3L+O_t(\log L)}`$ by a binomial sum. Independently, more than $`tL`$ exceptional hits occur, an event of probability at most $`2^{-L D(\max(t,1/2))}`$. Multiply and let $t$ increase to $`\beta`$.

Conversely, for any $q$ require every one of those $`3L`$ common hits and the odd leftover if present. Require exactly $`\lceil uL\rceil`$ exceptional hits for some $`t\lt u\le1`$. Conditional on these events the expected path score is $`\lceil uL\rceil/L`$ by symmetry, so the expected positive part is at least $`u-t`$. The events together have probability at least $`2^{-3L-LD(u)-o(L)}`$ by the single-bin lower bound. Choose $`u=1/2`$ when $`t\lt1/2`$, otherwise let $u$ decrease to $t$. Equation (1) proves (4). This is strictly below (3) at every $`0\lt\beta\lt1`$, since $`D(\beta)\lt\beta`$ on $`[1/2,1)`$ by convexity and the endpoint values. In particular the obstruction persists at arbitrarily small fixed positive error.

## Decoder erasures with free separate events

Use two ternary components, each target uniform on the two other letters. Bob sees the pair or a blank at each site, independently and fairly. Alice does not see masks. The single and pair costs are $d$ and $`2d`$ with $`d=\tfrac12\log_2(3/2)`$, by [the erasure calculation](i20-value-switch.md#exact-one-switch-price-for-two-components). Thus (3) still applies. For each specified path every advance event is free. A singleton test answers yes on a reveal of a different letter, and complements, constants and coordinatewise lifting cover word events. Here the actual price satisfies

```math
R(\beta)=3d/2\qquad (0\lt\beta\le5/6). \qquad (5)
```

For the upper bound send codes serving all first-part labels and all baselines with vanishing TV, at cost $`3Ld+o(n)`$. The exceptional report uses a valid uniform letter on a reveal and a uniform ternary guess on a blank, giving overlap $`5/6`$. To justify the product comparison despite the shared mask, couple the common codes to their ideal product rows by [the response-map construction](i20-value-union.md#constructing-one-message). Along the requested path discard the baseline at the exceptional position. All remaining ideal outputs use only their own site observations and independent map draws given the input, hence are independent of the exceptional rule. The overall coupling loss is vanishing uniformly in the chosen path.

For the converse take independent uniform ternary inputs and uniform path weights. Condition on masks, revealed values and all coins. Give credit for every proposed letter at revealed sites. The chord comparison still applies to the independent symbols at blanks with $`p_j=2/3`$. On the aligned hit array, score greater than $`t=\beta/2`$ requires all but $`2/t`$ of the blank common labels to hit. With probability tending to one over masks their number $b$ is $`3L/2+o(L)`$, since first-part blanks count twice and baseline blanks once. For instance take deviation $`L^{2/3}`$ and use Chebyshev. On these masks the conditional expected positive part per candidate is at most

```math
(2/3)^b\,2^{O_t(\log L)}=2^{-3Ld+o(n)}.
```

As in (2) average the bound $`t+M 2^{-3Ld+o(n)}`$ for the actual message on typical masks, using the trivial bound one outside them. Thus $`R\ge3d/2`$. This argument never makes the final output test conditional on the mask.

## Relation to subset requests and checks

[TIMING at `9b3c8a17d`](i20-timing-design.md#timing-and-criteria) characterizes whether a request family forces the full price at every fixed positive error. For noiseless bits, vanishing coverage by omissions of positive density tests that universal property. A fixed floor needs the quantitative probability of enough simultaneous hits, as in (1). Here each path selects a subset of the site-component pairs. Its exceptional demand on the suffix is a single coordinate even though its complete path is far from every other one. Any **fixed** number of sampled successful paths can witness only that many exceptional labels. Charging all labels from a positive fraction of successful paths at their full information costs would contradict (4) and (5).

[Python](i20-value-box.py) checks the positive-part comparison on 3,072 binary and 5,832 ternary combinations of path-specific proposals and integer thresholds, with 2,208 and 3,564 strict inequalities respectively. It checks the distance construction for 60 lengths and all 32,726 nonempty row subsets at the smaller lengths. [Lean](i20-value-box.lean) proves the conditional chord inequality for any finite law and positive interval width, using only `propext`, `Classical.choice` and `Quot.sound`. Width zero is immediate. The iteration, minimax argument, asymptotics and erasure coding remain handwritten. No independent verification or priority claim. Use Lean 4.19.0 and a built `MATH_PROJECT` with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` as a Lake package.

```sh
python3.13 -B metrics/information-dec20/i20-value-box.py
file="$PWD/metrics/information-dec20/i20-value-box.lean"
(cd "$MATH_PROJECT" && LEAN_PATH="$(printf "%s:" "$PWD"/.lake/packages/*/.lake/build/lib/lean)" lean --trust=0 -DwarningAsError=true "$file")
```

The general formula (1) concerns no side information. An exact formula for arbitrary families with hidden erasures, including (5) above its displayed floor range, remains open.
