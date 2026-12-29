# How much can a truthful copy save?

Use [the regular pairs](window.md) and call the observation hidden if at least one of the two regular types has no nonzero one-way label on the supplied shells. At polynomial width the [lower bound](hidden.md) gives linear distinct repeats in raw names for labels alone, even with a polynomial number of them. This note treats bounded local changes of names, genuine duplicate coordinates, and the difference between two meanings of padding.

## A trusted space threshold

Let $B$ count all trusted bits outside the proposed address, for now just the supplied label list and any promised zero suffix. Suppose $`B\ge\delta m`$ for some fixed $`\delta\gt0`$. There is a reversible change, with constant forward and inverse caps depending on $`\delta`$, after which the exact scan uses **constant width and zero repeats**. Even a small positive linear fraction suffices. Neither an absolute site address nor a direct centre label is required.

Test the address shape first. For each regular type $i$ the template has two slots for every raw bit of $x$, one horizontal and one vertical. Write the two arrays of physical names as $`x^X,x^Y`$. All other address slots have fixed values for this type. The arrays occupy the same slots in both types, since the offsets are below 32 and the guard leaves a far larger gap. Check all fixed bits, including the two flag fields, the two guards and the selector, against each template. A match here alone allows different words in $`x^X`$ and $`x^Y`$. Check the exceptional positive address by a separate flag in parallel.

**Truth on this larger domain.** Every matching regular shape, even with unequal arrays, lies far inside the board. For all sufficiently large sizes, all its supplied labels beyond distance 40 are zero. Indeed the two coordinate displacements from possible pair squares are multiples of $`16\cdot2^p`$ after the fixed offsets are removed. A reachable square must be aligned in both directions as in the [empty-location proof](hidden.md#which-products-are-forbidden). There are no labels outside that square except on the remote base or other pairs, and no point of that square is farther than 40. This also holds for a cycle. Thus all but a constant number of the $B$ slots are usable as zeros on **both** regular shapes. If the offset lists depend on the selector, discard the union of the two constant exceptional sets of slots.

Partition the positions of the two arrays into corresponding chunks $I$ of size at most $k$. Choose $k$ so that there are at most $`B-O(1)`$ chunks, for instance $`k=\lceil 2/\delta\rceil+1`$ for large $m$. For each chunk change one distinct usable slot by

```math
z'_I=z_I\oplus [x^X|_I\ne x^Y|_I] .
\qquad (2)
```

This is a whole-cube involution with both row sizes at most $`2k+1`$. It fixes zero and the first letter. No truth assumption enters the change of names. Only the **verification** uses the promise. For a regular shape, the new slots are precisely the chunk mismatch indicators. Check that they are all zero. Thus equality of all the copies has already been determined without reading either data array. This would be false for merely checked zero slots, since a false slot could cancel the mismatch.

For each batch, scan the horizontal edge bits grouped by their left ends and the vertical ones grouped by their right ends. Keep one diagonal value and a running flag on each shore. Each physical bit is read once because every edge has exactly one end on each shore. Compute the per-batch OR and AND of the two shore tests, then accumulate $Q$ and $C$. For the regular case require $`Q\land\neg C`$, the template and the mismatch test. The separate origin flag simply recognizes the one positive exception, regardless of the values of the mismatch slots. The template and exception tests use the same sequence, including at unequal arrays and on negative instances. Ignore the remaining supplied slots or read them once. Any checked padding is left unchanged by (2) and inspected once for zero. Printing both tables and transitions costs $`O_\delta(d\log(d+1))`$ bits.

In fact if there are enough slots, XOR one horizontal bit into each. This gives an extra horizontal copy under the same shape test, with caps two. Compare original horizontal and vertical bits in the left grouping, and use the extra copy in the right grouping. If no slot is transformed, even arbitrarily many distant zeros do not duplicate the foreground.

Combining (1) with (2), on a sequence of hidden observations one can achieve $`o(m)`$ distinct repeats by some uniformly bounded caps and polynomial width **if and only if** $`B=\Omega(m)`$. Indeed if the ratio has lower limit zero, take a subsequence with $`B=o(m)`$ in (1). The sufficient direction attains zero. The caps may depend on the fixed lower ratio. This is a scale classification and does not give a common optimal constant at each prescribed pair of caps.

For example with corner distance, two bits per slot and the three protected vertices omitted, the number of candidate offsets before their omission is

```math
(2R+1)^2-(2r+1)^2=4(R-r)(R+r+1).
```

Thus an annulus of area $`o(m)`$ cannot furnish the saving through a local relabelling in the hidden regime. A linear-area annulus can. If the outside radius grows, visibility and the amount of trusted storage are separate conditions. One cannot deduce a single cost from the inner radius alone without specifying the outer radius and representation.

## Supplying actual coordinates

Suppose the corresponding absolute coordinates are trusted too. Use $`m+7`$ bits per coordinate and a fixed code for outside sites. As little as **one** in-board horizontal coordinate at a listed offset on each regular template suffices for zero repeats already at identity. On the matching shapes its high data array is exactly $`x^X`$. The offset after removing the high data translation lies within $R+33$ of $`16\cdot 2^{p-1}`$. The buffer prevents any carry or borrow into the data slots. This calculation remains valid on a false address with different vertical bits. Use that copy in the right grouping above, comparing the two primary arrays together in the left grouping. If the chosen supplied positions differ between types, take both sets of bits in parallel in the common order, maintaining a test flag for each type. All position data are paid for. On the exceptional positive shape use the direct address comparison. An actual absolute vertical copy works as well. The site coordinates concern the specified offset, not the existence of a full triangle there.

This improvement need not survive a change of names. To remove it on a hidden type, XOR the corresponding primary horizontal or vertical raw bit into **every** supplied copy slot of that bit in the chosen template. Use its fixed selector layout. Keep all other positions unchanged. This is a zero- and first-letter-preserving involution of caps two. On the chosen regular yes words every supplied site coordinate now consists of constants. The transformed image also has constant labels. In any block mixture from these words the fixed address shape remains intact and the arrays may differ. Undoing the XOR restores the **correct** absolute coordinates for the mixture, since exactly the same buffer argument works with different horizontal and vertical data. Whenever the decoded level fails its batch test the true labels are zero. Thus the products in (1) need no extra pattern charge for the coordinates, and linear distinct repeats follow. The same construction works for arbitrary literal extra views of the data with fixed layout.

## Promised and checked bits

The standard promise here covers only the supplied observations. Adding a string of **promised** zeros increases $B$ and therefore allows (2), even for an empty annulus. Appending zeros whose correctness is part of the decision leaves the hard implication in (1) intact. If one instead promised equality of the two primary arrays on regular shapes, even with an empty annulus the two-grouping scan would work directly at identity. That promise would already remove the misaligned no instances. It does not follow from merely giving true labels.
