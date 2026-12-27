# Transferring many local restrictions through arbitrary answer strings

**Cost candidate.** In the hybrid model there is a single distribution of cheap block words which tests every fixing of the arbitrary gates. It allows the ordinary circuit left by a fixing to have its **own** family of local restrictions. No control, target, or choice of restriction needs to be common across answer strings.

## Model

Let $`N=2^n`$ and $`s=n^2`$. Write $Y$ for tables having a circuit of at most $s$ paid De Morgan gates on $n$ address bits, including binary AND and OR, unary NOT and constants. Input references, output selection and fan-out are free. Split by prefixes into $`L=N/B`$ blocks with $`B=2^m=\Theta(n^4\log n)`$. Put

```math
t=\lfloor n^2/32\rfloor,\qquad T=tL,\qquad
H=T\log_2(B/t)=\Theta(Ln^2\log n).
```

Each block must have a fixed list of actual signals depending only on the local word and identifying its index in the projection of $Y$ there or declaring absence. Extra local data are allowed. The joint list $C$ has $`d=o(N)`$ distinct wires. The same acyclic implementation must decide membership in $Y$ everywhere. Count each of its ordinary paid gates once, and let $Q$ count arbitrary additional gates, each with one Boolean answer. There is no restriction on their inputs, fan-out or nesting for the lower bound.

Cut the incoming wires of the arbitrary gates, replacing their outputs with formal bits. For each fixed string $`a\in\{0,1\}^Q`$, let $`C_a`$ be the list in this ordinary circuit. At an actual input the true answers give a consistent string. We never require consistency at other inputs in the same test.

A **restriction** for $`C_a`$ specifies one target raw row $i$ and fixes at most $k$ **other** raw rows to prescribed bits. It must make the whole list insensitive to toggling $i$ for every completion of those controls. Its support includes both the target and controls. Say the restrictions are disjoint if their supports are pairwise disjoint.

**Transfer.** Fix constants $`\gamma\gt0`$ and $k$. Suppose every $`C_a`$ has at least $`\gamma N`$ disjoint restrictions. Then

```math
Q=\Omega_{\gamma,k}(H).
\qquad (1)
```

In fact the only recovery property used is injectivity of $C$ on a product of the projected sets. The product contains tables that are globally rejected. The transfer is therefore for observation circuits, including the ones required to output a decision. The one decision bit alone can be queried directly.

## A cheap ensemble with many independent data bits

All logarithms are base two unless otherwise indicated. Divide each block into $J$ equal bins, with $J$ a power of two between $`c n^2/2`$ and $`c n^2`$ for a small fixed $c$ chosen below. Set $`D=B/J`$, so $`D=\Theta(n^2\log n)`$. Divide each bin into $r$ successive layers where $`r=\Theta(\log n)`$ is a power of two chosen to make $`D/r`$ a square power of two. Write $`D/r=b^2`$. Regard the positions of each layer as the same $`\mathbb Z_b^2`$ grid. There are $`M=LJ`$ bins and $`Mr=\Theta(H)`$ layers.

Choose independently in each bin the following data.

1. Color positions by two bits, uniform and $`2(k+1)`$-wise independent. Read the symbols as $`0,1,*,*`$, one symbol for each pair of bits. This uses $`O_k(\log n)`$ seed bits. For example evaluate two independent polynomials of degree below $`2(k+1)`$ over the binary field of size $D$, taking one coordinate of each value. Interpolation gives the required independence.
2. Visit one vertex per layer by a stationary lazy walk on the Margulis–Gabber–Galil graph, starting uniformly. The eight moves add or subtract twice the other coordinate, optionally plus one inside the signed increment, to either coordinate modulo $b$. With probability half stay put, and otherwise take one of these eight moves uniformly. The choices take $`2\log b+4(r-1)`$ bits.
3. Draw $r$ independent fair data bits, one per layer. Use the indicated constant at positions colored zero or one. At a star position use the data bit if visited, and zero otherwise.

Every resulting local word belongs to the projection. Hardwire its own data and ignore the prefix. A lookup from the bin number returns the $`w=O_k(\log n)`$ bits specifying the bin. The remaining evaluation needs only $`(\log n)^{O_k(1)}`$ gates. Binary field operations here amount to polynomial arithmetic in $`O(\log n)`$ bits in a fixed basis. All walk steps can be unrolled with binary adders and the address layer selected by comparisons.

For clarity, generate indicators of all $J$ bin numbers using a tree of partial conjunctions and shared literal negations for at most $`2J+O(\log n)`$ gates. Divide the lookup word into chunks of at most $`\lfloor\log n\rfloor`$ bits. Per chunk, group the indicators by their chunk value and OR within each group, costing at most $J$ gates. OR the relevant group signals for each output bit at cost at most $`n\log n+O(1)`$ per chunk, sharing the constant zero. There are a bounded number of chunks depending on $k$. The leading coefficient bound is uniform for fixed $c$ as $`\log D=(2+o(1))\log n`$. Thus choosing $c$ sufficiently small makes the total at most $`n^2`$ for large $n$. This uses the multi-output lookup principle of [the supervisor's hour-five report](../../reports/2026-12-27-082444-hour-05.md#make-most-individual-changes-invisible) at `e51036c7313338191ccf580de48195489f2ee0e5`. The present test stores many walk samples per bin.

## Concentration for any one fixed family

Fix an answer string and its disjoint restrictions before drawing the colors. A restriction matches if the target is a star and every control receives its prescribed constant color. Its probability is at least $`p=4^{-k}/2`$. Write $Z$ for the number of matches.

Reveal the $M$ bins' color seeds one at a time, tracking the conditional expectation of $Z$. At a step only restrictions meeting that bin can contribute to the change, at most $D$ by disjointness. For each of them the updated conditional probability is a fixed weight in $`[0,1]`$ times the indicator that the requirements in the new bin match. These indicators are conditionally pairwise independent by the chosen independence and disjointness. Hence the change has conditional variance at most $D$, absolute value at most $D$ and conditional mean zero.

Set $`\epsilon=\gamma p/4`$. The conditional chance of a downward jump greater than $`\epsilon D`$ is at most $`1/(\epsilon^2D)`$. To lose at least $`\gamma p N/2`$ requires at least $`\epsilon M`$ such jumps. Taking a union bound over their possible indices and multiplying conditional bounds on any fixed set of steps gives

```math
\Pr[Z\lt\gamma p N/2]\le
2^M(\epsilon^2D)^{-\lceil\epsilon M\rceil}
=\exp(-\Omega_{\gamma,k}(H)).
\qquad (2)
```

The controls may lie in completely different blocks from each other and their targets.

### Visiting the targets

Condition on colors with $`Z\ge\gamma pN/2`$. The matched targets form a fixed set. At least $`\epsilon Mr`$ layers have target density at least $`\epsilon`$ by averaging. In each bin discard the last layer and take the remaining dense layers. This retains at least $`m_0\ge\epsilon Mr/2`$ layers in total for large $n$.

Use the standard spectral estimate in [Hoory, Linial and Wigderson, Theorem 8.2](https://www.ias.edu/sites/default/files/math/csdm/05-06/shoory_expander_graphs_and_their_applications.pdf#page=69). The nonlazy adjacency matrix has second eigenvalue at most $`5\sqrt2`$. Thus on mean-zero vectors the lazy transition $P$ has norm at most $`\lambda=(1+5\sqrt2/8)/2\lt1`$. For any vector $f$ supported on the complement of a target set of density at least $`\epsilon`$ in a selected layer, Cauchy–Schwarz gives

```math
\|Pf\|_2^2\le \lambda^2\|f\|_2^2+
 (1-\lambda^2)(\mathbb E f)^2
\le (1-(1-\lambda^2)\epsilon)\|f\|_2^2
```

with normalized counting measure. Write $`\rho\lt1`$ for the square root of the final coefficient. The avoidance probability for any specified $u$ selected layers is at most $`\rho^u`$. Propagate densities from the uniform start, setting entries on the target set to zero at each specified layer and then applying the transition. These steps contract the norm by $`\rho`$, all others are nonexpanding, and total mass is bounded by the norm. Independent bins multiply the bounds.

For a small constant $`\alpha\in(0,1/2)`$, the probability of visiting targets in at most $`\alpha m_0`$ selected layers is at most

```math
\binom{m_0}{\lfloor\alpha m_0\rfloor}
 \rho^{m_0-\lfloor\alpha m_0\rfloor}
\le \left(2^{h_2(\alpha)}\rho^{1-\alpha}\right)^{m_0}
=\exp(-\Omega_{\gamma,k}(H)),
\qquad (3)
```

choosing $`\alpha`$ so the base is below one. Here $`h_2`$ is binary entropy. We used that all visits can be covered by some set of the indicated size. Sampling just one position per bin would only give a tail on the scale $M$, too weak for this argument.

## Charging the full transcript

If $Q$ is a sufficiently small constant times $H$, a union bound over the $`2^Q`$ strings in (2) and (3) supplies **one** choice of colors and walks for which every string has at least $`\beta H`$ visited matched targets, for a constant $`\beta\gt0`$. Keep these colors and walks. Vary all data bits visiting stars freely and fix unused bits to zero. If there are $P_0$ used data bits this gives $`2^{P_0}`$ distinct inputs, each in the product of projections.

For fixed $a$, the matched controls have the required values on this entire cube. The corresponding target data bits can therefore vary jointly without changing $`C_a`$, by changing them one at a time. There are at most $`2^{P_0-\beta H}`$ images for this string. The union of the images over all strings must have at least $`2^{P_0}`$ elements by recovery. This forces $`Q\ge\beta H`$, proving (1) by taking the smaller of the two positive constants on $Q/H$. The hidden coordinates can differ completely between strings. This argument handles arbitrary sharing and does not sum sizes of distinct ordinary computations.
