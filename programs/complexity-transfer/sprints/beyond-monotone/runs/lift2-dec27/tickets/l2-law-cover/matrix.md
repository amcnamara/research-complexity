# One matrix with many possible positions of the gap

**SUPPORT · circuit · candidate hand lower bound.** Use [the mixed test and dimensions](cover.md) at each sufficiently large $`P=16v`$. Set

```math
 m=P/4,\quad k=P/2,\quad r=k+g,\quad N=2k+g.
```

There is one admissible matrix with $N$ distinguished variable positions, called auxiliary positions below. It has two properties.

1. **Selectable gap.** For every $g$-subset $S$ of the auxiliary positions there is a positive law such that every test monotone on $S$ has advantage at most $`2^{-m/16}`$ if it uses at most $`c m^2/\lg m`$ gates. Here and below $c$ is an absolute positive constant. Signs on every other position are allowed. Each of these laws actually admits an exact fully monotone test of size $`O(m^2/\lg m)`$.
2. **One diffuse law.** On one further law on the same matrix, the same size bound yields advantage at most $`O(2^g g/\sqrt j)+2^{-\Omega(P)}`$ for a test monotone on any $j$ auxiliary positions with $`j\ge g`$. For tests that use only $`h\le k/4096`$ auxiliary inputs, even with all signs, the bound improves to $`O(g\sqrt h/P)+2^{-\Omega(P)}`$. The proof of this second assertion is in [the incidence estimates](incidence.md). The same exact upper bound applies.

Here monotone on a set means that raising positions there with everything else fixed cannot decrease the output. The bounds thus include the syntactic sign restriction of the question. The matrix is existential at each order. All test choices may know it.

## A hard family of signs with cheaply described inputs

For a binary $`m\times m`$ matrix $C$ put $`\chi_C(a,b)=(-1)^{a^{\mathsf T} C b}`$ on independent uniform binary $m$-vectors. There exists a fixed $C$ such that for **every** pair of binary circuits $`D_0,D_1`$ of at most $`G=\lfloor c m^2/\lg m\rfloor`$ gates each on these data, even with signed inputs free,

```math
 \left|\mathbb E_{a,b}\chi_C(a,b)(D_0(a,b)-D_1(a,b))\right|\le 2^{-m/16} . \qquad (1)
```

To prove it, greedily select matrices with pairwise rank of their difference at least $`m/4`$. At most $`2^{m^2/2}`$ matrices are removed per selection since every difference of smaller rank factors through $`m/4`$ binary coordinates. Thus at least $`2^{m^2/2}`$ are selected. Distinct signs have inner product at most $`2^{-m/4}`$ by first averaging over $a$, which leaves the probability that the difference annihilates $b$.

For fixed $`D_0-D_1`$ of squared norm at most one, let $u$ selected signs have absolute inner product greater than $`2^{-m/16}`$ with this function. Orient them to make the correlations positive and sum them. For $`u\gt0`$, Cauchy–Schwarz gives

```math
 u^2 2^{-m/8}\lt u+u^2 2^{-m/4},\qquad u\le 2^{1+m/8}
```

eventually. A pair of circuits has at most $`2^{O((G+1)\lg(m+G))}`$ descriptions in total, by ordering gates topologically and listing the type and at most two predecessors, then the output. This count allows arbitrary binary truth tables, constants and projections. For sufficiently small $c$ the union of the excluded lists is smaller than the selected family. This gives (1). Descriptions of the large matrix, the law and the chosen cover give no extra advice to the restricted circuits beyond the choices already counted.

## The endpoint construction

Use the [bilinear pair construction](https://github.com/amcnamara/research-complexity/blob/d8dc940097b3e7bdbfbdadd06d58b072a33b7612/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-odd-test/passes.md#two-restrictions-at-the-same-weight) with a different auxiliary part. Before [orthogonal augmentation](https://github.com/amcnamara/research-complexity/blob/d8dc940097b3e7bdbfbdadd06d58b072a33b7612/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-odd-test/exposure.md#an-admissible-law-with-scattered-relevant-positions), take independent axes $`u_i,v_i`$ for $`1\le i\le m`$, one axis $`\theta`$, and a disjoint binary auxiliary space of dimension $r$. The target is $`t=\sum_i u_i`$. The designated columns are $`t+\theta`$ and a list $F'$ of $g$ independent auxiliary vectors. Use $N$ auxiliary variables and the following $`2m`$ data pairs,

```math
 (u_i,u_i+\textstyle\sum_j C_{ij}v_j),\qquad (v_j,v_j+\theta).
```

In the auxiliary space call a $k$-set $W$ good if its columns together with $F'$ are a basis, and call an $r$-set $Y$ good if it is a basis. The incidence proof produces auxiliary columns and $F'$ such that for **each** $g$-set $S$ there is a good $W$ disjoint from $S$ with $`Y=W\cup S`$ good. This includes full rank in the auxiliary space.

The pre-augmentation rank is $`2m+1+r=P+d`$, with $`4m+N=2P+g`$ variables and independent designations including $t$. Select one member of each pair by $`a_i,b_j`$. The selected data are independent by triangular pivots. Combining all first-kind choices and the second-kind choices indexed by $`C^{\mathsf T}a`$ gives $`t+z\theta`$ with $`z=a^{\mathsf T}Cb`$. The independent data span misses $`\theta`$.

* For $`z=0`$ the data and a good $W$ give $P$ independent variables forming a complement to the designated space and spanning $t$.
* For $`z=1`$ the data and a good $Y$ give $`P+g`$ independent variables spanning a hyperplane through the designated space and missing $t$.

For clarity, [the parent augmentation](https://github.com/amcnamara/research-complexity/blob/fbb8ebc3faa931178eea409e656ea0255df6c483/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-basis-gap/duality.md#extending-arbitrary-lists-by-fixed-positions) doubles the original list in the top rows and adds one zero-top column. It appends bottom rows from the orthogonal quotient and $`2(P+d)+1`$ private identity columns. Fix the copies and zero-top column low and the private pivots high. Their contraction restores the data and auxiliary columns. The new positive weight is exactly $`H=3P+2d+1`$, and the negative weight is $`H+g`$. Denote the resulting variable word by $`E(a,b,U)`$ for auxiliary subset $U$. Only the pair choices and the bits of $U$ vary. No entry of $C$ need be read as a separate data input.

Take any distributions on good $W$ and good $Y$ independent of the uniform data. Form a positive word by taking $`E(a,b,W)`$ at $`z=0`$ and $`\overline{E(a,b,Y)}`$ at $`z=1`$. Both are legal by the paired endpoint calculation. The orientation probabilities here are **those of the bilinear bit itself**.

## A common estimate for signed tests

For each auxiliary word $U$ put

```math
 h_{a,b}(U)=T(E(a,b,U))-T(\overline{E(a,b,U)}).
```

This belongs to $`[-1,1]`$ and is monotone on the auxiliary positions on which $T$ is monotone, since the second input changes in the reverse direction. For fixed $U$ the two terms are the circuits in (1) after substituting constants and signed data literals. There is no dependence on the number of fixed positions in their resulting description length. Expanding the two orientation indicators $`(1\pm\chi_C)/2`$ gives

```math
 \left|\Delta_\mu(T)-
 \tfrac12\mathbb E_{a,b}\left[\mathbb E_W h_{a,b}(W)-\mathbb E_Y h_{a,b}(Y)\right]\right|
 \le 2^{-m/16}. \qquad (2)
```

In particular for a prescribed $S$ take the two fixed endpoints $`W,Y=W\cup S`$ from above. If $T$ is monotone on $S$, the main term in (2) is nonpositive. This proves the first lower bound with no separate charge for signed access elsewhere. On this law every slot in $S$ is always absent in the positive, so the law-dependent two-literal construction actually gets advantage one.

## Exact gates on these same laws

The designated data pairs supply both signs of the logical bits as distinct **positive** inputs. Use them in the usual order for the first orientation and swapped for the complemented orientation. In each copy compute both signs of all $`m`$ linear forms $`C^{\mathsf T}a`$. Split $a$ into groups of size at most $`w=\lfloor\lg m\rfloor`$. In each group compute and share every subset parity by removing one selected member, at most six binary gates per two-rail XOR. This costs $`O(\lceil m/w\rceil 2^w)`$. Each linear form now takes one such result per group and $`O(\lceil m/w\rceil)`$ more gates. Form both signs of its product with $`b_j`$ by one AND and one OR, and sum the products modulo two on both rails. The two copies together cost $`O(m^2/\lg m)`$ gates.

Gate the even result of the first copy by one augmentation pivot position and the odd result of the second by the added zero-top position. OR the two gated results. These three gates select the right answer on every supported endpoint and its complement. All original auxiliary positions may be ignored. Thus the circuit is exact on the stated support closures. The example establishes the price of particular tests and leaves the other laws of this matrix unconstrained.
