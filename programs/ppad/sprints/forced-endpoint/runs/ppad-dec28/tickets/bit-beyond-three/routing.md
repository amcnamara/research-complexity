# Sharing the same incidence gates across whole names

A natural objection to the [sparse test](pack.md) is that a single name can use **all** its digits. An arbitrary affine summary confined to one field really can fail. Use [the product on that one field](products.md#two-steps-and-a-bank-of-guards), fixing all other data. The summary must be injective on that word by the all-ones translation argument, so its width must be at least $r$. Dividing the data permanently into independent groups of at most $D$ pins with separate affine summaries has the same problem. Any one such group is covered by at most $D$ fields. Each group needs at least its own width in summary bits, even if the affine coefficients depend on the controls. This argument assumes fixed output widths for the groups and no other data route.

Here is a redesign with a single set of physical digit gates. It handles all of [the sparse settings](pack.md#how-many-controls-the-circuit-covers), including the length-five lists, **together with** a second class that can look up every bit in selected data rows. This is a different upper bound from [the mixed readout](products.md#one-physical-circuit-defeats-that-conversion), which covers many more simultaneous products but uses at most three selected digits in its sparse case.

## Extra controls allowed

Keep the layout, the data names pointing into the blocks, the source and either endpoint promise, and the path bound $T$. In the second class the block rules can vary arbitrarily with the offset, subject to the following conditions.

* Call a block zero when every truth table in both maps there is identically zero. Call a data row passive when all four names point to zero blocks and both tables map the all-zero pair to zero. At most $k$ data rows are nonpassive. Only high bits, truth tables and reserved records are needed to compute these flags.
* A reserved rule can read the first 80 coordinates, any data coordinate, and its own coordinate. This suffices for instance for the two-step products on up to $k$ rows, with a guard reading itself. More generally the mask at each offset in a tested block may use an arbitrary pass set of low words, with both rules zero on passing words. These are arbitrary unary predicates on the entire name offset.

There is no new input flag. Use the sparse case when $`|J|\le k`$, and the second case otherwise. On the union, this choice is always valid. The circuit is total, with arbitrary behaviour outside the union.

## Fixed wiring and cheap selection

Let $R$ be a power of two in $`[r^2,2r^2)`$. Place the data rows in $R$ consecutive groups with $`g=\lceil (B/4)/R\rceil`$ rows per group, padding the last groups with zeros. Label the $`4g`$ fields within a group by a lane $h$, specifying a row position and one of the four names. An actual digit now has coordinates $`(b,h,j)`$, with group $b$ modulo $R$ and $`0\le j\lt r`$. Use $`4gR=B+O(R)`$ copies of the high-girth graph, indexed by $`(c,h)`$. Connect each digit to its usual edge $j$, but in copy

```math
(c,h)=(b+j\bmod R,h).
```

These are fixed wires. Every copy has one position per edge, since $`b=c-j\bmod R`$. Missing padded data are zeros.

In sparse mode enable positions with $`j\in J`$. In the second mode enable every position in a group containing a nonpassive row. Compute one enable bit per **pair** $`(b,j)`$ shared by all lanes there. This takes only $`O(Rr)`$ gates after finding the mask and group flags. Use exactly one input AND per nondistinguished digit and one XOR at each of its endpoints, with the omitted initial bit handled just as in [the single-field construction](pack.md#a-sparse-binary-encoding).

In sparse mode a copy sees at most $k$ edges. In the second mode any given enabled group $b$ contributes to a fixed copy on at most one edge $j$, since $`r\le R`$. Thus again at most $k$ edges are active. Forest recovery applies to every copy. In particular a fully active word has been spread over $r$ different copies.

## Get the decoded digits to the correct destinations

For each $c$ use $k$ slots. In sparse mode, slot $i$ asks for the $i$-th selected digit $`j_i`$ in increasing order. In the second mode it represents the $i$-th nonpassive **row**, in physical order. If this row is in group $`b_i`$, ask among the copies at $c$ for edge $`j=c-b_i\bmod R`$ when $`j\lt r`$, and otherwise return zero. Several requested rows in a single group can ask for the same edge. Empty slots are padded and ignored.

The row flags cost $`O(D\ell+B(\ell-r+1))`$ gates. One may use a unary saturating count of active rows at each prefix to assign ranks in $`O(kB)`$ gates. For a particular rank this yields at most one set bit among the row flags. Encode the position in $`O(B)`$ gates by a balanced tree. Each subtree sends a presence bit and its set-bit index, using its children and ORs of the corresponding index digits. The cost summed over heights is $`O(B\sum_{j\ge1}j/2^j)`$. Thus all $k$ row numbers, group indices, lane positions, and their table and high name bits cost $`O(kB(1+\ell-r))=o(N)`$ gates, including one-hot selection of the printed controls.

All cut formulas and slot choices for given $c$ are shared across the $`4g`$ lanes. Enumerate at most $`(r+1)^k`$ padded lists of digit positions for that $c$. A fixed formula per legal list and slot specifies the decoding subset of vertices. Repetitions in the list count only once in the forest. Over all $c$ these computations cost at most

```math
R(r+1)^k\,\mathrm{poly}(r)=2^{o(r)}=o(N)
```

gates. This uses the actual $k$ specified in [the layout](pack.md). Applying those formulas, including initial-bit handling, costs $`O(gRkv)=o(N)`$ gates on all the copies.

1. In sparse mode rotate the output bundles for each slot by $`j_i`$, so at index $b$ read the lane vector from $`c=b+j_i\bmod R`$. All fields now have the ordered digit slots of the earlier decoder.
2. In the second mode rotate by $`b_i`$ for each slot, so at index $j$ read the lane vector from $`c=b_i+j\bmod R`$. At the first $r$ indices select the four lanes for the specified row. These are its four full low words.

Each variable rotation uses a binary multiplexer per wire and per digit of the shift. The charge is $`O(kgR\log R)=o(N)`$. Selection within the lanes at the end costs $`O(krg)=o(N)`$. There is no separate selection tree of size $r$ at each digit.

## Finishing the second class

Keep all reserved coordinates individually and the up to $k$ nonpassive rows. The remaining state bits stay zero from the source on applying either map, since their named blocks are zero. Every reserved rule uses only its own bit, a small fixed coordinate or an address that can be matched against the $k$ selected row numbers. Thus computing the reserved coordinates costs $`O((D+1)(k+1)\ell)`$ per map value. For the selected data rows a multiplexer on the eleven blocks suffices per name, costing $`O(k(D+\ell))`$ in all. Unroll the promised prefix and compare the states as in [the earlier count](pack.md#pay-for-the-whole-readout). Even with both last-stage circuits built, this adds only

```math
O\big((T+1)(D+1)(k+1)\ell\big)=o(N).
```

The size is still $`3(M-1)+o(N)`$ and the same three cells per digit can be erased under zero restrictions. This defeats the suggested extra charge merely for needing full information about a word somewhere on the promise. The [larger product test](products.md) can require many more than $k$ selected groups in one setting. That case is outside this routing guarantee.

## Replay

[routing.py](routing.py) holds the masks and wire endpoints fixed during each data calculation and checks both slot permutations with the same incidence layout. It tests eight edge positions, 64 groups and three rows per group. It covers all 219 subsets of at most five digit positions and 504 row selections including coincident groups, wraparound and the initial bit. The small graph tests the routing and recovery identities. The vanishing overhead is the large-width count above.
