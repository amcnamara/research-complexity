# What the small shores give at the actual alphabet

**HOST · compare · hand derivation.** This tests a particular rank argument, using the [earlier direct Index matrix, (10)](https://github.com/amcnamara/research-complexity/blob/ad941a2d3bccf09b6fb48994215f2f3eeec6dc4e/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-shared-binary/rank.md) inspired by [Pitassi and Robere, sections 4–5](https://www.cs.toronto.edu/~toni/Papers/rp-stoc17.pdf#page=6). Counting a union of coordinate spaces gives a sharper bound than adding their dimensions. It also identifies a family on which this particular matrix has a legal rectangle of almost half its full rank.

## Ordinary ranks, allowing signs

On a connected simple graph of order $`v\ge 2`$ with $m$ edges, fix a public binary charge $c$ of odd total. All pairs of rows $`x\in[q]^m`$ and columns $`y\in(\{0,1\}^q)^m`$ occur. Write $`z_e=y_{e,x_e}`$, with $`q\ge2`$. A defect at $w$ means $`c_w+\sum_{e\ni w}z_e=1`$ modulo two. Give each vertex a matrix $`A_w`$ supported on its defect pairs, requiring $`\sum_w A_w`$ to be all ones. Let $`R_\pm`$ be the minimum sum of real ranks, and $`R_+`$ the minimum imposing entrywise nonnegativity. Both use ordinary real rank.

If $`B_w`$ agrees with a witness $M$ on defect pairs of $w$, then with entrywise products

```math
 M=\sum_w A_w\circ B_w,\qquad
 \mathrm{rank}(M)\le\sum_w \mathrm{rank}(A_w)\mathrm{rank}(B_w).
 \qquad (1)
```

Indeed each pair of rank-one summands contributes at most one outer product. This works with arbitrary signs. [Transfer.lean](Transfer.lean) proves (1) from column bases over any field on finite sets, assuming agreement only on the support and the sum condition. The following construction of the extensions is by hand.

Let $`k=\lfloor v/2\rfloor`$, write $`\delta S`$ for the edge boundary and put

```math
 f_S=(-1)^{\sum_{i\in S}c_i+\sum_{e\notin\delta S}z_e},
 \qquad M=\sum_{|S|\le k} f_S,\qquad
 B_w=\sum_{\substack{|S|=k\\w\notin S}} f_S .
 \qquad (2)
```

At a defect, inserting $w$ into any smaller shore missing it flips the sign, giving precisely the required agreement. Equality of cuts in a connected graph means equality or complementation of shores, since the symmetric difference has empty boundary. Hence cuts in each $`B_w`$ are distinct. For $M$ the empty shore alone uses every edge.

## An exact dimension count

Independently erase each edge with probability $`1/q`$, obtaining a set $Z$ of erased edges. Then

```math
 \mathrm{rank}(M)=q^m,\qquad
 \frac{\mathrm{rank}(B_w)}{q^m}
 =\Pr\big[\exists S,\ |S|=k,\ w\notin S,\ \delta S\subseteq Z\big].
 \qquad (3)
```

To see this, take the Walsh transform in all of Bob's independent bits. For a shore with used edges $`T=E\setminus\delta S`$, each choice of one table cell per edge of $T$ gives a coefficient column equal, up to sign, to the indicator of that choice of Alice's addresses on $T$. These columns span all functions of $`x_T`$. No other shore with a different cut contributes to them. The empty shore gives every row indicator for $M$. For $`B_w`$ the column space is the sum of precisely the indicated spaces.

Use a tensor basis on the row set with one constant and $`q-1`$ other basis functions per coordinate. A basis vector occurs in this sum exactly if it is constant on all edges of at least one of those cuts. A uniform choice of the basis vector makes its constant coordinates distributed as $Z$. This proves (3), including all intersections between the spaces.

Write $b$ for the minimum size of any cut at $k$. Equations (1)–(3) imply

```math
 R_+\ge R_\pm\ge
 \frac1{\Pr[|Z|\ge b]}\ge
 \binom{m}{b}^{-1}q^b\ge
 \left(\frac{qb}{\mathrm e m}\right)^b .
 \qquad (4)
```

The union bound here counts sets of $b$ erased edges. The alternative union bound over shores gives $`q^b/\binom{v-1}{k}`$. More generally $`b/m\ge 1/q+\epsilon`$ suffices for exponential rank sum by the binomial tail bound for any fixed $`\epsilon\gt0`$. For two addresses one can also use (3) directly when a random retained graph has a component of size greater than $`\lceil v/2\rceil`$ except with exponentially small probability. Fixed positive expansion alone does not ensure that property.

## Adverse test on simple bounded-degree expanders

Take an even-order bounded-degree core expander of order $n$ and expansion $`h_0\gt0`$. Attach four disjoint pendant paths of three new vertices each to each core vertex. The order is $`v=13n`$ and the degree increases by at most four. With $d$ crossing edges at most $d$ of the connected groups of thirteen split. The side with fewer core vertices has at most $`13(d/h_0+d)`$ vertices, since every crossing core edge counts. This proves fixed positive expansion. Any odd charge works.

Let $w$ be one pendant tip. Fix Alice's address on its edge and both of Bob's entries there to give a defect. Leave every other address and table free. This legal rectangle even fixes a wrong local pattern. On it $`M=B_w`$. The reduced graph after removing the tip is connected, and two distinct shores missing $w$ of size $`v/2`$ cannot be complementary on its $`v-1`$ vertices. Thus the cuts remain distinct after deleting the fixed edge. The same calculation as in (3) applies, now with denominator $`2^{m-1}`$ at $`q=2`$ and with just the remaining edges.

Ignore the arm of $w$. On each of the other $`4n-1`$ arms, the expected number of vertices disconnected from the core by erasures is $`3-(1/2+1/4+1/8)=17/8`$. They form whole components of size at most three. Also the tip alone is isolated with probability one half. The arms are independent. Bounded-variable concentration gives at least $`13n/2`$ detached vertices and at least three isolated tips except with probability exponentially small in $n$. Reserve the isolated tips. Take nonsingleton components until exhausted or the next would overshoot the target. Fill the remainder with singletons, since in the overshoot case at most two are needed. This gives a shore of the required size crossing no retained edge. Consequently

```math
 \mathrm{rank}(M\text{ on this rectangle})
 \ \ge\ 2^{m-1}(1-\exp(-\Omega(n))).
 \qquad (5)
```

Thus even optimizing the extension of this $M$ at $w$ cannot give an exponential full-to-maximum-local rank ratio. This rules out that particular witness for a uniform theorem. It leaves the rank claim itself open on these parameters.

## Two transfers with their actual losses

**Arbitrary supplied expanders.** In the [earlier tree reduction](https://github.com/amcnamara/research-complexity/blob/ad941a2d3bccf09b6fb48994215f2f3eeec6dc4e/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-shared-binary/rank.md#entering-at-an-arbitrary-singleton), take $`q=2^{1024}`$ on the cubic source minus one edge of order $t$, with $`b\ge t/512`$. The shore bound after (4) gives $`R_\pm\ge 2^t`$. Pull back each host matrix by separate row and column maps and add by the fixed decoder from tuple vertices to source vertices. Rows and columns may repeat, so rank cannot increase under pullback. Summation costs at most the sum of the original ranks. Support and total one survive, as does nonnegativity when present. The first-contact path and the removed edge in that construction ensure that every surviving defect decodes. For any public odd charge add a fixed edge vector with boundary the difference from the desired singleton, by pairing terminals along paths. Bob can add it to both entries of each table. A product of one bit from each party uses the two table entries zero and Bob's bit before this translation.

This gives $`\log_2 R_\pm=\Omega_{\Delta,h}(v/\log_2 v)`$ on every supplied expander under the [Chuzhoy–Nimavat minor theorem, v2, Theorem 1.1](https://arxiv.org/pdf/1901.09349v2#page=3) and the cited guest construction. Vertices **plus edges** of the guest cost at most $`10tq^3`$. The available minor budget is proportional to $`v/\log_2 v`$. This deduction extends the earlier tree calculation to signed weights. Enlarging the guest to linear order would exceed that guarantee.

**The existing simultaneous family.** Keep the full [socket construction](https://github.com/amcnamara/research-complexity/blob/541af4c54e9304889177e286acea3a6a7deac39b/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#split-the-degree-once), at the [explicit packing constants](https://github.com/amcnamara/research-complexity/blob/fbeae88f113c556000cfca2f6170ee53e00ff0aa/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-direct/zones.md#one-explicit-choice-of-the-constants) $`\Delta=2^{40}`$, $`h=2^{-1024}`$, $`\rho=2^{-31}`$. Use their packing assertion as a premise. For each packed skeleton set of order $t$ the source with cycles of length $`L=\Delta+1`$ has $`Lt`$ vertices and

```math
 m\le (L+\Delta/2)t\lt 2^{42}t,\qquad
 b\ge \frac{ht}{3(1+(\Delta+h)/2)}\gt 2^{-1067}t .
```

Here the floor half is in the middle third. The cut estimate is the cycle rounding in (3) of the socket construction. The already paid alphabet $`q=2^{32784}`$ makes $`qb/(\mathrm e m)\gt2`$. Hence (4) gives $`\log_2 R_\pm\ge b`$ on the source. Even a very small positive expansion works at these **specified** constants. For other packing constants this test requires its numerical inequality.

Pull back by the existing separate maps. Alice selects tuples with absent link entries zero and enables connecting paths in the selected cell trees, with one anchor path. Bob's two entries are a public mask and the mask plus the cell bit, or plus one on a unit tree. Connectivity permits the mask for **each** adjusted odd charge. Only selected tuples can be defects and each decodes to its socket. Thus the full two-address game on every such induced piece has $`\log_2 R_\pm=\Omega(t)`$. Taking the full skeleton, extending by equal table entries on exterior edges to solve the exterior vertex equations, gives $`\log_2 R_\pm=\Omega(v)`$ on this fixed four-regular host with its original singleton. No new large table is given to the players on that host. This part needs the packing and the indicated projections, with no polynomial-calculus lifting assumption. It is a separate deduction from the prior reviewed circuit result.
