# Sending one label when the observer has few promise patterns

Use the [assigned exact model](https://github.com/amcnamara/research-complexity/blob/a176998921c055660b4904145cffffa205a3b12b/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-four-labels/proof.md#model-and-general-comparison). The legal triples form a nonempty product promise $`P(x,z)\land Q(y,z)`$ on finite alphabets. The Boolean answer there is $`D_1(y,z)=D_2(\beta(x,y),z)`$. Write $`K=2^b`$ for the number of available labels, with $`b\ge1`$. The chain is $`D(B(A(x),y),z)`$, deterministic and exact with fixed binary lengths, free public descriptions and local work. The reader sees only the report and question. Let $`R\ge1`$ bound the longest list of pairs with $`P(x_i,z_i)`$ and $`\neg P(x_i,z_j)`$ for $`i\lt j`$.

Let $H$ be the number of distinct sets $`C_y=\{z:Q(y,z)\}`$. Then a report of $b$ bits suffices whenever the supplier budget is at least

```math
H\big((K-1)(K+\lceil\log_2 R\rceil)+Kb\big). \qquad (1)
```

In particular this handles the completely unrestricted observer promise $`Q\equiv1`$ with one pattern. For fixed $`0\lt\delta\lt1`$ it gives the $b$-bit report at $`p=\lfloor\delta R\rfloor`$ whenever $`R\ge 16K^2/\delta^2`$ in that case. Indeed $`\lceil\log_2 R\rceil\le 2\sqrt R`$ for positive integers, and the cost is at most $`2K^2+2K\sqrt R\le\delta R`$. The worst minimum report in this range is exactly $b$, since the single-supplier indexing task with all questions legal and a free $b$-bit observer word already requires this much.

## Proof

Choose public suppliers successively, each admitting a question missed by all its predecessors. Pair it with one such question. At most $R$ choices suffice to hit every incident question, by the list definition. Pad this array of representatives to length $R$ by repetition. No information about the actual inputs is used.

Fix one class $U$ of observer inputs with common question set $C$ and an actual supplier $x$. For $`S=\{z\in C:P(x,z)\}`$, form the answer rows

```math
v_y=(D_1(y,z))_{z\in S},\qquad y\in U.
```

There are at most $K$ distinct rows, since $`\beta(x,y)`$ determines the whole row. Select at most $`K-1`$ columns distinguishing them all. Start with no columns. Whenever two distinct rows still agree on all selected columns, add a column where they differ. Each addition increases the number of classes in the partition of $U$ by the selected answers. The empty question set gives a single class.

The observer does not know $S$. Here is how to communicate a selected column $z$ independently of the size of the question alphabet. Use $`\lceil\log_2 R\rceil`$ bits to name a public representative $u$ admitting $z$ and $K$ bits for the table $`(D_2(l,z))_l`$. For **every** $`y'\in U`$ this table applied at $`\beta(u,y')`$ gives $`D_1(y',z)`$. Legality holds on the entire class. Pad the column list to length $`K-1`$ with constant-zero tables at any valid representative.

The observer can reconstruct the partition of $U$ by these evaluation vectors, using the public class and its transmitted columns. Index the resulting groups by the ordered vectors actually attained, at most $K$. The supplier sends a $b$-bit label per group, padding to $K$ entries. Use $`\beta(x,y')`$ for a canonical member $`y'`$ of the group. It works on every question in $S$ for every group member because the selected columns distinguish all different full rows.

Construct all $H$ descriptions from $x$ alone and concatenate in fixed public order. On input $y$ use its class and its vector to look up one label. The reader applies $`D_2`$ directly. This proves (1) with a single decoder for all supplier messages. The labels may be redesigned by the canonical-member rule. The table descriptions are needed only on the first link.

## The cost of the last bit

For $`t\ge1`$ let the supplier hold $`x\in[K]^t`$. Use $`y=(u,h)\in[t]\times(\{0\}\cup[K])`$ and $`z=(v,i)\in[t]\times[K]`$, with $`[K]=\{1,\ldots,K\}`$. Require $`x_v\ne i`$ and $`u=v`$. Answer $`[h=i]`$. Send the separate label $h$ for positive $h$, and $`x_u`$ for zero, using the equality decoder.

This is the [earlier endpoint family](https://github.com/amcnamara/research-complexity/blob/cd94f4db18fa88ac237aea671fe0907b2fd12d5f/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-header/endpoint.md#necessity-even-with-a-redesigned-code). It has $H=t$ and triangular length $`t+1`$. After the first supplier only one new question per row is possible. Starting with the all-ones word and a question asking for index two, change one coordinate to two from the all-ones word in turn and ask for index one there. This attains the length.

At a zero observer request in one row, the required label sets over all indices omit one different label each. Every $`K-1`$ intersect and all $K$ do not. If one supplier class contains words differing at a row, all indices in that row are admitted in the class. The report for that class must distinguish the all-zero vector and $K$ unit vectors, even with a redesigned decoder. Sending $h$ suffices. With the full word available to the observer the separate label suffices, and at each fixed supplier there are $K$ different rows on its admitted indices. Hence the exact minimum report length is

```math
q_{\min}=
\begin{cases}
b+1 & p\lt bt,\\[0pt]
b & p\ge bt.
\end{cases}
```

Thus at fixed $b$ a linear cost in $H$ can be necessary to attain $q=b$. The extra report bit removes that cost on this example.

## A limit on using only pairwise intersections

Take $`b\ge2`$. From each complementary pair of balanced subsets of the label alphabet choose one containing a fixed base label. This gives $`n=\binom{K}{K/2}/2`$ distinct questions. The decoder tests membership. Allow every observer bit vector of length $n$ with all questions permitted. For each question the required label set is the named side or its complement according to that bit. Every two requirements at different questions intersect. Indeed two disjoint half-sets are complements, which would come from the same question.

Use as suppliers every singleton and every unordered pair of questions, with membership for $P$. On each supplier, choose a label meeting its one or two requirements. The triangular length equals $n$ by the singleton witnesses. With one supplier class the unrestricted report needs exactly $n$ bits because all observer vectors occur on that class. This is a genuine cost if one keeps that class intact. At a fixed positive fraction and all sufficiently large $n$ the supplier can name itself in $`\lceil\log_2(n(n+1)/2)\rceil`$ bits. The observer can then send just the separate label. Thus even the full set of orientations allowed by pairwise intersection gives no superquadratic lower bound here once the supplier is redesigned.
