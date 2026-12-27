# When a copy reference determines the bits

Use [the interval convention](intervals.md) throughout. The prices below refer to descriptions for replay. An erased buffer gives the machine no readable copy of an earlier submission.

## Earlier submissions as an unrestricted dictionary

Suppose an occurrence points into an earlier submission. Its starting position, direction and length still restrict correctly when it is split. The problem is that the **string at that address can change with the donor**. The actual writes are the bits produced by that donor, even if a different donor supplied the earlier word in the assembled history. Nothing in the model enforces that the assembled history still admits the same description. This problem already occurs at depth one.

For the true target $`Y_m(s)`$, $`m=\log M`$ and $`s=\lfloor M^{1/4}\rfloor`$, use the [middle identity comparison](../tape-scale-queries/polarity.md#what-goes-wrong-when-replies-change) at `69e938735126c4e58ee2eac0151020e14805ebc2`. There are pairs of halves $`u_i,v_i`$, indexed by $`i\in\mathcal I`$, with

```math
u_i v_j\in B\ \Longleftrightarrow\ i=j,\qquad
\log|\mathcal I|=\Omega(s\log s).
```

Only the target exponent $`1/4`$ matters here. One can also take the [quarter identity](../tape-scale-stream/cut.md#an-identity-with-freedom-in-the-last-quarter) at `f8d6801feb03ac658231f08659784d708477d615` with no tail budget. Apply its packing and conflict proof at arity $`m`$ and budget $`s`$. It uses $`\log s+O(\log m)\lt m-2`$ eventually and $`\log s\gg\log m`$, both true here. The diagonal has the form $`fff0`$ with a zero last quarter, so use $`ff`$ and $`f0`$ as the two halves.

Consider a list beginning with $`u_i v_i`$ and continuing with $`r`$ identical submissions. All are exposed positives. Describe the first word by literals, then each repeat by a single copy of that first word. Give each later half a separate owner, with the initial word held elsewhere. The first half of each repeat has the same pointer on every list. Retaining all owners on list $`j`$ except a single later first half from list $`i\ne j`$ changes a true answer to NO. The first word in that assembled history is still $`u_j v_j`$. Even the previous reply, the address of every source bit and the length of every copy agree across the lists.

For any scheme with fixed public data permitting **independent** replacement of each such half by an equally labeled occurrence while preserving replies, each later first-half label must distinguish all $`i`$. For uniform $`i`$ any prefix-free local labels therefore cost at least $`\log|\mathcal I|`$ bits on average per such owner by Kraft's inequality. Summing expectations incurs no independence assumption. With $`r=M`$ and $`\mu=1/4`$, the cost is at least $`\Omega(Ms\log s)`$, whereas the literal root and all split pointers together use $`O(Mn)`$ bits. The excess ratio grows without bound. The same example permits chains pointing to the immediately preceding occurrence.

This is a comparison of descriptions under a specified replacement rule. It does not produce a globally exact machine or assert that physical visits must have these owners. The submissions alone require at least $`(r+1)(M+1)`$ steps on a real path. The example leaves open stronger constraints using how a machine actually regenerated its repeated words, including dependencies already fixed by boundary data.

When a referenced part is fixed by the same packet's earlier decoded data, that particular dependency is harmless. For example, if every source restriction in a local list points either into fixed data or into bits already reconstructed in that list at specified offsets, induction in list order determines every bit. A short pointer into another owner's unrecorded values has no such guarantee.

## Positive words in the earlier sweep test

Use [the actual column words](../tape-scale-sweeps/columns.md) and [sweep schedule](../tape-scale-sweeps/sweeps.md) at `27d683cd64dc816ce2ef80d255a8f4661ee46427`. These use **different powers** and decide a different predicate. At their original powers, the genuine positive columns require order $`N/n`$ dictionary pieces on almost all of their own donors. This can be checked directly on the words without transferring a decision lower bound.

Write $`S_*`$ for the old source threshold, $`M_*`$ for the query length and $`s_*`$ for the target threshold. There are $`v`$ columns and $`G=L/(vb)`$ groups, with $`b`$ between $`n`$ and $`2n`$. The first (pending) bit is included in its actual position. In each column the encoding of a group occupies **one consecutive interval**, with fixed length $`M_*/G`$. All its bits are determined by a single $`b`$-bit value, recoverable by the unit masks. The columns are positive on the old law. On any fixed $`q=\lfloor J/v\rfloor`$ groups the values in all columns together are independent uniform $`b`$-bit words, where $`J=\Theta(S_*)`$, $`q=\Theta(s_*)\to\infty`$. These are the two premises from the column calculation.

Split the groups in their physical order into $`B_0=\lfloor G/q\rfloor`$ full blocks of $`q`$ groups, ignoring a possible last remainder. Since $`Jb=o(N)`$ and $`qv\sim J`$,

```math
B_0=\Theta(N/(Jn)),\qquad
\text{uniform bits per full block}=qvb\sim Jb .
```

If all columns together use $`F`$ pieces, the total number of parts on the full blocks is at most $`F+vB_0`$, by splitting at the block ends in each column. Some full block therefore takes at most $`F/B_0+v`$ parts. If $`F\lt aN/n`$ this is $`O(aJ)+o(J)`$. For this block alone specify the chosen dictionary out of at most $`2^{aS_* n}`$, then the restricted parts in order, with column delimiters. The decoded substrings determine the $`qvb`$ uniform bits. With $`C`$ and the old parameters fixed the total price is at most

```math
a S_* n+O_C(n(F/B_0+v+1))\le O(a Jn)+o(Jn).
```

Use fixed-width fields with part counts and pad to the stated budget. For sufficiently small $`a`$ this is less than half the block's uniform bit count. For each fixed block count descriptions **before** selecting a block or a dictionary. A union over the at most $`N`$ blocks gives probability $`2^{-\Omega(S_* n)}`$ of such a short parse. No joint independence between different blocks is needed.

Conversely a single dictionary listing the encoded intervals for all $`2^b\le N^2`$ possible values has polynomial count and length. One piece per group per column gives $`vG=L/b=\Theta(N/n)`$ pieces, allowing for every reuse and including the pending bit. Thus the old sweeps can have low physical cost in their own comparison while failing the small-piece hypothesis. They do not contradict (3).
