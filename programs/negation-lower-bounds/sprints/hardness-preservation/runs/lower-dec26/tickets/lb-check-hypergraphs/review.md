# One comparison for bounded rank hypergraphs

**Confirmed for [comparison (14)–(15)](https://github.com/amcnamara/research-complexity/blob/b13a690b45258a88d2ca28d03e2f111788923dee/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-triples/comparison.md)** of `lb-residual-triples` at `b13a690b45258a88d2ca28d03e2f111788923dee`, with the inputs below. At every sufficiently large length one pair satisfies

```math
h(P)=1,\qquad h(N)=g(P)=g(N)=0,\qquad
F_j(P)\le F_j(N)\quad(1\le j\le t).
\qquad (15)
```

The same two words work for the answers. A reader can use a different witness in the proof of its own slot comparisons. The verdict ends at (15).

## Scope and pin

Use the [fixed seed](https://github.com/amcnamara/research-complexity/blob/610bd7ccd2c566eb3455918088daa3dc060e58b7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-induced/result.md#the-physical-model). The least prime $`m\ge(\log_2 n)^2(\log_2\log_2 n)^3`$ and fixed program choices $`k=\Theta(\sqrt m)`$, $`c=\Theta(k/\log m)`$ retain their rounding. The predicate $h$ accepts subsets of $`\mathbb F_m`$ containing the image of $`1,\ldots,k`$ under a polynomial of degree below $c$ with at least $`\lceil k/2\rceil`$ distinct values there. Fix integers $`r\ge2,t\ge1`$ and $`\sigma,A\gt0`$. On the whole cube $`g\le h`$, with at most $`n^A`$ nonuniform positive binary AND and OR gates, unrestricted sharing and depth, free wires, constants and fan-out.

Each increasing Boolean reader has at most $`m-\sigma k`$ slots. Each slot is constant or an integer quota $`[e_H(x)\ge b]`$ counting members of its own family of distinct sets contained in $x$, with sizes from two to $r$. Mixed sizes, nested members, arbitrary overlaps and length-dependent choices are allowed. Neither slots nor readouts carry a size charge. Fix constant slots, including out-of-range quotas, at their values.

The original eight-file pin stands. At `164066a6f4476ae4c0beee22177d8315e4620adf` only `audit.py` among those files differed. The additional physical subtree check there and the later application are outside this review. The [replay and adverse tests](checks.md) use the original bytes.

**Prior exposure.** I previously reviewed K3, subset, weighted and induced graph comparisons and knew the private row, embedding, transfer, charge, coloring and short list arguments. I knew the warning about triples sharing a pair. Related search matches may have been visible. The first test and exposure were frozen before opening this ticket's evidence and deferred reading.

**First test.** I tried to make both points of a common pair indispensable, then repeated such cores in a matching, hub and chain. I checked mixed ranks, adjacent quotas, adaptive choices after seeing the background, a control admitting few winners, and disjoint omissions across readers. The key question was why a slot need only exclude one point even when many different pairs could be dangerous.

## What I verified

| Step | Verification in this review | Inputs used |
|---|---|---|
| (7) | [Degree levels, grid calculation, link degrees, lower tails and union bound](estimates.md). New Lean checks cover the reduction to a large intersection and the squared degree bounds. | Published grid incidence theorem, independent affine map and product background. |
| (10) | The argument below checks the first singleton even after earlier larger cores. [Cutoff.lean](Cutoff.lean) uses the full original family. | The supply in (7) and the witness tail (2) derived here. |
| (20) | Both the stated rate and a separate, coarser bound below. [Collision.lean](Collision.lean) proves the finite count for the coarser bound. | A two-point injection from [Terminal.lean](https://github.com/amcnamara/research-complexity/blob/ceff3e9797550b5f92041b549f4bcc5592a10ce5/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-induced/Terminal.lean) and independent list draws with (17). |
| (21) | The nested cutoff count, order of limits and independence of constants below. [Cutoff.lean](Cutoff.lean) proves the finite budget and nesting. | Fixed rank, fixed number of rows and readers, and (11) verified below. |

## The first singleton and (10)

Use the fixed cores and constants of [the estimates](estimates.md). Record singleton steps alone, in order $`p_1,p_2,\ldots`$. At the step for $`p_j`$ record $`\lambda_j=\lfloor u^r d_i/2\rfloor`$, where $`d_i`$ counts incident edges in the current residual. By (7) the residual witness count is at most this integer, and keeping that point and the background supplies at least this many edges of the original family.

For $`p=p_1`$ let $F$ contain **every original edge avoiding** $p$, with $`Q=|F|`$. At cutoff $T$, [rule (10)](https://github.com/amcnamara/research-complexity/blob/b13a690b45258a88d2ca28d03e2f111788923dee/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-triples/deletions.md) protects $p$ exactly when

```math
b\le\lambda_1\quad\text{and}\quad
\big(Q\lt b\ \text{or}\ (b\gt T\ \text{and}\ Q\le Cb)\big), \qquad (10)
```

where the level condition is required in both alternatives. Without a singleton there is no protection. If $`Q\lt b`$ no witness passes on $F$. Otherwise a protected pass there requires $`Q\ge b\gt T`$ and density at least $`1/C`$. Apply (2) at this fixed fraction for sufficiently large fixed $T$ and sufficiently large lengths. Summing over $`J=O(m)`$ protected slots costs $`O_{u,r}(J/(mT^{1/r}))`$, giving (11) per row. Outside this exception a pass on $H$ requires $p$, since all edges counted without $p$ belong to $F$. Deleting a different point leaves $p$ available to supply the quota from its own link. This works even if the deleted point is in a large core removed before the first singleton. Using only the residual to define $F$ would fail [the outside singleton test](checks.md).

## Local tests and candidate counts

Suppose (15) fails on an infinite sequence. Choose the small fixed density $u$ as specified below and a sufficiently large fixed $`T_0`$. Let $`q_j(T)`$ be the number of points outside the distinct protected centers for reader $j$. Each protected slot removes at most one position. Thus $`q_j(T)\ge\sigma k`$ and the unprotected slot count is at most $`q_j(T)-\sigma k`$. In `HyperReview.lost` take integer slack $`\lceil\sigma k\rceil`$.

Pass to subsequences successively for the fixed readers. If at some fixed $`T_j\ge T_0`$ the candidate fraction stays bounded below along a subsequence, keep that subsequence and treat **all** its slots locally. Otherwise $`q_j(T)=o(m)`$ for every fixed $`T\ge T_0`$. Set $`T_j=T_0`$, reserve the protected slots and treat only the rest locally. Both properties persist on further subsequences. With $`q_j=q_j(T_j)`$, at most $`C_jq_j`$ slots need local tests for a fixed $`C_j`$. Candidates avoid every first singleton protected at that reader's cutoff.

For a candidate $x$, test each local singleton list as follows.

* At its first point with $`b\le\lambda_1`$, protection must have failed. Thus $`Q\ge b`$. For $`b\le T_j`$ require the vertices of $b$ fixed edges of $F$, with probability at least $`u^{rT_j}`$. Otherwise $`Q\gt Cb`$ and [the test in (8)](estimates.md) has probability at least $`u^r/2`$. Either test supplies the quota on the background outside the global exceptions.
* At a later singleton of rank $l$ require an earlier singleton in the background, of probability $`1-(1-u)^{l-1}`$. Otherwise there is no requirement, including at the first singleton with $`b\gt\lambda_1`$.

Every test is increasing and excludes $x$. Its negative log success probability is at most $`B_j/l^2`$ since $`-l^2\ln(1-(1-u)^{l-1})`$ is bounded for $`l\ge2`$. Charge $`1/l^2`$ per occurrence. Total charge is at most $`2C_jq_j`$, so at least half the candidates have charge at most $`4C_j`$. Each such point has $`O_j(D^{2r})`$ occurrences by the list length bound. Each reads at most $`O_{j,u,r}(D^r)`$ bits, so the conjunction $`J_x`$ has polylogarithmic support.

Increasing events on product bits have nonnegative covariance by conditioning on the last bit and induction, since both conditional expectations increase with that bit. Iteration gives each eligible test probability at least $`v=\min_j e^{-4C_jB_j}\gt0`$ even with overlap. Draw disjoint lists $`H_j`$ of $`h_0=\lfloor\sigma k/(4t)\rfloor`$ eligible points uniformly among those remaining in reader order, independently of the entire row experiment. There are at least $`q_j/2-th_0\ge q_j/4`$ choices at every draw. This gives (17), $`\Pr[x\in H_j]\le4h_0/q_j`$. For any fixed lists the mean passing fraction in each is at least $v$. Each reaches $`v/2`$ with probability at least $`v/2`$, and by positive association all do so with probability at least $`(v/2)^t`$.

## Sampling premises

The following are earlier internal inputs. I checked their hypotheses here. Their proofs are outside this verification.

* For fixed $L$ take independent uniform polynomial images $`Y_i`$ and their union $U$, independently of $R$. Use [overlap](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/overlap.md), [common minimization](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/rows.md) and the [background version](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/controls.md). Except with probability $`o(1)`$ they give $`R\subseteq X\subseteq R\cup U`$, winning supports $`W_i\subseteq X`$ of size at most $k$ and private sets $`K_i\subseteq(Y_i\cap W_i)\setminus R`$ of size at least $`k/3`$ disjoint from every other witness. Varying just the private points in $X$, acceptance is exactly fullness of at least one private set. Choose them using the original samples alone and take empty witnesses on failure for upper bounds. Repeated values are allowed. The expected number of coincident evaluation pairs per image is $`\binom k2/m=O(1)`$ by pairwise independence, so loss of half the image has probability $`o(1)`$.
* Apply one fresh uniform invertible affine map to all samples, denoting images by primes. Postcomposition preserves $h$. The [embedding result (5)–(7)](https://github.com/amcnamara/research-complexity/blob/bd5d61b1c8e2339ef3d33c1a06221582cefdad72/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-full/embedding.md) uses fixed disjoint lists of size $`\Theta(k)`$, polylogarithmic support excluding each tested point and the simultaneous passing fractions just proved. Its guarantee for **every** sufficiently large subset of a successful image permits the adaptive $`K_i`$. For $`a=(t-1)2^t+1`$ and sufficiently large fixed $L$, with probability at least $`\kappa\gt0`$ there are $a$ rows each having $`x_{ij}\in K'_i\cap H_j`$ with $`J_{x_{ij}}(R')=1`$ for every $j$. This is uniform for fixed lists, so averaging gives (18).
* Condition on $`R'`$ for [positive transfer (11)–(12)](https://github.com/amcnamara/research-complexity/blob/bd5d61b1c8e2339ef3d33c1a06221582cefdad72/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-full/transfer.md). The images and background retain their independent laws by conditioning first on the map. Pinning the background in $`z\mapsto g(R'\cup z)`$ costs no additional gates. For $`e=\lceil\log_2m\rceil`$ and $`w=\lceil\log_2(n^A+2)\rceil+4e`$, $`C_L\max(w/c,\sqrt{e/c})\le u`$ eventually since $`\log n=o(c)`$. A second independent mask gives union density at most $`2u`$. By $`g\le h`$ and a union bound over polynomials as in [the earlier control (13)](https://github.com/amcnamara/research-complexity/blob/66e5a839b37631e1df797e034d21fffae1f71cb0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-thresholds/thresholds.md), the probability of $`g(R'\cup U')=1`$ is at most $`m^c(2u)^{\lceil k/2\rceil}+O(m^{-2})=o(1)`$. Choose $u$ initially so this holds and $`m^c2^ku^{k/12}=o(1)`$ for the background premise. Both choices precede $L$ because $`c\log m=O(k)`$.

## Independent list bound (20)

Work before conditioning on (18). For any fixed pair of distinct points and any row there are at most $`k(k-1)`$ preimage pairs in the witness and one affine map per preimage pair. Conditional on all original sets, the hit probability is at most $`k(k-1)/(m(m-1))=O(1/m)`$. A full nonsingleton core implies such a hit. Independently the deletion list touches any of its points with probability at most $`4rh_0/q_j`$. A small terminal family has at most $`L_0`$ edges, each containing a pair, so its witness hit probability is $`O(L_0/m)`$. Its entire support meets the list with probability at most $`4rL_0h_0/q_j`$. The two events may involve different terminal edges. Sum over $`O_r(D^r)`$ cores per local slot, at most $`C_j q_j`$ local slots and all rows. This gives exactly the order claimed,

```math
\sum_j LC_jq_j\,O_r\left(\frac{(D^r+L_0^2)h_0}{m q_j}\right)
=O\left(\frac{D^r+L_0^2}{k}\right)=o(1).
\qquad (20)
```

**Independent check.** Merge all nonsingleton cores and the small terminal support of each slot into one set of size at most $`B=O_r(D^r+L_0)`$. Every violation of (12) needs two witness hits and one list hit anywhere in this set. The list hit can be one of the two witness hits. The probability is at most

```math
\frac{B^2 k(k-1)}{m(m-1)}\frac{4B h_0}{q_j}.
```

[Collision.lean](Collision.lean) proves containment in this event and its finite product count given (17). Uniform independent permutations of eligible pools with previous choices skipped realize the list draws on a finite space. The total error $`O(B^3/k)`$ still vanishes, even when $`q_j=\Theta(k)`$. The argument tolerates arbitrary repetitions across slots. [A coupled list](checks.md) illustrates why its inclusion probabilities alone would be insufficient.

## Reserved bound (21)

Only readers with $`q_j(T)=o(m)`$ at each fixed $`T\ge T_0`$ reserve slots. Keep all lists, tests, rows in the sampling plan and protected positions defined at the original cutoffs. Now choose a second fixed $`T\ge T_0`$. Raising the cutoff can only remove protection. The reserved slots losing it are a subset of all slots unprotected at $T$, hence number at most $`q_j(T)=o(m)`$. Apply (11) at $`T_0`$ to those slots at cost $`o(1)`$. On the rest apply (11) at $T$ with at most $m$ slots per reader. For the **same** event of a pass away from the first singleton on any originally reserved slot, the limsup probability over lengths is at most

```math
O_{u,r,t,L}(T^{-1/r}). \qquad (21)
```

The cores and original families avoiding the first point are independent of this second cutoff. In particular $L$ and $`\kappa`$ stay fixed. Letting $T$ increase proves a vanishing error without any uniform convergence assumption on $`q_j(T)/m`$.

## From one deletion per row to one loser

Fix an outcome of (18) outside all exceptions. For any assignment $`f:[a]\to[t]`$, remove the unretained private sets from $`X'`$ and delete $`x_{i,f(i)}`$ in each retained row. By privacy the resulting $`N_f`$ loses and contains $`R'\cup(W'_i\setminus\{x_{i,f(i)}\})`$ for each retained $i$. The upper word $`R'\cup U'`$ has control zero, so all these words and witnesses do too.

Here is the local implication for $`j=f(i)`$. Follow the cores while the witness passes. Missing a core leaves the entire witness count in the next residual. A full nonsingleton core survives by (12), so its link supplies the current count by (7). A surviving singleton or an earlier background singleton supplies its level. A later singleton deletion requires just such an earlier background hit. Deleting the first singleton either forces the quota directly or the quota exceeds its level, contradicting a residual pass. A large terminal family uses (7). A small terminal family has zero witness edges or an inactive hole by (12). Reserved slots use (10)–(11) and (21). Thus all slots for reader $j$ compare, giving $`F_j(W'_i)\le F_j(N_f)`$.

There are at most $`2^t`$ full answer vectors. At least $t$ retained witnesses share one by the choice of $a$. Assign a different one to each reader and complete $f$ arbitrarily. Any one of these witnesses and this same $`N_f`$ give (15), contradicting the failure subsequence. This [coloring step](https://github.com/amcnamara/research-complexity/blob/66e5a839b37631e1df797e034d21fffae1f71cb0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-thresholds/colors.md) gives no joint order of all supplied data on that pair.
