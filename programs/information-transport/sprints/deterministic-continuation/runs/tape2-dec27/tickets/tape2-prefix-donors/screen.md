# A failure seen on a genuine YES

**PREFIX · [update](../../../../../../OBLIGATIONS.md) · candidate.** The [fast comparison](../tape2-prefix-rectangle/screen.md) at `eeed212cfc088cb522b38cfd427e1ff536533cb7` can reject on **every** matching column while each column's entire initial test has a genuine positive extension. This holds even for unions of a small constant fraction of the tests. Other failures of the same test can include a forbidden pattern before the first rejection. Here are both constructions.

## Domain and observations

Use the [guards](../tape2-prefix-guards/guards.md) at `5c7b66a1619ec5eb7a5687129f8af64e00191fdf` including the specified order of the adjustment. The parameters for fixed rational $`0\lt\mu\lt1/8`$ and real $`0\lt\epsilon\lt1/2`$ are

```math
\begin{aligned}
N&=2^n,\quad S=\lfloor N^\mu\rfloor,\quad L=\lfloor\log_2 S\rfloor,\quad B=SL,\quad
k=\lfloor L/16\rfloor,\quad K=2^k,\\[0pt]
R&=32K^4,\quad D=N/R,\quad m=\lfloor(1-\epsilon)B\rfloor,\quad
P_0=2^{\lceil\log_2 m\rceil},\quad W=RP_0/2,\\[0pt]
q&=2^{\lfloor(\log_2(\epsilon B/8))/2\rfloor},\qquad
d=n-\log_2 P_0-4k-6 .
\end{aligned}
```

Take any seed $U$ of $`q^2`$ bits, experiment $`\beta`$, payload $u$ of $m$ bits and mask $A$ selecting one two-bit bundle per pair. The table is in increasing order of $`(z,Z,y,X,D_1,D_2,r_1,r_2,p)`$, with respective widths $`1,d,1,4k,1,1,1,1,\log_2 P_0`$. Denote the guarded prefix of length $`N-W-m`$ by $v$. All $K$ suffixes $`s_T=u\Vert\mathrm{table}(E_\beta(p)\land X_T)`$ for $`T\subseteq A`$ give genuine YES. Here $`X_T`$ conjoins the requested bits and $`E_\beta`$ is one except for final value $`\beta`$. A YES has at most $S$ gates using binary AND and OR and unary NOT, free primary inputs, fan-out and output selection. Either price zero or one for constants works.

Use the [permanent read](../tape2-prefix-compress/read.md) at `f764294eae518ddf7e41a07f1ed1dfafe218ddff`. Give a test the metadata of every record, **all input data** of all its assigned ranges, including overlaps, and of all its other probes, including whole special rows. Give it the whole suffix. This dominates the data needed in the indexed test even if it quits at its first failure. It does not include the full verification after a pass. Metadata here include dictionary structure, codes, delimiters and sizes. Traversals can use separate tracks and ignore all unselected literal and dictionary contents. Take the mask probe at the start of the second marker region and the ordered leading-110 values of $Z$ in that half as one type. This fixes choices allowed by the fast comparison.

On a single work tape an advancing copy sees every bit. Equality of this particular test's data makes its comparison outcomes reproducible. It need not preserve all the earlier states or every crossing of the tape head. The same distinction applies when this initial test is run inside an exact machine and its failure is retained only as information.

## Two estimates on actual gates

1. **Spare capacity after a local change.** Replace the last 32 leading-10 adjustment rows at $y=0$ in **both** halves by the simple rule on the earlier rows, with its usual mask. Leave the rest intact. By the [initial segment property](../tape2-prefix-guards/control.md#which-words-are-positive) those earlier rows use $`r_1`$ or $`r_1\lor(r_2\land F(Z))`$ for one prefix test $F$. The modification uses at most $64W$ prefix positions. Denote the new prefix by $`v_0`$. On each original suffix the new word has circuit size at most

```math
(m+q^2)/L+o(S)\le (1-7\epsilon/8+o(1))S.
\qquad (1)
```

Indeed use the [two packed lookups](../tape2-source/late.md#a-cheap-starting-circuit-and-exact-saturation) at `c84c83f65b2f928ee26f1b5ff192483c34b193fa`, polynomial in $n$ gates for the field evaluation and all address tests, and the guard $`\neg z\lor(X_T\land(y\lor X_{A\setminus T}))`$ conjoined with this core. No circuit synthesis algorithm or adjustment information is given to the machine.

2. **Catalogue.** Write $M$ for the number of all genuine YES words at this length. Then

```math
\log_2 M\le B+O(S).
\qquad (2)
```

Use free constants for the upper count. Trim a minimum circuit on $t$ gates. Two gates computing the same function could be merged into the earlier one. Consequently there is no nonidentity automorphism fixing inputs. The $t!$ gate labellings give distinct descriptions even if the incoming wires are ordered arbitrarily once and for all. Counting labelled lists with arbitrary pointers, even cyclic ones, gives at most $`(n+t+2)(3(n+t+2)^2)^t/t!`$ functions. For $`t\ge n+2`$ the logarithm is at most $`t\log_2 t+O(t)`$ by the elementary factorial bound. Smaller sizes cost $`O(n\log n)`$ bits. Sum through $S$. Compare the [nearby catalogue argument](../tape2-layout-witness/profiles.md#uniform-and-typical-conclusions) at `cb1f05a645d0f8c70f54a65a6ac82886f7181211`.

## Dispersing the failures

Let $b_0$ round $4B/K$ **up** to a power of two. For each index $`0\le i\lt K`$ choose a distinct interior $`Z_i`$ in that index's second-half leading-110 range, away from probes. There are $`\Theta(D/(BK))`$ choices per range. On $`v_0`$ use $`z=1,Z=Z_i,y=0`$ and replace the first $`b_0`$ values of the constant-one template by an arbitrary binary word $`a_i`$ other than all ones. Retain the mask $`X_A`$, duplicating the change for all lower scratch and duplication bits. There are exactly $`K^2`$ live $X$ values. The extra positions are at most $`16K^2 K b_0=O(K^2B)=o(RB)`$. All changes are in **one common prefix**.

Each changed template stays nonzero since $`b_0\lt P_0`$. The true length per $X$ is either one nominal piece or two identical nominal pieces. The dictionary has the same occurrence codes and sizes as before, with no overflow. In particular if one nominal frame has only inactive masks it is unchanged. Neither the first-half width and field probes, nor the second mask probe, nor any adjustment, terminal or field check depends on these new bits. The tests' selected marker data see exactly their own words. Every indexed test fails, since its marker should be one at every live position.

The number of different patterns on one live copy per chosen row is $`(2^{b_0}-1)^K=2^{Kb_0-o(1)}`$. Remove the at most $M$ projections of all YES words. Each remaining pattern alone forbids **every** completion. This gives at least $`2^{3B}`$ common negative prefixes for large $n$ with unchanged suffixes and no exception on $U,u,A,\beta$.

For any set $I$ of at most $`\epsilon K/32`$ indices, retain just its changes to $`v_0`$. This one prefix works with **all** the matching suffixes as YES. To see the price, form a lookup on the selected rows of $`b_0`$ columns. Decode the selected $Z$ values at cost $`O(n K)`$, followed by the low address blocks. Use groups of $`L-4\lceil\log_2 L\rceil`$ among $`2^{\lceil\log_2 L^2\rceil}`$ columns as in (1). The row length is a multiple of this block width eventually. Making all subset ORs once and combining the chosen ORs for each high address costs $`|I|b_0/L+o(S)\le\epsilon S/4+o(S)`$. Mask and select the result with polynomial in $n$ additional gates, besides the row decoder. Together with (1) this is below $S$. These are positive **extensions of the observed data**. The prefix is allowed to change outside those data. In particular every individual fast failure, on the very same suffix, occurs on a genuine YES.

## Concentrating a forbidden assignment

Instead put $4B$ free bits on the first-half reserved adjustment table at $`r_1=0`$, with identical masked copies on the second half. There are $`64P_0\gt4B`$ available positions before duplication. This is allowed by the comparison and leaves the simple earlier adjustment rule intact. By (2) at least $`2^{4B}-M`$ of these choices already exclude every YES, at fixed original row. This takes $O(RB)$ edits. Require the common local shape checks of the special rows before the indexed marker checks, as is possible within the original price. The arbitrary array is read in full in these checks. All $K$ tests now see this negative certificate, even if they later fail at the very first wrong marker bit. One can include the marker failures just constructed. Without them even a complete comparison acceptance can include that same certificate.

Both examples use the original $O(N)$ read and $O(DB/K)$ initial test steps by the [perturbed-row bounds](../tape2-prefix-rectangle/screen.md#cost-on-perturbed-rows). Only the comparison language can use its failure as the verdict. Neither recognizing that the inspected bits are inconsistent with every small circuit nor finding a compatible circuit is a free operation in the decision model.
