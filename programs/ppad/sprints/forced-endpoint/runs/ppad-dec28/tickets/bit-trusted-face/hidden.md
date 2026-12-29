# When the observation cannot distinguish an empty location

Use [the fixed layouts and promise](window.md). Suppose at least one regular type is hidden, meaning that on every supplied site other than the three withheld vertices its **one-way** template is zero. The centre could then be full or empty. A cycle may give a third, different list. Put $B$ equal to the number of trusted label bits, counting any promised blank or zero slots. Here site positions are implicit. Any **checked** zero padding is separate. Its values are unrestricted by the promise and a nonzero padding string requires rejection.

For fixed forward and inverse caps $a,b$ the following holds on the printable family, for all sufficiently large sizes.

```math
D+\lambda_H+O_b((\log m)^2)
       +\frac{bM}{B_0}\log_2 w \ \ge\ c_{a,b}m,
\qquad
0\le\lambda_H\le bB .
\qquad (1)
```

Here $`c_{a,b}\gt0`$, $`M=\Theta_{a,b}(m)`$ is the edge count of one level and $`B_0=\Theta_{a,b}(m^{1/(512ab)})`$. The charge $`\lambda_H`$ below counts information needed across the chosen blocks to keep the trusted fields correct. It vanishes for permutations, including identity, even with polynomially many supplied labels. Thus at polynomial width the raw cost is $`\Theta(m)`$ distinct and total repeats. The lower bound holds simultaneously for all allowed changes if $`B=o(m)`$. When one can append polynomially many **trusted** zeros for free, this last hypothesis need no longer hold.

## Which products are forbidden?

Fix the hidden type, with relative offsets $`(s_x,s_y,o)`$ from [the site table](window.md#the-fixed-family-and-the-whole-set-of-full-faces). Use the following data bits. Hold every level except one at corrected constant zero. On the selected level let $n$ be its number of indices per shore and $M$ its number of edges. Use arbitrary raw data on that level, put $`g=1`$ and write the resulting candidate pair start as $T$. Form the word with

```math
(X,Y,o)=(A+16T+s_x,\ 16T+s_y,\ o)
```

and set all other fields to zero. Follow by $H$. This extends a map $E$ to **all** raw data. It need only present actual yes words on two particular sets. Those are all assignments in which the corrected edge labels depend only on the left vertex, or only on the right vertex, with a nonconstant labelling on the chosen shore. Then $Q$ holds, $C$ fails, the face is full and the observed list really is zero. The two sets share the same extension even on the constant labellings for which a cycle could make the list incorrect.

A word before $H$ in this extension has two copies of each selected raw bit and constants elsewhere. There is no carry, because $T$ has low $p$ bits $`2^{p-1}`$, both offsets are below 32 and $`p=h^2`$. In particular each output of $E$ uses at most $a$ raw bits. Each raw bit is obtained by decoding its $X$ slot with at most $b$ input bits of $`H^{-1}`$. This is an identity on the whole extension.

For an arbitrary proposed encoded word $y$, use these same decoders to recover the chosen level in $X$. Call its batch condition $`Q_*(y)`$. Guard only the following fields in $`H^{-1}(y)`$.

1. Keep the two three-bit prefixes 011 and 000, the selector $o$ and both low fields of $`p+4`$ bits as in the extension.
2. Keep every trusted symbol zero.

**Key implication.** If the guards hold and $`Q_*(y)`$ fails, $y$ is a legal **no** word. There is no assumption that all guarded words obey the promise.

Indeed the prefixes and residues write the decoded coordinates uniquely as

```math
X=A+16u+s_x,\quad Y=16v+s_y,\qquad
u,v\in[0,N),\quad u,v\equiv 2^{p-1}\pmod {2^p}.
```

The two integers may be completely different. In particular the flags, the other data levels and the two horizontal and vertical data fields have not been synchronized by fiat. Both coordinates are away from all exterior sides by more than $`R+2`$ for large $h$. For example $`u,v\ge2^{p-1}`$, $`X+Y\le80N+64`$, and $`2^{p-1}`$ grows faster than any allowed $R$. The address is valid. The origin pair is also out of range.

Every other nonzero site lies in a pair square whose translation is $`(A+16T',16T')`$ with the same spacing residue. Reaching any such square from a supplied location or a proposed vertex forces $`u=T'=v`$. Indeed each coordinate difference between the translations is a multiple of $`16\cdot 2^p`$ of magnitude at most $`33+R+1`$. If this square were occupied, the decoded $X$ data would be those of that pair and would pass $`Q_*`$. The failure therefore makes all the observed sites and centre labels zero. This proves the implication, even with arbitrary checked padding. In particular the lower bound uses real no addresses, including misaligned ones, in the same literal half. A truthful observation on a cycle is never needed to derive a contradiction.

The same argument applies if signed contour sums alone are supplied on complete rings after cancellation for the chosen type. The extension supplies the fixed code for zero. A failed batch again forces an empty regular location with those same sums. The coding length of every supplied integer is included in $B$.

## Pay once for each necessary correlation

Append ignored reads of omitted coordinates. Mark the union of the inverse supports for the selected $X$ data slots, at most $`bM`$ names. Split time as each $`B_0`$ new marks are met, attaching the trailing reads to the last block. Give each physical coordinate to the block of its first read. There are at most $`bM/B_0`$ internal boundaries. No block owns more than $`B_0`$ marks, even if there are very many other positions.

Group the two sets of yes images by these records.

* Record every internal state at a block boundary and the values of all distinct repeated names.
* Record the bits in the inverse supports for the prefix, residue and selector guards. Their number is at most $`b(2p+15)`$.
* For each trusted bit whose inverse row meets more than one ownership block, take the union $U$ of its inputs with those of all other such rows. Record the joint pattern on $U$. Define $`\lambda_H`$ as the base-two logarithm of the number of different such patterns on the chosen yes images, with this schedule and partition. This costs a factor of at most $`2^{bB}`$ in the number of records. A trusted row internal to a block costs nothing, even if many rows use its inputs.

Mix any words of one record freely by ownership block. Each block still sees its supplier's values, including every repeated read. Its transition is reproduced. The result is accepted. All the guards hold because a split row has its recorded arguments, while an unsplit row receives its arguments from one word. The key implication forces $`Q_*`$, by correctness on legal no instances. The mixed word need not itself be a legal yes instance. In particular this does not argue from rejection of corrupted labels.

[Promise.lean](Promise.lean) verifies the recovery of the guards and this last implication from replay and the empty-location condition. It also verifies the elementary arithmetic separating two distinct translates. The state replay uses the [fixed scan argument](https://github.com/amcnamara/research-complexity/blob/512cf6464b11d551b89686f89594a1c22906779e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-label-rereads/rereads.md#a-quantitative-transfer).

## The precise product input

Use the [batch product argument](https://github.com/amcnamara/research-complexity/blob/512cf6464b11d551b89686f89594a1c22906779e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-face-reads/pairs.md#cover-bound-with-extra-allowed-words) at its stated revision. Here is the interface and how the quantitative loss is paid. For fixed $a,b$ choose a sufficiently large **fixed** level $j$, independent of $h$. Use the same $`M,n`$ at this level and the scale

```math
B_0=\left\lfloor n^{1/(512ab)}/a\right\rfloor .
```

The input is a cover of the nonconstant single-shore images on both sides by products on a common partition with at most $`B_0`$ decoder marks per part. It suffices that **every word of each product decodes to data satisfying the batch condition of this level**. No test on other levels is used. The row maps are common to both shores with the given caps and recover the raw coordinates on the extended layer images. Then the number $W$ of products satisfies $`\log_2 W=\Omega_{a,b}(n)`$.

To see why this weaker requirement suffices, write $`k=ab`$, $`s=2k`$, $`l=64k`$ and $`\eta=2^{-4kl}/512`$. Choose $j$ with $`s^3/2^j\le\eta/2`$. For each shore, among equalities capable of failing on mixtures of parts, pack disjoint unpinned supports of size at most $s$. In each batch with an available opposite diagonal-shift pair force one opposite failure by the same parity assignment, freezing the decoder supports for both of its bits. This costs at most $`sn/2^j`$ temporary indices. On each packed support untouched by the freeze, each product must omit a pattern. Otherwise it could assemble a mixture violating both tests in the same batch. That is precisely where $`Q_*`$ suffices. Every diagonal assignment counted here is nonconstant because of the opposite failure. If there are no live batches, the packing is empty.

Each omission costs a fraction at least $`2^{-s}`$ on disjoint supports. Pin each round's maximal packing permanently to zero, after releasing the temporary freeze. Remaining active supports in live batches shrink, so there are at most $s$ rounds. With $`\gamma=-\log_2(1-2^{-s})`$, the [pin bound](https://github.com/amcnamara/research-complexity/blob/512cf6464b11d551b89686f89594a1c22906779e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-face-reads/pairs.md#force-an-opposite-failure-in-each-live-batch) is

```math
s^2\left(sn/2^j+(\log_2 W)/\gamma\right).
```

If $`\log_2 W\le\eta\gamma n/(2s^2)`$, this is at most $`\eta n`$ per shore. At most twice that many vertices per shore are lost to batches with no available opposite pair. The [remaining comparison argument](https://github.com/amcnamara/research-complexity/blob/512cf6464b11d551b89686f89594a1c22906779e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-face-reads/pairs.md#use-the-surviving-comparisons) only uses these conclusions, input recovery and common local maps. In each part the at most $`aB_0`$ demanded edges admit the weighted forest pruning at loss $`1/(64k)`$, followed by depth cuts losing another $`1/l`$. Their total weight is at most $`kM`$. After dropping compromised comparisons, discarded vertices and pin neighbourhoods, more than $`2n/(1-1/(64k))`$ edges remain. They force equal recovered labels between two vertices farther apart than $`4kl`$. Their at most $`2k`$ combined dependencies allow a mixture constant on each pruned component separating these vertices, since its components have diameter at most $`2l`$. This is the contradiction from that argument. Thus the product input holds with its original scale.

The product of block projections of each record above satisfies exactly this interface. Counting records gives (1), since $`n=\Theta_{a,b}(m)`$. In particular at polynomial width the boundary term is $`o(m)`$. No lower bound comes from repeated names on just one path of an adaptive computation.

## Upper bound without using any observations

At identity check the two address templates, matching all copies for the chosen regular site, including zero flags in the vertex, spacing and the two high prefixes. Check the origin exception directly. Regular templates use the **same** slots for the raw data for either type. In each batch read the corrected incident pairs in the horizontal data to evaluate the two shore tests, accumulating $Q$ and $C$. Accept the regular template just when $`Q\land\neg C`$. Test any checked suffix once. This costs constant width and $`O(m)`$ extra reads, even with arbitrarily many ignored but once-read trusted positions. It covers both orientations and never assumes that two coordinates coincide before checking. Substituting the relevant inverse rows of any $H$ costs $`O_b(m+q)`$ reads in addition to one pass, for $q$ checked zeros. The neighbourhood itself can be arbitrarily long within the stated polynomial convention.
