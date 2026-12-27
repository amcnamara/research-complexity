# Exact block projections and retained ordinary pins

**Circuit resources confirmed.** The two parity maps, paid membership and ordinal bits, and projection merges in [incidence.md](https://github.com/amcnamara/research-complexity/blob/bc19100059a6b24fb5176e7b0ce732dbb5e0c7b1/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-oracle-incidence/incidence.md) at `bc19100059a6b24fb5176e7b0ce732dbb5e0c7b1` meet the simultaneous bounds for every allowed sequence $D$ and all sufficiently large $n$. The circuit is nonuniform and deterministic on all tables.

**Extra pin condition confirmed separately.** Use a fresh XOR tree for each bin in this same construction. At most $`4L\lceil B/D\rceil`$ retained ordinary pins can be charged. This implementation choice matters when counting the uses of intermediate gates.

The verdict is for the assigned upper construction under **locality**. It makes no lower-bound or priority claim.

## Scope and adverse test

I froze the test and prior exposure at 08:44:24 UTC on 2026-12-27. I had checked affine images, adaptive depth, one-sided error, randomized De Morgan size, capped faces and cuts, balanced affine observations, and simultaneous cuts for menus. I had seen the program background and sparse patches around literals. I did not recall this projection construction. I tested slow growth of $D$, the largest permitted $D$, collisions with absent words, incompatible siblings, repeated pins and the first use of a reused driver.

Write $`N=2^n`$, $`s=n^2`$, $`B=2^m=\Theta(n^4\log n)`$, $`L=N/B`$, with binary logs and integer $`D\to\infty`$, $`D\le\sqrt n`$. Membership in $Y$ means that the table on $n$ variables has a circuit with at most $s$ gates, charging each binary AND or OR, unary NOT and constant. Inputs, wires, fan-out and output choice are free. Fix any $`n-m`$ coordinates for the block addresses. A live word at block $i$ is a member of the projection $`P_i`$ of $Y$. For any union of blocks the number of distinct projected words is at most $`|Y|`$. A padded gate list with three type bits, two input indices per gate and one output index gives, eventually,

```math
 \log |Y|\le(s+1)(2\lceil\log(n+s+1)\rceil+3)\lt 6s\log n .
```

For a stress test let $`t=\lfloor s/32\rfloor`$. A suffix literal with any $t$ positions flipped is live. Split the suffix into at most six chunks of length at most $`\lfloor\log n\rfloor`$ for large $n$. Within a chunk of length $j$, computing all equality tests by shared prefixes costs at most $`j+\sum_{\ell=2}^j2^\ell\le4n`$. Form each exception by at most five ANDs and combine by at most $t$ ORs. The literal and its XOR with the mask cost at most five more inner gates. This costs at most $`24n+6t+5\le s`$ and ignores the prefix. Thus even one such family has $`\binom Bt`$ members, including dense words. Its log size is at least $`t\log(B/t)=\Omega(s\log n)`$. When $`\log D=o(\log n)`$, the $`O(s\log D)`$ query bits in a block could not specify this family alone. The list also carries ordinary parity wires. The following count covers all live words.

## Why the two maps can be fixed

For $q$ bins let $`Z_j`$ denote the parity vector of $j$ independent uniform bin draws. I checked the cutoff in (3) independently using uniform independent signs $`\sigma_\ell`$. For $`j\ge 2r`$ and $`r\ge1`$, put $`M=q^{-1}\sum_\ell\sigma_\ell`$. Expanding the power and averaging the signs gives

```math
 \Pr[Z_j=z]=\mathbb E\left[M^j\prod_{\ell:z_\ell=1}\sigma_\ell\right]
 \le\mathbb E M^{2r}=\Pr[Z_{2r}=0]\le(2r/q)^r .
```

Only matching parities survive in the expansion. The inequality uses $`|M|\le1`$. For the last bound pair up equal draws. Each perfect pairing forces $r$ independent equalities of probability $`1/q`$ each, with at most $`(2r)^r`$ pairings. This allows $j$ to be arbitrarily large relative to the number of bins. The pinned proof splits the first $`2r`$ draws into equal halves. Given the remaining draws, the required parity translates one half-count function by a permutation. Its inner product with the other half is at most the unshifted square sum. Lean verifies this finite comparison.

**Incidence map.** Take $`v=\lceil B/D\rceil`$, $`a=\lceil B/\sqrt n\rceil`$ and $`k=512t`$. For all large $n$ we have $`15s\le k\le16s`$, and

```math
 \frac{2k}{v}\le\frac{32sD}{B},\qquad
 \frac{4k}{a}\le\frac{64s\sqrt n}{B},\qquad
 \frac{vk}{a^2}\le\frac{32ns}{DB}.
```

Both of the first two expressions are at most $`1/n`$ eventually, and the last is $`o(1)`$. These estimates hold at both ends of the $D$ range.

Assign each labeled block position two independent uniform endpoints among the $v$ bins, with replacement. The XOR of the incident bits in each bin defines $R$. A pair at distance $j$ contributes exactly $`2j`$ independent draws to its difference, with loops canceling and parallel labels counted separately. For $`j\ge k`$ use the cutoff at $`2k`$ draws. The probability of any distant live collision is at most $`|P_i|^2(2k/v)^k\le n^{12s-k}\le n^{-3s}`$.

Let $U$ be the set of **all** short differences returning zero, including zero itself. For $`1\le j\lt k`$ its mean number of members of weight $j$ is bounded by

```math
 \binom Bj (2j/v)^j\le(2eB/v)^j\le(2eD)^j .
```

Thus $`\mathbb E|U|\le(8D)^k`$. Markov gives $`|U|\le4(8D)^k`$ with probability at least $`3/4`$. Intersect with the event of no distant live collision. In each nonempty live fiber, subtract one fixed live word of that fiber. Linearity over $`\mathbb F_2`$ and the exclusion of distant live collisions make these differences distinct members of the same $U$. Hence the largest fiber has size at most $`4(8D)^k`$. No union bound over the fibers is needed.

**Second map.** After fixing $R$, give each first-stage bin four fresh independent uniform placements among $a$ bins, with replacement. Their parities define $F$. For each short positive weight $j$, a union bound over **all** first-stage difference vectors of that weight gives

```math
 \binom vj (4j/a)^{2j}\le (16evj/a^2)^j .
```

The sum is at most a geometric tail starting with $`16evk/a^2=o(1)`$. For larger weights consider only pairs of live residues. The cutoff at $`4k`$ draws gives probability at most $`|P_i|^2(4k/a)^{2k}\le n^{12s-2k}`$. So we can fix $F$ injective on $`R(P_i)`$. This preserves the live fibers exactly. Choose these two maps separately for each block. Existence in each finite choice suffices, even with exponentially many blocks.

## One circuit, including the wires that are read

Let $`b=\lceil k\log(8D)\rceil+2`$. There are at least $`4(8D)^k`$ ordinal codes. A fixed list consists of the $a$ actual wires of $`FRx`$, a membership bit for $`x\in P_i`$ and the $b$ bits of its zero-based ordinal among live words with residue $`Rx`$. Use ordinal zero on absence. Each membership and ordinal digit is a separate arbitrary one-bit query on the original block. Its truth function uses the same fixed maps and ordering as the rest of the circuit. Each listed wire depends only on its own block or is constant.

If the flag is clear, the list means absence regardless of its other digits. Otherwise $F$ determines the live residue from its compressed image and the ordinal determines the unique word there. Hence the list determines any fixed index of that word in $`P_i`$. Decoding the list for this assertion is free. When the circuit uses the list, the decoding is inside the truth function of **each charged parent query**. The wiring is fixed before the input arrives.

**Ordinary gates.** XOR is one allowed outer gate. Use disjoint binary XOR trees for different output bins, forwarding a singleton directly and using the common zero for an empty bin. Multiplicities may be canceled by parity before wiring. The first stage has at most $`2B`$ leaf occurrences, the second at most $`4v`$ per block. A tree with positive leaf count uses one fewer gate than leaves. Two shared constants suffice, including query headers. Thus

```math
 S\le 2N+4Lv+2\le 2N+8N/D+2.
```

This counts each physical gate once. The summed list width is $`L(a+b+1)=O(N/\sqrt n)`$, since $`b=O(s\log D)=O(s\log n)`$ and $`s\log n=o(B/\sqrt n)`$.

**Separate retained-pin audit.** Sever all incoming arcs to queries and retain exactly the ancestors of the listed wires, including those wires. Membership and ordinal answers are listed and drive no ordinary pin. Merge queries are downstream. The constant-one header wire has no ordinary uses. A zero used in both headers and empty bins is counted by its remaining ordinary uses.

Every internal tree gate below a root drives only its own parent pin, by the disjoint layout. A second-stage root drives no ordinary pin. In the first stage, any use of an ordinary root, including a shared zero in place of an empty bin, by a second-stage gate consumes one of the four placements of that bin. Forwarding a singleton to the list uses no ordinary pin. A forwarded raw signal is exempt regardless of its fan-out. Consequently **all** the charged pins, including the first pin of any reused driver, belong to at most $`4Lv\le8N/D`$ placements. The bound uses the specified tree implementation. Sharing arbitrary internal subexpressions would require a fresh count.

**Exact decision.** For each nonleaf node use the set of restrictions of members of $Y$ to its full union of blocks. A valid parent must have valid children. When all children are valid, recover their actual words and test whether the tuple itself belongs to the parent set. Incompatible live children then give failure. At any internal node an index with a separate failure code fits

```math
 w=\lceil6s\log n\rceil+2
```

bits by the gate-list count. Each digit is a one-bit query on the child lists or codes. Assign arbitrary behavior to unreachable codes. By induction every node reports the actual union projection or its absence. The root returns only the validity bit, which tests membership in $Y$ on all tables. No common witness for different child projections is presumed.

**Arity, pins and path count.** Set $`g=2^{\lfloor(\log n)/2\rfloor}`$ and $`r=2^{\lfloor2\log n\rfloor}`$. The first parent reads $g$ lists, so its data width is $`g(a+b+1)=O(B)`$. Higher parents use at most $`rw=O(n^4\log n)=O(B)`$ pins per digit. The block count $L$ and both group sizes are powers of two. Eventually $`L\ge g`$, and each further level shrinks the node count at least twofold until the root. A final short group is allowed.

Even with a common query language, headers can specify $`n,m,D`$, node, mode and digit in $`O(n+\log w)`$ bits. One may reorder address variables once by free input relabeling since that preserves the inner gate cost. Equivalently include a coordinate mask of $n$ bits in the header. The truth functions can refer to the first qualifying maps in a fixed finite order. Their descriptions and evaluation time are unrestricted. Each repeated header or child pin is charged separately. Thus each query, including a leaf with $B$ raw pins, has arity $`O(B)`$, so the total query pin count is $`O(QB)`$.

The first level has $`L/g`$ parents, and there are at most $`2L/g`$ nonleaf nodes in total. The number of answers satisfies

```math
 Q\le L(b+1)+2wL/g
   =O(Ls\log D)+O(Ls\log n/\sqrt n)
   =O(Ls\log D).
```

The last step holds even for arbitrarily slow growth since $`D\ge2`$ eventually. In particular the first merge uses groups of order $`\sqrt n`$ independently of $D$. The number of queries on a path is at most $`2+\lceil(\log L)/\lfloor2\log n\rfloor\rceil=O(n/\log n)`$. Digits of a node are parallel. All dependencies go from raw bits to lists to successively larger groups.

## Evidence and verification limits

[Zhang, December 2026, Lemma 5.1](https://zenodo.org/records/25438060/files/paper_cc_journal_zenodo.pdf#page=13) uses vertex parities of a high-girth graph and further buckets for sparse recovery. Here short even edge sets are allowed, class ordinals are paid for, and the second map only needs injectivity on live residues. I checked the cited comparison and derived the bounds above directly. The semantic index supplied context. The academic search found no resolved citation graph for the deposit under its DOI. Coverage was partial S2AG CS (2026-11-10), arXiv metadata through 2026-12-25 and Crossref from July 2026. I did not verify another edition.

[Projection.lean](Projection.lean) has six checked declarations.

* `shiftedPairs` compares shifted products of two equal half-count functions with their unshifted square sum, summing over extra draws.
* `capacity` injects each fiber into a common difference set under the short-difference premise. `ordinalFits` checks the zero-based bit range.
* `leafExact` decodes to the actual word or absence assuming injectivity on the live image. `mergeExact` proves the one-node rule using only the restriction implication from parent to child.
* `pinBound` counts every qualifying pin in any retained subset of a model with raw occurrences, one parent pin per private gate, and four possible placements per bin. Output names may repeat arbitrarily. The correspondence between the fresh trees and this pin model is the hand argument above.

With Lean 4.19.0 each declaration reports `propext`, `Classical.choice` and `Quot.sound` under `#print axioms`. Map existence, the probabilistic and asymptotic estimates, the realization of the query DAG and the full induction over that DAG are hand proofs.

[checks.py](checks.py) performs 3,200 exact comparisons of parity maxima, checks all 6,561 ordered incidence assignments for four labeled positions and three bins, and tests the rounding inequalities on 2,222 parameter pairs. Testing with rounded-up widths, the bound $`2w/g`$ can exceed $s$ at finite sizes. For instance it exceeds $s$ at $`n=16384`$. The proof uses $`2w/g=O(s\log n/\sqrt n)`$ and needs no unit coefficient at those sizes.

The concrete circuit control uses four four-bit blocks with live words $`\{0,3,4,7,11,12,15\}`$. Each sibling pair must contain distinct live words and the two pairs must agree in order. The small relation tests the construction independently of any circuit-size promise. A loop, parallel edges, repeated placements, a shared zero and raw singletons all occur. Omitting the flag confuses 8 with 0. Omitting the ordinal confuses 3 with 0. Two distinct first residues, from 1 and 0, agree after the second map. All 65,536 input tables passed, with 63,135 absent at a leaf, 637 incompatible at siblings, 1,722 incompatible only at the root and 42 accepted. The physical count was 86 ordinary gates, 28 listed bits, 25 queries of maximum arity 19, three queries on a longest path and 353 query pins. After cutting query inputs, 80 ordinary pins were charged out of 96 possible placements, including 48 uses of the shared zero. These finite checks exercise the accounting and exactness separately from the asymptotic estimates.

Run from the checkout root with the sibling Mathlib build available.

```sh
ticket=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-check-projection
python3 -B "$ticket/checks.py"
file="$PWD/$ticket/Projection.lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -t0 -DwarningAsError=true "$file")
node graph/github_math.cjs "$ticket/review.md"
```
