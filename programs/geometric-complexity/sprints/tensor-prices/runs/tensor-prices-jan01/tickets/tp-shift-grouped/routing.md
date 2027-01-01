# How many tests must the grouped products use?

Use [the slice assertion (2)](slices.md) with $`M=2^n`$, $`K=2^{n/3}`$, $`k_0=K/64`$ and a fixed feature space as there, for example all polynomials of degree at most $`\lfloor n/20\rfloor`$. For each grouped product $i$ consider the set of second-copy pairs where **both** its remaining factors fail to be linear in those features,

```math
 S_i=\{(u,v):f_i(\cdot,u)\notin\mathrm{span}(z|_A),\quad g_i(\cdot,v)\notin\mathrm{span}(z|_B)\}.
```

These sets are rectangles. Each positive pair belongs to more than $`k_0`$ of them on the counted cuts, provided $`R\le K^2/n`$. This requirement concerns functions of the grouped inputs themselves. No particular first-copy decomposition is prescribed.

## Deleting the most used tests

Fix any nonempty dictionary of Boolean tests on words, of size at most $`2^{M/(16n)}`$. Suppose all but $B_0$ of the $R$ labels can be assigned one test each from this dictionary so that

```math
 (u,v)\in S_i\quad\Longrightarrow\quad b_i(u)\ne b_i(v). \qquad (7)
```

The assignments can depend on the cut. Let $t$ be the number of distinct tests actually assigned. Both grouped functions can still be arbitrary on the indicated pairs. They can also contribute outside them, provided at least one remaining factor there is linear in the prescribed features. For instance, ordinary products supported on the mismatch of a fixed bit satisfy (7).

**Necessary condition.** Outside a fraction $`2^{-\Omega(M)}`$ of labelings, simultaneously for all shifts and all such assignments with $`R\le K^2/n`$,

```math
 B_0+(R-B_0)\max\left(0,1-\frac{n-2}{t}\right)\gt k_0 . \qquad (8)
```

For $t=0$ only the first term is used. The same assertion holds with the copies interchanged. If $`B_0\le K/128`$, this forces $`t\ge n-1`$ and

```math
 R\gt B_0+(k_0-B_0)\frac{t}{t-n+2}.
```

In particular $`t\le n+O(1)`$ costs $`\Omega(nK)`$ labels. An $`O(K)`$ construction under this restriction requires at least $`(1+\Omega(1))n`$ tests. Alternatively it must have $`\Omega(K)`$ labels outside the restriction. A list longer than $`K^2/n`$ already exceeds the claimed order lower bound for large $n$.

**Proof.** For any fixed sequence of at most $`n-2`$ tests, partition the cube by their answers. There are at most $`M/4`$ cells. Within each cell greedily pair unused words at distance at least two until impossible. At most two words are left in each cell, since three distinct words cannot be pairwise neighbors in a cube. Thus at least $`M/4`$ disjoint pairs have been selected. All choices here can be fixed before assigning colors.

Independent fair labels make the chance of no crossing among these pairs at most $`2^{-M/4}`$. Pad shorter sequences by repeated tests or refine the empty sequence with any test. Union over at most $`2^{M/16}`$ sequences shows that outside a fraction $`2^{-3M/16}`$ every sequence admits such a crossing. Intersect with the good event of [the slice count](slices.md). This proves the simultaneous assertion needed even for test choices made after seeing the cut.

Delete the $`\min(t,n-2)`$ most frequently assigned tests. There is an accepting $u$ and rejecting $v$ with identical answers to all deleted tests and $`H(u,v)\ge2`$. Thus $`X_e(u,v)\gt0`$ even at $e=1$. None of the labels using the deleted tests contributes to (2) here. The number left is bounded above by the left side of (8), by averaging the assignment multiplicities. This proves (8).

## What the six lists pay

Use the [reviewed six lists](https://github.com/amcnamara/research-complexity/blob/678715040a851cfff7cc8f6796e3372d3c14a29f/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-check-threshold/review.md#six-lists-for-three-addresses) for $`X_{2e}`$ with $`2e=4^{-L}`$ and $`L=2^{\lceil n/3\rceil}`$. Then

```math
 X_e^{\otimes2}
 =\tfrac12(X_{2e}\otimes H+H\otimes X_{2e})+e^2J^{\otimes2}. \qquad (9)
```

The two oriented mismatches per bit and the six lists cost at most $`24nL+1`$ labels. In the first summand take the corresponding second-copy bit as the test. In the second summand both remaining factors on the first copy are literals, so $`S_i`$ is empty. The last product is constant and also has empty $`S_i`$. Assign any bit to these empty cases. Thus $t=n$ suffices and $B_0=0$. The order $`nK`$ is forced within the substantially larger class (7) using these tests, even with different grouped functions, membership dependent on both inputs of one side, and optimized common shift.

## Why the number of tests matters

There are $`8n`$ parity tests such that every two distinct words differ on more than a quarter of them. Choose the masks independently and uniformly among all bit subsets. For any nonzero difference vector, the number $Z$ of tests detecting it is a sum of $`8n`$ independent fair bits. Thus

```math
 \Pr[Z\le 2n]\le 2^{2n}(3/4)^{8n}.
```

A union over fewer than $`2^n`$ nonzero differences leaves failure probability below one. Repeat each test in both orientations $`\lceil K/n\rceil`$ times. This provides $`O(K)`$ rectangles of the required mismatch kind covering every distinct ordered pair more than $`k_0`$ times. It is only a cover. The numerical product equations in (1) have yet to be imposed. A lower bound using just these coverage multiplicities cannot exclude this many parity tests.
