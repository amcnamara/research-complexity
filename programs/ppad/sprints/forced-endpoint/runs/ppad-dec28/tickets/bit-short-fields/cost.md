# The address and wire tradeoff

GEOMETRY · 29 December 2026 UTC · [Repeated reads](reads.md) · [Signed placement](layout.md)

The obstruction can be priced in **physical wires**. For bounded activity, getting down to $`O(m\log m)`$ address bits costs a power above linear. The exponent depends on the constants in the width, depth and activity bounds. Conversely every fixed positive power allowance suffices, with a width constant depending on that allowance.

## Quantitative lower bound

Use the [test and encoding model](reads.md#exact-test) with $`p=b^2`$ requests. Let $q$ be the number of auxiliary bits, $s$ the upper bound on groups active at a bit, and $W$ the entire verifier port count. Retain the fixed depth, the polylogarithmic activity cap and the global selector budget. Allow arbitrary $W$. Set

```math
w=\log p,\qquad R=2+W/p,\qquad D=\log R+\log w .
```

Then

```math
(qs+pw)D=\Omega(pw^2). \qquad (4)
```

The same inequality holds with $`qs`$ replaced by the actual total activity on the typical samples of [the read bound](reads.md#the-supplied-fields). The additive term allows direct verification with no auxiliary bits when enough wires are provided.

**Changes to the proof.** For $`W\ge p^2`$ the $`pw`$ term suffices. Otherwise mark gates above fan-in $`T=\lceil Rw^A\rceil`$ and the acceptance gate. The number of record bits is now $`O((1+p/w^A)w)`$. The log size for each substituted marker bit is still $`O(w^{6a})`$ since $`W\lt p^2`$. Thus the exponent in [the resampling bound](reads.md#summarizing-the-large-gates) is independent of $A$ and $R$. Choosing $A$ sufficiently large still makes the total expected description length $`o(p)`$. All the arguments for the forced table entries and the row separators are unchanged.

The enlarged graph has $`F\le WT^{2d}\max(1,\lceil s\rceil)^2`$ edges. Hence for a fixed $K$,

```math
\log\bigl(e(1+F/p)\bigr)\le KD .
```

Choose a constant $`0\lt\gamma\lt1/(64K)`$. If $`\gamma w/D\lt4`$, the $`pw`$ term proves (4). Otherwise take $`\rho=\lfloor\gamma w/D\rfloor\ge4`$. The log number of edge sets of size at most $`p\rho`$ is bounded above by

```math
p\rho\log\bigl(e(1+F/(p\rho))\bigr)
\le K\gamma pw.
```

An edge set connecting at least $`p/4`$ rows to other terminals of their own groups costs at least $`(p/8)\log b=pw/16`$ bits of high-assignment freedom, up to the $`O(b\log b)`$ balancing correction. The [sparse graph count](reads.md#why-many-layers-are-necessary) therefore applies with this radius. Each of order $p$ far rows needs order $w$ bits per layer on order $`w/D`$ disjoint layers, proving (4).

For the [table of isolated edges](layout.md#source-with-a-whole-table-at-each-endpoint), $`p=\Theta(m)`$, and both face coordinates, type and proof fields count. For total supplied width at most $`C m\log m`$ and bounded $s$, (4) forces $`W\ge m^{1+\eta}`$ for some fixed $`\eta\gt0`$. This concerns verification of the face including projection. With the literal projection the extra domain arithmetic and equality cost only $`O(m\log^2 m)`$ wires, so the same power conclusion (possibly reducing $`\eta`$) holds for the label circuit itself. A separately expensive projection must be charged.

## Matching the product

In [the staggered tape](layout.md#construction-without-complete-word-checkpoints) use any polynomial-time length-dependent period $r$ from $`\max(3,\lfloor\log w\rfloor)`$ up to $`\lceil w\rceil`$ for large $m$, here writing $`w=\lceil\log m\rceil`$. The same prefix and depth proofs work without alteration. There are $`O(mw)`$ comparisons and $`O(mw^2/r)`$ stored digits. Charge $`O(w(r+1)2^r+w^2)`$ ports per comparison and $`O((r+1)2^r)`$ per digit. Including both returns, eight banks, moves, ports, label templates and address arithmetic gives

```math
Q=O(mw^2/r),\qquad
W=O\bigl(mw^2(r+1)2^r+mw^3\bigr),\qquad
B_{\rm print}=O(Ww).
```

Here $Q$ includes the face address and type. The entire signed placement has bounded activity on the test family. The path lists are polynomial in size since $`r\le w`$. The depth bound $`64`$ includes negations and the label outputs. The extra costs of checking a supplied face, if requested, preserve the wire estimate at fixed depth. Thus $`\log(2+W/m)+\log w=O(r)`$ and the left side of (4) is also $`O(mw^2)`$ at the corresponding scale.

* At near-linear wires this gives $`O(mw^2/\log w)`$ bits, matching the restricted lower bound.
* With $`\log w\ll r\ll w`$ the same construction interpolates between that regime and a fixed power loss.
* For any fixed $`\epsilon\gt0`$, choose a fixed rational $`0\lt\delta\le\min(1/2,\epsilon/2)`$ and take $`r=\lceil\delta w\rceil`$ for large lengths. Then $`Q=O_\epsilon(m\log m)`$ and $`W=O_\epsilon(m^{1+\epsilon})`$. The polynomial factors in $w$ fit the exponent slack. This does not give near-linear wires at a fixed width constant by sending $`\epsilon`$ to zero.
* At the small-width end the [direct slot layout](../bit-shallow-labels/layout.md#proof-of-the-depth-and-cost-bounds) already gives $`O(m)`$ address bits with $`O(m^2)`$ ports at fixed locality. This too matches the product up to constants.

The matching claim is for the product in (4). It does not identify the exact power exponent for an individual width constant. The lower bound is for exact projection or exact returned values. All upper bounds preserve all endpoints and thus suffice for a signed threshold on the agreement promise.

## What if every printed field mixes many groups?

A fixed decoder can itself be charged. Suppose the actual supplied strings need not obey any activity restriction, but at least one correct history per tested input is generated from $q$ latent bits satisfying the field hypothesis by a fixed, constant-depth circuit on those bits and the public pins. Include every decoder port and copy, without any injectivity or correctness requirement on malformed codes. Compose the decoder and verifier. The composition is complete on the samples and sound on every spliced input because any accepted decoded string is sound. Only completeness on the samples was used in [the proof](reads.md). The bound (4) now charges $q$ and its activity cap, at the combined depth and wire cost. This allows shared recodings mixing all groups at once. In particular, masking local fields by cheap global tests does not invalidate their obstruction.

A control in [recoding.py](recoding.py) splits each group's $b$ data bits into disjoint consecutive slices of $`k=\log b`$ bits, dropping any remainder. For each slice index take the OR over groups of the AND of that group's slice. Cycle through these masks, XORing one into each supplied bit of the bank. Formation of the masks costs $`O(p)`$ ports and constant depth. Expansion or inversion uses $`O(q)`$ more ports and constant depth with all fan-out charged. At the all-zero table, changing any one group to all ones toggles every mask. A raw field internal to one group therefore becomes active for at least $`b-1`$ groups. The original fields themselves give a short description from which this recoding expands, so the composed test applies. A verifier using a different mask on an output than the one it checked can accept a wrong return. This is why the entire decoding relation is part of the observation.

More generally, reaching the requested length with near-linear ports and exact projection requires evading even such a representation by short fields with few active groups. It remains possible that a genuinely shared encoding can do so. The fixed-colour examples cannot obstruct a computation that discards the individual replies.
