# Selecting tests with fixed fillers

This is the linear implication used twice in [the review](review.md). It retains a constant fraction of the dimensions, enough for the two products. It uses the sparse checks and symmetric rank method in the linked sources. I changed the padding, distribution, and dimension budget, then checked the original selection separately below.

## A sufficient selection statement

Let $r$ be sufficiently large, $`k=3r`$, $`H=\lfloor r^2/8\rfloor`$, $`t=\lfloor r/2^{40}\rfloor`$. Suppose at most $`r^5`$ spaces of functions on the $r$-subsets of $`[k]`$ are prescribed. Each has dimension at most $H$ and consists of restrictions of real quadratics in the membership bits. Evaluate functions at distributions by expectation.

There are words $`V_Y\subseteq[k]`$ and test distributions $`w_B`$ for all $`Y,B\subseteq[t]`$, and a nonempty finite family of distributions $`\mathcal T`$, such that

* every word has loss zero at every member of $`\mathcal T`$,
* at $`w_B`$ its loss is $`g(\lvert B\cap Y\rvert)`$, with $`g(j)=1-j+\binom j2`$,
* every quadratic, even outside the spaces, has quadratic test values as a function of $B$,
* for every function in any one prescribed space, vanishing on $`\mathcal T`$ implies vanishing on all $`w_B`$.

The spaces are chosen **before** the words. The last implication holds for all their members, including ones chosen after the words.

Reserve $r$ labels permanently at zero. For a set $S$ of at most $r$ other labels write $`w(S)`$ for the uniform padding of $S$ to size $r$ from the reserved pool. For any quadratic $q$ the padded value is

```math
 q(w(S))=c-\sum_{i\in S} l_i+\sum_{\{i,j\}\subseteq S}B_{ij}.
```

Indeed a filler is present with probability $`(r-\lvert S\rvert)/r`$, and two with probability $`(r-\lvert S\rvert)(r-\lvert S\rvert-1)/(r(r-1))`$. Mixed terms multiply the first probability by one membership bit. The coefficients are fixed linear functions of $q$, uniquely read from sets of size at most two. Consequently the array of pair coefficients on any fixed $r$ of the remaining labels lies in a space of dimension at most $H$ per prescribed space. Reserve these $r$ positions for random copies. This projection is why we can dispense with random fillers at the cost of a smaller rank threshold.

## Tight masks and the symmetric array

I checked the sparse construction in [Paired stars, sparse checks](https://github.com/amcnamara/research-complexity/blob/19ff3ae9718fda1dc943a945b74c47ec05f5613e/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-paired-stars.md#a-fixed-family-of-columns-with-sparse-checks) with unrestricted word weights as in [Mixed faces](https://github.com/amcnamara/research-complexity/blob/a15027aa27475cf4b7aa00504922400ba2805579/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-mixed-faces.md#choosing-the-words).

Put $`m=16t`$. Throw eight independent uniform row indices per column of a $`t\times m`$ count matrix $A$. A dependence with $j$ nonzero coefficients forbids a row with one occurrence in its support. Thus it uses at most $`4j`$ rows. For $`1\le j\le m/8192`$ the probability of any such support is at most

```math
 \binom mj\binom t{4j}(4j/t)^{8j}
 \le \left[\mathrm e^5\,4^4\,16^4(j/m)^3\right]^j\le 16^{-j}.
```

The row totals $`D_i`$ satisfy $`\mathbb E\sum_i D_i^2=8m+8m(8m-1)/t\le1032m`$ by counting coincident throws. The sum of failure probabilities is below one even after charging $`1/2`$ by Markov for exceeding $`2064m`$. Fix a successful matrix.

There are at most $`\prod_i(1+D_i)\le129^t`$ binary input images. Some fiber $`Ax=f`$ therefore has more than $`(16\mathrm e)^t`$ words. This exceeds $`\sum_{j\lt t}\binom mj`$ by weighting the sum with powers of $`t/m`$ and using $`(1+t/m)^m\le\mathrm e^t`$. The fiber shatters $t$ positions. Indeed a binary family shatters at least as many sets as its size by induction on coordinates. The union of its last-bit slices gives shattered sets without that bit, and their intersection gives sets to which the bit can be appended. Keep one word per trace $Y$.

Use a pin $p$ equal to one, both literals for each bit and distinct row labels as follows. In row $i$, order the $`D_i`$ occurrences, including repetitions. At occurrence $o$ make one indicator per $`1\le j\le f_i`$ for being the $j$-th one. Each of two kinds of sets $T$ has exactly one active member.

* At one occurrence use all its indicators and the opposite of the underlying bit.
* For one ordinal use the corresponding indicators across that row.

These labels together with the literals and pin fit among the last $r$ slots since $`2m+1+\sum_i D_i^2\le33056t+1`$. Unused slots can stay zero. Each random position independently copies one with probability $`1/2`$, otherwise a uniform literal. Include in $`\mathcal T`$ the following masks evaluated with $`w(S)`$.

1. Each constant one alone and with any one other nonfiller.
2. Each original complementary pair, and each copied literal paired with the original opposite, alone and with any one further nonfiller.
3. Each $T$ alone, with the pin, and separately with each original literal.

The sizes are at most $`8m+2\le r`$. Every mask has one or two hits on every chosen word. For $`w_B`$ take $`w(S)`$ on the positive originals at the trace positions in $B$. This gives the first three assertions.

Now suppose $q$ vanishes on the tight masks. Complete $B$ symmetrically with $`B_{ii}=B_{0i}=l_i`$ and $`B_{00}=c`$, where index zero is auxiliary. Each constant one has row zero's entries, since its single equals $c$ and its pair with $i$ equals $`l_i`$. For any listed complementary pair its mask with the pin minus its own mask gives singles summing to $c$. Hence the pair coefficient is zero. Inserting each third label gives a row sum equal to row zero, including at the two members by the chosen diagonal. A copied literal thus repeats the original row, by subtracting the same opposite.

For each $T$ insertion of the pin gives $`\sum_{i\in T}l_i=c`$. For an original literal $a$ outside $T$, insertion gives $`\sum_{i\in T}B_{ia}=l_a`$. For $a$ inside, its opposite is outside, so subtract that equality from the singles sum. This handles repeated occurrences and also a row with no ones. Summing the occurrence equalities in one row counts each ordinal once after summing its indicators, giving

```math
 \sum_j A_{ij} B_{j^+,a}=f_i B_{0a}
 \quad (a=0\ \text{or an original positive literal}).
```

Here $`j^+`$ denotes the original positive literal of bit $j$. For $`a=0`$ use the singles sums directly. Thus every column of the core submatrix on zero and positive originals belongs to $`U=\{(x_0,x):Ax=fx_0\}`$. By symmetry it defines a bilinear form $S$ on $`E=U^*`$. Indeed the annihilator of $U$ is in both kernels, so the matrix descends to the dual of $U$. Write $`X_i\in E`$ for the form copied at random slot $i$, namely $`x_0`$, $`x_j`$ or $`x_0-x_j`$. On distinct random slots $`B_{ij}=S(X_i,X_j)`$, including repeated copies. If $`S=0`$ then every test value vanishes.

## The random equations

The following verifies the method of [Selection, Sections 3–4](https://github.com/amcnamara/research-complexity/blob/fbddb384f005e8feefaa83611ad14cb7a2d0e64c/programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-geometry/selection.md#3-one-random-vector-tests-many-symmetric-forms-at-once) for this law and for the pinned law below.

Each draw misses every proper affine hyperplane with probability at least $`\eta=2^{-16}`$. Write the equation as $`X(x_0,x)=b`$ with nonzero normal in $U$. If $`b\ne x_0`$, the one draw suffices. If $`b=x_0\ne0`$, at least one of each pair of literals misses since their sum is $`x_0`$. Otherwise $x$ is a nonzero kernel vector with more than $`m/8192`$ nonzero entries, and both literals there miss.

For a $d$-dimensional space $K$ of symmetric forms with $`d\gt0`$, fixed linear $`A':K\to W`$ and injective linear $`J:E^*\to W`$, consider

```math
 T_X(S)=A'(S)+J(S(X,\cdot)),\qquad q_*=\gamma\sqrt d,\qquad \gamma=2^{-10}.
```

I checked the rank step by bounding an expectation on the low-rank event. If $`\Pr(\mathrm{rank}\,T_X\ge q_*)\lt\eta/2`$, low outcomes affinely span $E$. Take a basis of differences from one low outcome $z$ to others. Evaluation on each basis vector has rank below $`2q_*`$ by subtraction and injectivity. Kill these evaluations successively. The last kernel is zero, so the number $p$ of strict drops satisfies $`p\ge d/(2q_*)`$. At each drop take a form in the preceding kernel with a nonzero evaluation there. Its evaluation at $`X-z`$ vanishes on all earlier basis vectors by symmetry. Its diagonal entry is nonzero with probability at least $`\eta`$. The number of nonzero diagonals is bounded by the rank of $`T_X-T_z`$ by triangularity. Its expectation is therefore at least $`\eta p`$ but at most $`2q_*+p\eta/2`$ by splitting low and high outcomes. This is impossible since $`8\gamma^2\lt\eta`$. Thus rank at least $`q_*`$ occurs with probability at least $`\eta/2`$ even with the offset.

For each projected space take independent equations annihilating it on the $r$ copy slots. Their count is at least $`\binom r2-H\ge r^2/4`$. Put $`L=\lfloor r/16\rfloor`$. Order pairs $`(i,j)`$, $`i\gt j`$, lexicographically and echelonize with distinct **last** pivots. At least $L$ rows $i$ have at least $L$ pivots each, since otherwise at most $`2rL`$ pivots exist. Select those indices and pivots before drawing. For a selected row its equations become

```math
 S(X_i,Y_j)+A'_j(S)=0,\qquad
 Y_j=X_j+\sum_{\ell\lt j}c_{j\ell}X_\ell ,
```

where the offsets involve only draws before $i$. Process the selected second indices in order. Until their $`Y_j`$ span $E$, each increases the span with conditional probability at least $`\eta`$ since the translation is already known. Write $`e=\dim E\le16t+1`$. Next process the first indices in order. Just before drawing $`X_i`$, the kernel of the preceding rows is fixed. If the $`Y_j`$ span, evaluation on them is injective on $`E^*`$. The rank step then drops the square root of the positive kernel dimension by at least $`\gamma/2`$ with conditional probability at least $`\eta/2`$. Its initial value is at most $e$.

For $L$ trials with conditional success probability at least $a$ the chance of fewer than $b$ successes is at most $`\exp(b-aL/2)`$, by successively taking conditional means of $`\exp(-I)`$ for the indicators $I$ and applying Markov. Count success after completion, and also at a failed span in the row process, charging that bad event separately. This avoids conditioning on future draws. The failure probability per space is at most

```math
 L\exp(e-\eta L/2)+\exp(2e/\gamma-\eta L/4).
```

Here $`2e/\gamma\le 2^{16}t\le r/2^{24}`$ and $`\eta L/4\ge r/2^{23}`$ eventually. The bound beats the polynomial list by a union bound. Hence one draw forces the entire form kernel to vanish for each space. This proves the selection statement.

## Audit of the stronger selection used in the pin

The [original restriction, equations (3)–(8)](https://github.com/amcnamara/research-complexity/blob/a15027aa27475cf4b7aa00504922400ba2805579/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-mixed-faces.md#one-restriction-with-the-order-of-choices-explicit) must handle codimension $h$ that could be lost by fixing a third of the positions. Here restore its $`L=\lfloor h/(4k)\rfloor\ge 2^{40}(t+\log_2(2M))`$ for $M$ spaces. I checked the following differences from the sufficient version.

* The sparse construction works also for small positive $t$ since the shattering inequality holds already for $`t=1`$. The special labels occupy at most $`k/16`$ since $`8L\le k`$. On all remaining slots draw zero, one, or a uniform literal with probabilities $`1/2,1/4,1/4`$. The same hyperplane bound follows from the zero draw for nonzero right side, the one draw for homogeneous equations with $`x_0\ne0`$, and column independence otherwise. Without conditioning these draws, the zero pool $F$ has mean size at least $`15k/32`$ and variance at most $`k/4`$. Failure of $`\lvert F\rvert\ge r+2`$ costs less than $`1/4`$ by Chebyshev.
* Include **every individual padding** in the tight masks. Fix any quadratic representative with singles $`\alpha_i`$ and pair coefficients $`\tau_{ij}`$ before padding. For fillers $i,j$, write $`d_a=\tau_{ia}-\tau_{ja}`$ for $`a\ne i,j`$. Interchanging $i,j$ with the pin present gives $`\alpha_i-\alpha_j+\sum_{a\in R}d_a=0`$ on the remaining $`r-1`$ positions $R$. Use the pin, $`r-3`$ common fillers and one variable label. This shows $`d_a`$ is a common value $d$ off the pin by comparison with a filler. There is room to avoid both exchanged and compared positions. Now use an original complementary pair with $`r-3`$ fillers as $R$. This gives $`\alpha_i-\alpha_j+(r-1)d=0`$, so the pin too has $`d_p=d`$.
* Thus $`\tau_{ia}=s_i+s_a`$ whenever $`i\in F`$ and $`a\ne i`$. For fillers define $`2s_i=\tau_{ij}+\tau_{i\ell}-\tau_{j\ell}`$ using two other fillers. Changing one helper at a time leaves this unchanged by the exchange identity. For a nonfiller set $`s_a=\tau_{ia}-s_i`$, independent of $i$. Subtracting these additive pairs and adding $`(r-1)s_i`$ to each single preserves the slice. The adjusted filler singles are identical, and the filler pairs against every position vanish. The preceding symmetric-array proof now gives $`\tau_{ij}=s_i+s_j+S(X_i,X_j)`$ on **all** distinct random positions, with $`X_i=0`$ on fillers. This derivation also removes the possible exceptional pin term.
* In the annihilator lose at most $`(33056t+2)k\le kL`$ equations by restricting support to random pairs and killing additive arrays. At least $`3kL`$ survive. The same echelon proof applies with at most $k$ positions. In the displayed tail bound use $`\ln L\le2^{-20}L`$, $`2e/\gamma\le2^{-24}L`$ and $`\ln(4M)\le2^{-39}L`$. Each summand is below $`1/(4M)`$. The union bound leaves room for the filler failure. For arbitrary quadratics the averaged padded values still have degree at most two by the same inclusion probabilities with denominators $`\lvert F\rvert`$ and $`\lvert F\rvert(\lvert F\rvert-1)`$.

These are linear implications on every direction in a listed space, independent of how a direction was obtained. For the second selection in [the review](review.md), all relevant differences already lie in a single such space on pairs. No assumption about the edges of an additional body is needed.
