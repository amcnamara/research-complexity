# If the printer can compute the truth entries

There is a useful distinction in how to impose the projection. Keep the label, source, locality and physical read requirements throughout. Under the **weaker** condition that only the new name fields must be constants or literals, the target width is achievable. One can in fact use constant names. The construction computes some of the new truth bits from the old address list.

## Setting the switches

For each old proposal, put the $m$ data tokens and $2m$ query tokens in fixed order. Set an unused query to request address zero. Pad to $N$, the next power of two at least $3m$. The printer sorts the token **indices** by address, data before requests at a tie, then by original index. Put padding last. This information depends only on the print. The sorted order specifies a permutation from original to sorted positions.

Use the classical [Beneš rearrangeable network](https://doi.org/10.1002/j.1538-7305.1964.tb04103.x) for a fixed template with a binary choice per switch. Here is the full argument needed for this use. A size-two network has one switch. At a larger size pair the inputs and pair the outputs. The tokens are edges joining their input pairs to their prescribed output pairs. This bipartite multigraph is two-regular, so color each even cycle alternately, including parallel pairs. A switch at each input pair assigns its two tokens to the two colors. Each color induces a permutation of size $N/2$, handled recursively. The output switches restore the prescribed order within each pair. Deterministic tie choices in the cycles suffice. Thus there are

```math
                       b(N)=N\log_2 N-N/2
```

switches, and reversing the stages with the same settings inverts the permutation. The printer computes those settings in polynomial time. I used the abstract of Beneš, *Optimal Rearrangeable Multistage Connecting Networks* (1964), for the historical comparison.

## Cost and sharpness at fixed target names

In the actual circuit each data token holds a flag and a bit of the current word. Every other token initially holds two zeros. Permute these two-bit records by the switches. Scan, replacing a running bit on data tokens, then invert the permutation on the running bits. At the original query positions this returns every requested bit, even if they all select one coordinate. All bits traversing a switch in this circuit have constant aggregate width, and the selection uses boundedly many ordinary binary gates. No address moves with them.

Use these circuits in [the physical construction](upper.md) with the switch settings as program bits. Use the same settings on both evaluations of a given map and on the reverse passes. No old query address is needed as a separate parameter. Retain at most $8m$ original truth bits and $4m$ arity bits as parameters. The zero test still masks every program input, while $S(0)$ comes from the original entry-zero bits. Thus the proof of both directions, including invalid copies, the zero source, mixed answers, cycles and isolates, applies unchanged.

* Each retained old metadata bit has one positive direct copy forward, none backward. There are **also** $2b(N)$ computed control entries forward, none backward. These are roots of the same program trees. Computing them may inspect old names and arities repeatedly. There is no literal copy bound on this dependence.
* The width is $`O(m\log(m+1))`$. The two maps together name each vertex bit at most three times. At most $3M$ names are genuine. With $4M$ fixed-width name slots and $12M$ truth and arity bits the print is $`O(m\log^2(m+1))`$ bits, including framing.

This width is optimal up to constants **when the target names are fixed**. The [matching family](restriction.md) on $`n=2^k=\Theta(m)`$ data coordinates has $`2^{nk}`$ distinct source-label sets. If two address lists differ in one selected location, a unit data vector separates their nonzero tails in that location. Distinct label sets require distinct target prints with fixed label reading. With all names and framing fixed at a given length, $12M$ other bits yield at most $`2^{12M}`$ prints, even with computed entries. This lower bound is only for that fixed-name comparison.

Run `python3 -B switches.py`. The checks cover all 40,346 permutations of sizes two, four and eight in both directions, and 5,898 data and request tuples through width three. They exercise just the routing and scan. The comparison explains why an argument against literal bits on the **full** ordered print must include the truth fields.
