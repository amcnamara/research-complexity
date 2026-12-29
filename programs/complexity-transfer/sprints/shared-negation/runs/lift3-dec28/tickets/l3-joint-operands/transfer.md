# What the single joint operation buys on the original ports

Assume [the blocked circuit (17)](blocks.md#claim), including [its deterministic price](price.md#one-fixed-bank). We give two separate transfers to the [fixed comparison](matrix.md#scope-and-the-escape). Let $`P=16v`$, $`\ell=\log_2P`$, $`L=\log_2\ell`$, $`16\le g\le\ell`$ growing and integral, and
```math
            D=1+\lfloor P/g\rfloor,\qquad
            E(P)=2^{2g+O(\ell/\log_2\ell)}.
```
Here $s$ denotes the **entire deterministic supplier size**, unlike the group length in the circuit proof.

## The two signs and one shared selector

Use the [port columns](../l3-interfaces/columns.md#the-forced-vector) at `f710864360bdd4f45e268026587e9a4e263757d2` and the [one-interval transfer](../l3-dual-images/transfer.md#the-common-decision-and-the-selector) at `7a15697a0edb11ab287dd0b7770cfdbade5a993f`. Each raw tuple $z$ at vertex $i$ has column
```math
                  c_i e_*+\sum_{e\ni i} e_{e,z_e} .
```
Here $`c_i`$ is the singleton charge. Write $A$ for the matrix and $`\tau=e_*`$ for the target. A coherent row sums to $`\tau`$, by edge cancellation and the one charge. Every superset therefore accepts. The functional assigning one to the mark coordinate and the supplied common table bit to each edge-address coordinate vanishes on all enabled tuples of a covered word. It still kills all enabled columns in every subset, and takes one on $`\tau`$. This proves rejection on the entire negative closure.

At weight $x$ of the raw input set $`j=\lfloor x/g\rfloor`$ and permit the first $`P-gj`$ of $P$ additional columns. The resulting mask $S$ of $`2P`$ positions has size $`P+(x\bmod g)`$. Compute all positive thresholds on $x$ with $`O(P^2)`$ gates. Search a complete binary tree padded to $`2^{\lceil\log_2 D\rceil}`$ leaves with one active parent at each depth. Form the right children by joining each parent with its midpoint threshold. One NOT of their OR, shared by all those parents, supplies their left-branch signal. Padded tests past the end are false. Each new level again has a unique live flag. Cumulative ORs of the leaf flags provide all the padding permissions. Thus the search and routing after the thresholds cost $`O(D)`$ including every complement. Both transfers use just
```math
                     k\le\lceil\log_2 D\rceil=\ell-\log_2g+O(1).        \qquad (24)
```

## With arbitrary nullity

Take the added columns zero. Membership is unchanged on every raw input. Apply (17) **once** to $`[A\mid 0]`$ on $S$ at interval start $P$, width $g$ and $`n=2P`$. The total price on both closures is
```math
                       P^{7/2} E(P)+O(P^2).                           \qquad (25)
```
Even $`g=\lfloor\ell\rfloor`$ gives at most $`P^{11/2+o(1)}`$. No separate pair or replay circuit is required. The [independent verdict](../l3-review-images/review.md) at `ae8e3b973120a86cd4d12ca768dcaa5a0c3fa39a` covers the earlier arbitrary-nullity theorem at its own pin with width factor $`2^{2g+O(\sqrt\ell)}`$ and the zero padding. It does not verify the faster circuit of (17).

## With only the promised central conclusion

For [exactly (1)](matrix.md#scope-and-the-escape), $`M=16P`$, $`m=M+2g`$, take $`n=2M`$ and interval start $M$. Thus
```math
              s\le P^{7/2} E(P)\le P^{11/2+o(1)}=O(M^6).
```
The exponent is $`4-\epsilon`$ before the width and subpolynomial factors, with $`\epsilon=1/2`$. Now suppose only this guarantee on the specified dense class is available. Zero padding of the port instance does not have that guarantee. Use the [bounded-nullity reduction](../../reports/2026-12-29-044629-masks.md#the-sufficient-statement) at `1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2` as calculated in [the earlier two-sign transfer](../l3-covered-bases/transfer.md) at `a165a50863f60819da71c8a6f452720e378cfd31`. We detail the obligations on the supplier to distinguish the two transfers.

For this transfer take the padded matrix $`\mathrm{diag}(A,I_P)`$ and target $`(\tau,0)`$. Write $`a_0=\mathrm{rank}(A)`$, $`r_0`$ for the enabled rank on $S$, and $`z=P-r_0`$. The supported kernel and the complementary supported row space have dimensions $`d_0=z+(x\bmod g)`$ and $`d_1=a_0+z`$. The identity columns do not change the answer. For guesses $`q=0,g,\ldots,g\lfloor P/g\rfloor`$ append $`\max(0,q-g)`$ random rows with target zero on the added part. Guard this decision by the complement of a suffix OR on the complementary mask. Its entries test whether $j$ random rows on the complementary supported row space attain the first unit, for grid indices $`j=a_0+q'+2g\le2P`$ with $`q'\ge q`$.

* On a positive use $`q=g\lfloor\max(0,z)/g\rfloor`$. The complementary dimension is at least $g$ below every such index, meaning $`d_1\le j-g`$. A fixed draw is injective and misses the unit except with failure probability at most $`2^{1-g}`$. At the target $`q\le d_0\lt q+2g`$. Appending rows is either vacuous or onto on the supported kernel except with probability at most $`2^{-g}`$. Adjust a witness using this kernel. The remaining nullity is below $`3g`$.
* On a negative at $`d_1\ge a_0+q+3g`$ there is a last suffix index $`j\le d_1-g`$ within $`2g`$ of $`d_1`$. Its map is onto except with probability $`2^{-g}`$, leaving nullity below $`2g`$ and forcing guard failure. In the other case $`d_0\lt q+4g`$. The target remains false. The expected size of the surviving kernel at $`l=\max(0,q-g)`$ new rows is $`1+(2^{d_0}-1)2^{-l}`$, so the chance of nullity above $`6g`$ is at most $`2^{1-g}`$. These assertions cover each guess. Unconstrained answers behind failing guards need no test of validity.

To convert each required draw to (1), the original weight lies in a width-$g$ interval starting at $`a=P`$ or $`P-g+1`$. Add $g$ enabled zero-bottom positions and $`K=M-a-g`$ enabled top units. Use independent fair top parts on nonunits and mark, project uniformly to $m$ rows and fill to $`2M`$ ordinary positions by independent disabled columns. Projection preserves the span of these enabled columns and the target with failure probability at most $`2^{-g}`$ since its dimension is at most $`M+g`$. Hence on success the weight is in the central interval and nullity has increased by exactly $g$. As in [the completion calculation](../l3-covered-bases/transfer.md#bring-every-call-to-1), the units lose independence with probability at most $`2^{K-m}`$. Conditional on their independence the other top parts in that basis are uniform, so the three global tests fail with probability exponentially small in $M$. Discard a globally invalid draw by wiring a constant. The conversion error is at most $`3\cdot2^{-g}`$ eventually. No per-mask test or advice is used.

For every fixed raw mask each required index has error at most $`9\cdot2^{-g}`$ per draw. The least odd $`N_0\ge16P/g`$ draws per index give majority failure at most $`2^{N_0}(9\cdot2^{-g})^{N_0/2}\le2^{-4P}`$. A union over $`2^P`$ masks and $`O(D)`$ indices fixes all choices. Swap AND and OR and the constants on the entire complementary computation including votes, computing the complemented guard directly on $S$. Share its suffix chain. OR the guarded target answers. Including all votes, (24) and the selector, the price is
```math
       O(D^2(s+1)+D^3+P^2)
          \le P^{11/2} E(P)/g^2+O(P^3)
          \le P^{15/2+o(1)} .                                        \qquad (26)
```
Here $`E(P)`$ absorbs the constants on the right. The slack in powers is strict even at the maximum width, hence below the literal $`P^8`$. More generally $`s=o(P^6g^2)`$ suffices. This calculation charges the whole fixed supplier at each call.

## Exponents and comparison

At $`g=\lfloor c\ell\rfloor`$ for fixed $`0\lt c\le1`$, the exponents in (25) and (26) are at most $`7/2+2c+o(1)`$ and $`11/2+2c+o(1)`$, respectively. Choosing a sufficiently small **fixed** multiplier for each desired degree gives the upper endpoint $`\ell-L+O(1)`$ at every degree strictly above $`7/2`$ with the extension, or strictly above $`11/2`$ with only the promised supplier. For example $`c=1/16`$ gives the endpoint under the literal degree $`15/4`$ cap via (25). No endpoint at exactly $`7/2`$ follows. At $`g=\Theta(\sqrt\ell)`$ the same two prices before the width factor suffice up to $`P^{o(1)}`$, giving $`\ell-L/2+O(1)`$. Any slower divergence saves $`\log_2g-O(1)`$ at the same fixed degrees. These are all-order results. There is no dependence of the degree on the desired additive saving.

Retain the three [lower inputs](matrix.md#scope-and-the-escape). At eight, the lower $`\ell-L-O(1)`$ and the earlier reviewed upper already meet up to constants. Thus neither the stronger lower midpoint nor the constant-loss lower endpoint is possible at eight. For any smaller fixed degree the lower transfers by inclusion of budgets. The new claim concerns the degree sufficient on the upper side. The obstructions on bases do not strengthen the unrestricted NOT lower bound.
