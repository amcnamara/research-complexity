# Separating the three requirements on the seed

The [conditional obstruction](criterion.md) needs witness separation near losing inputs of an easy predicate, a short verifier and a monotone size lower bound, all at one scale. These controls distinguish the requirements.

## A repair with addresses computed on actual perfect matchings

Use the exact template of the conditional obstruction, taking the easy predicate identically false. Take a hard degree-three matching core at side size $`\lfloor d/8\rfloor`$ and adjoin $`\lfloor d^{2/3}\rfloor`$ isolated four-cycles. For all large $d$ these use fewer than $d$ flags. Ignore the unused positions. Words are the full perfect matchings, each with a linear-size verifier. These tests have exponential monotone cost by restricting the cycles to ones.

Include in the list for the address lemma one family for each fixed core matching, containing **all** its extensions across the cycles. This adds at most $`2^d`$ families of size $`2^{\lfloor d^{2/3}\rfloor}`$, exceeding the required cutoff. Thus the very same address circuit covering all requisite local families can cover these also.

Pin the cycle primaries to one and **all** dispersed copies to zero. Every successful word certificate still implies a full primary matching of the owner, since the mixed choice omitting a primary needs a dispersed one. Conversely any successful primary core matching has an extension with an address whose first index is outside the matching, for instance an unused index. This extension needs only primaries. If only actual flag indices are used as addresses, choose a core index outside this particular matching. One exists for all large $d$ since the pruned core is hard, hence has more than one perfect matching. When using that variant include extensions with a specified outside core index by choosing the color after fixing the core matching. The result is exactly the hard independent OR again, covered by $`r+1`$ centers per owner.

Here even a sublinear number of extra primary pins per owner suffices beyond removing the dispersed reads. The address circuit uses the matching itself. The failure is that one surviving primary input can have many different witnessing words. Surjectivity on those words helps the repair.

## Many separated witnesses with easy verification and easy monotone size

Write $`d=2m`$ and take a binary linear code on $m$ positions defined by at most $`m/2`$ parity checks. We use a fixed incidence graph with every position in four checks and the following property for some absolute $`\delta\gt0`$. Every nonempty set of at most $`\delta m`$ positions meets some check exactly once. The checks can have varying sizes.

Here is a short existence proof for large even $m$. Each position independently takes four distinct uniform neighbors among $`m/2`$ checks. A bad set of size $s$ would have at most $`2s`$ neighbors. The probability of such a set at this size, for $`s\le m/4`$, is at most
```math
\binom ms\binom{m/2}{2s}(4s/m)^{4s} \ \le\ (16\mathrm e^3 s/m)^s .
```
This sums to $`o(1)`$ for small enough fixed $`\delta`$, by splitting at $`\sqrt m`$ and bounding each part by a geometric series. The dimension is at least $`m/2`$. Each nonzero codeword has weight greater than $`\delta m`$, since a single incident position would violate its check.

For each codeword take the $m$ flags $`(i,\text{bit at }i)`$, one of two per position. Use $`E=[|X|\ge m+\lfloor\delta m/2\rfloor]`$. These words have pairwise union size greater than $`m+\delta m`$, meeting (1) for large $m$. Checking one word takes linear Boolean size by the total number of incidences. Nevertheless (2) has polynomial monotone size.

Start with the available flags as the options for each position. In each round keep an option only if it is present and **each** incident check allows it together with some available choices at the other positions in that check. This is a monotone test. For the other positions accumulate reachability of the two parity states by AND and OR, starting with just parity zero. Use $`2m`$ simultaneous rounds, enough to stabilize since each strict change deletes a flag. Accept if $E$ holds or all final option sets are nonempty. This costs polynomially many binary monotone gates, even recomputing the parity sets for each incidence.

A contained codeword survives by induction. Conversely, suppose $E$ fails and every final set is nonempty. The positions with both options left are fewer than $`\delta m`$ since every position uses at least one flag. If there were any such positions, some check would include just one, so with its other values fixed it could support at most one of the two options there. This contradicts stability. Thus every position has a unique value, and stability implies they jointly satisfy all checks. This proves the upper bound.

## Counting without the verifier condition

Use the same word collection but take arbitrary subfamilies. Every subfamily retains the separation and gives a different function, since on the exact support of a word below threshold it returns precisely the membership bit. There are at least $`2^{2^{m/2}}`$ resulting functions. On $`2m`$ inputs, circuits of size at most $`s=2^{m/4}`$ have at most $`2^{O((s+1)\log(s+m))}`$ descriptions by specifying two incoming wires and a gate type per gate, plus the output. Thus some subfamily meets the **exponential** monotone lower bound and separation simultaneously. This counting argument does not give a short verifier. In fact the number of linear-size Boolean verifiers, even with existentially chosen extra inputs, is only $`2^{O(m\log m)}`$ for each fixed linear size factor, since unused guesses can be dropped. The expressive power of a graph of linear order cannot be justified by the unrestricted counting argument.

These examples do not rule out a different family meeting all three conditions. They rule out dropping one of the requirements in an application of the conditional obstruction to native HALF-CLIQUE.
