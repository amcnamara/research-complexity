# Checking compressed rows after the marker

**Claim.** There is a uniform auxiliary language with $`\Theta(B)`$ log positive catalogue size and a deterministic decider with the following costs on [the guarded source](../tape2-prefix-guards/guards.md) in its specified lexicographic order. Use [the notation and reading procedure](read.md). From blank, through the first cut take $O(N)$ steps. From there through one verdict take

```math
O(DB)=O(NB/R)\quad\text{steps},\qquad O(D)\quad\text{sites over the entire execution}.
\qquad (3)
```

This holds for **every** seed, adjustment selected by that order, experiment, payload and selection, on every continuation of length $b$, with zero error for this language. Its answers on every displayed column and on the literal final flips agree with MCSP. This is a comparison with a specified positive set. The additional requirement for exact MCSP is given below.

## Positive set

Fix a rational $`0\lt\delta\lt\epsilon`$. For a sufficiently large power-of-two input length use either width $`P_0\in\{p_*,2p_*\}`$ and any power of two $q$ with $`\delta B/32\le q^2\le B/16`$. These constantly many choices include the true parameters by the rounding in the parent. There is no need to compute $`\epsilon`$. Use $`a=\log_2 P_0`$, $d=n-a-4k-6$ and the resulting address fields. We require a witness for at least one choice. Reject all smaller dimensions and nonpowers.

Use [the parent structural comparison](../tape2-prefix-guards/control.md#which-words-are-positive) at `5c7b66a1619ec5eb7a5687129f8af64e00191fdf`, allowing an arbitrary **whole** $`P_0`$-bit word $`U_*`$ in place of the zero-padded payload in the core. Explicitly, at $z=0$ require the following core $`G(Z,y,r_1,r_2,p)`$, independent of $`X,D_1,D_2`$.

* For $y=0$ and leading-zero $Z$, take the field rule $`U_{x,P_{w'}(x)}`$ with $`q^2`$ arbitrary seed bits. Here $x$ is the low $`\log_2 q`$ bits of $p$, and $`w'`$ consists of the remaining bits of $`(Z,p)`$, grouped into field coefficients low first with high zero padding. Use the polynomial basis for the first monic irreducible in binary order.
* At $y=0$ and leading-10 $Z$, require one at $`r_1=1`$. With $`r_1=0`$, allow an arbitrary table on the last 32 such $Z$ values indexed by row, $`r_2,p`$. On earlier rows use zero everywhere or $`r_2\land F(Z)`$ with $F$ testing that an initial segment of the free bits of $Z$ is all ones, of one length between zero and $d-7$ throughout.
* At $y=0$ and leading-110 $Z$, require one. At $y=0$ and the last $Z$, require $`U_*(p)`$. At $y=1$ and the last $Z$, require $`E_\beta(p)`$, one except for value $`\beta`$ at the last $p$. Set all other values to zero.

At $z=1$, take this entire table masked by $`X_A`$ (one two-bit bundle selected per pair). Only for the final $y=1$ row replace that mask by $`X_T`$, where $`T\subseteq A`$. The conjunction for the empty set is one.

The log count is at most $`q^2+65P_0+O(n)=O(B)`$, including the union over choices. Different seeds alone give the lower order since the first $`q^2`$ symbols are the seed in order $`(s,x)`$ with the constant coefficient $s$ outermost. At rational $`\epsilon`$ one may instead keep exactly the parent language, restricting the choices to the true parameters and requiring the original leading zeros of $`U_*`$. All time bounds below still hold.

## Rigidity of the displayed answers

The parent [lexicographic argument](../tape2-prefix-guards/control.md#which-words-are-positive) includes every chosen predecessor. Briefly the first $`2^{32P_0}`$ adjustment subsets vary only on the last 32 rows. They give more distinct endpoints than the entire circuit catalogue of log size $`(2+o(1))B`$. Every point term begins with the same $d-7$ free ones, so even the intermediate substitutions can only give the initial-segment rule on earlier rows. Thus every prescribed match belongs.

A possible change of width cannot mask a wrong answer. In the first half, the start of the leading-110 region is address $3N/8$. There the first $w$ letters are ones. At offset $w$ from that address the symbol is zero if $W=w$ (first $y=1$ row), one if $W=2w$ (still $y=0$). This fixes the width on every display, even with an arbitrary suffix. The first half now fixes **all of** $G$, including $`U_*`$ and $`\beta`$, regardless of seed interpretation. The second-half marker determines $A$ by testing each single cleared bit of the all-ones $X$. In the final row the same tests at $p=0$ determine the requested bits. Each pair of bits of a bundle must agree on membership. Test containment for a positive answer. At all-ones $X$, the last $y=0$ row must have the same payload as in the first half. At the literal last address the required value is $`\beta`$. Consequently this union accepts exactly $`v=u,T\subseteq A`$ on the displayed columns, including requests inconsistent within a pair, and rejects every final flip of a match. A flip only changes that last address, so displayed mismatches also stay rejected. These are [the actual gate labels](../tape2-prefix-guards/guards.md#label-lower-bounds) for the exact predecessors, under either convention for constants.

## Moving the description on one tape

After the marker, $n$ is known. Read the width probe first. Each choice of $q$ needs at most one trial. Obtain a description of $O(B)$ bits comprising the seed, the short arbitrary adjustment table, the earlier switch, $`U_*,\beta,A,T`$, and small registers. These data can be **extracted**, without enumerating descriptions.

1. The seed, adjustment exceptions and final core data occur in a constant number of unmasked rows. Probe the masks as above in the second half, requiring their form. In a separate mode one may admit arbitrary whole-bundle $T$, keep the last payload $v$ and final symbol literally, and postpone their comparisons to the end. The two terminal rows are entirely literal on tape.
2. For the earlier adjustment rows inspect $`r_1=0,r_2=1,p=0`$ with the other low fields zero, in the first half. The allowed flags form a terminal interval, possibly empty. Binary search for its beginning, rejecting an inadmissible threshold. This takes $O(n)$ probes. Even on nonmonotone data this prescription just proposes a description. Every bit must subsequently pass the full check.
3. To locate a probe or row, traverse the compressed records with a sliding binary address register. A traversal costs $`O(D\,\mathrm{poly}(n))`$ on the claimed histories. Find the endpoints by frame lengths. All records meeting a single true row occupy $O(W)$ consecutive sites. Indeed every nominal frame lies within a row and even on arbitrary data its record costs at most a constant times the frame length, charging each full strip to at least one piece consumed at its size and storing a short remainder literally. The fixed initial literal interval fits inside the first row for large $n$. Within these sites one may recover each wanted letter by its own scan of the record, identifying its segment, code and offset with sliding small registers. Even $O(W)$ such lookups cost $`O(W^2\,\mathrm{poly}(n))`$ locally. Move a collected array to the common register by one marked round trip per bit, at most $O(DB)$ for all its bits. Only small registers travel on the repeated binary searches.

All these charges fit (3), since $`W=\Theta(RB)`$ and $`W^2\,\mathrm{poly}(n)=o(N)`$. Prepare the field by trial division through half-degree for successive monic candidates in $`O(q^{3/2}\mathrm{poly}(n))`$ steps. Now traverse the records in address order with this same description. A regular record on the claimed inputs takes $O(B)$ consecutive sites by [the reading bound](read.md#why-old-guesses-cost-little). A trial can reject oversize strips that would be impossible on its proposed form. Move the description by $O(B)$ sites between adjacent regular records, shuttling each bit once on spare tracks with marked source and destination cursors. Spend $`O(B^2)`$ steps including initialization and clearing of local scratch. For the initial literal and four literal frames per guess even $`O(W^2\,\mathrm{poly}(n))`$ steps **per frame** suffice, including carrying the description across them and direct bit checks. There are only $O(n)$ of these. All visited sites lie within the stored interval and $O(W)$ additional sites at its ends.

## Generating one expected word in quadratic time

For a regular frame compute the unmasked word of length $`\tau`$ at its $`(Z,y)`$. A scan with work polynomial in $n$ per site handles the address tests. Copying a consecutive piece of the description uses two cursor marks and one shuttle of distance $O(B)$ per letter. There are a bounded number of pieces outside the field case, including repetitions over both $D$ bits and the scratch inputs.

For the field use [the batch observation](../tape2-prefix-density/control.md#verifying-the-field-in-a-known-interval) and [the column arrangement](../tape2-layout/batch.md#local-rearrangement). Here a simpler quadratic schedule suffices. Divide the $p$ range into $`P_0/q^2=O_\delta(1)`$ aligned batches. In one batch the required order is $`(s,x)`$, and the seed address is $`(s\mathbin{\oplus}c_x,x)`$. The offset $`c_x`$ is the value at $x$ from all higher coefficients. It costs polynomial time in $n$ to compute locally. Use this schedule on tracks within distance $O(B)$.

* Transpose the $`q\times q`$ seed using a mark on the first remaining element of each row. Collect one column per pass, advancing the marks. Shuttle each marked bit to a sequential output cursor. Keep a separate mark for resuming the current pass. Even $O(B)$ per bit and $O(B)$ per pass give $`O(B^2)`$.
* At each column keep a local register and separate output track. Use direct indexing **inside the column** for each of its $q$ shifted entries. A sliding register suffices in $`O(q\,\mathrm{poly}(n))`$ per entry, including return. Carry the small parameters to the next column explicitly. The total $`O(q^3\,\mathrm{poly}(n))`$ is $`O(B^2)`$.
* Transpose back with marks and copy the batch in order. The same seed is kept for the next frame.

Thus no binary address register must be moved across $B$ cells for each of $B$ random requests. Other than the moved description all scratch can be reused within the current neighborhood.

## Checking a frame without expanding all copies

**Unmasked.** A regular frame with $`j\lt n`$ starts at a known phase of the predicted periodic word. Handle each successive segment separately. Its coded run has $l$ whole pieces of length $s$, with $`s\mid\tau`$ on any valid description. Reject an impossible larger strip. Let $`d'=\tau/s`$ and let $`C_i`$ be the code of piece $i$, indexed from zero. Check

```math
C_{i+d'}=C_i\quad(0\le i,\ i+d'\lt l),
\qquad
\mathrm{word}(C_i)=\mathrm{expected}(i)\quad(0\le i\lt\min(l,d')) .
\qquad (4)
```

The expected pieces are taken starting at the **actual segment phase**. Moving by $`d'`$ pieces advances exactly one true period. Thus the two tests imply every comparison by induction. Conversely a correct run must repeat codes by canonicity. This is [periodicTest](Period.lean). Check an overflow literal or a short final piece directly, using the phase updated by actual consumed lengths.

There are at most $`h_j`$ codes. Even a quadratic number of code operations with $`O(B\,\mathrm{poly}(n))`$ time each fits $`O(B^2)`$, as $`h_j^2\mathrm{poly}(n)=o(B)`$. Check at most $`\tau`$ coded letters and $`O(\tau)`$ literal letters in this segment. Set the starting phase by one marked scan. Use marks for successive dictionary positions, code and expected position, wrapping at the marked ends. Each letter costs $O(B)$ with only the bit and finite flags in transit. Address arithmetic and resetting cursors between pieces can be charged to the code operations and a bounded number of scans. The number of segments is $`O(1+\log_2(\tau/t_j))=O(1+n-j)`$, where $`n/j\le 1+n-j`$ absorbs the linear factor in $B$. In particular there is no extra factor of $n$ on the dominant frames.

**Masked.** For $j=n$ each regular frame must have one segment with $`s=t_n`$. It begins on a true word boundary. Each of the at most $h$ codes corresponds to one fixed half or a whole word, at a known $X$. Calculate its mask bit with small registers. For each combination of code, part and mask bit that occurs, check the coded word once against the predicted part or zeros. There are at most twelve combinations. A code scan with direct lookups costs at most $`O(h^2 B\,\mathrm{poly}(n))`$, and the bounded number of letter comparisons costs $`O(B^2)`$ by marked shuttles. For a zero core word a live mask can correctly give the zero code. Require agreement of the letters, without inferring inactivity from that code.

By [the summation in (1)](read.md#why-old-guesses-cost-little), all regular comparisons together cost

```math
O\left(B^2\sum_{j=j_0}^n (1+n-j)f_j\right)
=O(B^2 D/B)=O(DB).
\qquad (5)
```

The marker holds throughout this work. Literal regions, reading after the cut, moving the description, extracting its contents and a constant number of trials all fit (3). Accept at the first entirely successful trial and otherwise reject at the end, with a single verdict. A consistent proposed description passes every check by construction. Conversely success checks each address, giving a witness to the entire predicate. No decision on an arbitrary malformed input relies on a structural promise.

## The additional exact-domain test

Write $`c=S-2k-3`$ and use the parent gate basis. For a structurally positive word, $`C(G)\le c`$ suffices for a genuine acceptance. In the special case $T=A$ there is an exact equivalence, valid even on the enlarged comparison set,

```math
C(\mathrm{word})=C(G)+2k+2,\qquad
\mathrm{MCSP}(\mathrm{word})=1\ \Longleftrightarrow\ C(G)\le c+1 .
\qquad (6)
```

Indeed the marker makes every selected input essential in turn and the unmasked cofactor stays nonconstant. Apply [the last two inputs argument](../tape2-prefix-guards/guards.md#three-gates-from-two-bits) after removing all but one selected bit. The matching circuit computes $`G\land(\neg z\lor X_A)`$. Already for fixed seed, mask and $T=A$, varying just the $`64P_0`$ arbitrary entries gives $`2^{64P_0}`$ distinct positives. At most $`2^{(2+o(1))B}`$ can be genuine YES words. The comparison cannot safely replace the test in (6).

For the **full** displayed labels, use the mode retaining any $T$ and allowing defects at the last payload and literal final position. At rational $`\epsilon`$ these positions are known. More generally permit the entire last $p$-block with all other low bits one in the penultimate row, comparing it to $`U_*`$, and the very last letter, comparing it to $`\beta`$. Verify all other structure. For such a decoded word $C(G)=c$ is a sufficient additional test to authorize **both** answers. With no defects the guard upper and lower bounds distinguish exactly containment. With any nonempty defect there, all remaining selection bits are essential after setting the mask bits to one, by comparing the damaged position with a clean copy. Setting the two $D$ bits successively to one and zero restores $G$. The [parent lower bound (4)](../tape2-prefix-guards/guards.md#label-lower-bounds) applies even when both rows are damaged. The witnesses for $T$ use a nonfinal $p$.

The unmasked half determines $G$ with the verified width. The additional test is on this core, regardless of how the seed or adjustment was proposed. If the structure or test fails, the lossless record permits an ordinary exact full-table fallback after the marker. Finite exhaustive circuit lists give $`2^{O(B)}\mathrm{poly}(N)`$ steps including head motion for the test and fallback. Small dimensions can use direct decision. The exact route therefore retains the linear earlier price but has **no proved fast later price** on the chosen cores. A sound test of equality with $c$ that passes the prescribed predecessors within $O(DB)$ steps from the extracted description would suffice there. For positive matches alone the one-sided sufficient test above would do. These are sufficient routes. No reduction here forces a general MCSP machine to follow them.
