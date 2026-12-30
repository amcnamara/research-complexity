# One three-way term or a sum of pairwise terms?

[TENSOR transfer](transfer.md) · cheap controls · all comparisons counted in the same graph

Write the raw input as three equal price vectors $`a,b,c`$. Give away all separate finite affine/max features of $`(b,c)`$, $`(a,c)`$ and $`(a,b)`$. Each reading has rank two thirds of the ambient dimension. The three kernels are nonzero coordinate subspaces with pairwise zero intersections. Thus changing just one vector is visible to **two** readings. A feature shared across those readings can be supplied many times at zero joint cost.

## The same tractable hull on both sides

Let $P$ be the [cardinality image](https://github.com/amcnamara/research-complexity/blob/a87172cab578d9420cabbd9796f929329804ba3e/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-045327-startup.md), with $t$ rows each of length $`m\ge2`$, one freely priced height and $`d=tm+1`$. Its generators put a subset indicator in one row, zero in all others, and squared subset size in height. Write $`H=h_P`$. Compare the two scalar supports

```math
 \begin{aligned}
       U(a,b,c)&=H(a+b)+H(a+c)+H(b+c),\\[0pt]
       V(a,b,c)&=H(a+b+c).
 \end{aligned}                                                               \qquad (9)
```

The first is the support of a sum of three linear images, the second the support of the diagonal image. All prices are real. The established control sorts each row, taking the best sum among the first $k$ entries plus the height price times $`k^2`$, over all sizes and rows. Every tied exchange at a threshold and every tying size and row attains the same support. The comparator count of [Ajtai, Komlós and Szemerédi as used by Goemans, pp. 2–3](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=2) gives $`O(tm\log m)`$ maxima. A comparator's low value is the input sum minus its high value.

Each summand of $U$ is free. For $V$, condition (1) of the transfer holds at zero with the three coordinate insertions. The [prefix count](placement.md#the-tied-face-and-the-count) and (2) give $`3^G\ge(m!)^t`$. Thus the joint cost of $V$ is $`\Theta(tm\log m)`$ even after redesign and bounded absolute error. For exact values this lower bound still permits arbitrary functions on two of the three pairs and locally Lipschitz functions on the third. Both functions in (9) already have cheap **total** cost. No computation of general correlation support is used.

## A factorial two-reading witness at zero joint cost

For $U$ fix $a$ in a small open box about zero, and take $c$ very negative in every coordinate, including height. Set $`b=v_\sigma-a`$ where $`v_\sigma`$ has height one and independently ordered negative odd entries in each row. Both $`H(a+c)`$ and $`H(b+c)`$ expose only the origin, even under small changes. Holding $`b,c`$ fixed and varying $a$ in direction $z$ with height zero gives

```math
             \partial_a U(z)=
                \max_{i,\,0\le k\le m}\sum_{j\text{ in the first } k
                     \text{ positions of row }i} z_{ij}.
```

This is exactly the [conditional derivative family (4)–(6)](https://github.com/amcnamara/research-complexity/blob/8105de776fbdeb0ca268e95da2e03e6bb97df0aa/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/rank-cuts/proof.md#an-explicit-left-inverse). It has rank at least $`((m-1)!)^t`$ over the reals, even with one fixed terminal per row. To recall the extraction, for a test order $`\pi`$ give nonterminals powers of two starting at one in that order in each row. Choose signs freely and balance each row to zero at its terminal. Increasing just the first terminal by one changes the derivative by one exactly when no proper prefix is positive, since the scores are integral. Every proper nonempty prefix has the sign of its largest magnitude. The positive signs can therefore be placed precisely on any subset of the nonterminals that never set a new magnitude record in their row under $`\sigma`$. Weight each change by minus one raised to the number of positive signs and sum. The sum is one if all positions set records, equivalently $`\sigma=\pi`$, and zero otherwise.

The third list sees $`(a,b)`$. Its increments can depend on the order through $b$ even when the probing argument $a$ is fixed. This is the first false step in extending the old rank bound to three readings. In (3) of the new transfer, ordinary two-block features are tested at small translates of a **common** base where their derivatives are close. In the failed test $`a+b=v_\sigma`$ forces the pair feature onto its own tied face. In particular that test alone cannot certify any joint comparison.

## Third differences detect interaction, with a cost limit

Take a forward difference of step one in each of $`a,b,c`$ along the same cell, keeping height zero and all other coordinates zero. All pairwise terms vanish after the three differences, even with arbitrary separate features and a free affine readout. On this line $V$ restricts to the segment support $`[a+b+c]_+`$, now using scalar coordinates. Starting at $`(-2,0,0)`$ only the upper corner is positive and the third difference is one.

More generally, start at $`(i,-j,-2)`$ for integers $`0\le i,j\lt M`$. The three differences of this **single hinge** give

```math
                       \mathbf1_{i=j}-\mathbf1_{i=j+1}.
```

The matrix has rank $M$ for arbitrarily large $M$, at exactly one joint maximum. With bounded error, scaling all eight probes by a large positive integer makes the nonzero exact difference grow linearly while the total error stays bounded. Thus even zero joint cost is excluded in that regime. The unbounded rank still cannot price many maxima.

A sharp linear control uses the sum of $d$ such hinges on disjoint triples. This is the independent-edge matching support with each edge price the sum of three observations. Take $`P=[0,1]^d`$ in (1). Each coordinate can be free, fixed to zero or fixed to one on a face, giving $`3^d`$ nonempty faces. Hence (2) gives $`G\ge d`$, attained by one hinge per triple.

## An obstruction to using just one partition

Fix $`0\lt\delta\lt1`$. Choose an integer $`C\gt4/(1-\delta)`$ and partition the original $n$ labels almost equally into $Cb$ classes, where $`1\le b=o(n)`$. For each choice of $b$ classes, read every single in their union and every pair meeting it. This reads at most $`(n/C+b)n`$ coordinates, below $`(1-\delta)D`$ for large $n$. There are at most $`(e C)^b`$ readings.

Every set of at most $b$ labels is covered by such a union. Thus **every** cell between disjoint groups having even one endpoint group of size at most $b$ lies in one listed row space. Its projection to that kernel is zero, so it fails (7) even before accounting for nuisance prices. The list precedes the grouping. Only groups larger than $b$ can serve either role in that independence test, limiting the number of cells to $`O(n^2/b^2)`$. With $b$ of order $`\log r`$ and $`(e C)^b\le r`$ this rules out constant density on one partition as $r$ diverges. This obstruction concerns the method. The [paired construction](placement.md#a-growing-list-at-the-original-scale) reuses the labels in many modes.

## Finite checks

[controls.py](controls.py) uses two rows of four cells and exact rational prices. It checks 576 different tied faces, the $`36`$-column identity via 82,944 pairs of signed probes, and both mixed-difference matrices of size 32. These are small finite checks on the controls. The asymptotic statements are hand proofs.
