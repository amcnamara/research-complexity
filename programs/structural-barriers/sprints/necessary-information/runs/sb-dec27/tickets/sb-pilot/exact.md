# Exact commitment before either gap can be reached

[Forecast](prediction.md) · [Parent definition](https://github.com/amcnamara/research-complexity/blob/3685cc770a1d2a788af6a72f8407f0309ffcac66/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-thresholds/bounds.md#contract-and-notation) · [Parent timing](https://github.com/amcnamara/research-complexity/blob/3685cc770a1d2a788af6a72f8407f0309ffcac66/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-thresholds/pilot.md#statement) · [Formal core](Pilot.lean)

**No strict saving is possible under the exact convention.** The sharp coefficient is $46/27$. The decisive fact is a finite one. Whenever the threshold $d$ satisfies $`d\ge2`$ and $`k\lt d`$, the only actual winner that can be settled by $k$ local pair reads is $a$. It matters that the parent assigns $a$ when neither gap hits, and that the maximum number of reads is finite.

## The observable that must be settled

In each of $n$ arbitrary physical triples $`(a,b,c)`$ the three possible answers are $`(a,a\oplus b,b\oplus c)`$. The observer uses independent noisy physical reads, each correct with probability $3/4$. The reader sees public coins and one report with all control included in the bound $`\lfloor3n(1-H_2(1/3)+\eta)\rfloor`$ bits. Work and coins are free. Each fixed word and late question must have error at most $1/3$. Write

```math
L=\log_3(1/\eta),\qquad d=\lfloor L-\sqrt L\rfloor,\qquad \rho=T/(3nL)
```

for the scale, gap and normalized **maximum** reads. Take $n$ to infinity first and slack to zero second. Then $`k=o(L)`$ suffices for the finite conditions above eventually, including every growing pilot in the question.

The label records the first member of the pair whose absolute difference of reply counts reaches $d$ on the actual path, with default $a$ if neither reaches it. Settling that label means it is determined at the latest just before local pair read number $`k+1`$, with termination used if there is no such read. Earlier decisions qualify. Even almost sure determination suffices. The label stays private and the scheduling of all other reads is unrestricted.

## The continuation at every decision

Freeze a word and algorithmic tapes. At the specified prefix neither position has yet hit and the sum of their absolute gaps is at most $k$. At every subsequent request for either position, choose a reply reducing its gap by one if it is positive, and either reply if it is zero. The resulting gap stays below $d$ because $`1\lt d`$. Other requests leave both gaps unchanged. This works through arbitrary adaptive changes of query.

Each prescribed reply has probability at least $1/4$. With at most $T$ remaining requests, conditional probability of neither hit is at least $`4^{-T}`$. Equivalently this follows by induction on the continuation tree, as proved in `Pilot.avoidQuarter`. The bound holds for every word and tape and hence after averaging over what is unknown at the prefix.

For any actual prefix prediction $G$ using the observer's information, and final label $F$, this proves

```math
P(G\ne F)\ \ge\ 4^{-T}P(G=b).
\qquad (15)
```

Termination before the next read only makes the default certain. With exact settlement the left side is zero at **each finite length and slack**, so $`P(G=b)=P(F=b)=0`$. The argument applies separately to every group, before any asymptotic limit. There is no need for a uniform lower bound on the tiny probability in (15). A preliminary plan that can be overruled on no-hit paths would change this inference.

## Why that label costs the claimed coefficient

Here are the ingredients of the [previous read charge](https://github.com/amcnamara/research-complexity/blob/c4dae6ffcc205ee7d218e7b04d5483c1ee72317e/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-overlap/converse.md#charging-the-extra-reads) specialized to a constant label. Test a uniform physical word. Invert the answers for every question from the same report and preselected algorithmic tapes. Write $`(u,v,w)`$ for the physical reconstruction errors of a uniform group and $`s=(u\oplus w,v)`$. The [report bound (1)](pilots.md#experiment) gives at most $`n\gamma`$ nats of divergence from the experiment with the same report and tapes, independent answer errors of probability $1/3$, and the observation tree run ignoring the separately supplied report. Here $`\gamma=(3\eta+1/n)\ln2`$. Therefore the group error law tends to the table there by subadditivity and Pinsker. In particular

```math
P(s=00)=1/3+o(1),\qquad P(s=01)=2/9+o(1).
```

Let $`\ell_j`$ be the terminal absolute vote gap times $`\ln3`$ at position $j$. Write $`L_U=\sum_{j\in U}\ell_j`$. Use the following disjoint blocks in a group. Always include $`\{c\}`$. At $00$ add both singletons $a,b$, at $10$ add $a$, at $01$ add $b$, at $11$ add the joint block $`\{a,b\}`$. Each selected flip changes the number of answer errors. The expected block count $K$ tends to $7/3$.

For clarity, [the posterior estimate (5)](https://github.com/amcnamara/research-complexity/blob/c4dae6ffcc205ee7d218e7b04d5483c1ee72317e/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-overlap/converse.md#first-exposure-the-cost-already-counted) gives

```math
\mathbb E\sum_{U\ \mathrm{selected}}\exp(-L_U)\le C\gamma,\qquad
\mathbb E\sum_{U\ \mathrm{selected}}L_U\ge K\ln(K/(C\gamma))
```

for an absolute $C$. Conditional on the actual transcript and tapes the physical posterior factors by position, with these log odds. The backward posterior tilts it by $`2^{-D}`$ in each group for local loss $D$. The conditional divergence controls the variance of $D$ by strict convexity of $`2^{-D}`$ on $`[0,3]`$ and the log Jensen gap. For a selected block, flipping it has probability ratio at least $`\exp(-L_U)`$ and changes loss by at least one in absolute value. Summing the two squared deviations from conditional mean loss over each flipped pair bounds the first expectation by a constant times the mean conditional variance. Jensen gives the second inequality.

On $`s=01`$ the first inequality implies that $b$ hits except on mass at most $`C\gamma 3^d=o(1)`$. As the label is $a$, that bit has already hit, and it is outside the selected blocks on this event. A later fall of its gap costs only $`o(L)`$ in mean. In detail the wrong-direction first hit has mass at most $`(1+3^d)^{-1}`$ by extending its stream. From a correct hit, for the vote $V$ signed toward the truth, $`3^{d-V}`$ has mean one at the bounded stopping time by the independent read probabilities. This bounds the positive shortfall of the terminal log odds from $`d\ln3`$ on correct hits. The extra mean charge is thus at least $`(2/9-o(1))L\ln3`$.

Every requested vote has drift $1/2$ toward truth. The difference between terminal absolute log odds and conditional mean signed log odds is $`2\ell_j/(1+\exp(\ell_j))\le2`$. Summing and using maximum reads to bound expected reads gives

```math
\rho\ge \frac23\left(\frac73+\frac29\right)-o(1)=\frac{46}{27}-o(1).
\qquad (16)
```

This uses the same reconstruction for every charge. No order bits were added to the report.

## A matching schedule including every timeout

Use the [two-list construction, (9)–(12)](https://github.com/amcnamara/research-complexity/blob/ea7ba118a95a69a54b148fec1d39ac8b47ea1e11/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-groups/construction.md#two-fixed-lists-and-their-costs) with **the second position** designated for possible omission. Its column has weight two. Measure every $a,c$ first, to absolute gap $`D_*=\lceil\log_3(192/\eta)\rceil`$. Measure $b$ only on nonties. Every $b$ read is preceded by an $a$ hit in its group, as $`D_*\ge d`$. Any timeout before an $a$ hit has no $b$ hit there and hence gives $a$ too. All labels are determined before any read. The example with $b$ first in the parent pilot discussion gave high-probability agreement with its plan. Using $a$ first here gives exact agreement.

For the resource check take $`p=1/3-\eta/4`$. Invert independent answer errors of probability $p$ and split the target physical error vector into $U$ on $a,c$ and $V$ on $b$. The first list covers all estimates with rounded type of $U$. The second covers all remaining partial estimates with rounded conditional counts of $V$ in each nontie class. In a tie the two answers containing $b$ have different error indicators and $V$ is fair conditional on $U$. The tie count is $`s_*=2np(1-p)+O(1)`$. With entropies in bits the fixed widths sum to at most

```math
n(2-H(U))+n(1-H(V\mid U))+O(\log n)
=3n(1-H_2(p))+O(\log n)
\le\lfloor3n(1-H_2(1/3)+\eta)\rfloor
```

eventually at each fixed small slack. These widths follow by covering the at most $`2^{3n}`$ requirements with independent uniform entries, using the reciprocal type probabilities times $`O(n)`$ entries in each list. Send only the two indices together. All choices of positions are discarded.

Cap at $`2D_*(3n-s_*)`$ reads and send fixed legal indices on timeout. Each of the fixed number of completed streams before truncation has the same duration law with finite variance and mean strictly below $`2D_*`$. The later streams use fresh signs even conditional on the first list. Chebyshev gives timeout probability at most $`\eta/32`$ eventually uniformly over inputs. Under uniform translation the omitted bits are fair and untouched. The rounded counts therefore give expected error $`p+O(1/n)`$ for each individual answer type on the comparison word with completed estimates substituted. Returning to truth adds at most $`3/(1+3^{D_*})\le\eta/64`$ per question. A public uniform input translation and a public cyclic shift, undone by the reader, transfer those means to every fixed word and question. Even allowing $`\eta/32`$ for rounding the shift law and $`\eta/32`$ for the type error gives total error below $1/3$ for large $n$. The leading maximum coefficient is $`2(3-4/9)/3=46/27`$.

The lower and upper bounds hold for the iterated lower and upper limits respectively. Their agreement needs no exchange of limits.
