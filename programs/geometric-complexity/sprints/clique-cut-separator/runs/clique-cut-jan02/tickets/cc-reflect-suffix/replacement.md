# A matching construction with all crossing pairs charged

**REFLECT · [slack](../../../../../../OBLIGATIONS.md) · candidate.** The [context test](context.md) becomes exponential on the [parity section](walsh.md) and remains sharp in the exponent. For either squared distance at **every** admissible positive shift, one can replace an arbitrary full-grid list of width $u$ by one of width $`u+O(l)`$ with the following properties simultaneously.

* On the section the completed totals vary in only $`O(2^{m/2})`$ dimensions, matching the necessary exponent at polynomial width.
* On either side every linear combination of the individual functions can have ordinary rank at most $`2^{\lfloor m/2\rfloor}+2^{\lceil m/2\rceil}+O(l^2)`$ across context and word, using one simultaneous **nonnegative** extension. This matches [(4)](walsh.md#the-bound-and-what-is-being-completed) within an absolute factor for large sizes.

A different replacement permits **signed** completions of polynomial rank for every linear combination on one specified side. The observed products are still nonnegative. Arbitrary real precision, polynomially many active terms on both sides and shifts tending to zero are all allowed.

Here $l$ is the number of fold digits, either the packed length or the original $N$. The statement also holds for Hamming on the original bits. The uncharged part of a proposed full upper bound is isolated precisely at the end.

## A variation bound with no choice of products fixed

Let $`M=2^m`$ and use the words and Walsh matrix $W$ of [the printed section](walsh.md#the-two-lists). Take all contexts $`c\ne0`$. Write $`T_c(z,v)`$ for the chosen distance between $`(c,z)`$ and $`(c,v)`$ minus the normalized shift $`\epsilon`$. Observe the entry whenever $`W_{cz}=-1`$ and $`W_{cv}=1`$. Take **any** separate completions $`G_c`$ of ordinary rank at most $u$ with nonnegative diagonal and no further conditions on the unobserved entries. Put

```math
 g=\dim\mathrm{span}\{G_c-T_c:c\ne0\}.
```

For a squared distance one must have

```math
 3g^2(u+3)\ \ge\ M-1.                                            \qquad (7)
```

For Hamming replace $3$ inside the parentheses by $`l+1`$. These are constraints on every full-grid factorization, even if products on each equal-context restriction are allowed to be discarded and replaced before measuring $g$. In particular $`g\ge2^{m/2}/\mathrm{poly}(n)`$ at any polynomial width.

Indeed stack the errors as one matrix with rows $c$ and columns $`(z,v)`$. Its rank is $g$. Its support lies entirely where the following matrix equals one.

```math
 J_{c,(z,v)}=1-4[W_{cz}=-1][W_{cv}=1].
```

Distinct nonzero binary linear forms are independent on a uniform binary vector, since the map to the two outputs has four equal fibers. Applied separately to $`z,v`$, the two quarter events for distinct contexts are independent. The rows of $J$ are orthogonal with squared norm $`3M^2`$. In the [proof of (6)](walsh.md#a-support-estimate-on-this-split) this replaces the Walsh squared row norm $M$ by $`3M^2`$. The only other use of Walsh entries was that on the support of a live column all corresponding diagonal multipliers equal one fixed sign. This holds here with sign $`+1`$, regardless of the value $`-3`$ elsewhere. Thus the stacked support has size at most $`3M^2g^2`$.

Every individual error has all $M$ diagonal entries positive and ordinary rank at most $`u+3`$ since a squared-distance matrix minus a constant has rank at most three. It contributes at least $`M^2/(u+3)`$ nonzeros by the [permutation argument](context.md#rank-zeros-and-a-random-set-of-eligible-contexts). Sum over the $`M-1`$ contexts. The Hamming argument uses its affine rank bound.

## Two independent halves pay once

Use the normalized square $D$, either the square of the packed difference or the original squared fold difference divided by four. Write $H$ for Hamming on the fold bits in the corresponding order. We work with $`0\lt\epsilon\le1`$, which covers all admissible positive shifts by the [forced neighboring positions](https://github.com/amcnamara/research-complexity/blob/3ac2b7c461fa173cab9af3b5405c8818bac71e6a/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect/packed.md#nonnegative-width-even-at-arbitrarily-small-shifts). For packed excess $`C\Delta^2-1`$ take $`\epsilon=1/C`$ and multiply the result by $C$. The [fold correction](context.md#one-list-on-all-crossed-contexts-of-the-section) supplies $`D-H`$ with at most $`4l`$ additional nonnegative products.

First handle the code rectangle consisting of all genuine parity words $`x=(c,z)`$ and **all** forbidden parity words $`y=(d,v)`$, with no requirement that $`c=d`$. Split the $m$ paired bits of a word into two halves of sizes differing by at most one. Start a fresh sign $`a_0=1`$ on each half. In its local order put

```math
 a_j(x)=a_{j-1}(x)(-1)^{c_jz_j},\qquad
 T_j(x,y)=\frac{a_{j-1}(x)a_{j-1}(y)-a_j(x)a_j(y)}2 .
```

Use one displayed fold digit per input bit. Put $`H_j=[c_j\ne d_j]+[z_j\ne v_j]`$. The term $`H_j-\epsilon T_j`$ is nonnegative on the **entire** word square. Equal local inputs give $`T_j=0`$ and otherwise $`|T_j|\le1\le H_j`$. Group columns by the two local inputs and the previous sign. This takes at most eight products per position, with both factors depending only on their own half of the input. Pay other Hamming mismatches directly by their two directed rectangles. Cost for $H$ with the decrease is at most $`2l+8m`$.

Summing $`T_j`$ within a half gives one if its two final signs differ and zero otherwise. Since overall parities are opposite, **exactly one** half differs. Thus this single list pays precisely $`H-\epsilon`$ on all prescribed pairs. There is no search for a first mismatching suffix and no repeated decrease.

To complete the products, use the very same functions on all words. With $`c=d`$ the error after adding the fold correction is

```math
 \frac{\epsilon}{2}\left(
 W_{c_L z_L} W_{c_L v_L} + W_{c_R z_R} W_{c_R v_R}
 \right),                                                       \qquad (8)
```

where subscripts refer to the two halves and $W$ uses the corresponding number of bits. This lies in the sum of two spaces of functions of the context halves. Its dimension is at most $`2^{\lfloor m/2\rfloor}+2^{\lceil m/2\rceil}-1`$, as constants occur in both. Together with (7) this pins down the exponent at polynomial cost. The unshifted case has zero error without any context variation.

Every left factor in the half payment lives on one half of $`(c,z)`$ and likewise on the right. All their linear combinations have ordinary rank at most the sum of the two half alphabet sizes. The remaining literal digits cost only polynomial rank. For fold corrections the radii before each position are sums of interval sign products and constants. Every individual term in such a sum, even when multiplied by an oriented digit indicator, separates between the two parts of the input because the digits are literals. The full set of left factors of all corrections costs $`O(l^2)`$ in summed ordinary rank, likewise on the right. All these extensions are nonnegative as individual functions since they use actual radii and digit patterns. This proves the asserted rank upper on the section.

## Signed completions change the conclusion

For a separate one-sided control write $`h(x)=\sum_j c_j z_j`$. It is odd on required and even on forbidden words. The identity

```math
 (h(x)-h(y))^2=\sum_j (h(x)-h(y))\big((c_j-d_j)z_j+d_j(z_j-v_j)\big)
```

routes this square through mismatches of the two input bits per position. Reserve $m$ of their repeated displays each. On a directed mismatch of an input take $s$ to be its row bit minus its column bit and $f$ its multiplier, either $`z_j`$ or $`d_j`$. The adjusted contribution of its $m$ copies is

```math
 m(1-f)+f\big(m-\epsilon s(h(x)-h(y))\big).
```

Split the bracket as $`(m-\epsilon h(x))+\epsilon h(y)`$ for $`s=1`$, or $`(m-\epsilon h(y))+\epsilon h(x)`$ for $`s=-1`$. This uses at most three nonnegative products per directed mismatch since $f$ is on one side alone. It is valid on all word pairs. Display complementation preserves Hamming mismatches. Keep all remaining mismatch terms.

Now add $`\epsilon((h(x)-h(y))^2-1)`$ on the code rectangle by one product per possible **even column count**. The row function at fixed even count $j$ is $`\epsilon((h(x)-j)^2-1)`$, nonnegative on every genuine codeword. Total width for Hamming is at most $`2l+12m+m+1`$. This gives exactly the same positive decrease at all permitted scales.

On the left, the displayed formulas define signed extensions of polynomial rank for the entire span. The count is a sum of $m$ separated functions of $`c,z`$, its square a sum of at most $`m^2`$, and literal masks preserve separation of each summand. The correction for a fixed count $j$ becomes **negative** at the missing words with $`h(x)=j`$. The formulas give exactly $`-\epsilon`$ on the virtual diagonal, as anticipated by [(5)](walsh.md#the-bound-and-what-is-being-completed). The indicators of a prescribed count on the right are not charged as low rank. Interchanging roles gives the analogous one-sided construction on the right by grouping the odd row counts. No simultaneous low signed ranks are claimed.

## Replacement in the full payment

In the chosen fold-bit representation let $A$ be the set of words of the literal code, allowing **both parities**. It is specified by fixed digits and the agreement or complementation of each occurrence of an input with a designated display. This characterization is exact because all inputs occur and all input assignments are printed. In the packed case use the inverse image of $A$ under packing and Gray conversion, so no alternate encoding of an array is lost.

Every noncode word violates a fixed digit or a relation of two digits. Choose one such violation on its own side. At those one or two positions every codeword differs from this word in at least one place. Thus on the rectangle with a code row and noncode column pay $`H-\epsilon`$ as follows.

* Keep the ordinary directed contributions on positions outside the selected test, with the exclusion on the column coefficient.
* Group columns by selected test and their one or two values there. Pay the tested positions minus $`\epsilon`$ by a single product per group. The row coefficient is their Hamming distance to that pattern minus $`\epsilon`$.

All coefficients are nonnegative on **every** codeword on the code side. There are at most $l$ tests and at most four patterns per test, hence at most $`6l`$ products including the unchanged positions. As functions on the code the factors have polynomial summed rank. Use the transpose on the other crossing rectangle. Add $`D-H`$ on all three replaced rectangles with at most $`12l`$ products total. All terms may be restricted to their respective rectangles by side indicators. When completing factors on the code side, extend those indicators as one on the whole code for a code-side factor and zero for a noncode-side factor.

Leave the original full-grid products on the remaining rectangle, restricted to noncode words on **both** sides. Conversely one can start with any payment on that rectangle alone. We have proved for normalized squared distances at each allowed shift

```math
 u_{\rm rest}\le u_{\rm full}\le u_{\rm rest}+26l+13m+1 .        \qquad (9)
```

Here the prices are the minimum nonnegative widths at that same shift. No restrictions on the supplied products, their activity or their values on canceled names are used. Hamming needs no fold correction.

In particular the additional products use $`O(l)`$-bit integer locations and polynomial work in the input length and the length of a supplied rational shift per entry and product. Testing a code violation only reads digits and their indicated relations. We have no generator or bit bound for arbitrary supplied factors. For the registered lift implications a Hamming list of width $a$ gives a cube lift with $`a+2N`$ inequalities, using the nonnegative coordinates and the cube sides, with all column equations free. From a packed list use the [two-cap comparison](https://github.com/amcnamara/research-complexity/blob/3ac2b7c461fa173cab9af3b5405c8818bac71e6a/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect/profile.md#an-unrestricted-alternative-with-two-signed-products-per-slot) at cost $`a+4N`$. From a physical squared-distance list the [reverse correction](../../../../MODEL.md#pay-for-one-common-decrease) costs at most $`4N`$ extra Hamming products with a changed positive shift. No new bound on $`u_{\rm rest}`$ follows from these constructions. That rectangle still has to handle every other genuine mixture and every remaining strict loss simultaneously.

## Evidence and scope

[walsh.py](walsh.py) checks literal visibility on the actual clique template, ordered halves and count contributions. [replacement.py](replacement.py) adds 7,680 guard payments, 37,280 signed continuation pairs and ranks $`3,5,7,11`$ of the completed context errors for two through five input pairs. The short codes in the guard test check the crossing rule independently of the clique construction. Run both with `python3 -B` in this directory. [Walsh.lean](Walsh.lean) checks the two-sign identity. The rank argument, status of missing entries, exact width bounds and replacement are hand derivations.

The [earlier grouping control](https://github.com/amcnamara/research-complexity/blob/3ac2b7c461fa173cab9af3b5405c8818bac71e6a/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect/active.md#control-at-the-same-dimension-order) used one continuing parity sign. Restarting in two halves retains the decrease and bounds the rank across the specific split. Compare also the [concurrent star replacement](https://github.com/amcnamara/research-complexity/blob/5d09f05c1250829729d63c02bb9a8276b6986461/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-parabola/sharing.md), which uses a distinct branch on a different set of words. Here an exact code test pays the crossing pairs at unchanged shift, including the maximum normalized shift. See [source coverage](walsh.md#scope-verification-and-prior-methods). No priority or independent verdict.
