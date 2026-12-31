# Which of the earlier adverse lists are feasible?

**RECURSE · signed · author obstruction.** The shortest lists in the parent's unconditional example cannot be the actual strict comparisons of one graph on a positive fraction of register signs. The same holds with additive slack of order the number of outputs times the block length, with the constant below. For the parent's conditional example, a graph trying to realize such lists must instead vary many independent responses on a part of the problem that is unchanged. These conclusions concern the specified columns. They do not exclude other causes of small eigenvalues.

Use [the actual gate test](split.md) at `19741de0d49ea1d7375ca4373f6fc2e91da8583c` with the parent's [two-bank example](../ir-recurse/grouping.md) and [three-bank transfer](../ir-recurse/transfer.md), both read at `be8ae202d2767d403717fbb980b57bfb49e5ab01`. The statements below apply after any redesign, with a fresh fixed decoder. They require only the linear identities of those examples, independently of how small their perturbations were chosen.

## Meaning of realization

Fix the whole exact graph, both retained banks, the register, and **any** linear decoder $F$ with $`FB`$ reading the mixed price block. A patch matches a specified dictionary if each oriented slot with nonzero response row in (3) decodes to zero or a scalar multiple of an entry of the dictionary. Choose a representative for each nonzero line once. Write $`s(a)`$ for the total number of strict gates on the patch, including zero decoded columns and strict constants. Multiple copies and either gate orientation are allowed. The list of nonzero matched entries must span $`E_a=\{az^\top:z\in\mathbb R^u\}`$ by (3). We only require a match at the selected patches.

Use $w$ for the block length called $B$ in the parent. Write $q$ for the number of blocks and $`h=qu`$. In the unconditional example $w$ tends to infinity with $`w=O(\log u)`$ and $`q=\lfloor u/w\rfloor`$. In the transfer, use its given parameters, including $`q\ge(\log_2(2u))^{3/2}`$. In both cases $`w=o(q)`$.

**Unconditional example.** For each fixed decoder, at most a $`2^{1-w/2}`$ fraction of signs can have even one matching patch with

```math
                          s(a)\le 2h+uw/512                                    \qquad (7)
```

for large $u$. This holds both for the smaller space choice $`w=\lceil\log_2\log_2 u\rceil`$ and for $`w=\lfloor2\log_2 u\rfloor`$ in the [directional mass test](../ir-recurse/mass.md). In particular the latter's entire allowance of $`u/4096`$ extra positions cannot suffice. The larger allowance $`h/64`$ of the unweighted parent example exceeds our exclusion.

**Conditional example.** The dictionary here is the one in the parent's (33), assuming a cheap tail exists. Vary only the prefix by the orbits below. Its true minimum list length on an orbit is $`3h+s_0`$, where $`s_0`$ is the unchanged minimum required on the tail. Take any $`N\ge 2^{w/2}`$ signs in that orbit with matching patches satisfying

```math
                        s(a)\le3h+s_0+uw/512 .                                 \qquad (8)
```

On these patches the arrays of actual oriented responses on tail slots must have rank **greater than** $`u2^{w/8}`$ modulo the initial raw rows. At exact minimum the bound strengthens to $`Nu/2-uw`$ as a non-strict lower bound. In particular fixed slot coefficients on the same tail positions cannot work, even though the desired tail map is identical on the whole orbit.

Here the array for a slot has one block of $u$ entries at every sign, including zeros where that slot has no response. The rank counts arrays across all these tests, so it is a dimension requirement on the one shared graph. It is **not** a sum of savings.

## Proof

**Signs and raw rank.** In every block simultaneously flip the same subset of coordinates numbered 2 through $w$, leaving all other coordinates fixed. This partitions signs into orbits of $`2^{w-1}`$ signs. The first sign in each block stays fixed. Different orbit members choose different colors in every block even modulo global reversal there. On any subfamily the augmented vectors $`(1,a)`$ have rank at most $w$, because the signs are affine in the same $`w-1`$ binary choices.

**What the span forces.** For clarity, the key input from the parent is as follows. Each color has $`(d+1)u`$ entries with $`d=1`$ or $`d=2`$ independent noise banks and rational targets supported on its own row block. The last $`du`$ targets are zero. On the short lists in (7) or (8), noise terms must cancel separately in each color for every output. Indeed all selected noise coefficient spaces together have dimension at most $`d s(a)`$, and the span of the selected targets, selected tail entries and $`E_a`$ has dimension at most $`s(a)+u`$. Their sum of dimensions is less than $`u^2`$ eventually. The generic noise map is injective on the former space with image disjoint from the latter by the nonzero minor argument in the parent. Invertible rescalings of individual columns do not change that argument.

For $m$ distinct entries of a color the space of noise-cancelling coefficients has dimension $`(m-du)_+`$ by independence of the stacked coefficient columns. Within each block the required target rank is $u$, so the sum of those dimensions is at least $u$. At least $`(d+1)u`$ positions are necessary per block. If only one color exceeds $`du`$ distinct entries, it must be full and be the sign's selected color to realize the required pattern. Multiple such colors cost at least $`(2d+1)u`$ positions. Tail entries must span the tail separately. Repeated copies can be combined to test these necessities, but every strict occurrence is still charged.

Let $`e_a=s(a)-(d+1)h-s_0`$, taking $`s_0=0`$ without a tail. Then $`0\le e_a\le uw/512\le h/64`$ for large $u$. At most $`e_a/u`$ blocks fail the single-color test just given, and at most $`2e_a`$ designated prefix entries are missing. For the latter estimate the sharper block count is $`e_a/(du)`$. Thus there are at most $`3e_a`$ extra positions after retaining one copy of each present designated prefix entry and reserving $`s_0`$ positions on the tail.

**Private directions despite duplicates.** A different query could spend a duplicate pair with opposite coefficients on a designated entry. Even if that pair contributes zero after summation, the *physical* slots it uses need no longer be private. We count these interferences before summing copies.

For a given query, on a block passing the single-color test, the selected color alone supplies the target map on that block after summing copies. Every other color on that block has at most $`du`$ distinct entries, hence its aggregate coefficients must vanish by noise cancellation. The selected color’s directional coefficients have rank $u$. At another query the same color is never designated. Count every **occurrence** there of any response on that color as a possible interference with the first query. Each costs one of the other query's extras. A fixed slot has a fixed decoded line, so each such occurrence can interfere with at most one query of the orbit. Deleting one affected row can lower the private rank on its block by at most one, irrespective of the size of its coefficient.

More precisely, sum over queries and blocks the dimension of the span of the private rows for that block's designated color. Failed blocks cost at most $`\sum_a e_a`$ dimensions in total. Nonprivate occurrences on passing blocks cost at most $`3\sum_a e_a`$ more by the preceding charge. The full private dimension at a query is at least the average of its block dimensions. Thus

```math
               \bar\lambda\ge u-\frac4{qN}\sum_a e_a\ge 15u/16.                \qquad (9)
```

**Which gates can pay for the rank?** With a tail, put the response rows on *all* oriented tail slots into the initial span in [the proof of (4)](split.md#why-the-charge-holds), on top of the raw rows. Let $R$ be the rank increase on the full family, zero in the unconditional case. On a sample this increases the initial dimension by at most $R$. At a gate with one preloaded slot, the gap row and that slot already determine the other, so this gate cannot raise the potential. In (4) replace $`ub`$ by $`uw+R`$ as an upper bound on the initial dimension. Keep only gates with neither slot preloaded in the right side.

Among such remaining gates with $`t_i\ge3`$, at most two occurrences per gate can be retained designated prefix copies, one for each oriented slot, by disjointness of the orbit colors. Thus at least a third of these occurrences are extras. There are at most $`3\sum e_a`$ non-tail extras, including any responses decoded to zero. For $`\bar e=N^{-1}\sum e_a`$ we have proved

```math
             \sum_{\substack{r=1,2,4,\ldots\\r\le N}}
                \left(\bar\lambda-\frac{2(uw+R)}r\right)_+
                      \le 54\bar e .                                           \qquad (10)
```

If $`N\ge2^{w/2}`$ and $`R\le u2^{w/8}`$, at least $`w/4`$ powers of two lie between $`8(w+2^{w/8})`$ and $N$ for all sufficiently large $w$. Each contributes at least $`u/2`$ by (9). This gives $`\bar e\ge uw/432`$, impossible under either allowance. Thus (8) forces the asserted rank. At exact minimum there are no extras, so (9) gives $`\bar\lambda=u`$ and (6) with the full sample gives $`Nu\le 2(uw+R)`$. Without a tail, fewer than $`2^{w/2}`$ signs in each orbit can have the cheap matching patch, proving (7)'s exception bound.

## Consequences and limits

If the actual decoding uses only these directions or zeros on a matching patch for every sign in the unconditional case, choose a sign outside the exceptional set and its matching patch. The attainable deletion is greater than the right side of (7) on this **one** child. The same comparison works with (8) given a sufficiently small tail rank. In either case deduct all changes of presentation as in [the child rule](split.md#one-child-and-scope). The main term in (7) was already forced by the dictionary. The additional charge detects a failure to realize a shortest list, even with unlimited fan-out. It does not give that dictionary to an arbitrary circuit.

There is a separate space cost. For example, if every orbit member in (7) had its exact minimum list, one copy of every color in every block would be needed somewhere in the fixed graph. Even just a fraction $`\beta`$ of all signs forces at least $`\beta 2^{w-1}`$ colors per block at exact length, by uniformity of block patterns. Each such color uses $`2u`$ distinct lines by genericity, and a gate supplies at most two. Thus $`M\ge\beta h 2^{w-1}`$. This alone is already prohibitive at counting cost for $`w=\lfloor2\log_2 u\rfloor`$. For $`w=\lceil\log_2\log_2 u\rceil`$ the entire dictionary fits in $`O(u^2\log u/\log\log u)`$ positions and the ordered comparison test still excludes the unaugmented lists.

No arbitrary lift pair is assumed to have the positive-part recurrence (3). The proof does not transfer to unrestricted $V$. This application is a hand deduction using the formally checked split, with no independent review.
