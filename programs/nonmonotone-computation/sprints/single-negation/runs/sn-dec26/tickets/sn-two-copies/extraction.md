# Direct extraction from two independent inputs

We prove the [review statement](statement.md), using $`a+b=m-1-d`$. All words are ordered by inclusion. The input presentation is [the two positive circuits](https://github.com/amcnamara/research-complexity/blob/66995a67ec90014b9763ae37f09b6998597a6203/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-total-code/statement.md#the-two-representations). We do not build a new majority switch for the OR. The aim is a positive circuit for one copy. Constants need no gates, so take $`f(0)=0`$ and $`f(1)=1`$.

## What the two axes force

Define $`H(z)=1-V(\bar z)`$. This is a positive circuit of the same size as $V$, by dualizing AND, OR and constants. On every supplied image, $U$ accepts all ones of the represented function and $H$ rejects all zeros. At weights at most $a$, $`U(z)=Y(z)`$. At weights greater than $`a+d`$, $`H(z)=1-Z(z)`$ since $`m-(a+d+1)=b`$. Thus on these respective exteriors they are exact at all codewords.

Take $M$ as in the statement. If $`M\le a`$, output $`U(P(x,0))`$. It is exact on every false input and accepts every true one. If $`M\gt a+d`$, fix the maximizing false input $v$ in its block, the second after relabeling. The whole slice $`P(x,v)`$ has weight at least $M$ and $`f(x)\lor f(v)=f(x)`$. Output $`H(P(x,v))`$. Each circuit costs at most $`2c`$. This is the exterior version of [Cruz's disjoint OR restriction](https://eccc.weizmann.ac.il/report/2026/361/download/#page=2) used in [the fixed slices](https://github.com/amcnamara/research-complexity/blob/954653de3735552acba24b24df26657d4e188391/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-four-corners/corners.md#what-the-fixed-slices-give).

Suppose $`M=a+j`$, $`1\le j\le d`$. Take $R$, $`S_x`$, $`B_x`$, $`t=d-j`$ as in the statement. The key inclusions are

```math
S_x\subseteq R\cup B_x = P(0,v)\cup P(x,0)\subseteq P(x,v).
\qquad (2)
```

Only positivity of the tests is used. In particular the last inclusion can be strict. The raw answer on **both ends** is $f(x)$. This uses the independent copies. Consequently

```math
\begin{aligned}
f(x)=1&\ \Longrightarrow\ Y(R\cup B_x),\\[0pt]
f(w)=0,\ B\subseteq B_w&\ \Longrightarrow\ Z(R\cup B).
\end{aligned}
\qquad (3)
```

On the first line use the short left support at $`(x,0)`$. On the second use the short right support at $`(w,v)`$, which misses every bit of $`R\cup B`$. Global intersection now prohibits either support from giving the opposite answer, even at these intermediate words. In particular $`B_x\not\subseteq B_w`$ for any true $x$ and false $w$. Equation (3) proves sufficiency of the strong separator tests for the weaker ones.

Use $`H(R\cup B_x)`$ as a first positive term. It rejects every false word by (3), since any right support enables $V$ on the complement. If $x$ is true and $`|B_x|\gt t`$, then $`|R\cup B_x|\gt a+d`$ and the same term accepts by (3) and disjointness. If $`t=0`$, no true word has empty $`B_x`$, so this already suffices. The hard case has $`0\lt t\lt d`$.

## One family of colorings performs both tests

Choose at most $L$ maps from the outside labels $`[m]\setminus R`$ into $d$ colors, so every set of at most $d$ outside labels gets distinct colors in some map. For a uniformly random map the probability of distinct colors on such a set is at least $`d!/d^d\ge\exp(-d)`$, using the integral lower bound on $`\ln(d!)`$. There are at most $`(m+1)^d`$ sets by listing their elements in order and padding. With $L$ independent trials the union bound on failure is at most $`\exp(-1)`$. Fix a good family permanently. This is [color coding by Alon, Yuster and Zwick](https://math.haifa.ac.il/raphy/papers/color.pdf). Randomness is only used to establish the existence of hardwired circuits.

For a coloring $h$ and palette $`C\subseteq[d]`$ of size at most $t$, define

```math
B^C_x=\{i\in B_x:h(i)\in C\},\qquad
S^C_x=(S_x\cap R)\cup B^C_x .
```

Build a positive gate $`T_{h,C}`$ by conjoining the following three tests.

1. Each color in $C$ occurs in $`B_x`$.
2. $`U(S^C_x)=1`$. One retains all the **available** inside bits, without setting a missing bit of $R$.
3. Take an ordinary separator $D$ meeting the weak tests. Supply the two input signals at each outside position $i$ by the following rule and test the resulting positive output.

```math
p_i=[i\in B^C_x],\qquad
q_i=\begin{cases}
1 & h(i)\notin C,\\[0pt]
\bigvee_{k\ne i,\ h(k)=h(i)}[k\in B_x] & h(i)\in C .
\end{cases}
\qquad (4)
```

Compute both polarities of every AND and OR by the gate and its dual. Exchange wires at a NOT. This costs at most twice the original binary gate count, and yields a positive circuit in the two input lists. On complementary pairs it computes $D$ at the first list. When the first test passes, (4) supplies at least the actual polarities of $`B^C_x`$. At a missing selected position, some other position of that color is present. If a color collides, some pairs can be $`(1,1)`$, which can only increase the output. If $h$ is injective on $`B_x`$, all the polarities are exact.

Output

```math
H(R\cup B_x)\quad\lor\quad
\bigwedge_h\ \bigvee_{C\subseteq[d],\,|C|\le t} T_{h,C}.
\qquad (5)
```

For a true input still to be covered, $`|B_x|\le t`$. In **every** coloring use its actual set of occupied colors as the palette. Then $`S^C_x=S_x`$, so $U$ accepts. The true verdict of $`D(B_x)`$ persists by (4), including at collisions. The choice of palette can depend on the input because the circuit ORs over the entire list.

For a false input $w$ the first term rejects. It suffices to find **one** coloring for which all palettes fail.

* If $`|B_w|\ge d`$, take a coloring injective on any $d$ of these positions. Every palette discards at least $`d-t=j`$ of the selected positions. Since the anchor maximized over **both** axes, $`|S_w|\le M=a+j`$, and hence $`|S^C_w|\le a`$. The second test would yield a short left support inside $`S_w`$, contradicting the right support at $`(w,0)`$. This rejection does not depend on any behavior of $D$.
* If $`|B_w|\lt d`$, take a coloring injective on all of $`B_w`$. Any palette that passes occupancy supplies exact polarities for a subset of size at most $t$. By the weak assumption $D$ rejects this subset. Here the third test suffices.

The two reasons for rejection are needed at the same gate. For example using only the separator after folding collisions leaves its answer uncontrolled when there are many outside bits. Using $`U(R\cup B^C_x)`$ in the second test would invalidate the bound on the number of retained positions.

**Accounting.** Pay at most $c$ for $`S_x`$ and $c$ for the dual term. The fixed word $R$ uses only constants. Per palette, at most $m$ gates check occupancy by grouping disjoint ORs and ANDing them. At most $`m^2`$ gates suffice for the other-position ORs, $c$ for $U$ and $`2g`$ for the ordinary computation. Five more gates per palette suffice for the conjunctions and the two outer combinations, with one final OR. This proves (1), including arbitrary earlier sharing. Each hash has at most $`2^d`$ palettes. In particular the size multiplier is $`O((2\mathrm e)^d(1+d\ln(m+1)))`$ and is polynomial in $m$ at the specified logarithmic deficit.

## Using the supplied one-NOT source

Freeze the unary output to zero and one at all its uses, obtaining positive $`A\le B`$ with $`A\le f\le B`$. When no NOT is used take the given circuit. Otherwise it suffices to compute (5) just on $`\mathcal S=\{x:A(x)=0,\ B(x)=1\}`$. Keep the tests for $D$ only on true and false points of this set. One can even maximize $M$ only over its false points, taking both axes as before. All uses of (2)–(3) are still valid, because each fixed anchor is actually false. With $J$ denoting the resulting positive circuit, use

```math
f=A\lor(B\land J).
\qquad (6)
```

This adds at most $`2s+2`$ gates. If there are no false points in $`\mathcal S`$, $B$ suffices, and if no true points there, $A$ suffices. This is where one may discard much of the promised comparison, without asking $D$ to take negative raw wires.

## Receiving the band comparison

At $`|B|\le t`$, $`R\cup B`$ has weight $`a+j+|B|`$. Thus (3) only uses [SYNTH (1)](https://github.com/amcnamara/research-complexity/blob/73f69b713fddab51e65a8b6b0d1e73a7f3e99d73/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-proof-deficit/band.md#from-short-proofs-to-the-band) at indices $`j+|B|`$. A left witness deletes $`j+|B|`$ positions from $`R\cup B`$ before testing $U$. A right witness deletes $`t+1-|B|`$ from its complement before testing $V$. The latter number is at most $d$ because $`j\ge1`$. Both tests are exact by padding a short support within the available positions. The input $B$ itself is a list of at most $t$ outside indices. Use sorted distinct indices padded with zero, or accept every valid ordering. Require valid lists on both sides. The usual ordinary binary comparisons, masking and validation cost polynomial in $`m+c+1`$. An ordinary separator on such lists yields the indicator version by a polynomial-size ordinary conversion, for example ranking the present bits by prefix counts. Both verifiers have at most $`d\lceil\log_2(m+1)\rceil`$ witness bits each, and data need only $`t\lceil\log_2(m+1)\rceil`$ bits.

Consequently, **ordinary separation for disjoint pairs with both data and witnesses of quadratic logarithmic length suffices**. This is a short-data use of [the distinction between raw and forced decisions](https://github.com/amcnamara/research-complexity/blob/dae211a12f12ebfd2d815c4a3d620a48410d9960/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-proof-deficit/decision.md). Enumeration works if either witness length can be reduced to $`O(\log(n+s+m+c+1))`$, by complementing a decision for the right side if necessary. In general the displayed witness lengths give only a quasipolynomial estimate. A circuit for $f$ on raw inputs does not automatically evaluate $D$ from the sparse list.

The proof also applies to [a band presentation](https://github.com/amcnamara/research-complexity/blob/73f69b713fddab51e65a8b6b0d1e73a7f3e99d73/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-proof-deficit/band.md#the-band-description) of the OR with width $d$, lower cutoff $a$ and positive exteriors $L,H$. Use $`L\lor[|z|\ge a+1]`$ in place of $U$ and $`H\land[|z|\ge a+d+1]`$ in place of the first term's underlying circuit. Pay $`O(m^2)`$ extra gates per copy for thresholds. On the restricted middle words $`R\cup B`$ an ordinary separator need only distinguish words containing a prescribed one from words contained in a prescribed zero. These forced sets are disjoint by order. This follows directly from (2) using the actual two bounding codewords. In particular if the band is fully specified and has ordinary polynomial evaluation on the middle layers, extraction is polynomial even for logarithmic width and arbitrary mixed features. With holes a decision at the explicitly prescribed points need not control the intermediate words in (2). The sparse separator addresses those words. No general growing-band simulation is assumed.

## Why both tests use the actual available labels

Here is a finite control for (5). Let $`x=(u,h)`$ and $`y=(v,k)`$ with answer $`f(x)=u`$. Take $`m=10,a=2,d=3,b=4`$. Use three copies of $h$, three of $k$, then $u,v$, then two zeros. A mixed version replaces the two zeros by $`h\land k`$ and $`(u\land k)\lor(v\land h)`$. Write $`u',v'`$ for the two independent answer positions and use

```math
U(z)=u'\lor v'\lor[|z|\gt2],\qquad
V(z)=(u'\land v')\lor[|z|\gt4].
```

Short left supports contain an answer position and short right supports contain both, so global intersection holds. Every actual answer has the required support. The anchor $`y=(0,1)`$ gives $`M=3,j=1,t=2`$. Take $D$ to be OR of all outside positions. It passes the weak tests, since the false word with $`h=1`$ has three outside bits and the other false word has none. If the second test were to fill the entire anchor instead of keeping $`S_x\cap R`$, then on $`x=(0,1)`$ **every coloring** could keep a nonempty color and accept. With the correct wiring some coloring separates the three bits and the second test rejects. This works both without mixing and with the two mixed positions.

For the opposite error replace the first six tests by three copies of $`h\lor k`$ and three zeros. Keep the two mixed positions. Use the same anchor. At $`x=(0,1)`$ the axis has no outside bits but $`S_x=R`$ passes $U$. Omitting $D$ accepts it falsely. In this example $`P(x,y)`$ has an extra bit beyond the union in (2). Both examples have trivial unrestricted positive solutions. They isolate errors in the proposed extraction.

[Extraction.lean](Extraction.lean) checks noncontainment, the palette loss count on a sublist of distinct colors, the two-polarity bounds and the three cases for the palette expression. It takes the supplied branch and separator implications, existence of the indicated colorings and the positive circuit interpretation as premises. Use the list of active outside labels without repetition and the fixed number of active inside labels. [Extraction checks](extraction.py) evaluate all color partitions on five outside positions for $`2\le d\le4`$ and $`1\le j\lt d`$, giving the tests adversarial values on unconstrained positions. They also evaluate the two-block examples on all inputs with both axis orders.
