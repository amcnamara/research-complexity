# Total positive price and the two port decisions

## Theorem

For any fixed $`O(n)`$-row binary matrix $B$ with $n$ columns, a fixed mark and one interval of $g$ consecutive weights, $`1\le g\le\log_2 n`$, one deterministic nonuniform binary AND/OR circuit on the permissions alone decides membership of the mark in the enabled span, for **all** masks in the interval. Enabled nullity is unrestricted. The total physical size is at most
```math
                         n^{10/3}2^{g+O(\sqrt{\log_2 n})}.              \qquad (15)
```
This candidate uses the [grouped change](bridge.md), its [network composition](outer.md), [sufficient endpoint estimates](endpoints.md) and the [scan](scan.md). All are parts of this proof. In particular a verdict on just the old one-level theorem would not verify (15).

## Charge the physical operations

Keep $`u,s,S,p,\Pi`$ from [the local setting](section.md#setting). The following are costs of one outer trial, prior to fixing. In every table step the affine operations and protected routing cost one factor $`2^q`$ up to polynomial factors in $u$ per data bit. The number of auxiliary choices is at most $`2^{d+1}`$. Thus $`\Pi`$ suffices for the width, including all the list, map and branch votes. We charge the count and rank guards, both signs of every computed observation, and all possible slots.

* At one ordinary position, for one fine version, the cost is $`\Pi O(ns)`$. There are $`O(n)`$ table additions per branch, including one common dense correction and one further addition per name, with $`O(s+n/S+S/s)=O(s)`$ fields. The one-hot indices select the bands of the next row of $`P_j`$ and all linear labels in $`u^{O(1)}O(ns)`$ gates. To evaluate that row on **all** center unit names, for each rank only $`O(s)`$ coefficients can be nonzero, and for each unit the possible ranks are in an interval of length $`O(s)`$. Form either sign by OR over the appropriate ranks, using prefix and suffix ORs for the outside zeros. This costs $`O(ns+n)`$, with no factor $S$. For the test mark, auxiliary columns and incoming vector in center coordinates use selected fixed constants on the relative frame, at $`O(ns)`$ per vector. Bits of translated encoded groups of the incoming column are fixed for each rank and relative offset, so lookup across all offsets costs $`O(ns)`$ as well. The move of each offset to its successor has at most two positions, since changing rank by one changes the first group by at most one. Positive gates on the rank flags supply both selectors, including padding. There is no evaluation of a long basis matrix on each stored name at every input. Counts and suffix thresholds can be shared at $`O(n^2)`$ total size. Initialization and final tests fit the ordinary bound per version.
* At a small block start the [local vote and exchange](paths.md#transport-inside-a-group) cost $`\Pi O(ns^3)`$ per center. Include matching index flags, selection of two aligned code groups and decoding. Even the direct choice of the desired $s$ literal positions from at most $`2s`$ possibilities costs $`O(s^2)`$ per name and label per version, within this price.
* At a large block start over **all** centers use (9), at price $`\Pi O(n s^5)`$. Both [name conversions](scan.md#convert-the-names-before-and-after-a-large-exchange) cost $`\Pi O(n S s)`$ per fine version. So do the preparation and final compression of (14), including their rank lookups. There are $`p^2=O(s^2)`$ versions, so the same $`\Pi O(n s^5)`$ total covers them. This calculation includes transporting the next entry data on each coarse edge. No outside supplier of a full bank of code symbols is assumed.

With $n$ inputs, $`\lceil n/s\rceil`$ small block starts and $`\lceil n/S\rceil`$ large ones, all terms fit
```math
 \Pi O\left(n p^2 n s+\frac ns p n s^3+\frac nS n s^5\right)
                         =\Pi O(n^2s^3).                               \qquad (16)
```
The sum counts the two different kinds of renewals even at coincident block starts.

## Fix the choices after proving the tails

For one fixed mask the common data failure is at most $`4(n+1)2^{-S/4}`$. Conditional on good common data, the events defining structural center failures use independent center choices and have the bound after (12). Conditional on those choices, the failures of the directed changes between good centers use independent interior choices as in (6). Thus by (8) the entire trial fails with probability at most $`2^{-\Omega(S/u^4)}`$. No independence of responses is claimed. The same exceptional sets cover all physical steps of this trial. In particular, one must not count each of the $p$ fine versions of a failed center as a separate independent failure.

Use the least odd $`F\ge16 n u^5/S`$ independent full trials. For sufficiently large $n$ the error per trial is at most $`2^{-S/u^5}`$. For a fixed required mask, strict majority errs with probability at most $`2^{F-SF/(2u^5)}\le2^{-2n}`$. Union over at most $`2^n`$ masks fixes all choices. There are $`Fp^2=O(nu^5)`$ physical versions, and the majorities of fine versions, centers and trials cost $`O(Fp^3+Fp^2+F^2)`$ even with quadratic votes. Thus (16) gives
```math
                 \Pi O(n^3s^3/S)=\Pi O(n^3 s),
```
which proves (15). Neither masks nor the successful trials are advice.

## Exact central promise and fixed closures

Use [the specified problem (1)](../../reports/2026-12-29-044629-masks.md#the-sufficient-statement) at `1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2` on [the fixed family](../../../../SPRINT.md#one-fixed-comparison) at `c060812c806717c8acbca153a2de1d39121b3dfc`. Write $`P=16v`$, $`\ell=\log_2 P`$, $`L=\log_2\ell`$, $`M=16P`$, $`h=g`$, $`16\le g\le\ell`$ integral and growing, $`m=M+2g`$. The fixed augmented matrix $`[B\mid t]`$ has $m$ rows, $`2M`$ ordinary columns, full row rank, every nonzero row combination and dependence of weight above $`M/32`$, and rank on every $J$ at least $`\min(m,|J|)-P-3g-\lceil3\sqrt M\rceil`$. On $`M\le |T|\lt M+g`$ and $`g\le |T|-\mathrm{rank}(B_T)\le7g`$, take $`n=2M`$. The total positive supplier cost on the mask alone is now bounded by
```math
          s_{\rm supp}\le P^{10/3}E,\qquad E=2^{g+O(\sqrt\ell)} .
```
This is at most $`P^{13/3+o(1)}=O(M^6)`$, with **both signs** required and all tests and votes included. This use of the theorem leaves all three matrix conditions unchanged.

Fix Lift2's labelled graph, constants, orders, link trees, matching and singleton charge at the first core vertex before choosing circuits. For each vertex tuple take the column having its charge on the mark coordinate and one on the selected address coordinate of each incident edge. Denote this port matrix by $`A_0`$. A coherent row sums to the mark unit, so every superset accepts. On any common two-entry parity table word the functional having value one on the mark unit and the indicated table entries on the edge coordinates kills every enabled column. It also kills every subset, so the negative closure rejects.

For raw weight $x$ allow the first $`P-g\lfloor x/g\rfloor`$ of $P$ padding columns. Pay $`O(P^2)`$ for positive thresholds. Identify the interval using a complete binary search padded to a power of two on $`D=1+\lfloor P/g\rfloor`$ leaves. At each level compute right children by midpoint thresholds on the unique active parent and share a single NOT of the OR of right children to form the left children. Out-of-range thresholds are false. Cumulative leaf flags give all the padding permissions. The resulting weight is $`P+(x\bmod g)`$. Total selector work after thresholds is $`O(D)`$ including NOTs. On both transfers use only
```math
                         k\le\lceil\log_2 D\rceil
                             =\ell-\log_2g+O(1).                        \qquad (17)
```

* With arbitrary nullity the padded matrix $`[A_0\mid0]`$ leaves every answer unchanged. Apply (15) once with $`n=2P`$. The complete price is $`P^{10/3}E+O(P^2)`$ up to the constants in $E$, at most $`P^{13/3+o(1)}`$.
* With only the specified central guarantee, zero padding need not be in the class. Use [the two-sign reduction](../l3-joint-operands/transfer.md#with-only-the-promised-central-conclusion) at `bd2be159b5ffb268ebbd1239cb7f2c99da0397fe`. To recall the checks, pad by identity columns instead. At enabled rank $`r_0`$ set $`z=P-r_0`$. The supported kernel and complementary supported row space have dimensions $`z+(x\bmod g)`$ and $`\mathrm{rank}(A_0)+z`$. For every guess $`q'`$ on the grid $`0,g,\ldots,g\lfloor P/g\rfloor`$ append $`\max(0,q'-g)`$ random rows on the target side. Guard it by the complemented suffix of the opposite tests starting at dimension $`\mathrm{rank}(A_0)+q'+2g`$. On a positive, rounding $`\max(0,z)`$ down to the grid leaves an adjustable target witness with remaining nullity below $`3g`$, and the guard passes, except for the per-index errors in the linked proof. On a negative, either a complementary test with at least $g$ dimensions of surplus forces the guard to fail or the target's original nullity is below $`q'+4g`$, leaving nullity at most $`6g`$ except for the indicated error. No appended equations can create a positive. The [completion](../l3-covered-bases/transfer.md#bring-every-call-to-1) adds exactly $g$ to each required nullity on success, sets the weight in the central interval and supplies the three global tests. All globally invalid draws are replaced by constants. Per required index the error is at most $`9\cdot 2^{-g}`$ per draw. The least odd number of draws at least $`16P/g`$ gives per-index error at most $`2^{-4P}`$, enough to fix every index for every raw input. Dualize the complementary circuits on the padded mask by swapping AND, OR and constants including the votes. Share suffix ORs, then join guarded target answers. This costs
```math
        O(D^2(s_{\rm supp}+1)+D^3+P^2)
              \le P^{16/3}E/g^2+O(P^3)\le P^{19/3+o(1)} .             \qquad (18)
```

Both bounds are strictly below the literal $`P^8`$. Every physical binary AND, OR and unary NOT is counted, including input complements and shared gates. Ports, constants, depth, wires and fan-out are free. There is one raw decision on both full closures. No other circuit is needed on the old residual.

## Growth and lower comparison

At $`g=\lfloor c\ell\rfloor`$ with fixed $`0\lt c\le1`$, the direct and promised-only powers before $`o(1)`$ are $`10/3+c`$ and $`16/3+c`$. For a fixed degree strictly above $`10/3`$, or above $`16/3`$ using the promise alone, choose $c$ strictly below its positive excess. Then (17) gives $`\ell-L+O(1)`$ on all sufficiently large orders. For instance $`c=1/12`$ gives a strict direct saving below degree $`7/2`$. No endpoint at the literal degree $`10/3`$ follows. At $`g=\Theta(\sqrt\ell)`$ we obtain $`\ell-L/2+O(1)`$ at the same fixed degrees. Any slower divergence saves $`\log_2g-O(1)`$. There is no dependence of the degree on the desired saving, no subsequence restriction and no further mask restriction at the ports.

The fixed induced packing, fixed-alphabet Index lifting and connected rational Tseitin degree inputs retain $`\ell-L-O(1)`$ as the lower bound at eight and therefore at smaller degrees. The [reviewed comparison at eight](../l3-review-width/review.md) already rules out the stronger lower midpoint and constant-loss endpoint. The new claim concerns the sufficient physical degree. It leaves the lower premises intact.
