# The two full-closure prices

**PRODUCT · circuit · candidate.** Use [the fixed comparison](../../../../SPRINT.md#one-fixed-comparison) at `c060812c806717c8acbca153a2de1d39121b3dfc`. For each sufficiently large order $v$ fix the labelled four-regular Lift2 graph, address order, matching, requests, split link trees, constants and singleton charge on the first core vertex. There are $`P=16v`$ ports. Require zero error on both full closures with the gap free. Count each physical binary AND, OR and unary NOT once, including signed inputs and common producers, with free input nodes, constants, wires, depth and fan-out. Circuits are deterministic nonuniform. Put $`\ell=\log_2 P`$, $`L=\log_2\ell`$ and let $`16\le g\le\ell`$ be integral.

## Exact supplier at the prescribed scale

Use [the middle-interval problem (1)](../../reports/2026-12-29-044629-masks.md#the-sufficient-statement) at `1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2`. Take $`M=16P`$, $`h=g`$, $`m=M+2g`$. Fix a binary matrix $B$ of $m$ rows with $`2M`$ ordinary columns and mark $t$. The augmented matrix has full row rank. Every nonzero row combination and every nonzero dependence has weight above $`M/32`$. Every set $J$ of augmented columns has rank at least

```math
                   \min(m,|J|)-P-3g-\lceil3\sqrt M\rceil .
```

The only input is the mask $T$. The required bit on both signs is

```math
    [t\in\mathrm{span}(B_T)]\quad\text{for}\quad
        M\le |T|\lt M+g,\qquad g\le |T|-\mathrm{rank}(B_T)\le7g .
```

Use [the common circuit and sampling price (11)](laws.md#one-decision) with $`n=2M`$, $`a=M`$. It accepts no signs, weights, flags, bases, rank indices or advice. The proof covers all nullities and keeps every stated condition. Denote its physical price by $`S_0`$, to distinguish it from the block length. We get

```math
                S_0\le P^{7/2}2^{3g/2+O(\ell/L)}
                  \le P^{5+o(1)}=O(M^6)=o(P^6g^2).                    \qquad (14)
```

It is also $`o(M^4g^2)`$ for every $`g\le c\ell`$ with fixed $`c\lt1/3`$. At $`g=\lfloor\ell/3-\ell/\sqrt L\rfloor`$ the same little-oh conclusion holds since the exponent saving dominates the overhead. We have no fourth-power estimate from (14) at the entire width $`\lfloor\ell\rfloor`$.

## Raw selector and the direct circuit

Use [the port columns](../l3-interfaces/columns.md#the-forced-vector) at `f710864360bdd4f45e268026587e9a4e263757d2`. The column of a local tuple $z$ at vertex $i$ is $`c_i e_*+\sum_{e\ni i}e_{e,z_e}`$. In a coherent assignment the chosen columns sum to $`e_*`$ since every edge address cancels and the charge sums to one. This representation survives adding any permissions in the upward closure $U$. A common covering table defines a functional equal to its entries on the edge coordinates and one at the target. The prescribed local parities make every covered column evaluate to zero. The same holds after arbitrary deletions in the downward closure $V$. Consequently this one span calculation settles both full closures, including all residual disagreements.

Let $A$ be the port matrix. From raw weight $x$ select the integer $`\lfloor x/g\rfloor`$ among $`D=1+\lfloor P/g\rfloor`$ possibilities by a complete padded binary tree. At each depth combine the active-parent flags AND their positive midpoint weight tests by OR. Negate that single bit and distribute both outcomes gated by the parent flags. Empty upper ranges can have constant zero tests. Induction gives one active node per depth. The actual word on the NOT inputs is the padded binary expansion of $`\lfloor x/g\rfloor`$. Positive threshold tables, all selector gates, and leaf ORs enabling the first $`p_0=P-g\lfloor x/g\rfloor`$ identity permissions cost $`O(P^2)`$ in total. Append these to the raw mask, obtaining $S$ of weight $`y=x+p_0\in[P,P+g)`$ for the matrix $`A_*=\mathrm{diag}(A,I_P)`$ and target $`(e_*,0)`$. Identity coefficients in a representation are forced to zero. This preserves the answer.

Apply (11) directly to this fixed $`O(P)`$-row matrix with $`2P`$ positions. Because there is no nullity restriction we need just one invocation including its own positive threshold. The direct price is

```math
 \#\mathrm{NOT}=\lceil\log_2D\rceil,\qquad
 \mathrm{size}\le P^{7/2}2^{3g/2+O(\ell/L)}+O(P^2) .                  \qquad (15)
```

The [reviewed pair](../l3-review-projections/review.md) at `e19221cea2f5b9a84a12e56f9555f32cd008740c` can also be retained at its common scale $`g=\lfloor c_0\ell\rfloor`$ for sufficiently small fixed positive $`c_0`$ by [its price](../l3-projected-budget/budget.md#physical-circuit-cost) at `812d6c58bf954295bbc902deddfc45780f44b82a`. Share the very same leaf flags. If $F$ is the free-boundary report, $`Z_0`$ the zero-boundary report and $H$ the decision here, use $`F\land(Z_0\lor H)`$. On $U$ both $`F,H`$ hold and on $V$ both $`Z_0,H`$ fail. This costs two final gates and $`O(P^{7/2})`$ for the reports, with no additional NOT. For other widths (15) handles the entire host itself.

## Through the two grids

For completeness we also price [the required reduction](../../reports/2026-12-29-044629-masks.md#from-the-raw-word-to-two-intervals) with (14) as the sole supplier. This uses the same selector and padding. Write $`R=\mathrm{rank}(A)`$ and $`r=\mathrm{rank}((A_*)_S)`$. The supported kernel and complement-supported row space have dimensions $`d=y-r`$ and $`d'=R+P-r`$, respectively, by restricting columns or projecting the row space to $S$. These are proof quantities only. Use multiples $q$ of $g$ from zero through $P$, with $`T_q=R+q+2g`$.

* At complementary indices $`j=R+2g,R+3g,\ldots`$ through $`2P`$, use a matrix with kernel equal to the row space of $`A_*`$ and append $j$ fair rows with target $`e_1`$ there. Test the complementary mask. Take majority separately per index, then suffix OR over $`j\ge T_q`$. Dualize the whole positive calculation including constants to return the negation of that suffix on the complementary mask, using $S$ itself. The empty suffix gives guard one. If $`d'\le T_q-g`$, at each required index the map on the complementary space is injective and misses $`e_1`$ except with probability at most $`2^{1-g}`$ by union over its vectors. If $`d'\ge T_q+g`$, the last grid point $`j\le d'-g`$ is in the suffix and has $`g\le d'-j\lt2g`$. It is onto except with probability at most $`2^{-g}`$ by union over nonzero output forms. This hit kills the guard.
* On $S$ append $`l=\max(0,q-g)`$ fair rows with zero additional right side. For a feasible system use $`q=g\lfloor\max(0,P-r)/g\rfloor`$. Then $`d'\le T_q-g`$ and $`q\le d\lt q+2g`$. Either $`l=0`$ or $`d-l\ge g`$. Onto restriction to the supported kernel, failing with probability at most $`2^{-g}`$, lets a witness clear all extra rows and leaves nullity below $`3g`$. On infeasibility, every $q$ with $`d'\lt T_q+g`$ satisfies $`d\lt q+4g`$ and $`d-l\lt5g`$. The expected homogeneous count $`1+(2^d-1)2^{-l}`$ bounds the probability of nullity above $`6g`$ by $`2^{1-g}`$. Adding equations preserves infeasibility. Hence even in the guard gap the target majority must reject.

For each such call use lower weight $`a=P`$ or $`P-g+1`$, respectively on $S$ or its complement. Add $g$ always enabled zero columns and $`K=M-a-g`$ always enabled fresh units. Give every old and zero column and the mark independent uniform top parts absorbed by these units. Project to $m$ rows by a fair linear map and add $`F_0=2M-2P-g-K`$ independent disabled columns. For a fixed required case the enabled span with mark has dimension at most $`M+g`$. Projection preserves it except with probability $`2^{-g}`$ or less, putting the weight and nullity in the required intervals by adding exactly $g$ to the earlier nullity.

The [global checks](../../reports/2026-12-29-044629-masks.md#put-every-test-in-the-same-middle-interval) apply at $`M=16P`$. The units lose independence with probability at most $`2^{K-m}`$. Conditional on their images being independent, put them first by a basis change. Short dependence and row pattern union bounds are $`2^{M/3-K}`$ and $`2^{M/3+m-K-F_0}`$ by counting patterns through weight $`M/32`$ and using the top coordinates and disabled columns respectively. For a subset with $i$ units and $j$ other columns, the remaining top rectangle is fair of shape $`(K-i)\times j`$. Counting kernel subspaces bounds loss above $`\lceil3\sqrt M\rceil`$ anywhere by $`4\cdot2^{2M+1-\lceil3\sqrt M\rceil^2}`$. As $`m-K=a+3g\le P+3g`$, this gives the required ranks. Globally invalid draws can give fixed constant answers. The conversion error is at most $`3\cdot2^{-g}`$ eventually.

Including the grid stage, each required majority on the next odd number $`J\ge16P/g`$ of draws has failure at most $`2^J(8\cdot2^{-g})^{J/2}\le 2^{-4P}`$. Union over all indices and $`2^P`$ raw inputs fixes a single zero-error circuit. AND guards with target majorities and OR over guesses. There are $`O(D)`$ indices per grid and $`O(D)`$ tests per index. Positive triangular tables for all the majorities cost $`O(D^3)`$ and sharing suffixes uses $`O(D)`$ additional gates. Thus the price with the actual (14) is

```math
 \begin{aligned}
    \#\mathrm{NOT}&=\lceil\log_2D\rceil,\\[0pt]
    \mathrm{size}&=O(D^2(S_0+1)+D^3+P^2)\\[0pt]
        &\le P^{11/2}2^{3g/2+O(\ell/L)}/g^2+O(P^3)
         \le P^{7+o(1)}\lt P^8 .
 \end{aligned}                                                       \qquad (16)
```

The same optional pair can be added at its stated scale within this bound.

## Degree and saving

Both routes give $`\ell-\log_2 g+O(1)`$ NOTs. At $`g=\Theta(\sqrt\ell)`$ this is $`\ell-L/2+O(1)`$, at $`g=\Theta(\ell)`$ it is $`\ell-L+O(1)`$, and $`g=\lceil L\rceil`$ already saves $`\log_2 L-O(1)`$. Every slower diverging width gives the corresponding unbounded saving at the same fixed cap. These statements hold for all sufficiently large orders, with no subsequence restriction.

For $`g=\lfloor c\ell\rfloor`$ with $`0\lt c\le1`$, (15) fits every fixed degree $`a\gt7/2+3c/2`$. Thus every fixed degree **strictly above seven halves** suffices for the upper endpoint with a sufficiently small fixed fraction. In particular this includes the literal fourth power. At degree five one may take $`g=\lfloor\ell-\ell/\sqrt L\rfloor`$. For (16) replace $`7/2`$ by $`11/2`$. Full $`g=\lfloor\ell\rfloor`$ fits every degree above five directly and above seven via the grids. Neither (15) nor (16) removes its subexponential factor at equality of exponents.

Retain [induced packing, Index lifting with fixed alphabet](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/review.md) of size $`2^{32784}`$ and connected rational Tseitin degree. The lower bound $`\ell-L-O_a(1)`$ therefore matches the candidate direct upper bound at each fixed $`a\gt7/2`$. Already the [reviewed image result](../l3-review-images/review.md) at `ae8e3b973120a86cd4d12ca768dcaa5a0c3fa39a` attains the endpoint above four, in particular at eight, ruling out both proposed larger unrestricted lower bounds there. The [all-budget comparison](../../reports/2026-12-29-060129-all-budgets.md) at `2cd77b35735d073d26a4baed67292c2fa33af270` uses a separate enlargement argument. This work sharpens a physical upper price. It adds no lower premise and provides no independent review.
