# A single submission defeats the movement bound under separate cut covers

**SCALE · candidate counterexample · [scale obligation](../../../../../../OBLIGATIONS.md).** Under the proposed replacement, the exceptional mass can be **one** on the very same YES distribution. This uses one fixed oracle and a fixed local nondeterministic machine. The oracle sees two copies of the same guessed seed around each block of the actual input. Its behavior on arbitrary words with *unequal* copies is essential to the small covers.

## Statement

Use [the model and full two-level law](../tape-scale-width/width.md#claim-and-quantifiers) at `c7825181d94bad0b3149360a8c7a291029c1aaa1`. Write $`N=2^n`$ and $`\ell=\lceil\log_2 n\rceil`$. For all sufficiently large $n$ and all integers $`256n\ell\le S\le n^2`$, there are common preparations for the **same** machine and oracle such that

* every word in the full domain has the correct existential decision, with a single verdict per path and no accepting path on any NO input,
* at every positive oracle length $m$, **each** Boolean reply has a cover by at most $m$ monochromatic rectangles across **each** prefix cut, including cuts within the data, and
* every table in the specified support has an accepting path using one query of length at most $`N^2`$ and making at most

```math
 O\!\left(N\left(1+\frac{S\ell^2}{n^2}\right)\right)
 = o\!\left(N(S/n)^{1/3}\right)
```

unit work-head moves through halt, uniformly over that range. The empty word has a constant response. Thus one can take $`C=2`$ simultaneously for the lengths and both cover bounds, even if covers are required at all smaller lengths. For any fixed $`C\gt1`$ the same conclusion holds eventually.

The work tape has a fixed finite alphabet, one local head, common initial contents at the parameters, and no clocks or free resets. There is a separate pausable, one-way input with permanent end marker. The only oracle interface is an initially empty invisible word, append operations, a stateless Boolean submission and erasure. A path need not receive any information back before the end of the input. The machine uses ordinary local choices. A sound accepting path need not be found deterministically.

## Source interface

Use the [supervisor's construction](../../reports/2026-12-27-104544-chunks.md) at `1ae9ef5f800ba2efa2b2a06691c092dcbf8a1a58` with its binary address order, gate accounting and independent seed bits. In the [notation of the parent](../tape-scale-width/width.md#rechecking-the-full-source),

```math
 k=\left\lfloor(S/(256n))^{1/3}\right\rfloor,\quad
 P=tq,\qquad t\lt4nk^2,\quad q\lt2k\ell,\quad P\lt8nk^3\ell\le S\ell/32 .
```

Number the $`P`$ seed coordinates in any fixed order. At each table position $i$ the high word and low fields determine a fixed coordinate $`\pi(i)`$, the number of $`(x,y,c_u(x,y))`$ in that order. For **every** seed $`V\in\{0,1\}^P`$, the word with bit $`V_{\pi(i)}`$ at position $i$ is YES. This is the only circuit premise used here. In particular the map may have arbitrary repetitions, including within a group and on opposite sides of the same cut. The oracle can use this fixed map in defining its response. Neither the machine nor the preparation is given $V$.

## Oracle on all words

Let $`\lambda=\lceil\log_2(n+1)\rceil`$. Use a prefix-free header

```math
 1^\lambda 0\ \mathrm{bin}_{\lambda}(n)\ \mathrm{bin}_{2\lambda}(S)
```

with the indicated fixed-width binary fields. Only the specified range above a single sufficiently large absolute starting length is enabled. Define

```math
 p=\lfloor n/32\rfloor,\quad g=\lfloor n/(32\ell)\rfloor,\quad
 L=pg,\quad B=\lceil N/L\rceil .
```

Partition the $N$ positions consecutively into $B$ blocks of size $L$ except for a possibly shorter last block. Partition each block consecutively into at most $g$ nonempty groups of size at most $p$. All boundaries depend only on the header.

After the header expect one triple per block, in order,

```math
 X_b\quad Y_b\quad \mathrm{rev}(Z_b).
```

The exterior words $`X_b,Z_b`$ each have length $P$, and $`Y_b`$ has the actual length of block $b$. The reverse notation just numbers the last field from the other end. These are **independent fields** on arbitrary queries. No equality of copies is checked, within or between triples. The required length is

```math
 m=4\lambda+1+N+2PB . \qquad (1)
```

Give zero on malformed words, including wrong lengths. For a valid layout, index $`Y_b`$ by its global table positions. For each group $I$ of this block and exterior word $E$ define

```math
 d_I(E)=\min\{i\in I:Y_b(i)\ne E_{\pi(i)}\}
```

with value $`\bot`$ for an empty set. A group fails exactly when

```math
 d_I(X_b)=d_I(Z_b)\ne\bot. \qquad (2)
```

Return one iff no group fails. The definition uses no query history. On physical paths with $`X_b=Z_b=V`$ for all $b$, a group fails exactly when there is any disagreement there. Therefore the one reply verifies the entire projection at once. On arbitrary unequal fields, different first disagreements can pass.

## Both covers at every cut

Fix a positive query length and a cut into a prefix and suffix. A label describes a rectangle if, given that label, admissibility is the conjunction of one predicate on the prefix and one on the suffix. A requirement specifying the value of any fixed bit is local on its own side. Repeated requirements on the same bit are harmless. Inconsistent ones give the empty rectangle. Covers below may overlap.

First fix a valid header for this length. Matching this header is local on the two sides, including cuts in the header. At most one triple can straddle the cut. Every other triple is tested in full by its own side. Local successes can be imposed on both sides for the one reply. A failure wholly on either side uses at most two rectangles in total for the zero reply. With no straddling triple this suffices for both colors.

**Zero in the straddling triple.** Specify one failing group and the three bits $`X_b(\pi(i)),Y_b(i),Z_b(\pi(i))`$ for every position of that group. Check (2) on the specified values and impose those values on their respective sides. At most $`g2^{3p}`$ labels suffice.

**One in the straddling triple.** At most one group has its middle bits on both sides. For that group specify the same triples of bits and verify that (2) is false. This costs at most $`3p`$ bits. For each other group all its middle bits are on one side, which also holds a complete exterior word $E$. Indeed a prefix containing these middle bits contains all of $`X_b`$, and a suffix containing them contains all of $`Z_b`$ in reverse order. Call the other exterior word $F$. It may itself be split.

Compute $`j=d_I(E)`$ on the side with $E$ and the group. Use one of the following labels, checking $j$ locally whenever it is specified. Number positions within the group.

1. $`j=\bot`$. This suffices on its own.
2. A position $j$ and bit $`Y_b(j)`$, requiring $`F_{\pi(j)}=Y_b(j)`$.
3. Positions $`i\lt j`$ and bit $`Y_b(i)`$, requiring $`F_{\pi(i)}\ne Y_b(i)`$.

In the last two cases the named middle bit must have its claimed value. The test on $F$ uses only the specified one bit of $F$, on whichever side holds it. Case 2 rules out a first discrepancy there. Case 3 proves an earlier one. Conversely whenever $`j\ne\bot`$ and the group passes, either $F$ agrees at $j$ or it disagrees there and has an earlier discrepancy. Thus the labels cover exactly the passing pairs. There are at most $`1+2p+2p^2`$ possibilities per group. Conjoining the checks remains rectangular even if the groups ask about the same seed positions.

Consequently, for a fixed header, each reply takes at most

```math
 3+g2^{3p}+2^{3p}(1+2p+2p^2)^g \qquad (3)
```

rectangles, with all intact triples included. In particular this count has **no factor exponential in the number of blocks**. Since $`\log_2(1+2p+2p^2)\le 2\ell+3`$, (3) is at most $`2^{n/2}`$ eventually. There is no assumption about a promise on the submitted word in these covers.

**Combining layouts.** At length $m$, possible valid headers have $`n\le\log_2 m`$ and $`S\le n^2`$, hence at most $`(1+\log_2 m)^3`$ possibilities and length $`O(\log\log m)`$. Only headers whose required length (1) equals $m$ are used. Any word not starting with one of these headers is rejected. Specifying its prefix through the maximum such header length covers the malformed cases by at most $`(\log m)^{O(1)}`$ further rectangles. If no header qualifies, one constant rectangle suffices. The total per reply is at most

```math
 (1+\log_2 m)^3\sqrt m+(\log m)^{O(1)}\le m
```

for all sufficiently large $m$. Increase the starting length for enabled headers once so every smaller length has constant reply. This defines a single oracle with the claimed bounds across all lengths.

## Producing the word with one local head

Use a fixed control and a common prepared tape with a marked header, $P$ marked-off seed cells and a ruler of $L$ cells in succession. Separate fixed tracks can hold boundary flags and data. The preparation depends on the parameters alone. No ruler is read remotely.

The machine chooses between two branches before reading the input.

* On one branch use a total exact fallback on the full domain. For example, because common preparation is unrestricted, a separate region may contain the finite YES list for this length and threshold. A one-head comparison with a stored input suffices, with no bound needed on this branch's moves. Submit the empty word once and ignore the answer on this branch if requiring exactly one submission per path.
* On the short branch append the header while walking along it. On the first rightward traversal of the seed cells guess one bit per cell, write it there and append it. Thereafter append exactly the stored bits on each rightward traversal. Each traversal produces one $`X_b`$. Across the ruler, consume and append the next input block, one bit per cell, stopping at the end marker if earlier. Detect the final block by checking the marker after the last advance, including a full final block. With input paused return over the used ruler and traverse the seed cells leftward, appending their contents in reverse. This produces exactly $`\mathrm{rev}(Z_b)`$ with $`Z_b=X_b=V`$. Turn at the flag and repeat if input remains. At the last return submit, then give that one verdict.

No simultaneous action beyond the stated model is needed. Stays suffice to separate a local read, write, append, move and marker test. No bit is sent from the oracle during the scan. The same guessed word stays on the tape through the last return. Neither a second work head nor random access to the ruler or a reset is implicit.

On every short-branch acceptance, the input agrees everywhere with a single projected seed, so it is YES by the source circuit bound. Every source word has such a guess. The fallback ensures completeness even for YES words outside the support. This gives exact existential acceptance on the whole domain. All branches halt. A wrong guess may reject a YES word, as permitted by this model.

The short path pays for the header, two traversals per block of the seed cells and two traversals of each used ruler segment. With bounded turning overhead, movement and query length are both

```math
 O(\lambda+N+PB)
 = O\!\left(N\left(1+\frac{S\ell^2}{n^2}\right)\right),
```

since $`L=\Theta(n^2/\ell)`$, $`P=O(S\ell)`$ and $`B\le 1+N/L`$. In particular both are $`O(N(1+\ell^2))`$. Dividing by $`N(S/n)^{1/3}`$ gives at most a constant times

```math
 (256\ell)^{-1/3}+\frac{S^{2/3}\ell^2}{n^{5/3}}
 \le (256\ell)^{-1/3}+\frac{\ell^2}{n^{1/3}}\ \longrightarrow\ 0 .
```

This covers the entire threshold interval with the original order of quantifiers. All seeds, including any multiplicities in their images, have a short acceptance. There is only one completed word with as many interruptions as the machine uses. Allowing additional calls cannot restore the proposed lower bound.

## Why the physical substitution fails

Across a single cut the party holding the middle group and one complete exterior can select its first discrepancy. The two cuts around a block may use different selections. The tape enforces equality of the two exteriors on a real path by physically scanning the same cells twice. With this equality, the word requires the middle to match **every** projected bit. Separate cut certificates grant no permission to exchange that middle for another copy's middle.

More precisely, restrict the exteriors of one triple to $`X_b=Z_b=V`$ and fix all other triples at passing constants. If the block uses $d$ different coordinates, the relation between the outside pair and the middle contains an identity matrix of order $`2^d`$. Choose one seed for each assignment to those coordinates and use the corresponding projected middles. In contrast, all ordinary prefix cuts obey (3). In the first full block at large $n$ the first $`\min(t,L)`$ positions use distinct coordinates by their different low fields. Both $`t/n\ge k^2`$ and $`L/n`$ diverge. Consequently even this query's passing language cannot have polynomial natural-order nondeterministic width. Cutting one accepting path at both boundaries would give a cover of the identity by at most the square of the width.

This is the missing physical operation in a transfer from [separate cuts to width](../tape-scale-width/cuts.md). The proposed charge would have to account for a joint check on two passes over an already stored seed. The machine pays for both passes. The oracle gets a long middle block between them at the price of appending it once. The [prior movement result](../tape-scale-width/width.md) retains its width hypothesis. No conclusion about the deterministic no-oracle endpoint or about a different YES law is implied.
