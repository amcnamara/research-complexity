# A product with the original allocation and both penalty terms

**Signed · TENSOR · author construction.** This tractable support graph defeats a fixed decoding advantage based only on the matched tests, even after optimizing the continuations. Every slot uses just one backward line. The [decoding calculation](advantage.md) applies simultaneously at every reference. The cost in the displayed small price dimension at balanced sizes is quartic. The count-sensitive question is separate.

## One set, all real prices

Use $t$ selectors, $q$ flags, and row length $m$. Write $`p=ij`$, $`h=ab`$, $`d=tq`$, $`e=m^2`$, and $`l=\min(t,q)`$. All three dimensions are positive. The bank pair $`w=(A,C)`$ consists of binary matrices of sizes $t$ by $m$ and $q$ by $m$. Write $`M_w X=AXC^\top`$. Prices are the data $`x_{ab}`$, two marker arrays $`u_{ia},v_{jb}`$ and one address price $`z_{i0}`$ or $`z_{ij}`$ per option. Use ordinary binary maxima, with free signed affine operations, arbitrary fan-out and no branches outside the graph.

Choose exactly one option. For $ij$, independently in each position $ab$ choose two bits $`\alpha,\beta`$ and receive $`u_{ia}\alpha+v_{jb}\beta+x_{ab}\alpha\beta`$. For $`i0`$ choose a left bit in every position and receive only its left marker reward. Always include the chosen address price. This is a linear image of a choice among products of simplices. Its scalar support is

```math
 \begin{aligned}
 F_{ij}&=\sum_{a,b}\max(0,u_{ia},v_{jb},u_{ia}+v_{jb}+x_{ab}),\\[0pt]
 F_{i0}&=m\sum_a [u_{ia}]_+,\qquad
 f=\max_{p\text{ including no flag}}(z_p+F_p).                             \qquad (1)
 \end{aligned}
```

All choices maximizing each local expression in a winning option are allowed, including both choices of a zero marker. The hull has marker counts, not necessarily binary coordinates. Scaling marker coordinates by $`1/m`$ and prices by $m$ makes the marker coordinates of the tested endpoints below binary. The price dimension is $`D_*=e+(t+q)m+t+d`$ and the affine dimension is $`D_*-1`$. Indeed the zero local choices supply all address differences, a single marked bit supplies each marker direction and the alternating sum in a single tetrahedron gives each data unit.

For every $w$ take $`X=x`$ in the open unit box, $P$ fixed with $`P/m\gt t+1`$ and $`P\gt e`$, and set

```math
 \begin{aligned}
 u_{ia}&=(2A_{ia}-1)P/m,\qquad v_{jb}=(2C_{jb}-1)P/m,\\[0pt]
 z_{i0}&=P-P\sum_a A_{ia},\\[0pt]
 z_{ij}&=z_{i0}-P\sum_b C_{jb}-(M_w X)_{ij}.                              \qquad (2)
 \end{aligned}
```

Every option wins at $P$ with unique local choices. Each sign forces the corresponding bit regardless of the other bit in its pair. Denote the resulting vertices by $`p_{w,i0}`$ and $`p_{w,ij}`$. Varying address prices alone exposes each one strictly. For another setting $`w'=(B,H)`$, the slack of $`p_{w',i0}`$ at (2) is $`P\|A_{i,:}-B_{i,:}\|^2`$, and that of $`p_{w',ij}`$ is

```math
 P\big(\|A_{i,:}-B_{i,:}\|^2+\|C_{j,:}-H_{j,:}\|^2\big)
                        +((M_w-M_{w'})X)_{ij}.                              \qquad (3)
```

Indeed replacing each left or right bit by the wrong one loses its marker reward $m$ times. The data choices in the flagged word earn $`(M_{w'}X)_{ij}`$. Thus both individual penalties, their difference, all $d$ destinations and all $e$ input positions agree with [the parent measurements (1) and (3)](https://github.com/amcnamara/research-complexity/blob/c4af289580a0276041083cf577ecb2ca30b82225/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/two-changing-banks/crossed.md). The gradient change from unflagged to flagged has data row $`A_{i,:}\otimes C_{j,:}`$, with all remaining coordinates additive in the two banks. No rearrangement of entries, restriction of bank pairs or quotient of the data is used. Other prices and other vertices of the correlation polytope are outside the claim.

## A different exact computation of the common sum

The initial expressions in (1) give perfect local readings. Here is a signed graph with the **same support on every real price**. Compute all $`F_p`$ as above, writing $`W=\sum_{ij}F_{ij}`$. Only flagged options occur in this sum. We will replace the computation of the flagged score by

```math
                z_p+W^*-\sum_{r\ne p,\ r\text{ flagged}}F_r,\qquad W^*=W.    \qquad (4)
```

The common value $`W^*`$ will be reached through a different part of the graph near all tests. Internal maxima in the local $`F_p`$, the no-flag terms and the new computation are separate. The same $`F_p`$ is reused everywhere it occurs in (4) and $W$.

Let $L$ be the smallest absolute value of any marker, $`B=\max_{ab}|x_{ab}|`$ and $`\mu=[L-(t+1)B]_+`$. Form

```math
 \begin{aligned}
 r_a&=\sum_i\min([u_{ia}]_+,L),\qquad
 s_b=\sum_j\min([v_{jb}]_+,L),\\[0pt]
 b_{ak}&=2r_a-(2k-1)L \quad (1\le k\le t),\\[0pt]
 c_{bj}&=2s_b-(2j-1)L \quad (1\le j\le q).
 \end{aligned}
```

The index $j$ in $`c_{bj}`$ is a count level. Compute two banks of hinges using these offsets,

```math
 \begin{aligned}
 y_{ab}&=\sum_{k=1}^t\big([x_{ab}+b_{ak}]_+-[b_{ak}]_+\big),\\[0pt]
 z'_{ab}&=\sum_{j=1}^q\big([y_{ab}+c_{bj}]_+-[c_{bj}]_+\big),\\[0pt]
 W'&=qm\sum_{ia}[u_{ia}]_++tm\sum_{jb}[v_{jb}]_++\sum_{ab} z'_{ab},\\[0pt]
 W^*&=\max\{W-\mu,\min(W',W+\mu)\}.                                      \qquad (5)
 \end{aligned}
```

Minima are negative maxima of negatives. Every occurrence of an offset outside its definition uses the **same signal**, including the subtracted hinge. Offset hinges can be shared across positions. For definiteness use a separate set of marker hinges for the two explicit sums in $`W'`$.

If $`\mu=0`$ then $`W^*=W`$. Otherwise local choices everywhere are forced by the marker signs. Let $`R_a,T_b`$ be the respective counts of positive left and right markers in the indicated columns. Now $`r_a=R_a L`$ and $`s_b=T_b L`$. The two offsets have magnitudes at least $L$, with positive signs exactly for $`k\le R_a`$ and $`j\le T_b`$. Since $`|x_{ab}|\lt L`$ and $`|y_{ab}|=R_a|x_{ab}|\lt L`$, subtraction in (5) gives

```math
                     y_{ab}=R_a x_{ab},\qquad z'_{ab}=R_a T_b x_{ab}.
```

These are exactly the total data rewards over all flagged options. The first two sums in $`W'`$ give their total marker rewards. Thus $`W'=W`$ on this open region and the last two comparisons in (5) strictly pass $`W'`$ there. This includes an ambient neighborhood of every price in (2). The intervening use of $W$ has zero reverse coefficient throughout these neighborhoods. No discrete side information is given to the graph.

Each four-way maximum in (1) is a tree of three binary comparisons. The final maximum is a tree with $`d+t-1`$ comparisons. The price operations, thresholds and shared offset hinges require $`O((t+q)m+e)`$ maxima. The two variable banks in (5) cost $`e(t+q)`$ maxima. The total is

```math
               G=3de+e(t+q)+O((t+q)m+e+d+t).                              \qquad (6)
```

All fan-out, including each use of the common sum, is counted by physical label. The four-choice products are tractable for all prices. No support computation for arbitrary correlation data is used.

## Actual continuations

Resolve ties only by genuine full-dimensional incident regions, as in [the parent's signed pairing](https://github.com/amcnamara/research-complexity/blob/c4af289580a0276041083cf577ecb2ca30b82225/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/two-changing-banks/crossed.md#one-physical-graph). On a winning address, the readout reaches exactly that option and has zero reverse contribution from the other branches. The path in a maximum tree to the winning leaf is unique. Choices inside a losing subtree do not affect the adjoints. The same assertion holds within every tetrahedron, since the winning local leaf is strict throughout a neighborhood of (2). There can be ties between losing leaves.

The offsets in each of the two subtracted hinge pairs of (5) have zero **net** reverse signal, since the two signs agree strictly and the same offset feeds both uses. The margin has zero reverse signal too. Hence all possible choices in computing $L$, including persistent ties, have no effect. The outer marker sums and the no-flag terms have strict markers. These facts apply for each incident word separately, including repeated uses of the same no-flag vertex. They leave no freedom to adjust the measurements by selecting different incident words, changing the maximum trees or reordering the shared sums. This is an assertion about this graph. A redesign can use (1) directly.

[The response calculation](advantage.md) determines all calibrations, proves the optimized advantage bound and compares with genuinely local auxiliary words.
