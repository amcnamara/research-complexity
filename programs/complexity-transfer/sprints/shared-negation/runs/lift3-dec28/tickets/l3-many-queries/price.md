# Price of each stage and implications at the fixed ports

**PRODUCT · circuit · candidate.** There are two separate calculations. The [new exchange (6)](refresh.md) is restricted. For the full host I use the existing unrestricted-nullity candidate, with its actual width cost. Neither the restricted upper bound nor the outage lower bound is used as an unconditional price for a full scan.

## What would move the degree

Take $`u=\lceil\log_2(n+2)\rceil`$, $`\omega=\log_2 7`$, $`S=2^{\lfloor\sigma\log_2 n\rfloor}`$ with $`1/2\lt\sigma\lt1`$, and $`p=2^{64}S`$. Use the [constant rate version](average.md#a-sharper-scale-with-a-constant-rate-code) of (6). The old product code gives the same powers with $`2^{O(u/\log_2 u)}`$ overhead instead of $`2^{O(\sqrt u)}`$, by enlarging the outer trial count by a subpower factor to allow the smaller exceptional budget. Indeed for the old budget the failure tail from the vertices is at most $`2^{-\Omega(E_*\log n)}`$ by independence, and $`S/E_*=2^{O(u/\log_2 u)}`$.

For $`F=\Theta(n/S)`$ independent trials in the constant rate version, the exponential tail in $S$ is sufficient. Take the constant so that $`2^F`$ times the fixed-input failure probability to power $`F/16`$ is below $`2^{-2n}`$ for one mark, and fix the wiring by union over masks. There are $`O(n/S)`$ global refreshes per trial. The **whole charge for these refreshes** under the rank hypothesis is

```math
     2^{O(\sqrt u)}
         \left(n^3S^{\omega-2}+n^2S^2+n^3\,2^g\right).                \qquad (14)
```

The first term shares translations of different requests. The second includes certification and scalar recovery on the short list. Only the third retains $`2^g`$ from the individual label reads and writes. At a single refresh the common-law [direct scalar scheme](../l3-common-laws/laws.md#physical-price-of-the-producer) charged $`p^2n S 2^{2g+O(\sqrt u)}`$ for the responses alone. Counting (6) per version and name gives $`2^{O(\sqrt u)}(S^{\omega-1}+S^3/n+S2^g)`$ for **all** labels. In contrast the [joint full change](../l3-joint-operands/width.md) has a charge of order $`S^2\,2^{g+O(\sqrt u)}`$ in this accounting per version and name. Thus even the part of (6) linear in the number of labels saves a factor $S$ before overheads. The fast product itself does not pay $`2^g`$. These compare upper estimates in different regimes. For $`g\le c\log_2 n`$ with fixed $`0\lt c\lt\sigma`$ the new exchange saves a fixed power over $`S^2`$ per receiving name. It gives no such estimate from (6) when $`2^g\ge S`$.

Two missing implications matter to the **total** price.

1. A sound exchange at (14) must also handle every active slot with true rank larger than the index, while giving exact answers at the true slots. The [rank-one excess](law.md#a-genuine-conflict-at-the-same-rank-index) defeats a single unindexed inverse. The positive scalar law test by itself repeats the evaluation on each sender. The [averaged obstruction](average.md) excludes a fixed bank with the specified survival and mixing rules even on true ranks. Neither obstruction applies to general positive nonlinear correction.
2. The ordinary updates of the scan still cost up to $`n(S+n/S)2^{g+O(\sqrt u)}`$ per position **per version**, from the boundary, shrinking future bits and group symbols of each name. Summed over $`Fp=\Theta(n)`$ versions and $n$ positions this gives $`n^3(S+n/S)2^{g+O(\sqrt u)}`$. For $`\sigma\gt1/2`$ that estimate already misses the goal. It would suffice to use short local renewals at amortized cost $`n^2 2^{g+O(\sqrt u)}/S`$ per version per position, including **maintaining and converting** the long boundary, preparing the short lists, all ordinary tests and renewing the shrinking string. No charge of (6) every $`n/S`$ positions is allowed by this estimate. It uses only one such exchange per $S$ positions. Initial and terminal dense reads at the old single-position price fit (14) after multiplying by $`Fp`$, since $`S\le n`$. The positive threshold tables, outer and inner majorities cost $`O(n^2+Fp^2+F^2)`$.

If these two assertions held with the original per-mask probability, activation and slot guarantees, for $`g\le(c+o(1))\log_2 n`$ the resulting degree before vanishing losses would be at most

```math
               \max\{4-\sigma+c,\ 3+(\omega-2)\sigma,\space
                           2+2\sigma,\ 3+c\} .                       \qquad (15)
```

For $`0\le c\lt1/(2(\omega-2))-1/2`$ take $`\sigma=(1+c)/(\omega-1)`$. This lies between one half and $`1/(2(\omega-2))\lt3/4`$. The first two terms coincide and dominate the other two. This gives $`4+c-(1+c)/(\omega-1)\lt7/2`$, including the limit $`4-1/(\omega-1)\approx3.447`$ at sublogarithmic width. Thus the two missing assertions would suffice for the direct endpoint at **each fixed degree above that limit**, by taking a small fixed positive fraction of logarithmic width. This is a conditional consequence. The price would also improve through the two grids by the same exponent difference. The tile variant under further name loss replaces $`\omega-2`$ in the second term by $`1-\tau(3-\omega)`$ and requires separate repair of all lost tiles before any such implication.

## Actual available full supplier

Use [the unrestricted joint construction (35)](../l3-joint-operands/uniform.md) at `51fcfb0739894d179b2a5ac46c5fc8c55c6cbf0a`. The [parallel scalar result](../l3-scalar-queries/result.md) at `01074531ff909ccfad8bd0d44a22692da372d39e` states the same price here. They are candidate results. At $`S=\Theta(\sqrt n)`$ they pay for the full changes at every global refresh and the original local updates at every position. Specifically the price at this scale is bounded by

```math
       2^{g+O(\sqrt u)} Fp\left(n^2(S+n/S)+(n/S)nS^2\right)
              \le n^{7/2}2^{g+O(\sqrt u)} .
```

The guards, amplification and endpoint tests are included. These arguments keep label information during the change. They require neither a true-rank oracle nor the fast product here.

Use exactly [the fixed conditions (1)](reachable.md#scales-and-the-promise) at $`M=16P`$, $`h=g`$, $`m=M+2g`$, $`n=2M`$, $`16\le g\le\ell=\log_2P`$, $`L=\log_2\ell`$. The full-rank, both support and all-subset promises on the augmented matrix are unchanged. On the mask alone require membership of $t$ on both signs in the stated weight and nullity intervals. The cited circuit takes only these positive inputs, with no bases, weights, flags, supplied signs or other observation. It works on this entire interval at arbitrary nullity. Its **actual supplier size** $s$ satisfies

```math
            s\le P^{7/2}2^{g+O(\sqrt\ell)}
             \le P^{9/2+o(1)}=O(M^6)=o(P^6g^2) .                     \qquad (16)
```

## Both closures with the original selector

Keep [the fixed Lift2 comparison](../../../../SPRINT.md#one-fixed-comparison) at `c060812c806717c8acbca153a2de1d39121b3dfc`. For every sufficiently large order $`v_0`$ the labelled four-regular graph, order, matching, requests, link splits, constants and singleton charge on the first core vertex are fixed before the circuit. There are $`P=16v_0`$ raw permissions. Count every physical binary AND, OR and unary NOT once, including common work and input complements. Inputs, constants, wires, depth and fan-out are free. The circuit is deterministic nonuniform with zero error on the two full closures and a free gap.

Use the [port columns](../l3-interfaces/columns.md#the-forced-vector) $`A_{i,z}=c_i e_*+\sum_{e\ni i} e_{e,z_e}`$ and target $`e_*`$. On a coherent address row the columns sum to the target by cancellation and odd total charge. Every superset stays feasible. On a covered word the common edge table and value one at the star give a functional zero on every column by the parity rule and one on the target. Every subset stays infeasible. This handles all residual disagreements as well.

For raw weight $x$, use $`D=1+\lfloor P/g\rfloor`$ here for the number of bins. A positive triangular threshold table gives all tests on $x$. Run a binary search on the bin index padded with empty upper leaves. At each level take the OR of the midpoint tests gated by their active parents, negate this single result once, and route the two results with the parent flags. By induction there is exactly one active node. The actual NOT-input word is the padded binary representation of $`\lfloor x/g\rfloor`$. Enable the first $`P-g\lfloor x/g\rfloor`$ identity columns of $`A_*=\mathrm{diag}(A,I_P)`$ as well as the original mask. The new mask $X$ has weight $`y\in[P,P+g)`$ and the extra coefficients at target $`(e_*,0)`$ must be zero. Total selector and padding cost is $`O(P^2)`$.

At arbitrary nullity one invocation on $`2P`$ columns now suffices. This direct price is $`P^{7/2}2^{g+O(\sqrt\ell)}+O(P^2)`$. At the small common logarithmic fraction of the [reviewed pair](../l3-review-projections/review.md), sharing the same selector, one can also keep the free report $`F_0`$ and zero report $`Z_0`$. Use $`F_0\land(Z_0\lor H)`$ with this full decision $H$. On the upward closure both $`F_0,H`$ hold, and on the downward closure both $`Z_0,H`$ fail. The [additional price](../l3-projected-budget/budget.md#physical-circuit-cost) is $`O(P^{7/2})`$ and two combining gates, with no new NOT. At other widths $H$ suffices independently.

## Using only promised calls

Check the [two grids](../../reports/2026-12-29-044629-masks.md#from-the-raw-word-to-two-intervals) at `1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2`, as in [the earlier return](../l3-common-laws/host.md#through-the-two-grids). Write $`R=\mathrm{rank}(A)`$, $`r=\mathrm{rank}((A_*)_X)`$, $`d=y-r`$ and $`d'=R+P-r`$. These last two dimensions are the supported kernel and the complement-supported row space by restriction to $X$. None is input advice. For each $q$ a multiple of $g$ in $`[0,P]`$, use threshold $`T_q=R+q+2g`$.

* The complementary system has kernel the row space of $`A_*`$. Test on the complementary mask after adding $j$ fair rows with target the first unit there and zero elsewhere, at $`j=R+2g,R+3g,\ldots`$ through $`2P`$. Use majorities per index. Dualizing the suffix OR for $`j\ge T_q`$, including constants, computes its negation directly on $X$. For $`d'\le T_q-g`$ each required map on that supported space is injective and misses its target except with probability at most $`2^{1-g}`$, by testing all vectors. The guard therefore passes with correct majorities. An empty suffix already passes. For $`d'\ge T_q+g`$ the last grid index at most $`d'-g`$ is in the suffix. The excess is in $`[g,2g)`$ and the image is onto except with probability at most $`2^{-g}`$ by testing nonzero forms. This hit kills the guard.
* On $X$ append $`l=\max(0,q-g)`$ fair rows with zero additional target. In the feasible case take $`q=g\lfloor\max(0,P-r)/g\rfloor`$. Then $`d'\le T_q-g`$ and $`q\le d\lt q+2g`$. For $`l\gt0`$ the map on the supported kernel is onto except with probability $`2^{-g}`$ or less. A solution can clear the new rows, with nullity below $`3g`$ even when $`l=0`$. In the infeasible case each $q$ not already killed satisfies $`d'\lt T_q+g`$ and hence $`d\lt q+4g`$. As $`d-l\lt5g`$, the expected homogeneous count $`1+(2^d-1)2^{-l}`$ bounds the chance of nullity above $`6g`$ by $`2^{1-g}`$. Infeasibility persists. This covers the guard gap.

For a required draw the old lower weight $a$ is $P$ or $`P-g+1`$, with nullity from zero to $`6g`$. Add $g$ enabled zeros and $`K=M-a-g`$ enabled fresh units. Add fair independent tops to the other columns, zeros and mark, absorbed by these units. Project by a fair linear map to $m$ rows. The enabled space with mark has dimension at most $`M+g`$ so is preserved except with probability at most $`2^{-g}`$. This puts the weight in $`[M,M+g)`$ and adds $g$ to nullity. Fill out with $`F_1=2M-2P-g-K`$ independent disabled columns.

The unit failure probability is at most $`2^{K-m}`$. Otherwise put those images first by a basis change. A union over patterns of weight at most $`M/32`$ gives dependence failure at most $`2^{M/3-K}`$ by the tops and row failure including rank at most $`2^{M/3+m-K-F_1}`$ by the units and fillers. With $i$ units and $j$ other columns the remaining top rectangle is fair of shape $`(K-i)\times j`$. Counting subspaces in its smaller kernel and taking all subsets gives loss over $`\lceil3\sqrt M\rceil`$ with probability at most $`4\cdot2^{2M+1-\lceil3\sqrt M\rceil^2}`$. Indeed a fixed kernel subspace of dimension $b$ costs $`2^{-b\max(K-i,j)}`$ and there are at most $`4\cdot2^{b(\min(K-i,j)-b)}`$ of them. Now $`m-K=a+3g\le P+3g`$. Invalid global draws can return constants. This verifies all three conditions and gives total error per required draw at most $`8\cdot2^{-g}`$ eventually, including the grid stage.

Use the next odd $`J\ge16P/g`$ draws at each index. Majority error is at most $`2^J(8\cdot2^{-g})^{J/2}\le2^{-4P}`$ for $`g\ge16`$. Union over indices and all $`2^P`$ masks fixes the wiring, without asserting any accuracy on unnecessary calls. AND guards with their target majorities and OR the results. The two grids each have $`O(D)`$ indices, $`J=O(D)`$, and triangular majority tables cost $`O(D^3)`$ in all. Share the suffixes. Substitution of (16) gives

```math
  \begin{aligned}
     \#\mathrm{NOT}&=\lceil\log_2D\rceil=\ell-\log_2 g+O(1),\\[0pt]
     \mathrm{size}&=O(D^2(s+1)+D^3+P^2)\\[0pt]
         &\le P^{11/2}2^{g+O(\sqrt\ell)}/g^2+O(P^3)
          \le P^{13/2+o(1)}\lt P^8 .
  \end{aligned}                                                       \qquad (17)
```

The direct size is at most $`P^{9/2+o(1)}\lt P^8`$ with the same NOT count. The optional pair fits either price in its stated regime.

## Fixed degrees

At width $`\Theta(\sqrt\ell)`$ the upper count is $`\ell-L/2+O(1)`$. At $`\Theta(\ell)`$ it is $`\ell-L+O(1)`$. Every slower divergence, including $`g=\lceil L\rceil`$, gives the unbounded $`\log_2 g-O(1)`$ saving. These conclusions apply for all sufficiently large orders without any subsequence qualification. For $`g=\lfloor c\ell\rfloor`$ with $`0\lt c\le1`$ the full estimates give every fixed degree strictly above $`7/2+c`$ directly and $`11/2+c`$ through (17). Thus the endpoint is obtained with a small fixed fraction at every degree above $`7/2`$ or $`11/2`$, respectively. At the fourth power directly take $`g=\lfloor\ell/2-\ell^{3/4}\rfloor`$. At degree $`9/2`$ directly and $`13/2`$ through the grids take $`g=\lfloor\ell-\ell^{3/4}\rfloor`$. There is no claim at the exact base degrees $`7/2`$ and $`11/2`$ from these estimates.

Keep [induced packing, Index lifting at the fixed alphabet](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/review.md) of size $`2^{32784}`$ and connected rational Tseitin degree. The original $`\ell-L-O_a(1)`$ lower bound remains. At degree eight even [the reviewed image argument](../l3-review-images/review.md) already gives the rival upper endpoint, so neither larger proposed unrestricted lower bound can hold there. [The review of projection sharing](../l3-review-sharing/review.md) at `32caac989876363cf7284d1ffa17d79a2432ab55` gives the endpoint at every fixed degree above $`15/4`$. The lower bound on mixed products here concerns a restricted stage. It adds no NOT lower bound, and the new fast price gives no independent improvement to the full-host exponent without both missing implications.
