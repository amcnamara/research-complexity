# Counting the many possible pivot lists

**Improvement to the permutation bounds in [Sections 3–4](sections.md#3-repeated-matrices-and-the-price-of-repair)** at `e9ba44f97ea2cb2385c1fb8bb493d55a9ed8f394`. The new estimate raises the leading constant for a fixed linear section from $`1/2`$ to $1$. It also detects a superlinear rank when fixed lifts work at every matched context. The binary matrix and alternating-order bounds there are unchanged.

Fix one signed scalar graph for correlation support with $G$ physical maxima, $m$ selectors, $m$ left labels and $`q=\Theta(m)`$ right labels. Use repeated permutation tests and $a=2G$ positions. Work after the recession limit for globally bounded absolute error. For any fixed choice of lifts for every matched address, at any realizing patch let

* $c$ be the rank of the rectangle differences of the active tables,
* $d$ be the rank of matched evaluations on the **subspace of their span with zero rectangle differences**, at most the full matched rank used earlier.

At $`G=O(m^2\log m)`$, for a uniform permutation, with high probability **every** realizing patch satisfies

```math
d+c\,\frac{\log\log m}{\log m}\ \ge\ (1-o(1))m .                        \qquad (1)
```

For any fixed linear section, $c=0$ and the actual backward correction from that section has rank at least $`(1-o(1))m`$ for every choice of actual incident continuations. When the lifts themselves work in all matched contexts, $d=0$ and $`c\ge(1-o(1))m\log m/\log\log m`$. If instead on a constant fraction of permutations some patch has $`d\le\alpha m`$ and $`c\le\beta m`$ for constants $`0\le\alpha\lt1`$, $`\beta\ge0`$, then

```math
G\ge m^{2+(1-\alpha)/(1+\alpha+\beta)-o(1)} .                         \qquad (2)
```

This lower bound is conditional. The internal changes in (1) need not use new gates on different slices.

## The space of tables

Use the [fixed-address construction](sections.md#4-arbitrary-fixed-lifts-per-matched-address). Its only input here is one list of $a$ real tables $`f_r(i,k,j)`$ on selector, left and right labels. The active positions $I$ at permutation $`\pi`$ span all tables

```math
X_{\pi(i),j}-X_{kj},\qquad X\in\mathbb R^{m\times q},\quad X_{1j}=0 .      \qquad (3)
```

Indeed the fixed lifts map to the true raw differences, so pairing with residual variations gives precisely these values. This uses the numerical factorization on the same positions for every address. The labels of $I$ can vary freely with the patch.

Write $`\Delta f`$ for the array with entries $`f(i,k,j)-f(i,1,j)-f(1,k,j)+f(1,1,j)`$ and $`R_\pi f`$ for the $`m\times q`$ array of $`f(i,\pi(i),j)`$. The joint error map $`E=(\Delta,R_\pi)`$ has kernel exactly (3). To see this, when $`\Delta f=0`$ put

```math
X_{kj}=f(1,1,j)-f(1,k,j),\qquad Y_{ij}=f(i,1,j).
```

Then $`f(i,k,j)=Y_{ij}-X_{kj}`$, and vanishing on the matching says $`Y_{ij}=X_{\pi(i),j}`$. The kernel has dimension $`(m-1)q`$. On the active span $E$ has rank $c+d$ by projection to its first component. By [the backward vanishing identity](sections.md#1-fixed-coefficients-and-varying-executions), the rank of the matched lift change dominates the full matched rank. A linear section gives only potentials because the raw address differences are sums of a selector-dependent and a left-dependent term for each $j$.

## A finite bound

Take integer caps $`c_0,d_0\ge0`$, put $`u=c_0+d_0`$ and choose a positive integer $L$. Define $`s=\max(0,m-1-\lceil Lu/q\rceil)`$. The number of permutations admitting **some** eligible list $I$ satisfying (3) and $`c\le c_0,d\le d_0`$ is at most

```math
(m-s)!\,\frac{a^s}{q^s s!}\left(\sum_{e=0}^u\frac{(a/L)^e}{e!}\right)\left(\sum_{h=0}^{\min(d_0,m)}\binom mh(m)_h\right).              \qquad (4)
```

Here $`(m)_h=m!/(m-h)!`$. Choose one eligible list per permutation. The proof counts many distinct descriptions for each target while bounding how many targets one description can serve.

**First list of labels.** For $`T\subseteq I`$ write $`r(T)`$ for the rank of the error vectors $`Ef_v`$ on $`v\in T`$. Minimize

```math
|I\setminus T|+Lr(T).
```

Set $`e=r(T)`$ at a minimizer. Comparing with $I$ bounds deletions by $`L(u-e)`$. Comparing with each $`U\subseteq T`$ gives

```math
|T\setminus U|\ge L(e-r(U)).                                          \qquad (5)
```

After choosing $k$ independent errors, take $U$ to include exactly the labels in $T$ whose error is in their span. Thus at least $`L(e-k)`$ new labels could extend the choice. There are at least $`L^e e!`$ ordered pivot lists of length $e$. This multiplicity pays most of the cost of describing pivots. A single rare error direction could foil that count on the untrimmed list.

**Matched rows.** In the span on $T$, consider the image under $`R_\pi`$ of the part with $`\Delta=0`$. This image has dimension at most $`d_0`$. Fix a set of $`h\le d_0`$ selector rows whose restriction is injective there, by taking rows containing independent coordinate readings. Send those indices and their images under $`\pi`$, once per permutation. This supplies the restricted error map consisting of $`\Delta`$ and just those matched rows. Its kernel on the retained span equals that of $E$ there. In particular **every** ordered pivot list counted above still works for the restricted map.

Given the first list and the matched rows, subtract from each dictionary table the unique linear combination of the pivot tables that zeros the restricted error, when possible. This rule is determined without $I,T$ or the rest of $`\pi`$. On $T$ it always works and produces tables of form (3). Every retained linear combination already in (3) is fixed. Deleting $`|I\setminus T|`$ rows lowered the dimension of the intersection with (3) by at most that many. Hence the corrected payloads $X$ span a space of dimension at least $`qs`$.

**Second list of labels.** Once $k$ independent payload columns have been recorded, the subspace of matrices supported on their span has dimension $qk$. At least $`q(s-k)`$ retained labels can therefore supply a new independent column. Use the first such column in the chosen corrected table, saving its corresponding column of $Y$ too. As in the [earlier decoder](sections.md#decoding-despite-extraneous-rows), these choices yield at least $`q^s s!`$ ordered lists of length $s$. Both columns at each step can be read from the label and the previous data alone.

The recorded input columns form a matrix of rank $s$ with a zero first row. Its $m$ rows have at least $s+1$ distinct values since $s$ of them must be linearly independent. The recorded outputs give exactly the permutation of these rows. If the distinct values have multiplicities $`n_1,\ldots,n_k`$, at most $`\prod_l n_l!\le(m-k+1)!\le(m-s)!`$ permutations work. The first inequality follows by moving units from smaller multiplicities above one to a largest one.

For fixed $e,h$, the two ordered lists admit at most $`a^{e+s}`$ possibilities. The row header has at most $`\binom mh(m)_h`$ possibilities. Each description applies to at most $`(m-s)!`$ targets, and each target has at least $`L^e e! q^s s!`$ descriptions in its class. Dividing and summing proves (4). The lists are a counting device. The two stages need no disjointness of physical labels.

## Asymptotics

Use natural logarithms and $`L=\lfloor q/\log m\rfloor`$ for large $m$. At $`a=O(m^2\log m)`$ consider all exact integer pairs $c,d$ with $`d\le m`$ and $`c\le m\log m/\log\log m`$. Apply (4) with these as caps. Then $`m-s=O(m/\log\log m)=o(m)`$. The first factorial costs $`o(m\log m)`$ in log and $`a^s/(q^s s!)`$ costs at most $`O(m\log\log m)`$. The row sum costs at most $`d\log m+O(m)`$.

To see the leading coefficient of the other sum, use $`a/L\le C m\log^2 m`$. For $`1\le e\le u`$ put $`x=e/(m\log m)`$. Then

```math
\log\frac{(a/L)^e}{e!}\le e\log\log m+e\log(C\mathrm e/x).
```

The second term is uniformly $`o(m\log m)`$ because $`x\le1/\log\log m+1/\log m`$ and $`x\log(1/x)\to0`$. Since $`d\le m`$, the log of that sum is at most $`c\log\log m+o(m\log m)`$. Compare with $`\log(m!)=m\log m-O(m)`$ and sum over the polynomially many pairs. For each fixed $`\eta\gt0`$, the fraction violating (1) with $`1-\eta`$ on the right is $`\exp(-\Omega_\eta(m\log m))`$. One can take $`\eta`$ slowly to zero. This permits preselected lists of $`\exp(o(m\log m))`$ rules at fixed $`\eta`$ and the same simultaneous restrictions of a typical master permutation as in [the overlapping-slice proof](paths.md#the-same-gates-disagree-on-overlapping-slices). On each restricted square use only the corresponding addresses and restrict the weight variations, so (3) still holds.

For (2), if $`a\le m^{2+\delta}`$ with constant $`\delta\ge0`$ then $`m-s=O(m/\log m)`$ under the stated caps. The two factors for the ordered lists cost respectively at most $`\delta m\log m+o(m\log m)`$ and $`\delta(\alpha+\beta)m\log m+o(m\log m)`$ in log. For the latter use $`a/L=O(m^{1+\delta}\log m)`$, $`e=O(m)`$ and $`e\log(m/e)=O(m)`$ for $`e\gt0`$. The row header costs at most $`\alpha m\log m+O(m)`$. Constant positive coverage requires $`\delta(1+\alpha+\beta)+\alpha\ge1`$ in the limit. This proves (2), including the cubic exponent at zero error. The earlier exact zero-header argument also gives the constant-factor cubic bound in that case.

## Comparison and replay

The density condition (5) is the classical condition in [Edmonds, Theorem 2, 1965](https://nvlpubs.nist.gov/nistpubs/jres/69B/jresv69Bn1-2p73_A1b.pdf#page=2) for packing spanning sets, applied to the retained vector matroid. Here comparison of the minimizing costs proves (5) directly. We need only the count of ordered extensions, followed by decoding a partial permutation with the remaining payload dimension. No priority assertion for the combination.

[Trim.lean](Trim.lean) proves existence of a minimizer satisfying the deletion bound and (5), then the numerical column bound given the dimension inequalities. The first uses `propext`, `Classical.choice` and `Quot.sound`. The second uses `propext` and `Quot.sound`. [Sections.lean](Sections.lean) gives the earlier factorial accumulation from per-step bounds. The rank, restriction, decoding and asymptotic applications are hand proofs.

[trim.py](trim.py) runs 72 exact tests, three synthetic lists for each permutation of four labels with two right columns. It checks minimizing subsets, every ordered pivot basis on the short header, and all second-stage choices for one such basis. The three cases delete zero, one and two rows and admit 216, 32 and 24 pivot orders respectively. The two-row deletion loses one payload dimension. Both partial decodings allow as many as two completions. The lists test the linear premises only.
