# Rereads versus width for exact endpoint labels

**SYMMETRY · candidate for [structure](../../../../../../OBLIGATIONS.md).** Consider the [overlapping unary family](https://github.com/amcnamara/research-complexity/blob/b1ebc66f983f4df9dcd1d8bff6e58ff5f88fb169/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-label-errors/errors.md#setup-and-the-stronger-tradeoff) with $n$ vertices on each shore. A polynomial-width deterministic scan using a fixed access sequence needs $`\Omega_{a,b}(n)`$ reads beyond first occurrences, even with arbitrary polynomial zero padding and a change of names of fixed forward and inverse locality $a,b$. In fact **linearly many distinct coordinates** must be reread. The bound is tight in order for the best encoding and for every encoding with linear total length. The dependence on padding for a prescribed encoding can be different.

## Cost and objects

The connected bipartite graph has $M$ edges, degrees two or three and $`5n/2\le M\le3n`$. The original dimension is $`m=M+1`$, including colour. The two layers have colour zero and edge bits

```math
A(u)_{ij}=r_i\oplus u_i,\qquad
B(v)_{ij}=r_i\oplus v_j,\qquad r_i=[i=1].
```

Here $u,v$ range over all $n$-bit labellings of the left and right vertices. The [unary pair](https://github.com/amcnamara/research-complexity/blob/b1ebc66f983f4df9dcd1d8bff6e58ff5f88fb169/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-overlapping-layers/obstruction.md#the-unary-pair) has these as the two composition fixed sets. Both common words are internal. The all-zero word $`A(r)`$ is the source and belongs to the left layer alone. The nonzero endpoints in all components are precisely the symmetric difference minus that source. There are $`2^{n+1}-5`$, all blue.

Adjoin $h$ zero bits. Apply one bijection $H$ of the entire $`d=m+h`$ bit cube which fixes zero and preserves colour. Its rows and those of its inverse read at most $a$ and $b$ named inputs respectively. Both bounds are fixed positive integers. There is no bound on how often a name may occur in these tables. Write $F$ for the encoded nonzero endpoints. Require the scan to recognize $F$ **exactly on the entire cube**, including rejection of inconsistent helpers.

The scan may depend on all tables. Each step reads a single word coordinate selected in advance, then changes state as a function of the step, state and bit. At most $w$ states are available at each level. The schedule is the same on every word. Write $`t_j`$ for the number of occurrences of coordinate $j$ and use

```math
R=\sum_j (t_j-1)_+,\qquad D=\#\{j:t_j\ge2\}.
```

This counts repeated helper and colour reads too. Append one ignored inspection of every skipped coordinate. This preserves $R,D,w$ and gives length $`d+R`$. A fixed schedule that sometimes ignores the answers is still charged for those slots. All logarithms below are binary.

## A quantitative transfer

For old edge $e$ let $`J_e`$ be the new names in its inverse row. Mark the union $J$ of these names, with $`|J|\le bM`$. Choose $`B_0\to\infty`$, $`B_0\le m`$, so that every set of at most $`aB_0`$ old edges contains a forest retaining at least a $`1-1/(64ab)`$ fraction of the set. We use the following earlier candidate lemma.

> For **every** partition of all $d$ new coordinates into parts each containing at most $`B_0`$ marks, an exact cover of $F$ by products over those parts has at least $`2^{c_{a,b} n}`$ members for a fixed $`c_{a,b}\gt0`$ and all large $n$. A product allows a set of local bit patterns independently in every part. It contains only accepted words. The products may overlap.

This is the [marked product bound](https://github.com/amcnamara/research-complexity/blob/b1ebc66f983f4df9dcd1d8bff6e58ff5f88fb169/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-extra-labels/padding.md#partition-by-decoder-reads), proved from the [two-layer obstruction](https://github.com/amcnamara/research-complexity/blob/b1ebc66f983f4df9dcd1d8bff6e58ff5f88fb169/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-overlapping-layers/obstruction.md#1-a-small-cover-would-allow-independent-choices-in-each-block). The premise counts distinct decoder names in a part, so unmarked helpers can be placed freely. In that proof, few products let one fix few labels on each shore so that arbitrary part mixtures satisfy the decoded equalities. The forest condition applied to each part's weighted demands then forces agreement along a large surviving component, contradicting recovery at two distant vertices. The earlier lemma is used with its exact acceptance condition. We do not infer it from a one-pass width lower bound.

Partition **time** into consecutive blocks by first occurrences of marked names. Close each block just after its $`B_0`$-th new mark except that the final block includes all trailing positions. This gives

```math
q=\max(1,\lceil |J|/B_0\rceil),\qquad q-1\le bM/B_0 .
```

Give each coordinate the home block of its first read. The home sets partition the **coordinates** as in the lemma. Write $C$ for the coordinates read outside their home, and $`P_C=\{x|_C:x\in F\}`$ for the attainable patterns there.

**Claim.** The schedule satisfies

```math
c_{a,b}n
\ \le\ \log |P_C|+(q-1)\log w
\ \le\ D+\frac{bM}{B_0}\log w
\ \le\ R+\frac{bM}{B_0}\log w .
\qquad (1)
```

Give every accepted word a tag consisting of its restriction to $C$ and the entering states of blocks two through $q$. Fix a nonempty tag class. Take the product of its projections on the home sets. For any member of that product choose, separately for each block, a word of that class supplying its home coordinates. During that block the entire sequence of bit values equals the sequence for its supplying word. Every other coordinate read there lies in $C$ and its value agrees across all suppliers. This includes a coordinate read any number of times within a block.

Starting with the common initial state, induction gives each prescribed boundary state and acceptance at the end. In particular the product cannot contain a spurious encoding. These products cover $F$ and number at most $`|P_C|w^{q-1}`$. Apply the lemma, then use $`|P_C|\le 2^{|C|}`$ and $`|C|\le D\le R`$. This proves (1).

Nothing here charges a shared name once per boundary. Repeating a single flag across every block contributes at most one bit to the first term. Many exact copies of one bit still contribute only one bit if these are the only shared coordinates. More generally, if on accepted words all the shared values are determined by $p$ original bits, then $`\log |P_C|\le p`$. Repeating many flags confined to a sublinear set of original inputs does not suffice at polynomial width. Concentrating all rereads within their home blocks contributes zero.

## Width scales and upper bounds

By the [graph estimates](https://github.com/amcnamara/research-complexity/blob/b1ebc66f983f4df9dcd1d8bff6e58ff5f88fb169/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-overlapping-layers/graphs.md) we may take $`B_0=\lfloor n^{1/(512ab)}/a\rfloor`$ in the polynomial-time construction. We may take $`B_0=\lfloor\lambda n/(2a)\rfloor`$ for a positive constant $`\lambda`$ in the existence construction. In particular, for any integer $`D\le c_{a,b} n/2`$ the respective width lower bounds are

```math
2^{\Omega_{a,b}(m^{1/(512ab)})},\qquad
2^{\Omega_{a,b}(m)} .
```

They hold at every finite padding length. With polynomial padding and polynomial width in the enlarged length or its fixed-slot print, $`(q-1)\log w=o(n)`$. Thus even the shared restriction has exponentially many attainable values. A count of all rereads alone can overstate their usefulness.

* At identity, read colour and any zero suffix once, check the source exclusion, and scan the edges grouped by left vertex, then grouped by right vertex. A group checks equality after removing offsets using one saved bit. Take exclusive OR of the two accumulated validity flags. This costs $`R=M`$ at constant width. A more economical order is to traverse the alternating cycle and inspect every chord at both of its ends, as detailed below.
* For any prescribed $H$, simulate these tests using local lookups in the inverse table. Check each decoded colour and helper once and each decoded edge twice. The decoded edges of the first pass suffice for nonzero testing. Thus at most $`b(2M+1+h)`$ actual bit queries suffice, with $`2^{b+O(1)}`$ states, before optional ignored reads. Reading the inverse on the whole input and testing every decoded helper ensures rejection of inconsistent encodings. Consequently $`R=O_b(d)`$. In particular $`h=O(m)`$ gives matching order **for every encoding**.
* For the two cycle-plus-chord constructions, start with a cycle edge and continue in cyclic order. Between consecutive cycle edges read the chord, if present, of their common vertex. Keep the first cycle value for the closing vertex, taking its chord at the end. At each vertex check the two corrected cycle values and any corrected chord value for equality, accumulating the result into its shore's flag. Store the preceding corrected cycle value, the first value, a possible chord value, and flags for the two tests, nonzero and fixed bits. The schedule specifies the offsets. Seven bits of state suffice, with exactly $`M-2n=\lceil n/2\rceil`$ repeats, one per chord. This works unchanged after a coordinate permutation.

## Repeating one order

A further distinction concerns $p$ full passes in the same order, even if some passes are reversed. Partition the underlying order once using the same marks. Each pass visits each part contiguously. Group accepted words by all states between the $`pq`$ visits, at most $`w^{pq-1}`$ tags. Take the same supplying word for a given part on **every** visit. Each visit reproduces its entering and leaving states, or final acceptance. This is a product cover with no extra shared pattern. Consequently

```math
(pq-1)\log w\ge c_{a,b} n,\qquad p\log w=\Omega_{a,b}(B_0).
```

In the existence family, polynomial width needs $`\Omega_{a,b}(n/\log n)`$ such passes. This last order of growth is attainable for identity with polynomial width. In any common order, assign $`\lfloor\log n\rfloor`$ vertices to each pass. For each assigned vertex store its first corrected bit and accumulate a failure on its shore if subsequent values differ. The position in the pass specifies whether a bit is first. Track the global flags across passes. This costs $`O(n/\log n)`$ passes with $`O(n)`$ width. Allowing two different orders changes this conclusion.

## Accounting and logical scope

Clear all added bits in both unary proposals on every input before conjugating by $H$. Words off the zero slice then have no mutual incident edges. Conjugation preserves the entire directed graph, source and colour. With $`p_0=\lceil\log(d+1)\rceil`$, both maps of the bijection cost $`d((a+b)p_0+2^a+2^b)`$ bits together. Each substituted proposal row reads at most $`ab`$ names. Both rewritten maps cost $`2d(abp_0+2^{ab})`$ bits, besides logarithmic headers, by [fixed-slot substitution](https://github.com/amcnamara/research-complexity/blob/b1ebc66f983f4df9dcd1d8bff6e58ff5f88fb169/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-extra-labels/padding.md#realization-and-print-on-the-enlarged-cube). The schedule and its transition tables use $`O((d+R)(p_0+w\log(w+1)))`$ bits. All the displayed upper bounds have polynomial print. The lower bound even allows free advice for choosing the scan.

The known source and common colour concern the description. This result concerns membership of a supplied **vertex word** in the full set of valid answers. The colour on every one of these descriptions is blue. A constant answer suffices for that decision. There is no implication here forcing an unrestricted separator to recover labels or to use a fixed access pattern.

## Formal coverage

[Replay.lean](Replay.lean) proves the arbitrary mixture step and the cardinality transfer for an arbitrary finite alphabet of shared patterns. It takes deterministic block behaviour, a home assignment, agreement on reads outside the home and an abstract lower bound for any mixture-closed tagging. Use the attainable patterns as the alphabet and the marked product bound for the latter hypothesis. Empty tag classes cost nothing, and every nonempty class supplies a product by choosing one representative per part. The passage from a schedule to blocks, the previous graph result and all asymptotic conclusions are by hand.

On Lean 4.19.0 with [mathlib](https://github.com/leanprover-community/mathlib4/tree/c44e0c8ee63ca166450922a373c7409c5d26b00b), `replay` reports no axioms. `tag_bound` uses `propext`, `Classical.choice` and `Quot.sound`.

```sh
p=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-label-rereads
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" --trust=0 -j1 -t0 -DwarningAsError=true "../$p/Replay.lean"
)
```
