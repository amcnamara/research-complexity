# The transfer at the price of the entire decision

**GUARD · reuse · candidate.** This checks the application of [the middle-mask argument (1)–(2)](../../reports/2026-12-29-044629-masks.md#the-sufficient-statement) at `1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2` to [the prices (27)–(29)](price.md). It is a conditional use of that argument. Write $`P=16v`$, $`\ell=\log_2 P`$, $`L=\log_2\ell`$, $`16\le g\le\ell`$ integral and diverging, $`M=16P`$, $`h=g`$ and $`m=M+2g`$. Require size at most $s$ on **each** matrix in (1). This includes all the gates used in mixing, selecting or aggregating on masks. There are no other inputs.

## Both closures through one circuit

Freeze [the comparison](../../../../SPRINT.md#remaining-work-in-lift3-dec28) at `c060812c806717c8acbca153a2de1d39121b3dfc`, with all Lift2 constants, ordered split graph, link trees, matching, requests and singleton charge at the first core vertex. For the [port matrix](../l3-interfaces/columns.md#the-forced-vector) $A$ use binary columns

```math
                    c_i e_*+\sum_{e\ni i} e_{e,z_e}
```

at stars $z$ of vertex $i$. A coherent edge-address row sums to $`e_*`$ by cancellation and the singleton charge, so every superset has that target in span. On a covering word the common two-entry parity tables with a one on the target give a functional killing all enabled columns. This continues to hold on every subset. Thus a span decision on the original raw ports covers both whole closures including their entire residual disagreement. The construction below computes this decision on all words.

Write $`R=\mathrm{rank}(A)`$. At raw weight $x$ enable $`p=P-g\lfloor x/g\rfloor`$ leading units in $`A_*=\mathrm{diag}(A,I_P)`$, with target $`\tau=(e_*,0)`$. Padding does not change feasibility since the new coefficients must be zero. The selected set $S$ has weight $`y=x+p\in[P,P+g)`$. The other weight lies in $`[P-g+1,P+1)`$. For $`r=\mathrm{rank}((A_*)_S)`$, the kernel supported in $S$ and row space supported in $`\bar S`$ have respective dimensions

```math
              d_0=y-r,\qquad d_1=R+P-r .
```

Indeed projection of that row space to $S$ has rank $r$. The latter dimension includes all the padding, including when no unit was enabled.

Take guesses $`q=0,g,\ldots,g\lfloor P/g\rfloor`$, put $`T_q=R+q+2g`$ and $`l=(q-g)_+`$. The two kinds of tests below tolerate arbitrary answers at nullity above $`6g`$. Draws are fixed later for all words.

* For the **complementary guard**, choose a matrix whose kernel is the row space of $`A_*`$. On $`\bar S`$, append the first $j$ rows of a random binary matrix with independent fair entries, with right side zero on the old rows and $`e_1`$ on the new ones. Use $`j=R+2g,R+3g,\ldots`$ through $`2P`$. Take a majority at **each** index. Form the suffix OR for $`j\ge T_q`$, empty OR zero. Use its positive dual on $S$ by swapping gates and constants, thus negating the OR on the complementary mask. If $`d_1\le T_q-g`$ and the suffix is nonempty, failure of injection on that space through $`T_q-1`$ rows costs at most $`2^{1-g}`$ per draw. A hit at $`T_q`$ costs at most $`2^{-g}`$ by summing over vectors and is required for any later hit. So all required majorities reject and the dual passes when correct. For $`d_1\ge T_q+g`$ the last grid point $`j\le d_1-g`$ belongs to the suffix. Surjectivity there costs failure at most $`2^{-g}`$ by summing over nonzero output functionals. Success gives a hit of nullity in $`[g,2g)`$, enough to block the guess.
* For the **target** append $l$ independent fair rows to $`A_*`$ on $S$ with right side zero following $\tau$. At $`q=g\lfloor(P-r)_+/g\rfloor`$ the guard must pass, $`q\le d_0\lt q+2g`$ and a feasible solution can be adjusted to the new rows by a kernel vector except for probability at most $`2^{-g}`$. Indeed $l$ is zero or $`d_0-l\ge g`$ so the restriction is onto with that guarantee. Nullity is then below $`3g`$. On infeasibility any guess that need not be blocked has $`d_1\lt T_q+g`$, hence $`d_0\lt q+4g`$ and $`d_0-l\lt5g`$. The new homogeneous solution count has expectation $`1+(2^{d_0}-1)2^{-l}`$, so the chance of nullity above $`6g`$ is at most $`2^{1-g}`$. Appending rows always preserves infeasibility.

The last argument treats guesses even in the guard's indeterminate interval. Relying on one test at the correct guess alone would leave false positives uncontrolled.

## Why only (1) is needed

Each test has $`2P`$ ordinary columns, a nonzero target and active weight in $`[a,a+g)`$ for $`a=P`$ or $`P-g+1`$. Add $g$ active zero columns and $`K=M-a-g`$ active units in a fresh top summand. Give all old columns, the zero columns and the target independent fair top parts. The units absorb these parts. The rank grows by $K$, weight moves into $`[M,M+g)`$, nullity grows by exactly $g$ and the answer stays fixed. A uniform map to $m$ rows is injective on the active span together with the target for a fixed mask except with probability at most $`2^{-g}`$, since its dimension is at most $`M+g`$. Append $`F=2M-2P-g-K`$ independent uniform disabled columns. Nullity $`0`$ through $`6g`$ before conversion now gives the full required range $`g`$ through $`7g`$ on a successful draw.

To check admissibility, loss of the units costs at most $`2^{K-m}`$. Condition on the map injective there, writing their images as the first $K$ units. The remaining columns including the target have independent uniform top parts conditional on that map. This conditioning is on the units only, before any demand for injectivity on the other enabled columns. The number of short patterns through weight $`M/32`$ is below $`2^{M/3}`$ as in [the matrix estimate](slices.md#uniformity-after-partial-assignments). Vanishing short nonempty column sums thus cost at most $`2^{M/3-K}`$. A short row pattern on the units and disabled columns costs at most $`2^{m-K-F+M/3}`$ after summing over patterns and all nonzero functionals with each unit pattern. Here $`m-K-F=-M+2P+3g`$. This includes rank failure. For a subset with $u$ units and $v'$ other columns the projected top rectangle after removing the units is uniform of shape $`(K-u)\times v'`$. With $`b=\lceil3\sqrt M\rceil`$ the subspace estimate used in (3) costs $`4\cdot2^{2M+1-b^2}`$ for **any** subset to lose more than $b$ from $`\min(K,u+v')`$. Since $`m-K=a+3g\le P+3g`$, this checks the last rank condition. All are conditions on the augmented matrix. Discarding a bad matrix by substituting a constant is a choice at construction time. With injection for the fixed input the conversion costs at most $`3\cdot2^{-g}`$ error per required bit.

## Fixing the draws and counting physical gates

At each required index and word the error per draw is therefore at most $`8\cdot2^{-g}`$. Take the least odd $B$ at least $`16P/g`$. Independent repetitions give majority failure at most

```math
               2^B(8\cdot2^{-g})^{B/2}\le2^{-Bg/4}\le 2^{-4P}.
```

A union over $`2^P`$ words and $`O(D)`$ indexes with $`D=1+\lfloor P/g\rfloor`$ fixes one family of successful choices. Each required bit uses one right side. The positive dual includes the majority and all constants including padding. No complemented raw inputs are supplied. AND each guard with its target majority and OR over the guesses. All masks, matrices and repetitions are fixed by the construction except for mask permissions derived from actual inputs.

Compute the $P$ raw threshold bits by the positive triangular recurrence. Determine $`\lfloor x/g\rfloor`$ by a binary decision tree, padding to the next power of two. At each depth OR the midpoint thresholds gated by their active parent signals. There is one active parent. A single NOT of that OR supplies the other branch for routing at this depth. The active leaf sets all padding bits by prefix ORs. Share this selector across all tests.

There are $`O(D^2)`$ calls, $`O(D)`$ triangular majorities of cost $`O(D^2)`$ each, shared suffix ORs and the selector with thresholds. Counting every physical binary AND or OR and unary NOT once, including shared producers and input negations, with free inputs, constants, fan-out, wires and depth, gives the deterministic nonuniform bound

```math
 \lceil\log_2 D\rceil=\ell-\log_2 g+O(1)\quad\text{NOTs},\qquad
 O(D^2(s+1)+D^3+P^2)\quad\text{total}.                         \qquad (30)
```

At $`s=O(M^6)`$ this is $`O(P^8/g^2)`$. At the sampled price $`O(M^6g^{4/3})`$ it is $`O(P^8/g^{2/3})`$. In general $`s=o(P^6g^2)`$ gives $`o(P^8)`$, hence below the **literal** cap eventually. The constants include $`16^6`$. A bound $`O(P^6g^2)`$ without a small coefficient need not fit. Widths of order $`\sqrt\ell`$ and $\ell$ respectively give $`\ell-L/2+O(1)`$ and $`\ell-L+O(1)`$. Slower divergence still saves $`\log_2 g-O(1)`$. If $`s=O(M^b)`$ for fixed $b$, every fixed degree above $`\max(3,b+2)`$ works. If available only on a subsequence of the prescribed orders the gain is confined to it. A restricted mask supplier gives this conclusion only with a proof that all required calls fall in its restriction.

The separately [reviewed positive trial](../l3-review-middle/review.md#paying-once-for-the-repetitions) is now available. [The actual counted costs](paid.md#both-full-closures-and-fixed-degrees) use (30) with whole exact suppliers and also give a version with the trial randomness included in the grid repetitions. The [class obstructions](linear.md) concern restricted implementations of the universal supplier. They imply no host lower bound. On this family the [three lower premises](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing) of induced packing at the prescribed scales, full Index lifting at $`2^{32784}`$ and connected odd rational Tseitin degree, together with the reviewed upper construction, give $`K_a(P)=\ell-L+O_a(1)`$ at each fixed $`a\gt5`$.
