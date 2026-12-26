# An independent block and the cost of its encoding

The [shared-input result](extension.md) keeps the two input strings fixed and enlarges the output alphabet. The same bounds also hold if the two factors must be independently variable on the communication domain. This second construction requires **no search for an extension** once the matching masks are given.

## Two disjoint banks of binary tables

Take a matching mask list satisfying [condition (3) of the parent](../ge-lift-fields/condensation.md) at `5bc9b9779e659aaba87e049424b8e22fbc74686d`. Give the pyramid any $P$ of those masks translated to a fresh bank of $n$ seeds. Use $kn$ more binary addresses for Alice and $2kn$ more table bits for Bob. Keep every pair of strings, with the same disjoint output names and all failures legal. Both blocks can now be set independently to **any of their own physical inputs**. Each block still uses overlapping parities internally.

Write $`n'=2n=128rp`$ and $`L'=3kn'=72n`$ for the new seed and total bit counts. Tagging the bank costs one public bit per mask if stored explicitly. The two XOR weights add. Therefore the combined list satisfies the stronger bound $`|AB|\ge r|B|/2`$ through size $p$, even for rows at identical relative offsets. The logical product test in [the field proof](fields.md) applies without change. Now use

```math
D'=rp/8=n'/1024=L'/36864 .
```

A preimage through size $p$ of a mask of weight below $`D'`$ has size below $`2D'/r=p/4`$. Thus (4) holds at the new cutoff. The matrix rank and denominator in the rank comparison become $`m^{n'}`$ and $`\binom{n'}{D'}m^{n'-D'}`$. The quotient is again at least $`(4/e)^{D'}`$. The cheap partitions ignore the pyramid bank by extending both sides of every rectangle freely on it. Every local graph report reads the same number of bits in its specified bank, with identical vertices and levels. The cover bound is now $`D'/(3r)=p/24`$.

Consequently, on this one enlarged product, PPAD cost exceeds $`L'/221184`$ and is linear, SoML and PPA costs are logarithmic, and the same polynomial field bound holds whenever the characteristic differs from $p$. This also explains why simply identifying the two banks can be unsafe. The opposite units in [the adverse test](extension.md) may now be assigned opposite values and both pass.

## A tempting cheaper local query

Instead give **each** pyramid bit its own independent two-cell table and one address, keeping the matching bank unchanged. This takes $`L+3P=\Theta(p^2)`$ bits. The decision protocol first reads the apex. If true it reports the negative unit. Otherwise, starting at the false apex, it reads the immediate subintervals. It reports the current implication if both are true and descends to a false one otherwise. A false singleton gives a unit failure. At most $`1+2(p-1)`$ logical reads cost two bits each. Opening a path to the answer as in [the PPAD argument](fields.md) costs $`O(p+\log F)=o(L+3P)`$. Thus this encoding loses linear PPAD cost on the very relation with all choices allowed. The analogous walk through either parity encoding costs $`O(pkr)`$ bits, already of the order of its total input length.

## Conventions on length and resources

The bounds use total length. Maximum party length differs by a constant factor. If equal lengths at every large integer $b$ are desired, choose the largest eligible prime whose Bob length is at most $b$, and pad both parties to $b$ unrestricted bits each, ignoring surplus bits. By Bertrand's postulate the next prime is below $2p$, so its Bob length is at most four times the present one. The unpadded length is $`\Theta(b)`$. The upper protocols ignore padding. A cheaper lower-bound counterexample on the padded relation would restrict to one on the original by fixing all padding. The same restriction applies to labelled partitions. For a fixed field the exceptional prime now accounts for at most a finite interval of lengths.

All choices of masks here precede the inputs. These results concern nonuniform, zero-error graph communication, with levels and witness names included in the accounting. There is no claim of a uniform algorithm constructing the masks at the stated cost, or of an implication for ordinary computational complexity.
