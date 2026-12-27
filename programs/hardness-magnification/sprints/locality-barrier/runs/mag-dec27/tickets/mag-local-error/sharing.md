# A common adaptive parity transcript

Suppose the encoder can first make up to $r$ arbitrary affine parity queries, adaptively, once for the whole string. For each output, once this common transcript is fixed, suppose the union of raw input supports on every residual path has size at most $a$. The residual paths may differ across positions. There is no restriction on reusing the common answers. With $`k=\lceil\log_2 K\rceil`$, $`\varepsilon\le1/32`$ and the same one-sided condition, we have
```math
 (r+1)(a+1)=\Omega\left(\frac{m}{(k+1)^2}\right).
```
In particular a common prefix of at most $d$ unrestricted parities followed by at most $d$ individual bit reads per output requires $`d=\Omega(\sqrt m/(k+1))`$. This also applies when all dense queries are linear combinations of $r$ fixed masks, even interspersed with local reads. Ask a basis first and use the results inside each tree. The conclusion does not hold by this proof with a different unrestricted prefix for each output.

## Coupling the shared observations

Use the $`M=m/8`$ blocks of the [four-pair gadget](planting.md). Set $`t=2(k+2)`$, $`s=64(r+1)t`$ and $`g=\lfloor M/s\rfloor`$. If $`g\lt t`$ the conclusion already holds. Otherwise form $g$ groups of $s$ blocks, plus any unused blocks whose switches always stay zero. In each group choose one marked block uniformly and independently, independently also of the seed. A group assignment $`x\in\{0,1\}^g`$ activates just the marked block in each group with $`x_i=1`$. For fixed marks and assignment the list has independent uniform suffixes of their prescribed types. This is a law on inputs independent of the encoder.

We couple all assignments for one seed with the following properties.

* Each fixed assignment and fixed marks have the specified marginal distribution.
* A random set of bad groups has expected size at most $`2rg/s`$. For **all** assignments supported off this set, the shared transcript is the same. Within each group the raw list then depends only on that group's switch, and the unused blocks are unchanged.

For each prefix query, split its linear part into contributions by group, assigning a constant and the unused blocks separately. Sample the unused blocks once. In each group run the [conditional parity simulation](planting.md#from-parity-queries-to-switch-reads) on the successive contributions of that group only. Supply the actual tree just the sum of the contributions and the unused part. Internally remember all contributions. Each simulation substitutes affine expressions inside its own group. Given the full history including internal choices, all unused variables are independent with their prescribed distributions. The next query is fixed by the history. Thus the same conditional sampling argument works even with adaptive shared queries. At the end sample remaining unused suffix variables and evaluate the substitutions in reverse. This last step restores the **whole list**, including the pivot blocks.

Use the same random tapes across assignments, with independent tapes between groups, and a fixed convention for selecting the next unused block in a nonconstant query. The simulation reads a block's switch only when consuming it. It never consults the marks directly. Select the next block from the reduced affine coefficients alone. Within a consumed block order the four possible values by their binary indices. At completion share a fresh uniform index per unused block across assignments, mapping it to a suffix of the prescribed type.

Run the coupling first on the zero assignment. Call a group bad if its marked block was consumed before the final completion. Each group consumes at most $2r$ blocks in expectation, since each contribution needs at most a geometric number of fresh coin trials of mean two. On the zero assignment these choices are independent of the marks. This gives the expected count of bad groups.

Changing switches only in good groups leaves the full simulation history identical by induction. No changed switch was needed during this history. At completion, only the marked unused suffixes with changed switches and dependent substitutions **in those same groups** can change. This proves the stated properties. Substituting across groups could spread a change everywhere, which is why the grouping is needed.

## Activating many switches

Choose a uniform $t$-element set $T$ of groups independently of the tapes. The probability it contains any bad group is at most $`2rt/s\le1/32`$. For each accepted singleton in a good group, choose an output distinguishing it from the zero assignment. Record every group whose bits occur on the two residual paths. At most $2a$ groups are recorded. All these choices precede $T$.

Use zero private switches when $T$ contains any bad group. Otherwise count as private each $`i\in T`$ with an accepted singleton and no other element of $T$ in its record. The count $P$ satisfies
```math
 \mathbb E P\ge t\left(1-\varepsilon-\frac1{32}-\frac{2a(t-1)}{g-1}\right).
```
A private switch can be recovered from its output on every subset of $T$ because the prefix and the residual observations then follow the selected zero or singleton path. The [private-switch upper estimate](bounds.md#bounded-parity-supports) therefore gives
```math
 \mathbb E P\le k+2t(\varepsilon+2^{-t}).
```
The upper estimate averages over an unconditional uniform subset of the independent $T$. It never asks for low error conditional on being good. Combining forces $`2a(t-1)/(g-1)\ge1/4`$. Since $`g\ge t`$ and $`M\lt s(g+1)`$ this proves the result.

The common observations are counted once in $r$. Computing their dense parities in the paid binary basis remains part of the [separate encoder charge](gates.md).
