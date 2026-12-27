# Price of a fixed semantic interface and the cost of avoiding it

Keep the [quadratic decision problem and its block size](branches.md). Take $`L=N/B`$ packed blocks and call a block covered when it satisfies [(11)](range.md). The number $u$ of uncovered rows is polynomial in $n$. The stronger range uses a sufficiently large absolute constant. The simpler $`h/4`$ range in the first proof also suffices here, with exponentially small uncovered fraction.

## Which implementation pays

Assume **one fixed vector** of $D$ actual signals in a binary outer DAG. For each covered block this vector gives the stipulated sufficient message on all full inputs. Lists of physical signals may overlap. In fact a fixed postprocessing of the vector, even with that block's two selector values supplied as extra information, suffices. The postprocessing receives no further outside data. The two affine functions of the complement can differ from block to block and need not themselves be exposed. Let $S$ count the union of the ancestors of the vector, charging every physical gate once. No condition is imposed on paths to those signals. The inner witness basis remains charged De Morgan.

Append the $u$ uncovered raw bits as free outputs. Fix any set $I$ of raw positions meeting each block in at most $`t=\lfloor n^2/16\rfloor`$ positions. On the face with zeros elsewhere every local pattern lies in the ball, even if the global table is rejected. Given the augmented vector and the actual selector pairs on all covered blocks, the [branch theorem](range.md) determines every pattern. Thus the augmented vector has at least

```math
 2^{|I|-2L}
 \qquad (15)
```

different values on this face. This is an information bound. No gates for the selector pairs have been granted to the DAG. Merely finding an isolating branch depending on the pattern would leave open whether the actual selectors provide those branches.

**Separate extraction input.** Apply [CHARGE's capped face inequality (5)](../mag-charge-semantic/cost.md#a-general-capped-face-inequality) at `6a77fd1c472b5dbd5d38664a2181e9cd90818d19`, a candidate adaptation of [Zhang v1, proof of Theorem 4.6](https://zenodo.org/api/records/25438060/files/paper_cc_journal_zenodo.pdf/content#page=12). Use width $`D+u`$, $`K=2L+1`$, $`\ell=1+\lceil\sqrt{nt}\rceil`$ and $`R=9\ell`$. Eventually $`R\le t\le B`$. The conclusion of that inequality would give an image of size at most $`2^{|I|-2L-1}`$ on some permitted face. Hence its size hypothesis must fail. With $`BL=N`$ this gives

```math
 S\gt 3N-4(D+u)-1-N\left(\frac{n}{\ell-1}+\frac{6R}{t-R+1}\right)
 =3N-4(D+u)-O(N/\sqrt n).
 \qquad (16)
```

The factor six reflects the two outside bits. In particular $`D=o(N)`$ gives coefficient three even for arbitrary binary outer functions with free constants. No summation of separate block circuits was used. The capped extraction and its verification belong to CHARGE. The new input to it is (15). The proof uses neither the supply of physical stops in [the multiple-port result](../mag-oracle-selector/ports.md) at `d977e7202cd80dcd9e6368906aab699fa7a29d84` nor the short zero certificates of the [hour-one control](../../reports/2026-12-27-042444-hour-01.md#outside-selectors-with-short-certificates).

## A matched bit-query example

For an attainable price use the [projection labels of MERGE](../mag-merge/decision.md#smaller-oracle-interface), at `17cd902514466798689f3623a3d6b2ea475cf952`. Take $`s=n^2`$, $`w=\Theta(s\log s)`$ sufficient for a live projection index or failure word, $`d=2^{\lfloor\log s\rfloor}`$, and $B$ the largest power of two at most $dw$. Use this partition throughout the comparison.

Choose two distinct outside raw bits per block as the affine pair. Include both bits and the $w$-bit word, masking odd positions by the first bit and even positions by the second. A one-bit query reads the block and the two bits to produce the requested masked digit. At fixed complement, equal messages mean identical live patterns or two impossible patterns. The first join internally unmasks each child. Joins on up to $d$ children recover the concatenation if all children are live and return its own projection label or failure. The root only tests validity. Rejection of a dead child is sound because projection of a global witness would make each child live.

This is one Boolean oracle language with constant mode tags and $`O(n+\log w)`$ fixed header pins for dimensions, location and digit. The total costs are

```math
 Q=O(N/n^2),\qquad
 A=O(n^4\log n),\qquad
 H=O(n/\log n),\qquad
 P=O(Nn^2\log n)
 \qquad (17)
```

for one-bit answers, maximum query arity, maximum number of queries on a path and total pins including repetitions, respectively. Indeed there are at most $`2N/B`$ nodes with at most $w$ queries per node. A join can take $`d(w+2)`$ word and mask pins. Two shared constants suffice. The example pays for raw selectors by wire references. Computing arbitrary prescribed parities could cost more. The detection of a small image in CHARGE uses the binary incoming-wire allowance before its equation (7). A unit-price oracle adds up to $A$ incoming pins. This is the failed ordinary step, with no wire separation claimed.

## A packed oracle redesign forcing raw observations

Now remove the masks, giving the same price with the unmasked labels, and change how the labels are formed. Use the guard idea of [SYNTH's packed redesign](../mag-synth-adaptive/packed.md) at `329f7b6c46732de6523a107f4344d905458e4bc1`. Here we choose a simpler guard and align it with the specified packed partition. This avoids an inference from adaptive identification to local messages.

At the first stage, in each block expose only two guard queries on its raw bits, OR and the indicator of at least two ones. Reduce the pairs in a tree of fan-in at most $d$ using two one-bit queries per parent. They compute the same two tests on the union, since a second one is either in one child or witnessed by two active children. Let $G$ be the final indicator of at least two ones. Give $G$ to each original bottom query. On zero this query returns the corresponding digit for a zero block, otherwise its original digit. There are no individual mask wires for the raw bits. Keep the original joins. When $`G=0`$ the real table and the zero substitute are both accepted. The circuit remains exact. Adding guard tags to the single language, $`O(N/B)`$ queries, one pin per original bottom answer and $`O(n/\log n)`$ depth preserves all four orders in (17).

Fix any covered block. On **all unit tables in that block**, every nonraw wire is the same. The initial guard answers reveal the block and no finer location, and all payload answers are forced to the zero evaluation. If a fixed vector omits two raw bits in this block, its values coincide on those two unit tables. The complement is zero in both, so even supplying the prescribed outside pair for free cannot distinguish them. This contradicts separation on that attainable branch. Consequently any fixed vector supporting the stated semantic messages on this redesigned DAG must contain at least

```math
 (B-1)(L-u/B)
 \qquad (18)
```

distinct raw wires. This is for the given partition. No internal wire of a query is observable. The new guard depends on the block as well as on its exterior and so is not an allowed complement selector. The example does not violate (16). It shows that a cheap oracle decision implementation can avoid the message premise altogether.

## Ordinary redesign and adaptive inspection have different quantifiers

Here is the ordinary fixed-observation control adapted to (11), following [SYNTH](../mag-synth/recovery.md#a-decision-redesign-defeating-every-fixed-observation) at `9561db577c33ede7dcb5e2eb922c16ba67c7a0c2` and [CHARGE's one-parity comparison](../mag-charge-semantic/decision.md#two-redesigns). For **any prescribed** $`D=o(N)`$, and **any** exact ordinary decider, a redesign of additive size $`N+o(N)`$ excludes all such vectors of width at most $D$ simultaneously over all choices of the common prefix coordinates. Let $U$ be the uniform polynomial upper bound on exceptional rows from (11). Use

```math
 b=\lfloor n/2\rfloor,\qquad
 r=\left\lceil \sqrt{N(D+U+b)}/b\right\rceil,\qquad
 M=rb=o(N).
```

Take $r$ disjoint groups of $b$ positions each, in any layout. Every table supported on a single group is accepted, using at most $`n+bn`$ gates for a nonempty support by direct minterms, or one for zero. Build a guard for a nonzero outside position or two active groups. Mask each grouped raw bit by AND with this guard before the old DAG and leave the others unchanged. All masked evaluations are correct by the preceding acceptance fact. Use OR trees within groups, an outside OR, and a binary group tree with activity ORs and sibling ANDs, followed by the OR of collision bits and the outside test. These and the masks cost $`N+O(M+r)`$.

Choose any eligible partition and any $D$ taps. On inputs with just one group active, only raw bits and ORs inside that group can reveal its internal pattern. All other signals depend at most on the group index. Some group has at most $`(D+U)/r=o(b)`$ tapped internal signals plus exceptional positions, by summation. Set an anchor and one representative of each tapped local disjunction to one, treating raw bits as singleton disjunctions. Leave all other positions zero except for a free nonexceptional bit in the group. Changing that one bit leaves all taps fixed. The affected covered block sees the same outside data and two distinct patterns of weight at most $`b\le t`$. This contradicts the branch conclusion. The group and free bit may depend on the partition and taps. The redesign does not. The additive estimate says nothing about a size minimizer or about one fixed redesign for every sublinear width schedule.

Finally, [SYNTH's adaptive identification bound](../mag-synth-adaptive/adaptive.md#what-this-pays-for) controls the reads **along a path**. Its [ordinary redesign](../mag-synth-adaptive/redesign.md) can require $N$ different labels across paths. In the [paid oracle variant](../mag-synth-adaptive/packed.md#consequence-for-observation), write $`b_*`$ for its larger raw block length $`\Theta(s^3)`$, $`Q_*`$ for its query count and $`t_*`$ for its sparse bucket count. The claimed depth cost $`\Omega(b_*\sqrt{Q_*t_*})`$ and union of at least $N$ inspected labels concern adaptive identification. The guard can depend on the current block, so it lies outside the complement-only hypothesis. This is a scope comparison only. Inequality (18) concerns fixed semantic block messages at (17) and supplies no adaptive depth bound. No result here forces a narrow semantic vector in every exact decider.
