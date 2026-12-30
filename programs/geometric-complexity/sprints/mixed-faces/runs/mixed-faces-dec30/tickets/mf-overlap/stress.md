# How overlap affects continuous restrictions

Use the same [intact-row experiment and notation](incidence.md). Parts 1 and 2 are lower bounds on genuine computations. Parts 3–5 construct **first layers only**. They bound the power of the single restriction test from [the earlier (9)](../mf-two-layers/fanout.md) and [the earlier (10)](../mf-two-layers/groups.md). They give no product upper bound.

## 1. Only small groups touch the selected rows

Suppose $P$ rows meet only groups of size at most $u$. Choose $k$ of those rows uniformly without replacement and let each traverse all unit segments. A group is hit with probability at most $`ku/P`$ by summing over its rows. Thus some choice has at most $`kuN_1/P`$ potentially varying first gates. By (2),

```math
 N_2+(k^2u/P)N_1\ \ge\ k(n^2-1). \qquad (8)
```

With $`P\ge\delta n`$ and $`u\lt2\sqrt n`$ this implies $`\Omega_\delta(n^{9/4})`$ even at unbounded incidence. Use $`k=\lfloor\sqrt{P/u}\rfloor`$ for sufficiently large $n$.

If the $P$ rows also meet at most $`\Delta\ge1`$ groups each, keep the half with incident weight at most $`2u/P`$ using the weights of [§3](incidence.md). Indeed the sum over the $P$ rows is at most $u$. Set

```math
 q=\max\{2u/P,(4/P)^{1/(\Delta+1)}\}
```

and suppose $`q\le1`$. Sample **all** groups independently with probability $q$. Conditional on one of these rows having all its groups sampled, the expected sampled weight is at most $`2q`$. As in [§5](incidence.md), some sample of weight at most $`4q`$ contains all incident groups of at least $`Pq^\Delta/4\ge1/q`$ rows. In (2) take all axes on just these rows. It gives $`4q(N_1+N_2)\ge n^2-1`$. For the same small groups and $`P\ge\delta n`$ this yields

```math
 N_1+N_2=\Omega_\delta\left(n^{2+\max\{1/4,1/(\Delta+1)\}}\right). \qquad (9)
```

This gives powers $`5/2,7/3,9/4`$ for incidence one, two and at least three respectively. The first two and the unbounded-incidence bound are sharp for this test in the sense below.

## 2. Large groups with many compatible maximizers

Suppose each observation for axis $a$ has at least $R$ rows attaining its largest value on the union of **all** unit segments. For each row and axis require one common point on $`[0,e_a]`$ attaining the peak for every observation that designates that row for that axis. Assume all groups are of this kind. This holds for the actual ambiguity maxima in [the earlier §4](../mf-two-layers/groups.md) if every group has at least $R$ rows. It allows empty intersection of the groups. There is no bound on incidence.

Assume $`R\ge16\log n`$ with natural logarithm. We may take $`N_1\le n^3`$ since otherwise the following lower bound holds immediately. Restrict to $`a_0=\lfloor R/(16\log n)\rfloor`$ axes. Independently keep each row free with probability one half, and otherwise fix it at its designated point for a uniform one of those axes. The chance an observation on the chosen axes has no such fixed maximizer is at most

```math
 (1-1/(2a_0))^R\le n^{-8}.
```

There are at most $`cnN_1\le n^5`$ observations. With probability at least one third at least $`n/4`$ rows stay free by Markov's inequality for the number fixed. So some restriction has that many free rows and freezes every maximum, including those outside the axes by the original constancy condition. Hence

```math
 N_2\ \ge\ (n/4)(na_0-1),\qquad N_{\rm total}=\Omega(n^2 R/\log n). \qquad (10)
```

The first inequality concerns the case $`N_1\le n^3`$. This recovers the five-halves obstruction for $`R=\Omega(\sqrt n\log n)`$ without disjointness. Having many participants by itself is insufficient for this argument.

## 3. A test for every choice of fixed backgrounds

For a negative test we allow even **different** subsets of unit segments on different varying rows. Let $M$ be the total number of selected row and axis pairs. Hold every other row fixed at an arbitrary point of its full box. Before any freezing the sum of the requested table dimensions over rows is at most $`nM`$. If $`n^2`$ first gaps with independent ambient table forms tie somewhere on this product at **each** table center, the common table slice from (9) of [the earlier test](../mf-two-layers/fanout.md) has dimension zero. Different ties can occur at different flag points, as the test selects their union. Its consequence then allows any second count. For small $M$ even granting all $`nM`$ dimensions gives the bound used below.

Here are first gaps forcing this behavior. Take $`D_0=n^2`$ and give every first gap a distinct $`0\lt t_i\lt1/(4D_0)`$. In any fixed ordering of entries let

```math
 v_i=(1,t_i,\ldots,t_i^{D_0-1})/16 .
```

Every $`D_0`$ are independent by Vandermonde. On the full entrywise unit box $`|v_i(Z)|\lt1/8`$. In particular they span all tangent directions upon restriction to any orthant. There is no staging of different families at different centers.

For a sum $u$ of flag coordinates in $`[0,n^2]`$, take $`P_0`$ a power of two in $`[n^2,2n^2)`$ and iterate $`T(x)=2x-4[x-1/2]_+`$ on $`u/P_0`$ for $`1+\log_2 P_0`$ steps. Call the result $`F(u)`$. On the unit interval $T$ is the tent map. Each iterate doubles the number of equal full monotone branches by splitting each branch into two. Thus $F$ is the triangular wave with zeros at the integers and ones at the half-integers. Every closed interval of length one in its domain has full range. This takes $`O(\log n)`$ pure gates per sum. With a perturbation $`0\le w\le1/16`$ independent of the varied coordinate, the first gap

```math
 F(u)-1/2+w+v_i(Z) \qquad (11)
```

has both signs on every such interval, and hence a tie. This remains true with all other flags fixed arbitrarily. The gates are counted once each even if very many row paths force ties.

## 4. Sparse examples

Let $`n=h^2`$ and label the rows by the $h$ by $h$ grid. In each group $G$ use (11) with the sum of **all** coordinates of the rows in $G$, taking $`w=0`$. The groups are small with no observation restriction. If any axis at a row of $G$ is selected, every first gap in $G$ has a tie as required in §3.

* **Incidence two.** Take the $`2h`$ horizontal and vertical lines. A set of $k$ varying rows hits at least $`2\sqrt{k}`$ groups since the product of the two projection sizes is at least $k$. Use $`\lceil n^{11/6}\rceil`$ gaps per group. For $`k\ge n^{1/3}`$ at least $`n^2`$ gaps tie. For smaller $k$ we have $`nM\le n^2 k\lt n^{7/3}`$. Total cost through the first layer is $`O(n^{7/3})`$.
* **Growing incidence.** For prime $h$ take all affine lines over the field of size $h$. A row is on $`h+1`$ lines and two distinct rows share exactly one, by the slope formula including the vertical case. For $`k\le h`$ varying rows the number of groups hit is at least $`k(h+1)-\binom{k}{2}\ge kh/2`$. For larger sets keep any $h$ points. Use $`\lceil 2n^{5/4}\rceil`$ first gaps on each of the $`h(h+1)`$ lines. Whenever $`k\ge n^{1/4}`$ the rank test again leaves zero dimensions. For smaller $k$ the total $`nM`$ is below $`n^{9/4}`$. Total cost through the first layer is $`O(n^{9/4})`$.

Thus second counts at the indicated orders pass every one of these rank inequalities. The assignments group many distinct first gates with exactly the same row dependence, as allowed in the incidence bounds. Counting each as a singleton group increases the recorded incidence and leaves the same small-group experiment.

## 5. Distinct large groups at quadratic cost

For all sufficiently large even $n$ split the rows into two banks of size $`n/2`$. For each bank choose $`L=\lceil16n\log n\rceil`$ maps from axes $`2,\ldots,n`$ to its rows. Require that every map uses at least $`n/8`$ different rows and that for any list of $`2n`$ distinct pairs of a bank row and an axis other than one, at least half the maps hit the list. A map hits if it selects the listed row for at least one listed axis.

For existence choose every image value independently uniformly in its bank. A given map uses fewer than $`n/8`$ rows with probability at most $`2^{n/2}(1/4)^{n-1}`$ by taking a union over possible image sets. For a fixed list with $`r_a`$ entries on axis $a$ the miss probability is

```math
 \prod_{a=2}^n (1-2r_a/n)\le\exp(-4) .
```

The probability that at least half the maps miss is at most $`2^L\exp(-2L)`$. There are at most $`n^{4n}`$ lists per bank. Summing the two failure estimates over both banks, maps and lists as appropriate gives a quantity tending to zero.

Use $`\lceil2n^2/L\rceil`$ gaps per map. For each gap take as its group the image of its map $f$ together with **three** extra rows from the other bank. Use distinct unordered triples within each family, possible since each bank supplies order $`n^3`$ triples for only order $`n^2`$ gates. All groups are distinct, including between families since their larger portions are in different banks. In each gap (11) use

```math
 u=\sum_{a=2}^n B_{f(a),a},\qquad
 w=\frac1{16}\max_{j\text{ in its extra triple}} B_{j1} .
```

This is exactly one permitted observation per column. Off column one, the maximum takes the specified row's coordinate against zeros and needs no binary maximum. Every group member matters. The sum and tent are shared over the copies of a map. The extra triple uses two maxima per gap. Physical cost through layer one is $`O(n^2+L\log n)=O(n^2)`$. There are many intersecting groups within a bank and no common row that can provide every column maximum across the two banks.

For $`M\ge5n`$ there are at least $`4n`$ selected pairs outside axis one and hence at least $`2n`$ in one bank. The maps hitting these pairs give at least $`n^2`$ different tying gaps by (11). For $`M\lt5n`$ we have $`nM\lt5n^2`$. Thus even second count $`5n^2`$ satisfies these individual restriction inequalities on this first layer. This demonstrates the loss from arbitrary overlap with **one group per gap and one observation per column**. It leaves open stronger joint arguments, restrictions allowing correlated flag motion, and whether a suitable second layer can actually supply the product.

## 6. Reproduction

Run `python3 -B stress.py`. [The finite check](stress.py) verifies 7,706 exact tent extrema on translated unit intervals and both sparse estimates on 68,405 nonempty subsets of size at most five on the order-five grid. The large example at $`n=256`$ uses 22,714 maps per bank, six copies per map and 272,568 distinct groups of minimum size 101. Among 206 tested lists, including pairs selected by low individual frequency and full strips, at most 877 maps missed a list within its bank. This sampling checks the mechanism. Universal coverage at sufficiently large order is the hand union bound in §5.
