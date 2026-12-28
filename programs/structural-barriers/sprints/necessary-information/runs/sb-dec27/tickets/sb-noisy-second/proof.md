# The sharp scale survives noise on both cuts

**Candidate for the [chain obligation](../../../../../../OBLIGATIONS.md).** On finite alphabets take a Boolean function $F$ with nonempty domain exactly $`P(x,z)\land Q(y,z)`$. Let $w$ be the minimum total nonnegative weight of complete rectangles inside $P$ covering each pair of $P$ to weight at least one. Suppose

* $`D_1(\alpha(x),y,z)`$ uses at most two bits with pointwise error at most $1/3$,
* $`D_2(\beta(x,y),z)`$ uses one bit with pointwise error at most $1/100$.

Then there is a chain $`D(B(A(x),y),z)`$ with pointwise error at most $1/3$ and **both** lengths

```math
O\left(\sqrt{w\log_2(w+2)}\right).
```

Only the displayed arguments and public coins independent of each fixed input are available. Costs are fixed binary maxima, including padding and control. Descriptions and local work are free. The [placement lower bound](https://github.com/amcnamara/research-complexity/blob/e6c00dea45b7aeeb1b3a686f4c10ca4665133210/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-exact-scale/proof.md) already has an exact second code. Thus the order here would be sharp in the worst case along that family.

The [exact proof](https://github.com/amcnamara/research-complexity/blob/e8437c472e6b0b5d53e2f2f47c2dff8dcd823b25/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-anchor-price/proof.md) inverts one second tape that works on every question. A signed cycle below precludes doing this in general. Instead each predicted answer specifies a function on tapes. In each column the functions at true tiles are close together. The [pair lemma](pairs.md) keeps enough tiles for one fixed input while making each column cheap to report.

## Local signs

Use signs for answers and second messages. Pad the separate codes and complete unused cases arbitrarily. Group each public tape by its induced maps, giving a finite probability space. Define $E$ to be the questions $z$ at which **both** signs occur among legal triples. Elsewhere the reader can answer alone, using a default if no triple exists.

For $`z\in E`$ let $`c_z(r)=D_{2,r}(+1,z)`$, where $r$ denotes the second tape. The probability that the decoder at $z$ is constant in its message is at most $2/100$. Indeed fix two legal inputs at $z$ of opposite answers. On such a tape at least one is wrong. On a nonconstant tape the decoder multiplies the message by $`c_z(r)`$. Thus for every legal triple with $`z\in E`$, in the disagreement distance of the pair lemma,

```math
d\big(F(x,y,z)c_z,\beta(x,y)\big)\le 3/100 .
\qquad (1)
```

Here $`\beta(x,y)`$ is the random sign as a function of $r$. Two legal questions at the same $`(x,y)`$ therefore give signed functions at distance at most $6/100$. The pair and questions can be fixed separately for each application of (1).

## The synchronized table

Fix a list of $n\ge1$ tiles $`L_i\times R_i\subseteq P`$, allowing repeats. For now require success on legal triples with $`z\in E`$ and $`(x,z)`$ covered by this list. Use

```math
S(x)=\{i:x\in L_i\},\qquad
Z_i(y')=R_i\cap E\cap\{z:Q(y',z)\},\qquad
I(y')=\{i:Z_i(y')\ne\varnothing\}.
```

For each active entry fix $`z_i(y')\in Z_i(y')`$. Let $`d_i(y')`$ be the four **raw** first-decoder signs at that representative, as functions of the first tape. Use arbitrary signs for inactive entries. Let $`f(x)`$ be the four indicators of the first label. Sum over labels and average over first tapes in the inner product. Then $`\|f(x)\|=1`$, $`\|d_i(y')\|=2`$, and

```math
i\in S(x)\cap I(y')\quad\Longrightarrow\quad
F(x,y',z_i(y'))\langle f(x),d_i(y')\rangle\ge 1/3.
\qquad (2)
```

This uses completeness and the precise product domain even at inputs of zero probability.

Fix an arbitrary law on the required triples, using defaults if there are none. We specify exactly which parts of the two earlier proofs apply. Use the $`(X,Y)`$ marginal in the auxiliary transcript of [sb-root-noise](https://github.com/amcnamara/research-complexity/blob/fb7506716470346b3eabb04be95372e234b14757/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-root-noise/proof.md#a-common-set-of-reliable-scores) with its [return lemma](https://github.com/amcnamara/research-complexity/blob/fb7506716470346b3eabb04be95372e234b14757/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-root-noise/returns.md), both at `fb7506716470346b3eabb04be95372e234b14757`. Use the designated block there with the directions just defined.

1. The deterministic schedule has forward cost $`O(\log_2(n+1))`$ including the designated stopping block, and an absolute constant bound $R$ on reverse length. With $C$ the stopped transcript **before** that block, the supplier has forecasts $`h_k`$ at $`U=(X,C)`$ starting at $`h_0=f(X)`$, ending at $`H=h_K`$ for $`K=10^{10}`$. These are iterated conditional means of unit vectors. The observer has $`g=\mathbb E[H\mid Y,C]`$. In particular $`\|H\|\le1`$ and the squared distance estimate of the pin gives $`\|g-H\|\le1/200`$ except on mass at most $`2\cdot10^{-6}`$.
2. Use the same $`n^2`$ return events that a pair $i,j$ is true, including repeats. On a supplier-recognizable retained set of starts with complement mass below $`10^{-9}`$, fix **any** $y'$, two true active tiles $i,j$ and $`1\le k\le K`$. By (4) of the return lemma applied to the two directions $`d_i(y')/2,d_j(y')/2`$, there is one endpoint $`x_*`$ with both tiles true whose raw scores at $`f(x_*)`$ differ from the corresponding scores at $`h_k`$ by at most $`4K\cdot10^{-14}=0.0004`$ each. By (2) both scores at $`h_k`$ have magnitude at least $13/40$ and each has the sign of **its own** answer at $`x_*,y'`$. We drop the old assertion that these signs coincide.
3. The [decision to proceed](https://github.com/amcnamara/research-complexity/blob/fb7506716470346b3eabb04be95372e234b14757/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-root-noise/proof.md#when-to-use-a-predicted-sign) still has probability at least $1/36$. Its flag bounds changes of the forecast vector after step one. Its observer test looks for **one index** with opposite large estimated scores at steps zero and one. The probability proof uses only the four label indicators, the stopped projection gain and an observer-selected test on a fresh label. It never compares signs across different indices. Outside mass $`10^{-5}`$ of inaccurate estimates, proceeding on a retained start implies that every true active index at $Y$ keeps its own step-zero sign. A first change would trigger the test since $`13/40-10^{-3}\gt8/25`$. A later change is impossible since consecutive scores differ by less than $`2(3/10)`$ on the flag. Thus the sign at $H$ equals $`F(X,Y,z_i(Y))`$ at each such index.

Append the retention flag and apply only the [row synchronization lemma](https://github.com/amcnamara/research-complexity/blob/e8437c472e6b0b5d53e2f2f47c2dff8dcd823b25/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-anchor-price/proof.md#synchronizing-a-table-by-naming-rows) of `e8437c472e6b0b5d53e2f2f47c2dff8dcd823b25`. The unit directions $`d_i(y')/2`$ have margin at least $13/80$ at $H$ on all true active entries by step 2. At distance at most $1/200$, $g$ gives the same signs on any named true row for **all** columns. Consequently at most 37 names of rows with prediction errors suffice for both sides to perform the same perceptron updates, locating the first error in each named row locally. This gives exactly the same table $`M_i(y')`$ even on false rows. On true active entries it gives the sign at $H$. This step uses no unanimity.

Now form the table of random signs

```math
W_i(y')=M_i(y')c_{z_i(y')}.
\qquad (3)
```

For each pair of true active tiles at every $y'$, take the **common** endpoint from step 2 at $k=K$. Both entries in (3) then use the corresponding answers for that endpoint. Applying (1) twice with $`\beta(x_*,y')`$ proves the diameter assumption (1) of the pair lemma. There is no need for a common endpoint for three tiles or for two different columns.

## A report for the actual observer

On retained starts use the [pair protocol](pairs.md) on (3) with $`1\le t\le n`$ and independent samples. Append its bits to the forward description. The supplier can compute its entire sequence from its table and $`S(X)`$, including the selected columns. The observer reproduces it from the synchronized table. On success let $J$ be the remaining set and $T$ the fewer than $2t$ matching endpoints in the actual column $Y$. Distinct active rows of $`J\setminus T`$ have distance below $1/4$ in that column.

False survivors can also cover the question. For each distinct pair of remaining active tiles with $`Z_i(Y)\cap Z_j(Y)`$ nonempty, choose one question $u$ there in public order. Estimate its raw answer $`\widehat F_u`$ by majority with fresh independent repetitions of the first label. The same $`O(\log_2(n+1))`$ supplier bits serve **all** comparisons. The individual error on any legal comparison is exponentially small in the number of repetitions because each independent trial succeeds with probability at least $2/3$. Choose the constant so a union bound over at most $`n^2`$ comparisons gives error at most $`10^{-5}`$ on the legal ones together. The labels are independent of the earlier choices.

Simultaneously discard a tile $i$ if some incident comparison gives

```math
d(W_i(Y),\widehat F_u c_u)\gt 6/100.
\qquad (4)
```

The distances are public functions of the maps, the predictions and the votes. On the preceding good events and proceeding, every remaining true active tile passes. Indeed its representative and each incident question are both legal, and step 3 and (1) apply. The comparison need only be accurate on legal inputs.

Write $J'$ for the active survivors. Choose the first row of $`J'\setminus T`$ for the default if one exists. Using a **fresh** second tape $r$ common to the parties, the report consists of the default bit given by its row in (3) at $r$ and a list of the names and sampled values of the rows of $`J'\cap T`$. Use an arbitrary default bit if there is no default row. The reader takes the value of the first listed row with $`z\in R_i`$, or the default bit in the absence of a hit, then multiplies the value by $`c_z(r)`$. The default requires no name. Neither the reader nor the report needs $Y$ to interpret a name.

To check this rule, for each required triple designate one true covering tile $k$ before any samples. The pair lemma bounds the probability of losing **that** tile. Assume it survives and all the good events above hold on proceeding. In particular $`k\in J'`$ and

```math
d(W_k(Y),F(X,Y,z)c_z)\le 6/100 .
\qquad (5)
```

* If a listed row $i$ covers $z$ and differs from $k$, then its comparison with $k$ exists. Both passed (4) against the same function, giving $`d(W_i(Y),W_k(Y))\le12/100`$. Thus any chosen hit gives error at most $18/100$ by (5), also valid for $i=k$.
* If no listed row covers $z$, then $`k\in J'\setminus T`$. The default row therefore exists and its distance to $`W_k(Y)`$ is below $1/4$. By (5) the error is at most $31/100$.

The identity of the selected row is independent of the fresh sample, even with multiple hits. The distance is exactly the conditional error on that sample. An incorrect prediction on an unrelated false row cannot force the removal of a true row.

## Fixed lengths and the order of choices

Use a fair reader answer on abstention, failure or no surviving active tile, with a bit in the report selecting that mode. An empty list of exceptions alone calls for the default. Default on malformed reconstructions and pad every field. Outside the retained set the supplier sends the failure indication and blanks. Before restricting to good events the probability of proceeding is at least $1/36$. Bad mass is below

```math
10^{-9}+2\cdot10^{-6}+10^{-5}+10^{-5}+10^{-6}+10^{-5}\lt10^{-4}.
```

These terms cover retention, distance, first estimates, the cap, removal of the designated tile and legal comparisons. For the random pair procedure we apply the bounds at each fixed eligible start with its own fixed designated tile. No simultaneous success over triples is assumed. Subtracting the bad mass gives average success at least

```math
\frac12+\frac{19}{100\cdot36}-10^{-4}\gt\frac12+\frac1{200}.
\qquad (6)
```

For each of the at most $`2^R`$ padded reverse strings the supplier tabulates the auxiliary forward transcript on that branch, the stopping block, retention flag, 37 padded row names and the capped pair bits. The auxiliary schedule is deterministic and uses the old forecasts. Each continuation is computable from $x$, hypothesized replies and public data alone. Infeasible branches can use defaults. The observer follows its own choices with $y$. No reverse message is sent. The independent comparison labels are included once. The fresh second tape used for the report is independent of the branch and comparisons.

With $`\ell=\lceil\log_2(n+1)\rceil`$ bits per name including a blank, the lengths before amplification satisfy

```math
p=O\big(2^R(\ell+n/t)\big),\qquad q\le 2+2t(\ell+1).
\qquad (7)
```

Take $`t=\lceil\sqrt{n/\ell}\rceil`$. Since $`1\le\ell\le n`$, both lengths are $`O(\sqrt{n\log_2(n+1)})`$.

Fix the remaining randomness by averaging for each law. Finite minimax applied to the required triples and the deterministic chains of these bounded lengths gives a mixture attaining (6) pointwise. Approximate the probabilities by dyadics retaining advantage $1/400$ and concatenate a constant odd number of independent copies at both boundaries to get error at most $1/8$ by reader majority.

Finally take $`n=\lceil8w\rceil`$. Publicly sample the tiles independently with probabilities at least half the normalized optimal weights. Use dyadic probabilities by rounding up from half with sufficiently fine precision on the finite support and distributing the slack. For every fixed legal pair the probability of a miss is at most $`(1-1/(2w))^n\le e^{-4}`$. Use the chain for that list with fresh coins. Questions outside $E$ are answered directly. Total error is at most $`e^{-4}+1/8\lt1/3`$. Nonemptiness gives $`w\ge1`$, proving the claim.

## A cycle rules out global inversion

Let $`m=129`$. The supplier input is a singleton, the observer names an edge $`j\to j+1`$ of a cyclically ordered set of $m$ vertices, and the question is a vertex. Take $P$ full and $Q$ incidence. Give $+1$ at the tail and $-1$ at the head. The first cut is free. For a second tape choose an edge at random from the first 128, remove it and alternate signs $`c_z`$ along the remaining path. Send the tail sign and multiply it by the reader's sign. Tails are always correct and only the removed edge's head is wrong. The pointwise error is at most $1/128$.

Both answers occur at every vertex. A one-bit decoder exact everywhere would have to be nonconstant at each vertex. Its signs would have to alternate on every edge of an odd cycle. Thus even a redesigned exact one-bit second code is impossible. Yet the chain can simply have the observer send the same noisy bit, with $w=1$. With an even cycle the same alternating construction works exactly. In the general argument an exact second tape would make each column's true signed functions identical and the [old deletion](https://github.com/amcnamara/research-complexity/blob/e8437c472e6b0b5d53e2f2f47c2dff8dcd823b25/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-anchor-price/proof.md#one-bit-for-a-large-deletion) would suffice after inversion.
