# Price the exact mask circuit separately from its use on ports

Use the [fixed experiment and central promise](matrix.md#promise). This section tracks the implications of [the trial tradeoff](trials.md) through [the middle reduction](../../reports/2026-12-29-044629-masks.md) at `1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2`. It uses the existing [weight transfer](../l3-joined-weights/transfer.md) and [joint amplification](../l3-joined-weights/packing.md) at `adc74c64a55af2b82e0eced3c945867b1d66b938` as candidates. Keep $`M=16P`$, $`h=g`$, $`m=M+2g`$ throughout.

## Which signs are required

Form the raw binary matrix $A$ with column $`b_i e_*+\sum_{e\ni i}e_{e,z_e}`$ for each port at vertex $i$ and star $z$, where $`b_i`$ is the fixed singleton charge. Use target $`e_*`$. A coherent row gives this sum since every edge coordinate cancels. On a covered word the common edge tables, together with value one at the target coordinate, annihilate every enabled column. Thus the span decision is sufficient on both **full** closures. We can implement it exactly even off the promise.

Write $`a_0=\mathrm{rank}(A)`$, $`A_*=\mathrm{diag}(A,I_P)`$, $`\tau=(e_*,0)`$. At raw weight $x$ enable the first $`P-g\lfloor x/g\rfloor`$ identity positions. They do not affect feasibility. Write $S$ for the resulting set and $`r_0`$ for its rank, $`z=P-r_0`$ and $`\rho=x\bmod g`$. Then $`|S|=P+\rho`$, $`|\bar S|=P-\rho`$ and

```math
 d_0=\dim V_0=z+\rho,\qquad d_1=\dim V_1=a_0+z ,
```

where $`V_0`$ is the kernel supported in $S$ and $`V_1`$ the row space of $`A_*`$ supported outside $S$. The latter identity follows by restricting the full row space to $S$. It uses the full padded rank $`a_0+P`$.

For $`q=0,g,\ldots,g\lfloor P/g\rfloor`$ put $`T_q=a_0+q+2g`$, $`l_q=\max(0,q-g)`$. A call below needs a correct answer only at enabled nullity at most $`6g`$. No validity flag will be used.

* **Complementary guard.** For each grid value $`j=T_{q'}\le2P`$, ask for a vector of $`V_1`$ attaining the first unit vector under $j$ independent fair rows. This is a span test on $`\bar S`$, using fixed equations with kernel the row space of $`A_*`$ and the new rows. Take a majority per index, then complement the suffix OR over $`j\ge T_q`$. When $`d_1\le T_q-g`$, at each such index the map on $`V_1`$ is injective except with probability at most $`2^{-g}`$ by counting nonzero kernel candidates. The target is hit with probability at most $`2^{-g}`$ by counting vectors. Thus these calls should give zero with nullity zero, and the guard passes. An empty suffix passes automatically. When $`d_1\ge T_q+g`$, choose the last grid index $`j\le d_1-g`$. It exists with $`j\ge T_q`$ since $`d_1\le a_0+P`$. Then $`g\le d_1-j\lt2g`$. Except with probability $`2^{-g}`$ the map is onto by counting nonzero annihilators, so this call should give one with nullity below $`2g`$. The guard fails. Other suffix entries can be arbitrary in this case.
* **Target.** At $q$ append $`l_q`$ independent fair rows to $`A_*`$ with zero right sides after $`\tau`$, testing on $S$. On a feasible input take $`q=g\lfloor\max(0,z)/g\rfloor`$. Then $`d_1\le T_q-g`$ and $`q\le d_0\lt q+2g`$, including $`z\lt0`$ when $`q=0`$. Either $`l_q=0`$ or $`d_0\ge l_q+g`$. Except with probability $`2^{-g}`$ choose a correction from $`V_0`$ attaining the added row values of a witness, by surjectivity. Feasibility persists with nullity $`d_0-l_q\lt3g`$. For an infeasible input, adding equations always preserves failure. At any index with $`d_1\lt T_q+g`$, one has $`d_0\lt q+4g`$ and $`d_0-l_q\lt5g`$. The expected number of surviving homogeneous vectors is $`1+(2^{d_0}-1)2^{-l_q}`$. By Markov the new nullity exceeds $`6g`$ with probability at most $`2^{1-g}`$. This covers even the indeterminate guard zone. Other target calls on this negative are behind guards required to fail.

## Bring every call to (1)

The enabled count starts at $`a=P`$ or $`a=P-g+1`$ with width $g$. Add $g$ enabled zero-bottom positions and $`K=M-a-g`$ enabled unit columns in a new top summand. Give all nonunits, including the marked column, independent fair top parts. Eliminating the units leaves the answer unchanged and raises the original nullity by exactly $g$. Weight is now in $`[M,M+g)`$. Project uniformly to $m$ rows and add $`F=2M-2P-g-K`$ disabled independent uniform full columns. For each **fixed** mask the enabled span together with the target has dimension at most $`M+g`$. Its projection is injective except with probability at most $`2^{-g}`$. When this succeeds the required call has nullity in $`[g,7g]`$ and both answers survive.

Discard any draw violating the global hypotheses and wire a constant in its place. The projected units lose rank with probability at most $`2^{K-m}`$. Conditional on their independence and the projection, use their images as the first coordinate units. The top coordinates of all other columns are still independent and uniform. Thus the [three completion estimates](matrix.md#complete-the-augmented-matrix-before-any-proposed-choices) apply with $`m-K=a+3g\le P+3g`$ and $`K,F\ge M-P-g`$. The union is exponentially small in $M$. Including the unit and span estimates gives conversion error at most $`3\cdot 2^{-g}`$ per fixed required input. This procedure uses a fixed matrix circuit in each draw. There is no input-dependent sampling or matrix selection.

## Two separate prices

Let $`D=1+\lfloor P/g\rfloor`$. In the deterministic-supplier calculation use the full $s$ of (15) in each draw. In the joint calculation use one independent trial of price $`s_1`$ after the conversion. Conditional on good matrix and valid induced mask, its further error is at most $`2^{-R^2/2}\le2^{-g}`$ by (14). The previous steps use only per-input estimates. Both versions have error at most $`9\cdot2^{-g}`$ per required index at each fixed original input. Repeat with the least odd $`N_0\ge16P/g`$ draws per index. Then

```math
    2^{N_0}(9\cdot 2^{-g})^{N_0/2}
    \le 2^{-N_0 g/4}\le2^{-4P}.
```

Union over $`2^P`$ original inputs and $`O(D)`$ indices fixes all choices. The target majority at each guess is ANDed with its guard. OR across guesses. The two sign arguments give a certified passing guess for every positive and no passing guess for any negative.

Boolean duality, swapping AND and OR and exchanging constants in the entire complementary-suffix computation including its votes, implements the guard directly on $S$. This computes the complement of that circuit's answer on $`\bar S`$ even on its bad trials. Thus the only NOTs are for $`\lfloor x/g\rfloor`$. Compute raw weight thresholds in $`O(P^2)`$ gates. In a padded binary search tree, AND the parent flags with their midpoint tests and OR those products at each depth. Exactly one parent is active. One shared NOT of the resulting signal suffices to route both children at every node of the depth. All routing and the ORs setting the identity permissions from the unique leaf take $`O(D)`$ gates using cumulative ORs. The padded choice is shared across every call.

There are $`O(D)`$ different complementary indices with shared suffix ORs, $`O(D)`$ target indices and $`O(D)`$ repetitions each. Triangular majority tables add $`O(D^3)`$. With all binary gates charged, including the inner votes and selections of (15), the two alternatives cost

```math
\begin{aligned}
 k&\le \lceil\log_2 D\rceil=\ell-\log_2 g+O(1),\\[0pt]
 s_{\mathrm{direct}}&=O(D^2(s+1)+D^3+P^2),\\[0pt]
 s_{\mathrm{joint}}&=O(D^2(s_1+1)+D^3+P^2).
\end{aligned}                                                     \qquad (16)
```

The latter fixes draws only for the masks actually induced by original words. A bank with one per-input trial is **not** an exact supplier uniformly over all masks. This is why the lower bounds (8) and (10) are consistent with that price.

## Diverging scales

Take $`R=\max(g,\lceil\sqrt{20u}\rceil)`$. With $`g=\lfloor c\ell\rfloor`$ and $`0\lt c\le1`$, (15) gives $`s_1\le P^{3+47c+o(1)}`$ and $`s\le P^{4+47c+o(1)}`$. The stand-alone supplier thus fits $`O(M^6)`$ for any fixed $`c\lt2/47`$, in particular $`1/32`$. In general even $`s=o(P^6g^2)`$ gives $`s_{\mathrm{direct}}=o(P^8)`$. Here the direct and joint exponents are at most $`6+47c+o(1)`$ and $`5+47c+o(1)`$ respectively. For the **literal** cap $`P^8`$ use $`c=1/32`$ directly or $`1/16`$ jointly. The slack in the powers absorbs all constants. No such cap at every linear multiplier, for example at $`g=\lfloor\ell\rfloor`$ itself, follows from this bound.

For $`g=\lfloor\sqrt\ell\rfloor`$ the stand-alone price is $`M^{4+o(1)}`$, the direct cost $`P^{6+o(1)}`$ and the joint cost $`P^{5+o(1)}`$, reaching $`\ell-L/2+O(1)`$ NOTs. The same powers and diverging gain $`\log_2 g-O(1)`$ hold for slower divergence. For each fixed degree above six directly or above five jointly take sufficiently small fixed $c$ to get the matching upper $`\ell-L+O(1)`$ on all sufficiently large orders. These are the same endpoint consequences as [the existing candidate](../l3-joined-weights/packing.md#physical-count), with a different allocation of repetitions. Given that upper argument, at eight the three original lower inputs would give equality up to additive constants at $`\ell-L`$ and would preclude both the stronger lower midpoint and the constant-loss lower endpoint. The cover obstruction adds no unrestricted NOT lower bound. No conclusion here is limited to a subsequence.

More generally a true bank of at most $`M^{1-\epsilon}`$ whole trials costing $`M^{c_0+o(1)}2^{O(g)}`$ each, with positive aggregation within the same total price, would give the upper endpoint directly at every fixed degree above $`c_0+3-\epsilon`$ for the relevant $`c_0\ge 1`$. The matching count (12) rules out that route for the stated certification budgets. Either a different guarantee or a physical sharing theorem beyond the count is still needed.
