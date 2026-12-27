# A path test for a two-address host

**Hand lemma.** Let $`d\ge 8`$ be an integer, $`t=2^{4d}`$ and $`q=2t^2`$. On a path with $`L\ge 1`$ edge coordinates, Alice chooses addresses in $`[t^2]\times\{0,1\}`$. At each edge Bob has $`t^2`$ independent bits $`y_j`$. The addressed value at $(j,b)$ is $`y_j\oplus b`$. Adjoin a virtual zero at the left end and a virtual one at the right. Output any of the $L+1$ places at which consecutive values differ.

On **any rectangle** of uniform product density at least $`2^{-d}`$, every deterministic binary communication protocol, with a fixed valid answer at each leaf and zero error, has worst case depth

```math
D\gt d\big(1+\lfloor\log_4 L\rfloor\big).
\qquad (1)
```

There is no bound on $L$ in terms of the alphabet. In the application we take $d=4096$ and $`q=2^{32769}`$, which fits inside the fixed $`2^{32784}`$ addresses by restriction. This is a protocol lemma. The conclusion for the host will require an argument producing a shallow **tree**.

## Monochromatic restrictions with small variance on both shores

Fix one desired output $z$ at one edge. Choose a uniform $t$-subset $S$ of the $`t^2`$ indices, and fair independent bits $`r_j`$ for $`j\in S`$. Use the rectangle

```math
A=\{(j,r_j\oplus z):j\in S\},\qquad
B=\{y:y_j=r_j\text{ for }j\in S\}.
```

Every pair reads $z$. On either side, a uniform point of the random restriction is marginally uniform. The conditional average of a real function $f$ over the restricted side has variance at most $`\mathrm{Var}(f)/t`$.

* For Alice, take the average of $t$ sampled values. Each has variance $`\mathrm{Var}(f)`$. Two distinct samples have covariance equal to the covariance of their means over the sign bit. Writing $`m_j`$ for these means, this is $`-\mathrm{Var}(m_j)/(t^2-1)`$ by summing the centered products over distinct ordered indices. It is nonpositive.
* For Bob, express $f$ in the orthonormal basis of products of coordinate signs $`(-1)^{y_j}`$. Averaging preserves exactly the terms supported in $S$. Orthogonality on the random specified bits gives the conditional second moment of the centered average as the sum of their squared nonconstant coefficients. The chance of retaining any nonconstant term is at most $`t/t^2`$.

Choose these restrictions independently on any set of exterior coordinates with any desired outputs. The same variance bound holds on the product. In detail, the operator taking conditional averages preserves constants and sends centered functions to centered functions. Its norm on the latter space is at most $`t^{-1/2}`$. Decompose the product into orthogonal summands indexed by the coordinates using the centered space instead of constants. Their images lie in the corresponding orthogonal summands for the independent restriction seeds. On each summand apply the one-coordinate inequality successively over slices, gaining the squared factor $1/t$ at least once on each nonconstant summand. This includes the vacuous case of no exterior coordinates.

Thus on either shore a set of density $`p\gt0`$ is missed with probability at most $1/(tp)$. Indeed a miss makes the conditional average of its indicator zero, at distance $p$ from its mean. The variance is at most $p(1-p)/t$. For a rectangle with product density at least $`2^{-2d}`$ this gives a useful first consequence. Every prescribed word of addressed bits occurs by applying the restrictions everywhere and taking a union bound over the two shores. In particular the rectangle cannot have a single valid output, since a transition can be confined to either end.

## Restoring density on an interval

In a protocol starting with the stated density, take the larger surviving side of each binary split for $d$ steps. This gives a subrectangle $`X\times Y`$ of densities $`\alpha,\beta`$ on the two shores with $`\alpha\beta\ge 2^{-2d}`$. No earlier stop is possible by the first consequence above. This already proves (1) for $`1\le L\lt4`$.

For $`L\ge 4`$ take four disjoint consecutive intervals of length $`\lfloor L/4\rfloor`$, ignoring leftover positions. For each interval $I$ keep the Alice strings on $I$ whose fiber in $X$ has density at least $`\alpha/16`$ on the exterior. Call the density of those strings $`a_I`$. Similarly use $`\beta/16`$ on the other shore, giving density $`b_I`$. A uniform full Alice input lies in $X$ and fails at least one such test with probability at most $`4\alpha/16`$. By independence of the disjoint projections under the full uniform law,

```math
\prod_I a_I\ge 3\alpha/4,\qquad
\prod_I b_I\ge 3\beta/4 .
```

So some common interval has $`a_I b_I\ge 2^{-(2d+1)/4}`$. Force the exterior values to zero on the left and one on the right by the random rectangles above. Each kept string on either shore has miss probability at most $`16\cdot 2^{2d}/t`$. By averaging the sum of the two missed fractions, there is **one** choice leaving at least half the kept strings on each shore. Their product density is at least $`2^{-(2d+1)/4}/4\ge 2^{-d}`$.

Each remaining string has a private choice of extension into the large subrectangle, agreeing with the forced restriction on its own side. Fix one such choice per string. The extensions work for every cross pair. There is no communication cost and every valid output is in the smaller path, including its two boundary comparisons. Relabel those outputs by subtracting the initial offset. The remaining protocol therefore solves the same problem at the starting density on $`\lfloor L/4\rfloor`$ edges. Iteration proves (1).

The [opposite pairs in the earlier width argument](https://github.com/amcnamara/research-complexity/blob/9d2a042ca014227960b6ca9a2b84ef120a6c7afb/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-certificates/proof.md#model-and-reduction) are useful here. The additional step is forcing both sides of a whole exterior with sufficient surviving fibers to repeat a constant-depth reduction indefinitely. The interval structure allows this without an image-subcube hypothesis on arbitrary high-entropy row sets.

## Scope and replay

[Beame and Koroth, ITCS 2023, Theorem 4.1 and its proof](https://drops.dagstuhl.de/storage/00lipics/lipics-vol251-itcs2023/LIPIcs.ITCS.2023.14/LIPIcs.ITCS.2023.14.pdf#page=10) require Bob's messages to be parities. Here Bob's messages can be arbitrary. We only use the path relation. The use of random rectangles needs the variance bound under any exterior target and the ability to choose the surviving interval before forcing those targets. No priority or general constant-gadget lifting claim is made.

Run `python3 -B programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-general/channels.py`. For $t=2$ the [finite check](channels.py) computes both averaging Gram matrices by enumerating the 24 restrictions for each target. It checks an orthogonal eigenbasis over the rationals on each shore, the squared centered norm $1/2$ and the product eigenvalue bound for two coordinates. It also checks 94,206 forced-interval comparisons through length ten. These checks concern the ingredients at small size. The proof of (1) is by hand.
