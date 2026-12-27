# A shared ballot circuit on the patterns with hard mark ranks

The [two-verifier construction](https://github.com/amcnamara/research-complexity/blob/841d96b96c968068bd8c0defe023b71a5a9e5d6c/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pattern-rank/forcing.md#from-two-verifiers-to-a-single-threshold) forces large positive circuits for ranks of arbitrary sets of marks. On exactly those patterns, with the [fixed-power prefix controls](https://github.com/amcnamara/research-complexity/blob/7221a0b77fa483496de67a498862ce8a5deca1e9/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-meet-laws/prefix.md#finding-a-step-that-pays-for-both-covers), the **raw ballot** admits the bound

```math
S_q(T)=O\big(t(n+s)+t^2\big),\qquad
q=\lceil\log_2(r+1)\rceil .
\qquad (1)
```

Here $n$ is the active block length, $s$ is the supplied source size, $t$ is the number of pattern edges and $r$ is the maximum induced matching size. This includes every cross edge, every setting of the raw blocks and the isolated padding pairs. Ignoring extra bits in padded versions is harmless. The construction also covers a general class of patterns and seeds, as specified below. Its two ingredients are a test on two block values and a count that can charge a group just once even if many of its private edges are high.

Use one exact nonuniform circuit, counting each binary AND, binary OR and unary NOT including at inputs once. Depth, constants, wires and sharing are free. The circuit may use the fixed graph as advice. No operation for finding an induced matching is supplied.

## A test on two words

Write $`H(x)=[|x|\ge p]`$. Use the clips in [the supplied split (3)](https://github.com/amcnamara/research-complexity/blob/7221a0b77fa483496de67a498862ce8a5deca1e9/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-meet-laws/prefix.md#the-two-covers) with lower endpoint zero. Thus $`U=f\land H`$, $`L=f\lor H`$ and $`f=U\lor(L\land\neg H)`$. For edge $e$ write $`m_e`$ and $`j_e`$ for the meet and join at its endpoints. Compute positive signals

```math
O=\bigvee_e U(j_e),\qquad C_e=L(m_e),\qquad D_e=H(m_e).
```

We seek $`T=O\lor\bigvee_e f(m_e)`$. Suppose $O=0$. Then $`D_e\le C_e`$ and an accepting meet is exactly $`C_e=1,D_e=0`$. If the meet accepts then the join also accepts under $f$, hence even the join has weight below $p$. A high meet makes both endpoints high. This verifies the proposed agreement of the endpoints.

Two edges **conflict** if they share an endpoint or have a cross edge in the fixed graph. A join in the graph then dominates both meets. Thus a high meet and an accepting meet cannot conflict, since their join would have both $f$ and $H$ true. Two conflicting high meets have rejecting union. All high meets reject.

Suppose a positive two-word circuit $P$ of size $v$ satisfies

```math
\begin{aligned}
f(x)=H(z)=1 &\ \Longrightarrow\ P(x,z)=1,\\[0pt]
H(x)=H(y)=H(z)=1,\quad
f(x\lor y)=f(z\lor y)=0 &\ \Longrightarrow\ P(x,z)=0 .
\end{aligned}
\qquad (2)
```

The middle word $y$ is quantified in the specification. The circuit receives only $x,z$. These requirements do not order arbitrary pairs. We give the price of such a test below.

## Groups of private edges and all outgoing crosses

Let $F$ be any finite nonempty simple graph of atoms with a proper coloring using at most $d$ colors, for any $`d\ge1`$. Make $d$ private left-right pairs per atom and insert all crosses in both directions between adjacent atoms. Add $k$ isolated pairs. Then

```math
r=d\alpha(F)+k
\qquad (3)
```

by the [packing bound including crosses](https://github.com/amcnamara/research-complexity/blob/841d96b96c968068bd8c0defe023b71a5a9e5d6c/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pattern-rank/forcing.md#keeping-cross-edges-in-the-packing-bound). Indeed all private pairs from independent atoms can be taken. In the other direction label packed private edges by copy index and packed crosses by the color of their left atom. For each label their left atoms are distinct and independent. A packed cross excludes any other edge with that left atom, and a private edge excludes any edge with a neighboring left atom. Two crosses of the same label have the same left color. Adding the isolated pairs gives (3).

At atom $u$ group together its private edges $`I_u`$ and all its outgoing crosses $`J_u`$ with left atom $u$. Each cross in this group conflicts with every other edge in the group. For an arbitrary list $X$ of bits on edges define

```math
A_u(X)=\max\left\{\sum_{e\in I_u}X_e,\ \bigvee_{e\in J_u}X_e\right\}.
```

The OR of an empty list is zero. Compute one switch for the group,

```math
W_u=\bigvee_{e,h\in I_u,\ e\ne h}
          \left(C_e\land D_h\land P(m_e,m_h)\right).
\qquad (4)
```

Use the **same** switch for both lists. Define a positive threshold representation of $`R_u(X)`$ for $X=C,D$ by

```math
[R_u(X)\ge1]=[A_u(X)\ge1],\qquad
[R_u(X)\ge i]=W_u\land[A_u(X)\ge i]\quad(2\le i\le d).
\qquad (5)
```

When the switch is off the count stops at one. In particular no complemented switch is needed. Each isolated pair contributes its own bit to each list. Let $`D_*`$ and $`C_*`$ be the sums of the represented integers on their respective lists, including those pairs.

### Correctness

While $O=0$, a group with no accepting meet gives identical counts. If a group has an accepting meet and no high meet, its counts are positive for $C$ and zero for $D$. If both kinds occur they must be on distinct private edges, since every cross of the group conflicts with every edge there. In this case (2) turns on (4), all crosses have zero flags of both kinds, and the private count for $C$ exceeds that for $D$. There is no decrease in another group. Therefore

```math
T=O\lor[C_*\gt D_*].
\qquad (6)
```

To bound $`D_*`$ it suffices to consider $O=0$. Call an atom heavy if $`R_u(D)\ge2`$. Suppose a neighboring atom has a positive count on $D$ and pick any high edge there. Its left endpoint reaches all private right endpoints of $u$. Thus it conflicts with **every** private edge of $u$. No private meet there can accept, and any two high private meets there have this common high neighbor with rejecting unions. By (2) no term of (4) can fire, contradicting heaviness.

The heavy atoms are independent and all atoms of count one are nonadjacent to the heavy atoms. If there are $a$ heavy atoms and $l$ atoms of count one, adjoining any one color class of those $l$ atoms to the heavy set gives an independent set. Hence $`da+l\le d\alpha(F)`$ and

```math
D_*\le da+l+k\le r.
\qquad (7)
```

This bound does not require identifying the heavy atoms with negative gates or actually finding the independent sets.

### Full price

Represent each group count by its list of threshold bits. Their concatenation, with the isolated bits, sums to the required total and has length at most $t$. Compute all thresholds of each total by prefix counting. For $O=0$, find $`D_*`$ by binary selection among $`2^q`$ leaves. At each level OR the split thresholds gated by their active node flags, negate once and propagate both children by AND with their parent flags. The unique active leaf $i$ selects $`[C_*\ge i+1]`$. OR with $O$, which also handles arbitrary intermediate answers if $O=1$.

Meets, joins, $O,C,D$ cost at most $`t(2n+3s+1)`$ using even separate copies of the source signals. There are at most $td$ ordered tests in (4) at cost at most $`td(v+3)`$. The two private prefix tables cost at most $`2t(d+1)`$ using one AND and one OR per entry. The first thresholds including all crosses and the remaining switch gates cost at most $4t$ more. The final tables and selection cost at most $`2t(t+1)+6\cdot2^q+q`$, as in [the original two-list computation](https://github.com/amcnamara/research-complexity/blob/841d96b96c968068bd8c0defe023b71a5a9e5d6c/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pattern-rank/ballots.md#both-lists-and-their-cost). Thus

```math
S_q(T)=O\big(t(n+s)+t^2+tdv\big).
\qquad (8)
```

In the two-verifier application $d=32$, or any larger allowed value. For general $d$, the switch cost in (8) can grow with $d$.

## Constructing the test for weight clips

Put $`h=b-p`$, $`a=\max(0,p-h)`$, $`B(n,i)=\sum_{j=0}^{\min(i,n)}\binom nj`$. With $`V=g_{[a,b]}`$, take

```math
P(x,z)=\bigwedge_{|S|\le h} V\big(x\lor(z\setminus S)\big).
\qquad (9)
```

The deletion uses constants. For $f(x)=1$ and $H(z)=1$ every argument has weight at least $a$ and contains $x$, so every test accepts. In the second line of (2), $`|z\lor y|\le b`$ and $`|y|\ge p`$. Thus $`S=z\setminus y`$ is on the list. Its argument is contained in the rejecting $`x\lor y`$, so that test rejects. This proof needs only one directed difference, even though the two private words need not have a rejecting union themselves.

For ordinary size $u$ of $g$, a sufficient price is

```math
v\le B(n,h)\big(n+1+Q(n,u)B(n,2h)\big),
\qquad (10)
```

where $Q$ can be taken $`O(u+(n+1)^3)`$. Indeed the [shared endpoint recursion](https://github.com/amcnamara/research-complexity/blob/7221a0b77fa483496de67a498862ce8a5deca1e9/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-meet-laws/prefix.md#two-costs-for-moving-the-endpoint) computes $V$ with one node per set of at most $`b-a\le2h`$ deleted positions. Each node simulates both signs of the ordinary circuit at its current top layer, using the threshold on the other bits for each negative literal. Each of at most $n$ such thresholds costs $`O(n^2)`$. The child count and clipping thresholds cost $`O(n^2)`$ more. This gives the stated $Q$. For arbitrary supplied clips use $f$ itself instead of $g$ in the recursion, since they agree through $b$. Then $u=s$ suffices.

**Fixed-power family.** On the [published active controls](https://github.com/amcnamara/research-complexity/blob/7221a0b77fa483496de67a498862ce8a5deca1e9/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-meet-laws/prefix.md#finding-a-step-that-pays-for-both-covers), the underlying $g$ has ordinary polynomial size, $`w=h+1`$, and $`B(n,2w)`$ times any fixed polynomial is at most $`2^{cn/6}`$ eventually by the strict entropy slack. Hence (10) gives $`v\le 2^{cn/3}\le K^{2/3}`$, with $`s\ge K\ge2^{cn/2}`$. For fixed $d$ this proves (1). For growing $d$, use $`tdv\le t^2 K^{2/3}`$ in (8), or use the batching refinement below. The construction works on active bits even before padding. For patterns of size polynomial in that active dimension the lower bound $`S_0(f)\ge K^\rho`$, $`\rho\gt1`$, precludes paying instead for positive deletion at linear price times a polynomial in the active dimension.

**Growing groups with a bounded coloring.** Let $`c_0\le d`$ colors suffice. Partition the $d$ private pairs of each atom into $`l_0=\lfloor d/c_0\rfloor`$ batches of sizes between $`c_0`$ and $`2c_0-1`$, putting the remainder in the first. Apply (4)–(5) separately to each batch of private edges, with no crosses in its computation. Sum those counts in the atom, then take the maximum with the one outgoing cross bit on the respective list. Only the first threshold of the sum needs an OR with this bit. Correctness is unchanged. If any private meet accepts, no cross can be high. If a cross accepts, no private meet can be high. Otherwise the strict increase test within each batch suffices.

An atom of $D$ count larger than $`l_0`$ must now have some batch of count at least two. The same common neighbor argument applies to that batch. For $a$ such atoms and $l$ others of positive count the bound becomes $`da+l_0 l\le d\alpha(F)`$ because $`l\le c_0(\alpha(F)-a)`$. The threshold lists can again be concatenated within each atom and counted by binary gates. This replaces $d$ by $`O(c_0)`$ in the test cost of (8). The [bounded degree of the two-verifier graphs](https://github.com/amcnamara/research-complexity/blob/841d96b96c968068bd8c0defe023b71a5a9e5d6c/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pattern-rank/forcing.md#a-graph-of-local-assignments) permits $`c_0=29`$ for every $`d\ge32`$, proving (1) also with growing copies.

The construction uses the particular copies and crosses in (3). The pair test price (10) need not fit a fixed polynomial times $s$ for unrestricted clips. These are two separate limitations.
