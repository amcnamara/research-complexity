# Charge one translated family of pairs at a time

**MERGE · Candidate hand proof.** Use the [matching note's parameters](matching.md), $`\ell=\log_2 s`$ and the same exact decision problem. Suppose each one-bit query has raw pins from at most one block, with $`Q\le cL`$ for fixed $c$. Charge $S$ ordinary gates of arity at most two anywhere in the acyclic circuit. Let $X$ of them be XOR or XNOR of two distinct direct raw positions. Then
```math
 (N-S-X)_+=O_c\!\left(\frac{N\ell^{3/4}}{\sqrt{s}}\right),\qquad
 (N/2-S)_+=O_c\!\left(\frac{N\ell^{3/4}}{\sqrt{s}}\right). \qquad (2)
```
The implicit constants also use the two constants in $`B=\Theta(s^2\ell)`$. The result bounds the **positive parts**. It allows arbitrary query arity, reuse and depth. In the preliminary-stage problem it suffices to count the $`N-2S`$ or more positions with no ordinary reader.

The [hour-six argument](https://github.com/amcnamara/research-complexity/blob/2a224a40333880d2879fd1bed8b967cb8b20640e/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-092444-hour-06.md#find-many-positions-invisible-to-ordinary-gates) gives $`Ns^{-1/4+o(1)}`$ by one pair of blocks. Here we vary a whole family of pairs. Only one orientation bit is needed, so the cost of repeating the data in a paid witness remains small even though the pattern of usable positions can be arbitrary.

## Invisible positions

We need a set $U$ of $`\rho N`$ positions and a common background bit $b$. On varying just $U$ against that background, every ordinary output must remain fixed **given** fixed earlier query answers. In the direct preprocessing case take all positions missing the preliminary pins and $`b=0`$.

For interleaving, use the supervisor's application of [CHARGE's graph](https://github.com/amcnamara/research-complexity/blob/2a224a40333880d2879fd1bed8b967cb8b20640e/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-092444-hour-06.md#find-many-positions-invisible-to-ordinary-gates). After deleting redundant pins, make a multigraph with one vertex per raw position. An ordinary gate with two direct raw predecessors gives one edge. One with a single such predecessor gives a stub there. Components with a cycle or a stub cost at least one gate per vertex, and all remaining trees save one gate apiece, including isolated vertices. At most $X$ trees contain an XOR or XNOR. Select one leaf in each other tree without a stub. Its sole ordinary reader, if any, is forced by a setting of its other raw input, since all essential two-bit functions except XOR and XNOR have one or three ones. Choose a common setting $b$ working for at least half the chosen leaves. No two selected leaves in different trees control each other. Use these working leaves as $U$, so $`\rho N\ge(N-S-X)/2`$. Ordinary gates on query replies are covered since their single direct raw predecessors would carry stubs.

## The family of pairs

It suffices to consider $`\rho\ge s^{-1/2}`$. Put $`a=\lceil\ell\rceil`$ and $`K=2^a`$. Take a uniform affine copy of the $a$-bit cube inside the space of block prefixes. Distinct indices have uniformly random distinct images. For each index count its fraction of positions in $U$. The mean of the $K$ fractions has expectation $`\rho`$ and variance at most $`\rho/K`$, by nonpositive pair covariance and the bound of each square by the original fraction. The expected number of direct query readers of these blocks is at most $cK$ since each reader charges at most one block. Chebyshev and Markov therefore give a copy with at least $`\rho KB/2`$ usable positions and at most $`4(c+1)K`$ readers in total. The first failure probability is at most $`4/(\rho K)=o(1)`$.

For suffix $z$ let $`d_z`$ count its usable copies. Pick a uniform nonzero translation on the index cube, partitioning the indices into pairs. The expected number of pairs of usable positions with equal suffix is
```math
 \frac{\sum_z d_z(d_z-1)}{2(K-1)}
 \ \ge\ \frac{\rho^2 KB}{16}. \qquad (3)
```
Indeed the mean of the $`d_z`$ is at least $`\rho K/2`$, eventually at least two. Use convexity or sum the squared deviations. Fix such a translation. In affine coordinates on the selected prefixes, this translation flips one index bit. The remaining $`a-1`$ bits and the $m$ suffix bits label the position pairs. Call the usable set of labels $D$. On all its labels the two raw positions are in different blocks. All positions within one block are on the same side.

The change of coordinates and test for inclusion in the chosen copy must be cheap in an inner witness. Choose $a$ independent pivot coordinates among the prefix positions. The index is affine in these coordinates. Check all other prefix coordinates by recomputing them from the index and comparing with the input. With the translation basis and a final conjunction this costs $`O(na+a^2)`$ paid gates since a binary XOR has constant cost. A general change of basis on all $n$ inputs could consume the witness budget.

## Shared lookup on the quotient

Write $`d=a-1+m`$. Use a further affine permutation on the $d$ label bits. The first $a$ permuted bits specify a row, leaving $`m-1`$ low bits. A stored row consists of one enable bit and these low bits, hence $m$ output bits. Set
```math
 R=2^{\lceil2\log_2\ell\rceil},\qquad
 u=\lfloor\ell-2\log_2\ell\rfloor,\qquad
 M=R\left\lfloor\frac{s(u-C)}{mR}\right\rfloor
```
for a sufficiently large absolute constant $C$. In particular $`M\sim s/2`$. Use only the first $M$ rows. For a uniform affine permutation the number of labels in $D$ per row has mean $`\mu=|D|/K\ge\rho^2B/16`$ and variance at most $`\mu`$, again by sampling without replacement. Some permutation gives at least $`M(1-4/\mu)`$ rows among those $M$ with at least $`\mu/2`$ eligible choices. At each good row select one such position, independently. Disable every other row. The word, copied to both orientations, differs from $b$ exactly at the selected labels in the copy. Let $p$ be the log of the number of distinct such words. Then
```math
 p\ge M(1-4/\mu)\log_2(\mu/2). \qquad (4)
```

Here is the cost check, adapting the [two-block lookup](https://github.com/amcnamara/research-complexity/blob/584f270cc5aa0108cfe9d90b2cfc9d8d01c32570/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-mixing/lower.md#a-shared-word-on-any-large-set-of-suffixes). Compute equality indicators for $`M/R`$ row groups and $R$ offsets. Partition the offsets into chunks of at most $u$. Within each chunk build every subset OR by adjoining a singleton to an earlier subset, sharing a zero. Each output in each group takes one subset per chunk, ORs them and masks by the group. Combine the groups by OR. Include the affine permutation, comparison with the low bits, enable and prefix tests, and complement the answer for $`b=1`$. The total cost is at most
```math
 O(na+d^2+(M/R+R)a)+1+\lceil R/u\rceil 2^u
 +m(M/R)(\lceil R/u\rceil+1)
 \ \le\ \frac{mM}{u}+O(s/\ell)\ \le\ s.
```
Indeed $`R=\Theta(\ell^2)`$, $`2^u\le s/\ell^2`$ and $`m=2\ell+\log_2\ell+O(1)`$. The cost hidden in $`O(s/\ell)`$ is uniform for $`0\le M\le s`$, so $C$ can absorb it. This is one storage circuit inside each positive witness, with the orientation **omitted** from its input.

## Cross the two orientations

Record the answers of all direct readers of the selected blocks in topological order. Their number $A$ is at most $`4(c+1)K=O_c(s)`$. If two such repeated words give equal records, both orientations may be chosen independently between them. Every gate on the resulting table has the same answer, by induction. At ordinary gates use the invisible-position property. At queries without variable pins use the induction hypothesis. Each remaining query sees variable pins from only one orientation, and has the same earlier answers as on the corresponding repeated word. This works for alternating ordinary and query gates. A final raw bit alone cannot decide a nonempty set of this sparsity. See [the earlier Lean induction](https://github.com/amcnamara/research-complexity/blob/584f270cc5aa0108cfe9d90b2cfc9d8d01c32570/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-mixing/Cross.lean) for the two-side form with ordinary outputs of the fixed-answer restriction absorbed.

If $`c_z`$ counts words giving record $z$, the ordered crosses from each cell are distinct and all accepted. Thus
```math
 2^{2p}=(\sum_z c_z)^2\le 2^A\sum_z c_z^2\le 2^A|Y|,
 \qquad 2p\le H+O_c(s).
```
Substitute (4). Since $`\mu=\Omega(s\ell)`$ and $`R=O(\ell^2)`$, the floor in $M$ and the fraction of bad rows together contribute $`o(1)`$ to the upper bound on the bits per stored row.
```math
 \log_2(\rho^2B/32)\le
 \frac{m(\ell+O_c(1))}{2(u-C)}+o(1)
 =\ell+\tfrac52\log_2\ell+O_c(1).
```
As $`\log_2 B=2\ell+\log_2\ell+O(1)`$, this gives $`\rho=O_c(s^{-1/2}\ell^{3/4})`$, proving (2).

The new exponent uses the size of the whole family. There are only $`O(s)`$ direct answers to pay for it, but there are $`\Omega(s B\rho^2)`$ available pair labels. Averaging at a single pair would lose the factor $s$.

## Coverage

[Patch.lean](Patch.lean) verifies the integer column estimate using a tangent bound for the sum of $`d_z(d_z-1)`$. With an integer $`j\ge2`$ no larger than the mean, it gives at least $`B j(j-1)`$ ordered pairs. The last implication assumes the translation double count. The displayed (3) uses the real mean directly. The file uses `propext` and `Quot.sound`. I also replayed [Cross.lean](https://github.com/amcnamara/research-complexity/blob/584f270cc5aa0108cfe9d90b2cfc9d8d01c32570/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-mixing/Cross.lean) and [the earlier interacting checks](https://github.com/amcnamara/research-complexity/blob/584f270cc5aa0108cfe9d90b2cfc9d8d01c32570/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-mixing/sample.py). The translation to the restricted circuit, existence of the affine choices, storage construction, cost and asymptotics remain hand proofs.

[patch.py](patch.py) checked the translation count on all 65,536 four-by-four supports. Of these 39,203 have mean column load at least two. A permutation matrix has no usable pair, illustrating the need for a load hypothesis. The coordinate test covers 336 affine embeddings, 2,688 prefix decodings and 128 joint cost and load examples. A conservative lookup example with $`\rho=s^{-3/8}`$, $`B=s^2\ell`$, $`C=24`$ and a catalogue allowance $`H+10s`$ gives a vacuous bound at $`\ell=128`$. The resulting $`2p-H-10s`$ exceeds $`0.009H`$ at $`\ell=256`$ and $`0.245H`$ at $`\ell=16384`$. These are illustrations of finite slack only.

```sh
P=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-preprocess
python3 -B "$P/patch.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$P/Patch.lean")
```
