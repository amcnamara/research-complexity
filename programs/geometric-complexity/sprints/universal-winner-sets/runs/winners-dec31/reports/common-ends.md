# One lifted segment per contact across all measurements

**Supervisor adverse test · faces · candidate.** In [the density test](dense-contacts.md), one may fix all the lifted segments before seeing the measurement. The same leading threshold holds at the original deletion allowance. A list of linearly many optimal certificates per measurement suffices. Conversely one certificate and a linear list of lifted segments suffice. More generally the two list lengths can share this factor. The choices are exact over the reals. The result leaves open the sharp threshold with simultaneous singleton lists on both sides.

## Quantifiers and cost

Fix a prescribed winning list, $`d=n-2\lfloor\log_2 n\rfloor-1`$ sufficiently large, and $`T=2^{\lfloor d/8\rfloor}`$. Start with **any** pair meeting the entire eligible face identity, of total supplied cost $B$ and negative cost $a_0$. Use its [first face projection](exact-variation.md#resource-and-conclusion) to the pyramid plus the negative image. For nonempty disjoint $A,X$ the price $`z_A`$ measures unit loss in the direction of the word $X$. A contact $C$ has $`|C\cap X|=1`$. Read changes of physical inequality slacks along a crossing in the contact face of that direction, weighted by a single optimal dual at $`z_A`$ and divided by positive rise.

Fix $`1\le j\le d`$. Put
```math
 k_0=\lfloor d/8\rfloor-\lceil\log_2 d\rceil,\quad
 e=\lfloor d/k_0\rfloor+2,\quad
 m=\max\{1,d-j-k_0+e\},\quad
 N=m+\lceil\log_2(m+1)\rceil.
```
For all sufficiently large $d$, $`k_0\ge1`$. Fix positive integers $u,v,s,h,L$ with
```math
                      uv\ge N,\qquad shL\ge N .                     \qquad (1)
```
At total cost $`B+a_0+O(d^2)`$, a replacement admits all the following choices at once.

* One permanent partition into groups of at most $s$ inequalities. At each $A$, a list of at most $u$ optimal duals.
* At each hit $`(C,X)`$, one actual projected unit-rise segment and at most $v$ pairs of lifted endpoints over it. Even the bottom preimage can be shared.
* For each $`(A,C)`$, a choice of one index on each side, independent of $X$. For **every** disjoint probe with $`|X|\ge j`$, after fewer than $T$ contact deletions the resulting payments are coordinate units on at most $hL$ fixed groups. This gives at most $L$ classes of affine dimension at most $`h-1`$ apiece, before or after clipping, with zero error.

The replacement preserves both inclusions of all required ambient faces and a full sum when supplied. Physical inequalities are counted once, allowing changing optimizers, free equations, arbitrary affine outputs and unbounded fibers. No cheap initial pair is asserted.

Taking $`j=\lfloor d/3-d^{2/3}\rfloor`$ gives $`N=(13/24)d+o(d)`$ and covers a fraction tending to one of the uniform disjoint probes. The [lower estimate (1)](dense-contacts.md#statement) already allows fresh choices on both sides. Thus when $`hL\log_2(b+1)=o(d)`$ for positive cost $b$, the leading threshold for a tenth of probes stays sharp even with $`v=1`$ and $`u=N`$, conditional on an affordable input for the upper direction. At $`j=1`$ the all-probe leading threshold is $`7d/8`$ by [the earlier moment](contact-moment.md#lower-estimate).

## One table suffices

The earlier Markov estimate used multiple tables and chose one from the entire probe. Here take a single binary linear map from $d$ bits to $m$ bits, chosen with independent fair entries for an existence argument. For every set $D$ of at most $`d-j`$ input positions, require that the kernel within the coordinate space on $D$ have dimension less than $`k_0`$. Write $`k=k_0`$ temporarily. There are at most $`2^{|D|k-k(k-1)}`$ subspaces of dimension $k$ there. Indeed count ordered independent lists, noting that each such subspace admits at least $`2^{k-1}`$ choices at each of the $k$ steps of a basis. If $`|D|\lt k`$ there is no such subspace. A fixed subspace of dimension $k$ is killed with probability $`2^{-mk}`$ by independence and restriction of each uniform linear functional to a basis. The union probability is at most
```math
          2^{d+(d-j)k-mk-k(k-1)}\le 2^{d-k(e-1)}\lt1 .
```
Fix a successful map. For $`D=[d]\setminus X`$ and any pivot $`i\in X`$, contacts with that pivot form the translate by the coordinate unit at $i$ of the coordinate space on $D$. Each fiber of the map there has at most $`2^{k-1}`$ points. Discard only contacts with the same image as $A$. This costs at most $`d2^{k-1}\lt T`$ simultaneously. Appending the binary digits of $m$ minus the image weight as [before](dense-contacts.md#why-a-single-partition-can-pass-the-whole-upper-range) gives a label of length $N$. For any different images a position of the extended label is one at $A$ and zero at $C$. Fix such a position per ordered pair, independently of $X$.

## Actual certificates for all combinations

Place the $N$ positions into a rectangular array with at most $u$ rows and $v$ columns, using at most $`2N`$ cells. For example use $`u'=\min(u,N)`$ rows and $`\lceil N/u'\rceil`$ columns. Pad by constant zero bits. For one cell write $a,b$ for its label bits on $A,C$. A certificate chooses an array row, giving indicator $z$ of membership for this cell. An endpoint pair chooses a column, giving indicator $y$. Thus exactly one cell has $`zy=1`$.

Start from the [pivot identity (C)–(D)](block-contacts.md#the-lift-and-the-shared-coordinates) with one [table reserve (4)](dense-contacts.md#accounting-for-every-extra-inequality). For clarity, with $`g_0=N-m`$, the extra box coefficient is $`dm(1+g_0)`$. Its loss buys $d$ copies of the extended label disagreement plus nonnegative remainders by the parity and count calculation. Constant padding adds zero disagreement. All remaining reserve coordinates stay stationary at the corner. Keep the pivot vector $p$ of (D), zero at the bottom and either zero or a coordinate unit at the top. Use $`P=\sum_i p_i`$. Remove the old term $`\sum_i(1-A_i)p_i`$. For each cell and each $i$ set $`x=A_i`$. Keep the oriented reserve product $`(1-a)b`$ and the product $`(1-x)a(1-b)`$ unchanged at both ends. Replace the reserve product $`xa(1-b)`$ and supply the removed term using these slots.

| Lower bound on slot | Weight in certificate | Bottom value | Top value |
|---|---|---|---|
| Main, once per cell | $za$ | $0$ | $`y(1-b)P`$ |
| First helper, per $i$ | $`z(1-x)(1-a)`$ | $0$ | $`y(1-b)p_i`$ |
| Second helper, per $i$ | $`z(1-x)`$ | $0$ | $`ybp_i`$ |
| First reserve, per $i$ | $zxa$ | $`1-b`$ | $`(1-b)(1-yp_i)`$ |
| Second reserve, per $i$ | $`(1-z)xa`$ | $`1-b`$ | $`1-b`$ |

The main slot is shared across pivots. Its coefficient and those of all other slots depend only on the measuring row and the certificate index. Their displayed values use only corner, word, pivot and column index. All are nonnegative. Use unit upper bounds on these new variables with zero multipliers.

At the bottom the last two rows together give exactly the old reserve product. At the top their change is $`-zyxa(1-b)p_i`$. Splitting the main entry by the summands of $P$, the net change for each $i$ is
```math
 zy p_i\big(a(1-b)+(1-x)(1-a)(1-b)+(1-x)b-xa(1-b)\big)
                  =zy p_i(1-x).                                    \qquad (2)
```
Summing gives the entire removed term, even when the selected cell has equal bits. Impose (C) with the modified right side for **every** measurement and **every** row index. The calculation shows every column choice satisfies all those equations. Every pyramid vertex at each box corner has a witness. By convexity the required auxiliary containment follows. At a measured price any row index gives a nonnegative slack identity plus the unchanged interval remainder, tight at the corresponding apex corner. These are genuine optimal duals on a single description.

At a surviving hit the unique pivot belongs to $X$, so $`x=0`$ there. Choose the row and column of the separating cell. At their intersection $`a=1,b=0`$, so the main payment is one and both helpers and both reserves have zero weighted changes. Elsewhere $`zy=0`$. All other terms of (D) have zero weighted changes at the disjoint probe as in the [segment argument](exact-variation.md#proof-on-the-true-sum). Only the main rows of the $N$ unpadded cells need grouping. Divide them permanently into at most $hL$ groups of size at most $s$ and leave everything else single. Allocate those groups to classes of at most $h$ each.

The parity and count remainders require $`O(dm+m^2)`$ slots by conditioning on the two old parity states or the $`m+1`$ possible counts on the measurement side, together with its next bit. The array costs $`O(dN)`$ inequalities including upper bounds. One system of slot bounds serves all the equations. The [true sum attachment](exact-variation.md#paying-in-the-original-coordinates) adds the box by a common section, one copy of the negative face and a finite gap allowance off the first face. There are $`O(d^2)`$ output bounds. Use the same certificate for that negative copy for each measuring price and keep its endpoint fixed along the segment. Over the true outputs choose preimages once per hit, taking the same ones for every column index. This gives the stated cost and preserves the promises without any assumption of ambient equality at a larger tie.

## Scope and checks

The earlier [two groupings](agreement.md#both-separate-readings-on-one-pair) allow a price-dependent partition or a word-dependent partition. Here the partition stays fixed. [Separate representatives](../../../../price-of-reuse/runs/reuse-dec31/tickets/pr-joint/scalar.md) in a different numerical test can alter mixed arrays without changing their averages. Here even one common lifted pair suffices when allowed a list of duals. The [published row-copy estimate](../../../../parity-of-optimization/runs/parity-dec31/reports/row-copies.md) concerns tied slope records spanning copy spaces on a graph. Our real lift hypotheses do not provide those records. Only the geometric and counting inputs linked in the proof are used, checked at `46c1c21c4c8f68f0a3af46a64febb9ddcba9f0eb`.

[Exact replay](common_ends.py) tests 38,016 combinations of duals and endpoint pairs, including 2,120 selected unit checks, plus 16,640 fiber counts and 4,805 parameter cases. [Lean](CommonEnds.lean) checks five local claims on the reserve, payment identity, selected cell, basis count and exponent. Only standard axioms were used. The simultaneous existence proof, full geometric transfer and asymptotics are hand arguments. Priority and independent review remain open.

Condition (1) is sufficient. There is no lower bound here on the product of the two list lengths. The earlier [fixed groups](grouped-variation.md#paying-for-the-two-upper-estimates) admit two singleton lists at a larger budget of $d$ positions. Requiring both lists to have length one at the sharp leading threshold, or bounding the cost of passing such a test after arbitrary redesign, would need further evidence. The minimum for exactly $k$ winners and the full-sum minimum remain Open.
