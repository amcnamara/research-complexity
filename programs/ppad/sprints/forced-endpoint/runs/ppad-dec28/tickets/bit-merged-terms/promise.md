# Signed tests supported on the two pure sides

**MASS · candidate.** Keep the [alternating colour assignment and prices](compare.md). Write $`B_A^{\rm bool}`$ for the minimum scalar mass with a Boolean completion on the full lifted cube. Set

```math
r=\lfloor q/4\rfloor+1,\qquad \rho=119/128 .
```

Then

```math
\tfrac12\rho^{-r}\le B_A\le B_A^{\rm bool}\le 2^{1032M}.
\qquad (1)
```

The same exponential order $`2^{\Theta(n)}`$ holds for $`H_A`$ and $`H_X`$. In particular, arbitrary real values on mixed inputs and arbitrary real coefficients do not avoid the lower bound. The upper bound in (1) uses only first-link row outputs. The lower bound allows **all** original inputs, including every activity and later wire. The essential step is to repair a signed test separately on the two products of constraints, with control of its value on wide cubes.

## Starting functional

Use the raw signed law in [the switched chain transfer, (8)–(9)](https://github.com/amcnamara/research-complexity/blob/53d980c6d62e991edf32a5d1515cb1360507409f/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary-sparse-cost/transfer.md) with the [reviewed Walsh completion](https://github.com/amcnamara/research-complexity/blob/5bad9b799fbfa3db64b75300a2e76ddd89aaa3cb/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-seventeen/review.md). Retain sign moments through $q$ and zero the higher ones. Denote this completed law by $`\mu`$, normalized to total weight one. For a raw character $`\chi_J(x)=(-1)^{\sum_{j\in J}x_j}`$ and any assignment $W$ to $`h\le q`$ raw bits fixing a particular forbidden raw pattern, the two facts needed are

```math
|\mu(\chi_J)|\le 2^{|J|/2}\quad\text{for all }J,
\qquad |\mu(W)|\le 2^{-249D+h/2}.
\qquad (2)
```

The second price is unchanged by truncation since $W$ has degree at most $q$. For the first, truncation gives the claim above $q$. No assumption on the total variation of $`\mu`$ is made.

## Two repairs

For colour $c$, make **all constraints of colour $`1-c`$ hold**. Act independently in their disjoint raw blocks. Leave uncovered coordinates alone. These rules fix an already valid block.

* Orient a switch by complementing its outgoing bits. Delete fixed ports. On $m$ remaining coordinates use a uniform nearest word of weight $k$, where $k$ equals two minus the number of fixed ones. Equivalently if the current weight is too large remove a uniform subset of the ones of the required size, and if too small add a uniform subset of the zeros. Undo the complements.
* At the two comparisons to a shared activity, copy that activity to both final wires. For a comparison to a constant write the constant.

Apply this product of stochastic kernels linearly to $`\mu`$, then lift each raw bit to a uniform pair with that XOR, independently. The resulting signed law $`\lambda_c`$ has total weight one and is supported on $`A_c`$. All inputs with the opposite colour present are excluded by construction. Unsatisfiability ensures that the requested colour occurs. This averaging constructs a dual witness and adds no variables or randomized choices to the representations.

Fix any lifted cube $Q$ specifying $s$ complete pairs and $p$ more single bits. Write $T$ for its decoded indicator on the $s$ raw bits. Let $`F_c(x)`$ be the probability that the repaired raw input passes $T$ given $x$. The conditional uniform lift gives exactly

```math
\lambda_c(Q)=2^{-s-p}\mu(F_c).
\qquad (3)
```

In particular a single specified half of a pair gives no information about the raw value, even after repair.

## Narrow tests agree with the same unmodified price

Suppose $`s\lt r`$. For each repair, take the union of blocks touched by $T$, including uncovered tested coordinates as singleton blocks. The two functions $`F_c,T`$ depend only on these $`h\le4s\le q`$ bits. A full assignment to them where they differ must violate a constraint in a touched block and therefore fixes a particular forbidden raw pattern. Also $`|F_c-T|\le1`$. Sum the second bound in (2) over at most $`2^h`$ such atoms. This gives

```math
\left|\lambda_c(Q)-2^{-s-p}\mu(T)\right|
\le 2^{-s-p+h-249D+h/2}\le 2^{-249D+6s}\le\rho^r .
\qquad (4)
```

Indeed $`r\le D`$ and $`\rho\ge1/2`$. The supports of the two repairs can be disjoint. They are compared with the same number on the left of (4).

## Wide tests are individually small

Use the weighted Walsh coefficient sum

```math
W(f)=\sum_J (3/2)^{|J|}|\widehat f(J)|,\qquad
\widehat f(J)=2^{-m}\sum_{x\in\{0,1\}^m}f(x)\chi_J(x)
```

on any $m$-bit block. By (2), $`|\mu(f)|\le W(f)`$ on the raw cube since $`\sqrt2\le3/2`$. The sum multiplies exactly for products on disjoint blocks, as each joint coefficient is a product with additive degree. Input bit complements change only coefficient signs. Output complements just relabel the tested values.

For each touched block let $f$ be the probability of its local test after repair. The entries below are maxima of $W(f)$ over all assignments to $t$ tested positions. A zero probability test is included. Blank entries have too few positions.

| Raw block | $t=1$ | $t=2$ | $t=3$ | $t=4$ |
|---|---|---|---|---|
| Switch $`(m,k)=(4,2)`$ | $119/64$ | $191/96$ | $175/96$ | $175/96$ |
| Switch $`(3,1),(3,2)`$ | $43/24$ | $35/24$ | $35/24$ | |
| Switch $`(2,1)`$ | $5/4$ | $5/4$ | | |
| Switch $`(2,0),(2,2)`$ | $1$ | $1$ | | |
| Activity and two copies | $5/4$ | $5/4$ | $5/4$ | |
| Fixed comparison | $1$ | | | |
| Untouched by constraints | $5/4$ | | | |

Here is an exact finite derivation of the switch entries. For a given test set $I$ and required values $d$, put $`Y_x`$ equal to all words $y$ of weight $k$ containing the ones of $x$ or contained in them. These are exactly the nearest words, and

```math
f(x)=\frac{\sum_{y\in Y_x}[y_I=d]}{|Y_x|}.
```

For each of the indicated $`(m,k)`$, enumerate the masks in $`\{*,0,1\}^m`$, tabulate this fraction on the at most sixteen words and replace each pair of entries along each axis by its half-sum and half-difference. Sum the absolute entries weighted by $`(3/2)^{\text{number of differences}}`$ and maximize by number of specified positions. [Exact rational replay](repairs.py) implements the entire calculation. As a check, for $`(4,2)`$ a single output literal has absolute coefficient sums $`1/2,5/8,0,1/8,0`$ at degrees zero through four. Thus its price is $`1/2+(3/2)(5/8)+(3/2)^3/8=119/64`$.

Copying the activity makes any nonempty test either impossible or a single literal, giving $`(1+3/2)/2=5/4`$. A nearest-word repair at this equality block would use majority. Its one-coordinate test has weighted sum $`1/2+(3(3/2)+(3/2)^3)/4=79/32\gt2`$, too large for this estimate.

Every table entry is at most $`(119/64)^t`$. The block probabilities multiply to $`F_c`$, so for $`s\ge r`$ equation (3) gives

```math
|\lambda_c(Q)|\le 2^{-s-p}(119/64)^s=2^{-p}\rho^s\le\rho^r .
\qquad (5)
```

Thus (4) and (5) imply $`|(\lambda_1-\lambda_0)(Q)|\le2\rho^r`$ on **every** cube, with no support restriction. The same difference applied to any exact separator equals one, by pure support and normalization. The triangle inequality gives the lower bound in (1). It also gives the lower bound for any legal labelled identity by taking its red part.

## A Boolean completion from the first link alone

The following disjoint partition provides an upper bound even if only first-link row outputs can be observed. Its leaves fix ordinary lifted literals, with no additional coordinates.

Partition by the $512$ network output words of the first link, fixing both bits of every pair. The initial word has odd population. If the final word has odd population, some comparison fails since the target population is even. All these comparisons are red, as there are $`512(2\log_2 M-1)`$ switch rows before them. Give this cell red. Otherwise some network has unequal input and output populations. Choose the first such network in the fixed order.

Use the [recursive wiring](https://github.com/amcnamara/research-complexity/blob/225ec90248080657951072f4737a76a0d2d15358/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary-sparse-cost/slice.md) with both boundary words known. At size two the unique switch fails. At size $`d\gt2`$ partition also by the first switch row's outputs and the last switch row's inputs, at most $2d$ raw bits. A failed exterior switch supplies its colour. If none fails, the two size-$`d/2`$ inner networks together have unequal input and output populations, so at least one does individually. Continue inside the first such child. Resolve all choices in fixed order. The added raw positions number less than $`4M`$ along any branch by geometric summation.

This partitions $X$ into at most $`2^{2(512+4)M}`$ legal cubes, since a binary refinement of depth at most $`1032M`$ has at most that many leaves. Every leaf has some failure of its assigned colour for every completion. The red leaves give a Boolean scalar completion, proving (1). This argument uses no agreement on mixed points. The classes of paid terms and the width of the observation are essential. A small Boolean circuit can retain just the parity described in the transfer calculation.

## Checks and limits

[Mass.lean](Mass.lean) verifies the signed atom error bound given the bad-atom prices and range, the weighted sum estimate after the factor from complete pairs, and the dual mass inequality for arbitrary finite supports and real coefficients. These use only `propext`, `Classical.choice` and `Quot.sound`. The original raw estimates are mathematical premises for the hand proof. The block construction, factorization, case split and disjoint partition are hand arguments. The local maxima are exact finite calculations. The bound concerns exact sums. Large total variation could amplify approximation error.
