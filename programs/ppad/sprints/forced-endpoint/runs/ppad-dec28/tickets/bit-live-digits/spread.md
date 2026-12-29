# How much variation in the crossing count can the same argument tolerate?

The [blue construction](blue.md) still gives $`n\gt2.51m`$ for all sufficiently large $m$ under the following weaker accuracy requirement, on a larger test family. All maps, embeddings, colours and literal positions obey the same exact rules. For an integer $`0\le s\le\lfloor m/10^6\rfloor`$, put $`K=2^s`$. Assume that on source-valid acyclic inputs with all endpoints blue, at most $`1+4K`$ edges and path lengths at most two, the image totals satisfy

```math
        \min T\ge2^{m-1},\qquad \max T-\min T\le K .
```

Here $T$ is the **sum** of the two crossing counts. For instance one can take $`s=\lfloor m/10^6\rfloor`$ and allow absolute error $`K/4`$ in each direction around the prescribed values on this family. For large $m$ those values have sum at least $`3\cdot 2^{m-2}`$. The four possible error contributions to the spread sum to at most $K$. No randomness or error in mutual incidence is assumed.

## Copies only at tag one

Reserve $s$ old coordinates, separate from the special and helper indices. On each such index $d$ set $`S_d=t\land d`$ and $`P_d=d`$, with $d$ on the right denoting its bit. Use this rule in the two-digit comparisons of [capacity Section 1](capacity.md#1-many-variable-positions-in-the-successor), the empty baseline and the [blue arm tests](blue.md#local-equations). No other active rule uses those indices. Ignored arguments are harmless. The constant single-edge family used to concentrate large fields stays unchanged and has all names free.

Both ends of a mutual edge have the same extra bits. These bits vanish at tag zero. Every allowed tag-one edge lifts to an edge for every extra string, and the extra string stays fixed along each detached path. Thus each detached path has exactly $K$ disjoint copies, preserving the endpoint promise. The origin still has its unique edge and the required zero predecessor. In both kinds of comparison there are no detached paths on the two diagonals. The off-diagonal has $K$ paths, forcing at least $2K$ crossings away from zero. The baseline has $2K$ paths in addition to the source edge.

Let $`A,B`$ be the diagonal totals and $M$ the off-diagonal total. The shorter diagonal path has at least $`\min(A,B)`$ crossings regardless of which diagonal is shorter. In the first comparison, common successors and record selection keep that segment. In the arm comparison, use `survive` and `crossing` of [Segments.lean](Segments.lean) directly. The mixed choice of settings follows the colour sequence of the shorter diagonal and its predecessor returns correctly at every step of that segment. Both comparisons require

```math
                      \min(A,B)+2K\le M\le\min(A,B)+K ,
```

a contradiction. The obstruction to omissions from the successor therefore still holds for all digits outside the reserved indices. This argument uses no agreement of the two diagonal path lengths or of their totals.

## Keeping the numerical margins

- Put the $s$ reserved indices **outside the aligned blocks** of [selection Section 1](selection.md#1-choice-order-and-helpers) so they cannot fill any requested helper subcube. Take $`a=\lfloor(m-s)/(2^{k+1})\rfloor`$ and reserve the last $s$ coordinates. Then $`m_0=2^{k+1}a\gt m-s-2^{k+1}`$. Since $`2^{k+1}\le m/1024`$, we still have $`2(0.999)m_0\gt1.995m`$. The separate two-digit comparisons have room for all helper pairs in their original block.
- The concentration bound on the number of large fields is unchanged. In the count of different surviving digits before enforcing privacy, the reserved $s$ indices cost at most $4sw$. Every other loss from $4mw$ is $`o(mw)`$, so for large $m$ these other losses together are at most $`6mw/10^6`$. Thus $`d\ge3.99999mw`$ as required by [capacity Section 3](capacity.md#3-private-digits-and-retained-fields). Even if charged separately, $2s$ reserved records together with $`0.1025m`$ ineligible records and $`o(m)`$ other reservations still fit within $`0.103m`$. The switch test in [the blue placement](blue.md#charging-the-return-record) already charges every missing digit using the retained total.
- At the baseline, dropping the first head of each path now loses at most $`1+2K`$ heads. At least $`2^{m-1}-1-2K\ge2^{m-2}`$ remain. The same second-image estimate gives at least $`m-2`$ different inputs to the rows of $R$. All budgets after this step are unchanged.

[Images.lean](Images.lean) proves the mutual-pair lifting equivalence, the spread contradiction, the second-image bound given the two read sets and surviving heads, and the numerical implications for those heads and lost digits. Its reports use at most `propext`, `Classical.choice` and `Quot.sound`. The path correspondence, interpretation of the read sets and asymptotic losses are by hand. At $`s=0`$ this argument includes the exact five-edge result.
