# A local permutation and several equality tests at the same table

**GRID · formal · candidate.** We give a local calculation for the sparse path experiment. All coefficients are binary. The circuit sees the ordinary table entries only. The experiment chooses the retained entries later.

## Reading the permutation once

On the grid let an internal vertex have two incident path edges. Order them by their positions in a **fixed** ordering of all its edges. Write $`X_{ij}`$ for the bit with these two labels and zeros elsewhere. The labels are $`0,\ldots,Q-1`$. On the test, $`X_{i,\rho(i)}=x_i`$ for a permutation $`\rho`$ fixing zero, and all other table entries vanish. If the directed path uses the edges in the opposite order, $`\rho`$ is the inverse of the prescribed permutation. This choice of coordinates also fixes the order of the two free matrix indices below.

For a cap $l$, write $`L_l`$ for the linear functional on the Boolean truth table of these $Q$ variables that sums the coefficients of the squarefree monomials with weights one through $l$. This is $`J+H`$ in the [parent expansion](https://github.com/amcnamara/research-complexity/blob/a8b2d798668c99b77405a6a85a30fea5125059a7/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-bands/gap.md#reused-expansion-and-a-new-way-to-bound-its-terms). Boolean reduction happens before this count. In particular, if $S$ is the set of **distinct** rows in a nonempty product of retained bits, its value under the functional is $`[|S|\le l]`$.

Order the full input tuples lexicographically using the fixed incident-edge order, with zero first. The retained pairs have exactly the order of the earlier coordinate, independently of $`\rho`$. We use the [parent position selector (10)](https://github.com/amcnamara/research-complexity/blob/a8b2d798668c99b77405a6a85a30fea5125059a7/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-bands/allpaths.md#total-weight-by-differences-of-local-caps) of cap $j$ and position $u$, with $`0\le u\lt j`$. On a subset $S$ of $w$ retained rows, its selected bit $`Y_i(S)`$ is zero outside $S$. At the row of zero-based position $p$ in $S$ it is

```math
 c(p)=\sum_{h=u}^{j-1}\binom hu\binom ph,
 \qquad b_w=\sum_{p=0}^{w-1}c(p).
 \qquad (1)
```

Here $`b_w`$ is the value of the unary factor. Expanding the two edge factors at this vertex asks for the selected marginals at labels $i$ and $z$ on the earlier and later edges, respectively. The local contribution is $`b_wY_i(S)Y_{\rho^{-1}(z)}(S)`$. Any further factors from unused edges only repeat the unary bit. For a design cap $k$, set

```math
 K_{it}=\sum_{w=1}^k \left(\sum_{e=w}^k\binom{Q-w}{e-w}\right)
             b_w\sum_{|S|=w}Y_i(S)Y_t(S),
 \qquad (P_\rho)_{tz}=[\rho(t)=z].
 \qquad (2)
```

Subset inversion gives the coefficient in parentheses, since each evaluation of weight $w$ occurs for every larger support containing it through size $k$. The blank contributes zero. Thus the filtered matrix is exactly $`K P_\rho`$. In path order transpose this **whole** matrix if the earlier edge is second. The true target uses $`K=I`$. No choice of constants in $K$ depends on the permutation. For $`i\lt t`$ the inner sum in (2) is

```math
 \sum_{0\le p\lt z\lt w} c(p)c(z)
 \binom ip\binom{t-i-1}{z-p-1}\binom{Q-1-t}{w-1-z}.
 \qquad (3)
```

The three intervals count the remaining selected rows before, between and after $i,t$. On the diagonal use $`\sum_{p=0}^{w-1} c(p)\binom ip\binom{Q-1-i}{w-1-p}`$ and use symmetry below it. These are the [parent counts (16)–(18)](https://github.com/amcnamara/research-complexity/blob/a8b2d798668c99b77405a6a85a30fea5125059a7/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-bands/cost.md) in fixed row order. With a binomial table available, all entries cost $`O(kj+k^3Q^2)`$ binary operations per choice of parameters.

We need to realize the dependence on $`P_\rho`$ through a table that also carries other information. For $`b\gt0`$ put $`W_b=\sum_{z=1}^{Q-1} X_{bz}`$. Use the following **linear** matrix of input bits.

```math
 A_{tz}=
 \begin{cases}
 X_{tz} & t,z\gt0,\\[0pt]
 W_1 & t=z=0,\\[0pt]
 0 & \text{otherwise}.
 \end{cases}
 \qquad (4)
```

On the test $`W_b=x_b`$, so $`L_l(A)=P_\rho`$ for every $`l\ge1`$. Every live term in $A$ uses just one **positive** row, denoted by $b$, with $`b=1`$ for the default. In particular the default case still requires a tuple with two nonzero labels. This will distinguish different layouts. We use $`KA`$ in a local factor. The replacement is a statement about linear functionals on the truth table. The factor itself need not be a permutation on any individual input.

## Comparing indices in the same table

Let $`k\ge2`$. For the moment fix one data row $b$ in (4). To compare $`t\le k-1`$ pairs of index values choose $t$ disjoint pools of positive rows and $`k-1-t`$ padding rows distinct from every pool and each other. All these rows must avoid $b$. Encode each value by a distinct row in its pool. A vector $s$ of values gives a set $`C(s)`$ of $`k-1`$ rows consisting of the codes and the padding. Write $`B(s)=\prod_{c\in C(s)}W_c`$. Each of two neighboring band factors supplies its own copy. For any data summand $D$ of (4) from row $b$, after restriction, write $`D=\delta x_b`$ where $`\delta`$ is its zero or one permutation entry. For all test caps $l$,

```math
 L_l\big(D B(s)B(s')\big)
   =\delta [k+\mathrm{dist}(s,s')\le l].
 \qquad (5)
```

Here the distance counts differing positions. The union has one data row, $`k-1`$ rows from the first copy and one fresh row per differing position. At $`l=k`$ we obtain the data entry **times every required equality**. This includes zero comparisons, when the copies consist entirely of padding. For $`k=2`$ reusing the data row as one of two different codes would let the product $`x_b x_b x_c`$ pass despite $`b\ne c`$.

If $`t\le1`$, take $E$ to be a product of $k$ distinct $`W_c`$ avoiding the data row. Its rows may overlap those in $B$. The correction

```math
 L_l\big(D(B(s)B(s')+E)\big)
      =\delta [l=k]\,[s=s']
 \qquad (6)
```

follows because $`L_l(DE)=\delta[k+1\le l]`$. When $`l\gt k`$ the first product already gives $`\delta`$ for **every** pair of indices. The extra term therefore has no index dependence. In the two band factors it can be implemented by putting $E$ on one side and replacing both code vectors by vectors of ones. Both sides still sum their respective labels. With no index to compare, (6) just selects the cap.

## Fixing the pools in advance

Reserve the first $2a$ positive labels for a later failure test, where $a$ is a fixed positive integer. Choose two disjoint sets of $`N=\lfloor(Q-1-2a)/2\rfloor`$ remaining rows. We use $`N\ge k`$. Partition the **terms** of (4) by the set to use for codes. Use the first set unless it contains the data row, in which case use the second. This splits $`KA`$ as a sum of two matrices and preserves (5) and (6) term by term. The outer expression enumerates these binary choices per marked table, before any inputs or permutations are given.

For $`n=\lfloor N/(k-1)\rfloor`$, partition the full index alphabet into classes of size at most $n$. Within each class a pool of $n$ rows suffices, and $`tn+k-1-t\le(k-1)n\le N`$. Enumerate one class per compared index, common to the two sides. The products use only that class on either side. Each equal pair is included once. The construction of (6) works separately inside each class. Neither the partition nor the allocation of rows uses $`\rho`$.

[Site.lean](Site.lean) proves the support and evaluation identities, equality at the design cap and cap isolation for lists of row pairs with at most one mismatch in the isolation case. [rows.py](rows.py) checks (1)–(6) by direct subset evaluations, including the reversed order, fresh pools and the failed overlap control.
