# Shared binary gates

Assume binary AND and OR, unary NOT, free fan-out and one gate charge per operation. Let $G$ be the size of any circuit computing all the bits of the **same map** $F$ of the [main statement](result.md). Wires to the decoder are free and no gates of the decoder are counted.

## A lower bound independent of query depth

Write $`H=\lceil\log_2 |F(D)|\rceil\le w^4`$. Then
```math
G\ \ge\ \max\{T,\ bm-1-H\}.
```
The first term holds since each distinct nonaffine output up to complement must occupy a separate gate. To prove the second, begin with $bm$ separate input components and process the circuit in topological order. Attach each gate to the components of its input ancestors, joining two components if necessary. A gate fed exclusively by constants needs no component. One gate makes at most one join. Each nonconstant output is now a function of one component, so equal output vectors permit splicing whole components of the two inputs without changing the output.

**At most one component touches every word.** Suppose two do, named $A$ and $B$. Make $`H+1`$ disjoint pairs of words. In the first slot of each pair pick a bit from $A$ and another bit from $B$. In both slots start from a common label for that pair. Choose labels so the radius-two Hamming balls for different pairs are disjoint. Greedy choice works since $`(H+1)\sum_{j=0}^4\binom bj\lt Q`$ for $`w\ge64`$. Give every unpaired word a distinct value outside all these balls. This too is possible since $`(H+1)(1+b+\binom b2)+m\lt Q`$.

In each first slot flip the chosen $B$ bit and independently either flip the chosen $A$ bit or leave it. All $`2^{H+1}`$ lists lie in $D$. If two lists with different choices had equal outputs, undo the $B$ flip in both at a pair on which they differed. The two altered lists would still have identical outputs. Only the inputs in $A$ differed before the edit, and that component is unchanged by it. Exactly one of the new lists has a collision, a contradiction.

**At most $H$ components miss a word.** Let their number be $h$. Select one input bit per such component. Fix all other bits so strictly more than half of the $`2^h`$ assignments to the selected bits give lists in $D$. This follows by averaging, since a uniform list has collision probability at most $`\binom m2/Q\lt1/2`$.

Two different surviving assignments cannot have the same output. Otherwise pick one selected bit where they differ. Splicing its entire component into the first assignment flips just that bit and preserves the output. If this creates a collision we are done. Otherwise pick a word missed by the component. In both the original and the flipped list replace that word by the **flipped** value of the word containing the selected bit. The two outputs are still equal. The replacement is outside the differing component and is identical on both sides. The flipped list now has a collision. The original remains distinct since in the flipped list before replacement no other word had the flipped value. This contradicts separation. Therefore $`2^{h-1}\lt |F(D)|\le2^H`$ when $`h\ge1`$, as required.

Starting with $bm$ inputs and finishing with at most $`1+H`$ components needs at least $`bm-1-H`$ joins. This argument needs no parity model.

## Upper costs for the grouped flags

For $`b\le d\lt 2b`$, compute pair equalities with $`O(bm^2)`$ gates. Otherwise use the groups of [the construction](encoding.md). Sorting each group and each two-group union with a source bit on each record gives all the flags using
```math
O\big(b g^2 k \log^2(2k)\big)
 = O\big(m^2 b^2 \log^2(2k)/d\big)
```
gates. For intersections, order ties by the source bit so that a boundary between sources in an equal-value run detects a common label. A [Batcher sorting network](https://doi.org/10.1145/1468075.1468121) on $u$ records uses $`O(u\log^2(2u))`$ comparators by padding to a power of two and using recursive bitonic merges. Each comparison and conditional exchange takes $`O(b)`$ gates on $`O(b)`$-bit records.

Here is a smaller simultaneous bound at $`k=2^{\lfloor w/2\rfloor}`$ and $`g=2^{\lceil w/2\rceil}`$. Let $`\sigma=\log_2 7`$. The size is at most
```math
m^{(3+\sigma)/4+o(1)}\qquad ((3+\sigma)/4\lt1.452).
```
This is an upper estimate using elementary matrix multiplication. It allows a circuit that shares work across outputs while the function of each output still admits its own shallow tree. The circuit itself need not evaluate those trees.

Sort the $m$ records by label and group. Detect internal duplicates from consecutive identical records. For an integer $`1\le t\le m`$, call a label light when it occurs at most $t$ times, counting repetitions. The other labels are heavy. Split the incidence product by these two types, following the [sparse multiplication method of Yuster and Zwick, section 3](https://theory.stanford.edu/~virgi/cs367/papers/sparsemult.pdf#page=5).

* For every sorted record, check the next $`t-1`$ records, ignoring out-of-range indices. Record a pair of different groups if both labels agree. This catches all light contributions, and extra true heavy contributions are harmless. Sort these candidate pairs with one marker per group pair to read the presence bits.
* Identify the start of each heavy run by a boundary test and a comparison with the record $t$ places ahead. Use prefix counts of heavy starts and propagate the heavy bit of the most recent run start. Thus each occurrence in a heavy run has its heavy index. There are at most $`u=\lfloor m/t\rfloor`$ such indices. Scatter the records into a binary presence matrix of dimensions $`g\times u`$ called $P$ by sorting the valid pairs of group and heavy index with a marker per address. Multiple occurrences set a single bit.
* The positive off-diagonal entries of $`PP^{\mathsf T}`$ give all heavy contributions. Split the columns into groups of $g$, pad the last with zeros, multiply square matrices and add. Use the ring of integers modulo $`2^{w+1}`$. The true entries are between zero and $m$, so the final positivity test is exact. Take the OR with the light results.

All routing here has fixed wiring. Sort invalid items after valid items, break ties with markers last, and flag a marker if its predecessor has the same key. Resort the markers to their fixed output positions. Prefix operations on records use associative counts or the rightmost defined value and can be done by doubling the interval length at each stage. Word lengths, tag lengths and modular arithmetic use at most polynomially many gates in $w$ per operation. There are $`O(mt+g^2+m+gu)`$ records.

For completeness the square product uses [Strassen's seven products](https://doi.org/10.1007/BF02165411). For block rows $`(a,b'),(c,d')`$ and $`(e,f),(h,i)`$ form
```math
\begin{aligned}
p&=(a+d')(e+i), & q&=(c+d')e, & r&=a(f-i),\\[0pt]
s&=d'(h-e), & u'&=(a+b')i, & v&=(c-a)(e+f),\\[0pt]
z&=(b'-d')(h+i).
\end{aligned}
```
Expansion gives rows $`(p+s-u'+z,r+u')`$ and $`(q+s,p-q+r+v)`$. Thus $7$ half-size products plus $`O(g^2)`$ additions give $`O(g^\sigma)`$ ring operations. The resulting total is
```math
O\left(\left(mt+g^2+\left(1+\frac{m}{tg}\right)g^\sigma\right)
  \mathop{\mathrm{poly}}\nolimits(w)\right).
```
Take $`t=\lceil g^{(\sigma-1)/2}\rceil`$. Since $`g=\Theta(\sqrt m)`$, this yields the claimed exponent.

This construction has a useful limitation. Its cross-group flags include Boolean matrix multiplication by restriction. Use two collections of $a$ groups with $`a\le\min\{k,\lfloor g/2\rfloor\}`$. For a binary matrix row in the first collection, slot $j$ contains label $j$ for a one and a private filler for a zero. Use the same labels and fresh private fillers for columns of a second matrix in the other collection, padding all unused slots privately. There are enough labels. The $`a^2`$ cross flags are the Boolean product. A near-linear gate upper bound for this specific map would give $`a^{2+o(1)}`$ gates for Boolean matrix multiplication at $`a=\Theta(\sqrt m)`$. Other exact encodings are not required to expose these flags.

Finally substitution into a decision circuit of size $C$ for the exact square threshold gives a distinctness circuit of size at most $`G_{\rm flags}+L+O(1)+C`$. A redesigned circuit for the decision alone can discard the whole encoding. No MCSP gate lower bound follows.
