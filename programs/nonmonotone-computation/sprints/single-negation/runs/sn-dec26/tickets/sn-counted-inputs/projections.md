# Encoding the seed on the tested coordinates

Let $`f(x)=H(x,\neg G(x))`$ be one increasing output on the full $n$-cube, with positive $H,G$, jointly $B$ binary gates and one NOT. Write $`A(x)=H(x,0)`$ and $`D(x)=H(x,1)`$. A data pivot has $`A=0,D=1`$. At such a pivot $`f(x)=\neg G(x)`$, so the low guard value asks for prediction one.

The [earlier lift](https://github.com/amcnamara/research-complexity/blob/49b3e588e7c0e8241f9cc8b35f9ed10fbb80b09e/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-all-pairs/markers.md#quantifiers) used separate raw bits for data and markers. Its predictor paid a difference between two lengths in the success threshold. Here the positions used to encode the data and the markers are also tested against **every partner**. One source works for all pairs and both signs. The price is that some formerly deterministic comparisons become probabilistic. We will bound the failure probability even with an arbitrary realization of one side held fixed.

## Source

Let $R$ be the set of all $N$ raw coordinates, with $`N\ge4`$. Choose an integer label length $`2\le\ell\le N-2`$. A request consists of a sign, a pair $`e\subset R`$ and a label $`X\subset R\setminus e`$ of size $`\ell`$.

Use sets $`F_r\subseteq R`$ such that for each $`(e,X)`$ some $`F_r`$ contains $e$ and misses $X$. This is the [cover-free condition of Bshouty and Gabizon, Definition 1](https://arxiv.org/pdf/1507.07368#page=2). As in [the earlier encoding](https://github.com/amcnamara/research-complexity/blob/49b3e588e7c0e8241f9cc8b35f9ed10fbb80b09e/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-all-pairs/markers.md#a-short-encoding-of-the-tests) we may use

```math
t=\lceil 8\ell^2(\ell+2)\ln N\rceil
\qquad (1)
```

sets. Include each position independently with probability $`1/\ell`$ in each set, independently over sets. Each requirement has chance at least $`1/(4\ell^2)`$ per set since $`(1-1/\ell)^\ell\ge1/4`$. The chance of any omission is at most $`N^{\ell+2}\exp(-t/(4\ell^2))\lt1`$. Fix good sets as wiring. Smaller forbidden sets are covered by enlargement to size $`\ell`$.

Take an integer $`h\gt\ell`$ with

```math
(n+2t)h^2\le N.
\qquad (2)
```

Allocate one disjoint square of $`h\times h`$ raw positions to each of $n$ data bits and $`2t`$ marker bits. For a raw word $v$ decode each square by OR of its row ANDs. Denote the outputs by $`x(v),p(v),q(v)`$. This is the usual read-once tribes formula with square dimensions. Its role here is to allow a sparse certificate for either value in the presence of a prescribed label. No coordinate is removed from $R$ by this allocation.

Let $`E_e=\{r:e\subseteq F_r\}`$ and $`I_X=\{r:F_r\cap X\ne\varnothing\}`$. With $`e=\{i,j\}`$ ranging over **all** pairs, define

```math
K(v)=\bigvee_e\left(v_i\land v_j\land\bigwedge_{r\in E_e}p_r(v)\right),\qquad
L(v)=\bigwedge_e\left(v_i\lor v_j\lor\bigvee_{r\in E_e}q_r(v)\right).
\qquad (3)
```

In the following display use $`x=x(v)`$ and $K,L$ evaluated at $v$. As in [the single-guard identity](https://github.com/amcnamara/research-complexity/blob/49b3e588e7c0e8241f9cc8b35f9ed10fbb80b09e/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-all-pairs/transfer.md#a-transfer-against-arbitrary-laws), take

```math
\begin{aligned}
G'(v)&=K\lor(G(x)\land L),\\[0pt]
H'(v,z)&=A(x)\lor K\lor(D(x)\land L\land z),\\[0pt]
H'(v,\neg G'(v))&=A(x)\lor K\lor(f(x)\land L).
\end{aligned}
\qquad (4)
```

Check the identity by splitting on $K,L$. Its right side is increasing on **all** raw words, including arbitrary changes inside squares. Each square costs $`h^2-1`$ binary gates once, and all decoders together cost at most $N$. Retain the original guard and copy the gates outside its cone at most twice for the two cofactors. Each of $K,L$ costs at most $`\binom N2(t+2)`$. Thus the source has just one NOT and at most

```math
B'\le 2B+N+2\binom N2(t+2)+6
\qquad (5)
```

binary gates. The sets in (1) determine connections. No test label is an input to this circuit.


## Random projections

Identify words with their sets of one bits. For each fixed request choose one projection from the seed inputs to the raw cube. The randomness is independent of the seed and of the vector law. The two signs use the following desired decoded values, with bars denoting complements in the marker index set.

| Request | Data | First markers | Second markers |
|---|---|---|---|
| Positive $`(e,X)`$ | $x$ | $`E_e`$ | $`\overline{I_X}`$ |
| Negative $`(d,C)`$ | $x$ | $`I_C`$ | $`\overline{E_d}`$ |

**Positive projection $`\lambda(e,X;x)`$.** Start with exactly $X$ present. In each square choose a uniform row among rows avoiding both positions of $e$. When the desired bit is one, fill that row with ones. This leaves $e$ absent. In a square with desired bit zero, the at most $`\ell`$ label ones cannot fill a row.

**Negative projection $`\mu(d,C;x)`$.** Start with exactly $C$ absent. In each row of each square choose a uniform cell outside $d$. When the desired bit is zero, set the chosen cells of that square to zero. This leaves $d$ present. In a square with desired bit one, the at most $`\ell`$ label zeros cannot meet every row.

In both projections make the choices independently and even for squares where the chosen cells will be unused. Each choice has at least $`h-2`$ options. Both projections decode exactly as displayed for every seed. For any fixed coins each coordinate is zero, one or a single uncomplemented data variable. For example, on a negative projection a selected data cell outside $C$ is the corresponding seed variable. There are no data-dependent choices of circuits.

## Pivots and pair changes

At $`\lambda`$ every present pair is disjoint from $e$, so some set in (1) contains it and misses $e$. Its first marker is zero. Thus $`K=0`$. Every absent pair misses $X$, so some set containing the pair misses $X$. Its second marker is one, giving $`L=1`$. Inserting both endpoints of $e$ forces $`K=1`$ since all the first markers in $`E_e`$ were one and cannot decrease.

At $`\mu`$ every present pair misses $C$ and therefore has a zero first marker. Every absent pair misses $d$ and has a one second marker. Again $`K=0,L=1`$. Deleting both endpoints of $d$ forces $`L=0`$ since the second markers in $`E_d`$ were zero and cannot increase. Also $K$ stays zero.

For every seed pivot either projection therefore gives a pivot of (4) with guard value $`G(x)`$. The two forced changes just proved set the guard to one and zero respectively **even if the tested pair changes the decoded seed itself**. This is why it is possible to include the data squares among the tested positions.

## Order with one arbitrary side fixed

Fix any seed $x$ and three distinct raw positions $i,j,k$. Use $`e=\{i,j\}`$ for the positive request and $`d=\{i,k\}`$ for the negative one. Suppose $`k\in X`$ and $`j\in C`$. Then $`E_e\subseteq I_C`$ and $`E_d\subseteq I_X`$. Thus the desired decoded words are ordered from positive to negative, in the data and both marker groups. This statement needs no disjointness between $X$ and $C$.

**Claim.** Fix any realization on either side satisfying its label inclusion. Sample the opposite label uniformly subject to its inclusion, and then its projection as above. In either direction

```math
\Pr[\lambda\not\subseteq\mu]\le
\rho=\frac{(\ell-1)(\ell+N/h)}{N-3}+\frac{\ell}{h-2}.
\qquad (6)
```

Indeed $`|\lambda|`$ and $`|R\setminus\mu|`$ are at most $`\ell+(n+2t)h\le\ell+N/h`$. Here the label costs $`\ell`$ positions, with at most $h$ extra positions per square on each side.

* Fix $`\mu`$ with $`j\in C`$. A fresh $X$ already contains $k$, present in $`\mu`$ since $`k\in d`$. Its remaining $`\ell-1`$ positions are uniform among $`N-3`$ candidates. A union bound for hitting a missing position gives the first term in (6). For any such $X$, each square receiving a full row has desired bit one on both sides. In those squares only positions of $C$ could be absent in $`\mu`$. Each one has chance at most $`1/(h-2)`$ of lying in the chosen row, giving the second term.
* Fix $`\lambda`$ with $`k\in X`$. A fresh $C$ already contains $j$, absent in $`\lambda`$ since $`j\in e`$. The first term bounds the probability of hitting any positive position of $`\lambda`$ with its remaining label. For every such $C$, each square receiving extra zeros has desired bit zero on both sides. Only positions of $X$ can be present there in $`\lambda`$. Each has chance at most $`1/(h-2)`$ of being chosen for a zero.

These bounds hold against an opposite realization chosen because its endpoint signal has a particular value. The side sampled afresh must still have its stated conditional distribution. The [counting argument](coverage.md) uses this distinction.
