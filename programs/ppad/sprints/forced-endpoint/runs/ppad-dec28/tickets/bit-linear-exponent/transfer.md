# Transfer of the completion argument and two different lower bounds

Use [the new printer](printer.md) and the [parent statement](../bit-fixed-arity-names/evidence.md#claim) at `62cb4d100fced7d15f63f8a51d2d73ed7563e3a0`. The parent loop enumeration, canonical normalization and promised count are inherited mathematical inputs. Here we check the parameter transfer explicitly.

## No early accepting hit

At a fixed promised core take one term. Designate the listed errors certified by it after excluding the exceptions from [the center proof](centers.md#simultaneous-charge). Each designated hit $Y$ has stripped prohibitions of weight at most $`z^{H_h}`$ and at most $n$ pinned records. Suppose such a hit lies in an early accepting region of [the rank partition](rank.md). The region has at most $B$ affine equations and at most $C$ revealed records. All its points in the larger domain satisfy the affine predicates. We recall why this would imply too many errors at this one core.

1. Apply [the second reduction](../bit-fixed-arity-names/completion.md#making-the-proper-links-small) to the stripped prohibitions. Work at decreasing sizes, replacing extensions of any nonempty proper center whose link weight exceeds $`z^{-2}`$ by the center. A set of $j$ literals has weight $`m^{-j}`$ and an extension in the link pays only for the extra literals. The new center costs at most $`z^2`$ times the weight discarded. All smaller sizes together receive at most $`z^{H_r}(1+z^2)\le z^{H_{r-1}}`$. Each literal still disagrees with $Y$. Total final weight is at most $`h z^{H_1}`$ and the proper links within each size cost at most $`z^{-2}`$.
2. Reserve $H$, pins, revealed positions and positions of every record or target label of weight above $`z^{-H_1-4}`$, summing weights of incident prohibitions. The latter positions number $`O_h(z^{2H_1+4})`$. Close under all six names per position in $Y$. As in [the parent](../bit-fixed-arity-names/completion.md#positions-to-preserve), also reserve and close on the support in remaining name records of any equation combination with nonzero name part on at most $B$ such records, repeating after restriction. Each step drops the name rank so this adds at most $`B^2`$ starting positions. The closed set has size at most

```math
p+(n+C+B^2+O_h(z^{2H_1+4}))\sum_{i=0}^{T+1}6^i=O(n).
```

Indeed $`z^{4(H_1+10)}\le n`$ and $`T\le\tau+h`$ is fixed in length. Copy both records there, disabling every prohibition on a copied slot and preserving all revealed maps.

3. [Choose pivots](../bit-fixed-arity-names/completion.md#keeping-both-choices-of-a-pivot-legal) for the remaining affine system, using a basis of the truth columns first and then name columns from distinct records. A functional vanishing on the columns so far and nonzero on the full span sees more than $B$ remaining name records, so a new record is available. There are at most $B$ pivot positions. Use labels only in the nonreserved, nonpivot set $U$ of size $`u=m-O(n)`$ for all remaining records. This excludes $m$, keeping the leading bit zero. At pivot positions offer one choice per name slot or two differing in just the specified bit for each pivot slot. Avoid same-record coincidences and any completion of a prohibition on earlier offers. Each step leaves at least

```math
u-m z^{-H_1-4}-O_h(1+(1+B)^h m z^{-2})\gt m/2
```

choices by the unary and link bounds. The desired pair exists by pairing low words under bit flip. This covers all combinations of offered choices.

4. Keep the prohibitions in $U$ and all nonempty remainders there compatible with some pivot offers. Remove supersets. [The parent bounds](../bit-fixed-arity-names/completion.md#conditions-on-the-free-block) use only fixed arity, the reservation threshold and the preceding links. With denominator $u$ the internal family's mass is $`O(z^{H_1})`$, its row and label maxima are $`O(z^{-H_1-4})`$ and its proper link maximum is $`O(z^{-2})`$. Remainders have total mass and proper links $`O_h((1+B)^h z^{-2})=O(z^{-1})`$ by adjoining each possible nonempty set of pivot literals. The row and label squared sums are bounded by maximum times sum within each family, combining with a factor two. Since $`z^{-1}=O(u^{-1/\tau})`$ and $`z^{H_1}=o(\sqrt u)`$, the hypotheses of [the finite conditional expansion](../bit-fixed-arity-names/expansion.md) hold with $`\xi=1/\tau`$. Its proof depth can exceed $`\tau`$ without using any printer seeds.
5. Use [the resulting unique-loop supply](../bit-fixed-arity-names/guards.md) on $U$. The copied positions are closed and force zero on a mutual tail. The same holds separately on $U$, and pivot positions read only $U$. Solve the equations by toggling basis columns as in [the parent count](../bit-fixed-arity-names/completion.md#counting-the-products). Consistency follows from $Y$ and the selected basis spans every possible discrepancy. The offered name alternatives implement exactly their bit toggles. These are legal prints in the certificate slice, including the three fixed successor tables. They match the pins and satisfy all predicates and name relations, so the positive implication makes them errors.

For $`F_i=1+2i+8(i)_2+128(i)_3`$ with falling factorials, distinct completions on $U$ already give at least

```math
F_u^{2u}\exp(-O(1+z^{H_1}+\log u))
\ge F_m^{2m}2^{-O(n\log m)}
```

distinct errors. Here $`m-u=O(n)`$ and $`z^{H_1}\le n`$. By the [source-valid upper count](../bit-dense-control/density.md#counting-the-first-and-second-steps) at `fe6549f287ad62933f6d20f74ed0894ca33f11bf` the promised fraction is at least $`2^{-\gamma m-O(n\log m)}`$. This exceeds the budget since $`n\log m=o(m^\epsilon)`$. Thus there is no such accepting hit.

## End of the term bound

The rank argument bounds the remaining designated fraction by $`3/(16M)`$ at every retained tuple. Average over tuples, then add back the fraction $`o(1/M)\le1/(16M)`$ charged in the name estimates over the whole list. This gives at most $`1/(4M)`$ per term. A union over $M$ terms proves three quarters clean in the same list, separately at every qualifying core. No union bound across descriptions is needed.

## What the old sampling cost forces

At fixed $`a,w,d`$, the [old parameters](../bit-fixed-arity-names/printer.md#scales) have $`\tau_{\rm old}=\Theta_d(h^3)`$, $`p_{\rm old}=\Theta_{a,d}(h^4)`$ and $`D_{\rm old}=\Theta_{a,d}(h^5)`$. Their geometric catalog count is $`T_{\rm old}=\Theta_d(h^3)`$ since $`\ell/g`$ tends to $`\tau_{\rm old}`$ at each fixed arity. Independent uniform catalog pairs even at just one entry per catalog already force at least $`m^{2T_{\rm old}}`$ points of support before filtering. Keeping the full old joint law on $`D_{\rm old}`$ entries per catalog forces at least

```math
m^{2T_{\rm old}D_{\rm old}}=m^{\Theta_{a,d}(h^8)}
```

trials in a full enumeration. There are enough evaluation positions per catalog since $`r_1\ge D_{\rm old}`$ eventually. The old coefficient enumeration attains this trial count and retains fraction $1-o(1)$. These conclusions require preserving the indicated joint laws. The present construction changes them, sharing evaluations across levels and limiting the **total** number required to be independent.

## What every common list costs

The parent's [projection bound](../bit-fixed-arity-names/adverse.md#lower-bound-for-all-lists) applies without any sampling or independence requirement on the printer. In this split put $`b_0=\lfloor2k/h\rfloor,\ q=k^h,\ f=\lceil 2q m^\epsilon/b_0\rceil`$. If

```math
J\le\frac{q\ln(q/(2f))}{-\ln(1-1/(2M))}
```

then color the list indices independently with $2M$ colors. At each color and disjoint batch of $h$ first fields, convexity gives at least $2f$ missing words in expectation. For this batch and color the missing indicators use disjoint indices for different words. A Chernoff estimate and union bound over colors and batches leave a coloring with at least $f$ missing everywhere. Use the $M$ largest colors. For each such color one term restricts each batch to its observed projection, covering its entire class. The union marks at least half the indices.

Under the unrestricted ternary comparison with initial table zeros, each batch is uniform and the batches independent. The mass per term is at most $`(1-f/q)^{b_0}\le\exp(-2m^\epsilon)`$. Restrict markings to actual products in the full loop slice over promised cores. The terms give positive certificates with zero pins. The [parent budget calculation](../bit-fixed-arity-names/adverse.md#paying-for-a-mark), using the [promised lower count](../bit-uniform-padding/mass.md) at `7d0f55cf16a49756bae673d3211ac7eade58569a`, pays all cores and terms, leaving promised fraction at most $`2^{-\gamma m-m^\epsilon}`$. This contradicts even a universal strict majority. Hence

```math
J=\Omega_{\epsilon,h}(M k^h\log m).
```

This admits repeated prints, arbitrary redesign and advice. The adversary may choose an allowed marking after seeing the list. A lower bound for a fixed computation, a different product model or all uniform separators would require an additional argument.
