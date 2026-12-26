# Two simultaneous ranges of full pins, with actual graph thresholds

Use [the crossing allocation](crossings.md) at $`r\ge1.99Q`$. Keep the numbers of each cutoff at every tree weight, leaving the choice between the two constant graph answers free on unused words. This time require **all** pinned counts on both ranges (10). We give one deterministic threshold per tree word with $`O(n^4)`$ ordinary gates. We do not require the cutoff to decrease with the tree input.

## What must be adjusted

Work in one direction at a time. In the low range use ones, and in the high range count zeros by dualizing K3 to $`1-F(1-\cdot)`$. Let $H$ be the respective limit $`H_+`$ or $`H_-`$. No tree word of weight above $H$ enters this range. The two sets of tree ranks are disjoint.

For $`0\le h\le H`$ the [outer allocation](crossings.md#outer-allocation) prescribes exactly $`c_h=P_h`$ nonconstant words, all with cutoff one in the chosen direction. Here $P_h$ denotes the pivotal count indexed from the chosen end. All requests for other indices using this direction have larger tree rank, and requests in the opposite direction stay away from this band. Write $`R_h`$ for the $`c_h`$ switch words and $`d_{h,i}`$ for their incidences. Choose them inside a single cylinder of words where both ordinary replacement branches vote zero. This requires only $`2jm`$ fixed positions. We justify the space and cost below.

Let $`M_J`$ denote the K3 total at weight $J$, $`T_{J,i}`$ its tree incidences and $`Z_J`$ the sum of its graph incidences in this direction. Use the generating polynomials of these indexed arrays, truncated after $H$. Write $A$ for the polynomials of counts by tree rank of words that win on any **nonempty** graph in this direction and $`A_i`$ for their tree incidences. On the empty graph remove exactly $`R_h`$ from these winners. With $`c(z)=\sum c_h z^h`$ and $`d_i(z)=\sum d_{h,i}z^h`$, set
```math
A=\frac{M+c}{(1+z)^Q},\qquad A_i=\frac{T_i+d_i}{(1+z)^Q}
\pmod {z^{H+1}}. \qquad (13)
```
These coefficients are integers since the divisor has constant term one.

**Compatibility.** The desired graph incidence sum has $`Z_0=0`$ and, by taking the difference between the two pins of a graph edge and summing over the edges,
```math
Z_{J+1}+Z_J=Q(M_J+c_J)\quad(0\le J\lt H).
```
The coefficient sequence of $`Qz(1+z)^{Q-1}A`$ satisfies the same recurrence. This proves agreement. Also $`\sum_i T_i=zM'-Z`$ and $`\sum_i d_i=zc'`$. Differentiate $`(1+z)^Q A=M+c`$ and multiply by $z$, which preserves the truncation. Substituting the graph incidence identity and cancelling $`(1+z)^Q`$ gives $`\sum_i A_i=zA'`$. Thus at rank $h$ the tree incidences sum to $h$ times the specified count.

## Space for all the integer adjustments

Compare (13) to the tree-only AND of the two [replaced votes](price.md#a-small-ordinary-replacement-for-every-seed), operating on the dual seeds in the zero direction. The dual original seed is also transitive, and a replacement for it is obtained by dualizing the ordinary replacement. The original and replaced ANDs have the same tree counts and incidences. Extending that tree-only answer over free graph bits contributes the factor $`(1+z)^Q`$.

The numerator discrepancies before division at index $h$ are bounded by the number of inputs of weight $h$ with a winning graph ballot, plus $`c_h`$. For any incidence the same bound works. Both terms vanish until at least $`e-1`$ on the one side, or $`w/2-1`$ on the zero side. In [the outer estimates](crossings.md#outer-allocation), the first term uses $`a=h`$ and the second uses $`a=h+1`$. Thus each of these discrepancies and the quota $`c_h`$ is bounded, for sufficiently large lengths, by
```math
\binom rh\exp(-.18Q)\quad\text{or}\quad \binom rh\exp(-.019w)
```
in the respective directions. The strict margins in those estimates absorb a factor two and polynomial changes of one in the tree rank.

After division the term carried from rank $`h-b`$ has an extra factor in absolute value, relative to the supply at $h$, of
```math
\binom{Q+b-1}b\frac{\binom r{h-b}}{\binom rh}
\le \frac{(2h)^b}{b!}.
```
Indeed $`Q+b\le 2(r-h)`$ in these bands. Only $`b\le .002Q`$ or $`b\le .0012w`$ can contribute respectively. The sum of the factors in each direction is bounded by $`\exp(.014Q)`$ or $`\exp(.010w)`$ eventually, using $`b!\ge(b/\exp(1))^b`$ at the largest index and multiplying by the number of terms. In particular every required change is an exponentially small fraction of its tree layer.

Use the [disjoint cylinder adjustments](price.md#exact-large-adjustments-with-a-polynomial-number-of-comparisons), starting from the replaced AND. Reserve the extra switch cylinder first, with its own distinct tag. Add a quota $`c_h`$ inside it to the selected set and hold those words fixed during repairs. Its incidences now determine $`d_i`$. All cylinders fix $`O(mj^2)`$ positions and have at least $`\binom rh\exp(-o(w))`$ completions whenever adjustments are needed. This follows by prescribing the bits successively, at cost at most $`O(\ln w)`$ in negative log probability per bit, since $h$ and $`r-h`$ are at least $`w/3`$. The exponentially small changes above, even multiplied by a polynomial, fit. Therefore the singletons for count adjustment and cross-branch exchanges for incidence adjustment give actual selected sets containing the switch words. All remaining selected words are constant acceptances.

Apply the construction independently from the other end and undo the dualization. At every remaining tree rank assign the prescribed nonconstant cutoffs to disjoint binary-code intervals and arbitrary constants elsewhere. This preserves the entire graph crossing sequence. The result has one graph cutoff on each actual tree word, on all ranks at once. The gate count is $`O(n^3)`$ per tree rank by the same cylinder comparisons and the replacement vote costs. There are $`O(n)`$ ranks. This prices the **ordinary** circuit, including any changes to the assignment of thresholds to tree words. The tag rules giving positivity for the crossing-only example were discarded.

The formal statement `nextPin` in [Quotas.lean](Quotas.lean) checks the recurrence comparison. The power-series inversions, estimates and choice of actual words are hand deductions. No conclusion about matching the central total or central tree incidences follows from the remaining crossing equalities.
