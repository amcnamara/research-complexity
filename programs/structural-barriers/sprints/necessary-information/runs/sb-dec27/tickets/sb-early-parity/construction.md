# Buying more reads when the early parity may be false

We prove the matching upper bound under the [stated budgets](prediction.md) using [the two thresholds](scale.md). The observer can ignore **both** exact parities delivered with the second batch. Rare disagreements can justify reading a whole ladder again. When the hint is close to a fair coin, doing that for every disagreement would waste a leading fraction of the budget.

## First list and path displacements

Set $`N=B-1`$, $`r=\lceil L\rceil`$, $`g=\lceil4L/c\rceil`$, $`t=\lceil(K+C)/2\rceil`$ for an absolute constant $C$ chosen below. On each open ladder partition its $N$ horizontal crossings in order into $`b=\lfloor N/r\rfloor`$ paths of lengths between $r$ and $`2r`$, appending any remainder to the last. Consecutive paths share an end rung. A strong vote is a majority of $g$ fresh copies. Use fixed tie rules throughout.

The first list takes strong votes on the upper left bit and all $`b+1`$ boundary rungs, a single vote on every interior rung, and $t$ copies on every horizontal edge. On each path minimize disagreement with all its horizontal and interior rung replies subject to the boundary rung decisions and the face identities

```math
r_{i+1}=r_i\oplus a_i\oplus b_i ,
```

where $`r_i`$ is the rung and $`a_i,b_i`$ are the two horizontals. A fit exists by choosing any top edges and interior rungs and solving for the bottom edges. Call the XOR of its top edges its displacement. The bottom XOR is determined by it and the end rungs. For each path $i$, let $`G_i`$ be the smallest increase in disagreement cost to change its displacement. Toggling both horizontal edges at one crossing always permits such a change.

Compare the XOR of all fitted displacements with the early noisy bit. The following requests depend only on the first record.

* On **agreement**, request every path with $`G_i\le h`$. Also request both paths of each distinct pair with $`G_i+G_j\le H`$.
* On **disagreement** when $`\nu\ge\log_3 L`$, request the whole ladder.
* On **disagreement** when $`\nu\lt\log_3 L`$, request only paths with $`G_i\le h+2U`$. Here $`U=\nu`$ for large $L$.

Apply the caps and grouping below. For every selected path take a strong fresh vote on each of its two rows' horizontal edges. Replace the path's fitted horizontals together. Integrate each row from the left using the strong upper left bit and first rung. No further fit is needed.

## What a gap certifies

Presample all potential strong copies on distinct edges and analyze an ideal experiment replacing strong decisions by their truths. On one ladder the probability of any strong error, even on unused copies, is at most $`(3B+1)\eta^4=o(\eta)`$ since $`\mathbb E 3^{-S_g/2}=3^{-cg}`$ with $`S_g`$ the sum of true correctness signs. For a fixed word the ideal fits are independent across paths and independent of the hint flip.

Let $`l_i`$ be the length of path $i$ and $`W_i`$ its wrong displacement event before repairs. Use the three triples

```math
(w,p_w,\lambda_w)=(h,p_0,\lambda(K,h)),\quad
(h_*,p_0,\lambda(K_*,h_*)),\quad
(z,\eta,\lambda(K_*,z)).
```

For $`0\le u\le 2L`$ the ideal bounds are

```math
\begin{aligned}
\Pr(G_i\le u)&\le A_1 l_i \rho^C p_w 3^{\lambda_w(u-w)},\\[0pt]
\Pr(W_i,\ G_i\ge u)&\le A_1 l_i \rho^C p_w 3^{-w-(1-\lambda_w)(u-w)},\\[0pt]
\Pr(\text{any first fit error on path }i)&\le A_1 l_i 3^{-2ct}
\end{aligned}
\qquad (15)
```

with absolute constants $`A_1`$ and $`0\lt\rho\lt1`$.

Here are the needed details of the [path argument](https://github.com/amcnamara/research-complexity/blob/31c1472666f2d06408606a4431f8c928f026d211/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-circular-menu/construction.md#gap-tails-for-one-path). Two fits with common end rungs differ on an even number of horizontals. Pair them consecutively in crossing order. Each pair with crossings $`i'\le j'`$ toggles its own edges and the rungs strictly after $`i'`$ through $`j'`$. These supports are disjoint and give exactly the differences, since a rung differs precisely when the number of preceding horizontal differences is odd. Each move is feasible. A move changes top displacement exactly when its two edges are in different rows.

For each fixed pair of span $j$ the true correctness sum has law $`S_{2t+j}`$. An error pair between fit and truth costs minus this score to undo, hence has nonpositive score by optimality. A wrong displacement has at least one pair crossing rows, whose score is thus at most $`-G_i`$. If the fit is entirely correct, a best opposite fit contains a pair with score at most $`G_i`$ because the changes add and are nonnegative individually. This also holds for some pair on an erroneous fit by its nonpositive score.

There are at most $`4l_i`$ candidate pairs per span. At $`k=2t+j`$, Stirling and the downward mass ratio give $`\Pr(S_k\le u)\lesssim L^{-1/2}3^{-F(k,u)}`$ on the indicated range and the same formula at $`-u`$. Indeed the ratio from $s$ positive signs to one fewer is $`s/(3(k-s+1))`$, uniformly below one here. Apply the supporting plane of convex $F$ at the point defining $`\lambda_w`$. Its count coordinate is at most $K$, its count slope is bounded below by a positive constant, and $`L^{-1/2}3^{-F}`$ at the point equals $`p_w`$. The negative threshold uses (1). Sum the resulting geometric bounds over spans, using $`3^{-c(2t+j)}`$ for score at most zero in the last line of (15). This proves (15) without conditioning on the minimizing fit.

## Agreements and false agreements

The expected number of individual requests on agreement is $`O(\rho^C Bp_0)`$ per ladder. For the single threshold use (15). For the extra paths, a path $i$ with gap above $`h\ge h_*`$ needs a partner of gap below $z$. Put $`d=\lfloor z-G_j\rfloor`$. Then $`G_j\le z-d`$ and $`G_i\le h_*+d+1`$. Sum (15) over distinct pairs using path independence. The cost is at most

```math
O\left(\rho^{2C} B^2 p_0\eta
\sum_{d\ge0}3^{-(\lambda_z-\lambda_{h_*})d}\right)
=O(\rho^{2C} B p_0). \qquad (16)
```

The slope gap tends to a positive constant by (6). The summation uses $`\sum_{i\ne j}l_i l_j\le B^2`$.

On agreement with a correct hint, a surviving wrong displacement before any abort requires **two distinct** original wrong displacements. The surviving path has gap above $h$. With its partner their gaps sum to more than $H$. The partner may since have been fixed. For partner gap at least $z$, use the second line of (15) at $`h_*,z`$. For partner gap below $z$ use the same bins, now requiring $`G_i\gt h_*+d`$ and $`G_j\gt z-d-1`$, clipping the latter threshold at zero. The identical geometric factor from (16) bounds the sum. Total cost in probability is $`O(\rho^{2C} B^2p_0\eta 3^{-H})=O(\rho^{2C}\eta)`$.

On **false agreement** one wrong displacement may suffice. But the independent hint must have flipped and this displacement must have gap above $h$. By (15) the probability of any such surviving error is at most

```math
O(\rho^C\epsilon Bp_0 3^{-h})
=O(\rho^C\eta),\qquad
\epsilon\le3^{-U}/2,\quad Bp_0 3^{-H}\asymp\eta .
\qquad (17)
```

All these bounds are on the indicated events, using unconditional ideal fit probabilities.

## Disagreements

For $`\nu\ge\log_3 L`$ the ideal whole request probability is at most

```math
\epsilon+O(B3^{-2ct})\le 1/(2L)+o(1/L),
```

since $`2ct\ge1.07L`$ eventually by (1)–(3). A bought ladder has no surviving horizontal error in the ideal experiment.

For $`\nu\lt\log_3 L`$ the higher cutoff is $`h+2U=H+U\le2L`$ eventually. A disagreement can come from a flip, a wrong displacement on the tested path, or at least one wrong displacement elsewhere. In the first and third cases the corresponding events are independent of the tested path's gap in the ideal experiment. For the path itself charge all first fit errors there. Summing over paths with (15) gives expected requests on this branch bounded by

```math
O\left((\epsilon+B3^{-2ct})\rho^C Bp_0 3^{2\lambda_h U}
       + B3^{-2ct}\right)=O(\rho^C Bp_0)+o(Bp_0). \qquad (18)
```

Indeed $`2\lambda_h\lt1`$, $`\epsilon=3^{-U}/2`$, and $`3^U\le L`$. For surviving errors we may drop the disagreement condition altogether. The probability of any wrong displacement with gap above $`h+2U`$ is

```math
O\left(\rho^C Bp_0 3^{-h-2(1-\lambda_h)U}\right)
=O(\rho^C\eta). \qquad (19)
```

This explains the extra $`2U`$ in the cutoff. It buys enough reliability without using too many menu entries even for frequent false alarms.

## Menu, report and limits

Use public groups of up to $`u=\lfloor\ln L/(R L^2)\rfloor`$ paths in a fixed order. Buy every group hit by an individual request. Cap such groups at $`H_0=\lfloor mR/(32\ln L)\rfloor`$ and whole ladders separately at $`J_0=\lfloor2n/L\rfloor`$. Overflow takes the empty list and a fixed report. Merge duplicates before taking strong votes. There are $`N_0=\lceil nb/u\rceil`$ groups. For large $L$ and then large $n$, $`N_0/H_0=O(L)`$ and $`H_0\le N_0/2`$. Even counting every subset of ladders, the log menu size including the empty list is at most

```math
n\ln2+H_0\ln(eN_0/H_0)\le\lfloor mR\rfloor\ln2 .
```

This uses the binomial sum bound obtained by weighting terms with $`(H_0/N_0)^i`$ for $i$ selected groups, and $`n=o(mR)`$. Every path of the protocol has cost per site at most

```math
\frac{2Nt+B+g(b+2)}{2B}+
\frac{g(2NJ_0+4ruH_0)}m\le K/2+O(1). \qquad (20)
```

Choose $C$ large enough in (15)–(19) to make the displacement error charges sum to at most $`\eta/64`$ per ladder and expected individual requests at most $`mR/(128\ln L)`$ across the ideal ladders, for all large $L$. Strong failures add $`o(n/L)`$ in expected whole requests and $`O(nB^2\eta^4)=o(mR/\ln L)`$ individual requests. Raw requests are independent bounded counts across ladders for each fixed word before grouping. At each fixed sufficiently small slack, Chebyshev and the strict margins bound abort by $`\eta/32`$ for sufficiently large $n$, uniformly over words. Groups hit never exceed raw individual requests.

At a fixed site, correct preceding displacements suffice for correct starting bits on its path using the end rung truths. An interior error beyond the displacement charges requires a first fit error on that path or a strong failure. The former costs $`O(L3^{-2ct})=o(\eta)`$ by (15), and the latter costs $`o(\eta)`$ on the ladder. The probability of acquisition error intersected with no abort is thus at most $`\eta/32`$.

For completeness take $`p=1/3-\eta/4`$, $`j=\lfloor mp\rfloor`$. A Hamming cover of radius $j$ exists with at most $`\lceil (m+1)2^m/\binom mj\rceil`$ centers by independent uniform centers and a union bound. A padded index takes $`m(1-H_2(p))+O(\log m)`$ bits by Stirling and fits the prescribed floor since the entropy derivative is at most two on the interval up to $`1/3`$. Independently shift the estimate by a public uniform cyclic shift and XOR with a public uniform word. Send only the index of a covering center and undo both operations for the requested site. Conditional on the estimate, the shifted site is uniform independently of the masked word. This adds at most $p$ error per fixed site. No flag or list identity need enter the report. Total error is at most $`p+2\eta/32\lt1/3`$.

For every fixed allowed slack a sufficiently repeated spanning tree and anchor with that cover give feasibility for all large $n$. Joining first lists on disjoint ladders, then joining the chosen second lists and concatenating reports, multiplies menu sizes and adds bit lengths within both floors. Total worst costs are subadditive on feasible sizes. Tile by any feasible size leaving a bounded remainder among sufficiently large feasible sizes. The inner limit therefore exists and equals the infimum of feasible costs per site. Combining (20) with (7) and $`K/B=o(1)`$ gives $`K/2+O(1)`$ uniformly in the early crossover.
