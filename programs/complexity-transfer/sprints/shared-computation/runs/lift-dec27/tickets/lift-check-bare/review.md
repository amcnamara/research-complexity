# Field term count and binary covers on the bare pyramid

**Verdict — confirmed** for the [assigned inequalities](https://github.com/amcnamara/research-complexity/blob/e31188d28ab4d4057ea30893667b7fe9f825dc01/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-bare/words.md#L1-L11). The same constants work over every field and for both full two-entry tables and complementary tables. For the dilation $H$ given below one choice is

```math
c=\frac1{4H},\qquad C=13,\qquad n_0=42H.
```

For every $`n\ge n_0`$ the minimum exact field term count and minimum physical rectangle DAG size satisfy

```math
2^{cn}\le\chi_K\le4^{2n-1},\qquad D\le Cn^2 .
```

**Scope.** The side $n$ counts levels including the apex. There are $`N=n(n+1)/2`$ sites. Alice has $N$ bits. Bob has $`2N`$ bits on the full domain or $N$ bits in the complementary encoding. All choices at all sites are independent in the sense of a full product. The outputs are the apex condition at value zero, an internal one with two zero children, or a bottom one. This includes the internal rule at the apex. No address need be returned. Both models are exact. Field factors can be arbitrary and may overlap and cancel. Binary covers allow enlargement, overlap, any depth and unlimited reuse. Each vertex including each sink counts once.

**Review record.** I inspected all six evidence files and the result record by `git show` at `e31188d28ab4d4057ea30893667b7fe9f825dc01`. All seven SHA-256 digests match the default pin. This verdict does not cover exact optimal ranks of other test matrices, correlated domains, other clauses or circuit consequences.

**Prior exposure.** Before the 07:14:32 UTC freeze, I had reviewed TRACE, SIGNED, two-address hosts, Boolean range, the regular family and the certificate-free Index estimate. I knew the sprint and related assignments, including signed costs, projections, rank, lifting and shared covers. The present tests are independent with substantial prior exposure. In particular I checked the field factorization directly and counted possible completions via reached sets.

## Upper bounds with both terminal conventions

Read the apex. Stop at zero. At an internal one read the left child, descend there if one, and otherwise read the right child. Descend on one or output the current internal site on zero. At a bottom one output that site. A read first obtains the address and then the selected entry. Each of the at most $`1+2(n-1)`$ reads has four possible transcripts, also when Bob stores just the complementary bit. The transcript leaves partition the product into rectangles with valid common answers. Their indicator products sum to one in any field.

For the shared graph, use one entry per site and address asserting that address and a selected one. The initial read costs one address test, two entry tests and two zero sinks. Its one branches go to the common apex entries. Each internal entry is itself the first test in a left read of three binary nodes. The two possible left addresses with selected value zero each lead to a right read of three more nodes. A right zero gives one sink for each combination of the child addresses. Each one outcome points directly to the common entry of the selected child, forgetting all earlier constraints. The entry rectangle contains the whole arriving branch. The total including bottom entries is

```math
5+2(3+2\cdot3+4)\frac{n(n-1)}2+2n
=13n^2-11n+5\le13n^2 .
```

The two upper bounds hold already at $`n=2`$.

## Rank on the smaller word triangle

Use side $`s\ge2`$, site set $V$, $`B=|V|`$ and alphabet size $`M=256`$. Alice has one of $M$ words per site. Bob can also use a spare symbol. The logical bit $`w_v`$ indicates word inequality. Let $`E(S)`$ be the set of bottom sites reachable from the apex along sites of $S$, including both endpoints. The [pinned test matrix](https://github.com/amcnamara/research-complexity/blob/e31188d28ab4d4057ea30893667b7fe9f825dc01/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-bare/words.md#L15-L51) evaluates

```math
P(w)=\sum_{S\subseteq V:\ E(S)\ne\varnothing}
      (-1)^{B-|S|}\prod_{v\in S} w_v
```

on this product. For each Alice tuple $x$ take the tensor of the differences of Bob columns, spare minus $`x_v`$ in each coordinate. A monomial missing a site is killed by the difference there. The full monomial has coefficient one and yields the point indicator of $x$. This proves rank $`M^B`$ in all characteristics, including when the difference is addition.

For the apex-zero label every term of $P$ vanishes. For an internal violation, both children must be absent from any contributing support. Toggling their parent cannot change reachability to the bottom, and gives opposite coefficients with the same evaluation. This also works at the apex. On setting bottom bit $`w_j=1`$, the coefficient at $`T\subseteq V\setminus\{j\}`$ is up to sign the change of the reachability indicator on adding $j$. Thus the surviving supports are exactly

```math
\mathcal F_j=\{S\setminus\{j\}:E(S)=\{j\}\}.
```

I used [a direct matrix factorization](formal.md#arbitrary-weighted-terms). Choose a base symbol. A tag has one symbol per coordinate, with the base indexing the constant feature and every other symbol indexing a point indicator. For a term carrying label $j$ allow all tags whose nonbase coordinates are contained in a member of $`\mathcal F_j`$. The two vanishing cases have no tags. On a term's nonzero support the restricted polynomial is the correct matrix. Multiplication by the two field factors extends that agreement everywhere. Summing the resulting factorizations gives the entire test matrix, so its rank is at most the sum of the allowed tag counts. This handles arbitrary cancellation, including terms supported on strict subrectangles.

For a uniform tag the nonbase set $U$ includes sites independently with probability $`1-1/M`$. The tag count for a bottom label is therefore $`M^B\Pr[U\in\downarrow\mathcal F_j]`$. The probability is ordinary real counting, with no division in $K$.

## A boundary that works for every completion

Suppose $`U\subseteq S\setminus\{j\}`$ and $`E(S)=\{j\}`$. Put a unit square at $`(i,t-i)`$ for each reached site, taking the second coordinate positive downward. Cancel common sides of their clockwise boundaries. The remaining directed edges are balanced at each lattice vertex. They decompose into simple directed cycles, so a cycle through the apex top edge exists. The following parity check handles corners where several continuations meet.

The upward ray from the apex center crosses the cycle once. For centers of two adjacent reached squares, the parities of their upward crossings agree. For vertically aligned centers the only possible change is across their shared side, which was canceled. For horizontally adjacent centers close the two rays above the picture. The boundary of this strip crosses a closed lattice walk an even number of times, since every entry has an exit. The bottom segment crosses only the canceled shared side. Half-integer center lines avoid lattice vertices. All reached centers therefore have odd crossing parity, by connectivity. The same argument with leftward rays gives odd horizontal crossing parity, since the cycle through the top edge also uses the unique entering edge at its left endpoint.

In particular the cycle spans the apex and bottom squares in both coordinates. With $`j=(a,b)`$ in square coordinates the spans are at least $`a+1`$ and $`b+1`$. Thus its length $`\ell`$ is at least $`2(a+b+2)=2(s+1)`$. Exactly half the edges have outward normal east or south, by balance of horizontal and vertical steps. At most two of those face outside the triangle, since only the reached bottom square can contribute them. Each other outward neighbor must be absent from $S$, as it is a child of a reached site. A missing square receives at most two charges.

Crucially the directed cycle **itself** specifies at least $`\ell/4-1`$ absent sites, independent of how $U$ was completed. Starting at the fixed directed edge there are at most $`3^\ell`$ candidates of length $`\ell`$, as immediate reversal is impossible. A union bound gives

```math
\Pr[U\in\downarrow\mathcal F_j]
\le M\sum_{\ell\ge2(s+1)}(3M^{-1/4})^\ell
=1024(9/16)^{s+1}.
```

This charges neither all choices of $S$ nor all bottom sites to a single term. The common label fixes the restriction. Comparing with full rank forces at least $`(16/9)^{s+1}/1024`$ terms on the word product.

## Check of the pullback to two entries

The following uses [the physical construction](https://github.com/amcnamara/research-complexity/blob/e31188d28ab4d4057ea30893667b7fe9f825dc01/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-bare/words.md#L53-L102). Encode the ordinary words with high bit zero and the spare with high bit one in $`d=9`$ bits. At every physical site Alice supplies her privately computed bit $u$ and Bob the complementary table $`(v,1-v)`$ from his own bit $v$. The site's value is their disagreement. A blank has $`u=v=0`$. No joint test is performed by the input maps.

**Which sites can fail.** At a logical parent take one incoming bit pair $`p_A,p_B`$ and let $`X_A,X_B`$ be the parties' concatenated child words. On each side split $p$ as the disjunction of $`p\land[X=t]`$ over all binary patterns $t$ of the appropriate length. A disagreement of a two-input Boolean operation requires a disagreement in at least one argument. Thus all binary expansion steps are valid. At a designated departure the two outgoing values are the disagreement of $`[X=t]`$ and zero.

* If exactly one party matches $t$, the first outgoing value is one.
* If neither matches, the incoming value is zero.
* If both match, both successors are zero and the incoming value is $`p_A\oplus p_B`$.

Hence a failure requires both words to match $t$ and the incoming private bits to differ. In particular a spare in Bob's child words prevents that failure. For initialization take private bits one and zero and use the logical apex word alone. Its designated failures identify the apex-zero condition. Later designated failures identify the internal parent regardless of which bit triggered them. The physical apex itself has value one.

Expand every equality guard by its conjunction of literal matches. Complementing a bit on both sides preserves its disagreement. Normalize each copy to the original private bit pair so incoming copies at a merge can be identical. Keep these copies even for guards that had no discrepancy. At the physical bottom each one identifies a bit of one fixed logical bottom site, hence a valid bottom answer.

**Exchanges and shared children.** For disagreement bits $u,v$, a right update has the ordered intermediate list $`u,u,u\oplus v`$. The first input continues and the second forks. If $`v=1`$, one of the last two entries is one. The first two entries can merge. Each party computes the new sum by XOR on its own side. A right, left, right sequence yields

```math
(u,v)\ \longrightarrow\ (u,u\oplus v)\quad\longrightarrow\ (v,u\oplus v)\ \longrightarrow\ (v,u).
```

This is a permutation of the private bits too, so it does not depend on the other input or on the field. Each exchange takes six transitions. Sorting by destination and bit puts copies next to each other. Left then right blocks from consecutive sites reach children in nondecreasing order. At a shared child the two arriving blocks refer to the same private words. Sorting by bit again and merging restores exactly $d$ wires.

**Space and depth.** Write

```math
R=2d^2 2^{2d},\quad A=R+2,\quad F=8(A+1),\quad
L=4F,\quad H=32A^2(L+2).
```

At a parent there are $`d2^{2d}`$ guards and $R$ output bits before collection. The initial comparison needs just $`d2^d`$ bits after expansion. One extra slot suffices during a swap. The child collects at most $`2d`$ arrivals. Each of two sorts needs fewer than $`A^2`$ adjacent exchanges. The splits add one wire at a time, the two collections remove one per merge, and the designated steps take at most one transition per guard plus one transfer for the level. These costs fit within $`32A^2`$ transitions per logical level, even allowing separate steps for normalization. Sites of one level pad with copies and operate in parallel.

At even depths in physical coordinates $`q=2x-t`$, slot $a$ at logical site $`(i,j)`$ has position $`(2i-j)F+8a`$. Consecutive slots have gap at least eight. Transfers shift centers by $`\pm F`$. A split uses both neighboring departure ports and a merge both arrival ports. Single ends take the right port. No wire both splits and merges in the same transition. The resulting ordered lists of odd ports have gaps at least two. The [Lean interpolation check](formal.md#ordered-interpolation) verifies unit motion, no collisions and availability of the designated blank. An independent placement check uses $`\max(r-i,s'-L+i)`$ at elapsed time $i$ between ports $`r,s'`$. It starts and ends correctly for $`|s'-r|\le L`$, changes by one since the two branches have common parity, and preserves gaps of at least two by monotonicity under translation.

Every placed site has a chain of unit steps from the physical apex, so it lies in the triangle. Additional adjacencies cannot invalidate a rule with a designated one successor. The separate unused neighbor at a designated departure stays blank. Initialization plus $`s-1`$ logical transitions uses at most $`Hs`$ physical steps. Continue all bottom wires right for any remaining steps. This covers all physical sides $`n\ge1+Hs`$.

**Direction and constants.** A field term on the full domain restricts to a term or zero on the complementary product. Pull it back through the two separate input maps. Every nonzero pullback has one fixed logical answer, since the physical position of a failure already determines its logical label. The identity remains pointwise one, with no expansion in the number of terms. Thus the word lower bound applies on both domains. With $`s=\lfloor(n-1)/H\rfloor`$ and $`n\ge42H`$ we have $`s\ge2`$ and

```math
\log_2\chi_K\ge(s+1)\log_2(16/9)-10
\gt (s+1)/2-10\ge n/(4H).
```

The dilation is very large. These constants give no practical lower bound at small side lengths.

## Verification and attribution

**Independent computation.** From the repository root run `python3 -B programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-check-bare/audit.py`. The [checks](audit.py) verify binary covers and their physical counts on both domains for sides two through 32. The first two sides have 35 and 89 vertices, with 22 and 130 leaves after unfolding. There are 588 private guard cases in the reduced word test, including 255 with a spare among the child words, and 210 interpolation probes at the actual large constants. For sides two through seven the counts of reached shapes ending at one leaf were respectively 2, 7, 34, 233, 2,370 and 37,567. Each supplied a directed cycle with the required missing cells. Through side five an independent path enumeration checked the downward closures for every completion and the coefficient cancellations over the integers.

**Formal coverage.** [FieldCount.lean](FieldCount.lean) and [Ports.lean](Ports.lean) check the masked rank inequality, interpolation and final floor arithmetic as explained in [the replay note](formal.md). I also ran the pinned `word_rank` checks, both `layout.py` cases and both parent Lean files from their exact bytes at trust zero. The parent Lean declarations cover local Boolean steps and the full-rank calculation. The contour bound, scheduling, interpretation of the common answer map, and complete combination of the estimates remain hand proofs. No astronomical triangle was materialized.

**External premises and priority.** This proof uses elementary counting and field linear algebra. No external lifting or percolation theorem is assumed. I traced the earlier [path test](https://github.com/amcnamara/research-complexity/blob/eef6cef64c031fcaff0fe54e8ff6c4d1f6068c77/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-signed/paths.md) and [ordered placement](https://github.com/amcnamara/research-complexity/blob/eef6cef64c031fcaff0fe54e8ff6c4d1f6068c77/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-pyramid/rails.md) at the cited revision. For comparison, [Pitassi and Robere, Definition 2.11](https://www.cs.toronto.edu/~toni/Papers/pr-stoc18.pdf#page=6) includes local first-party data in the canonical answer. [Göös et al., ITCS 2019, Theorem 6](https://drops.dagstuhl.de/storage/00lipics/lipics-vol124-itcs2019/LIPIcs.ITCS.2019.38/LIPIcs.ITCS.2019.38.pdf#page=9) uses a growing Index alphabet. [De Rezende et al., v1, Theorem A.8](https://arxiv.org/pdf/2001.02144v1#page=24) requires gadget rank at least four. The complementary local matrix here has rank two. Program and public index searches, S2AG CS through November 10, 2026, arXiv metadata through December 25, selected citation searches and web searches leave coverage incomplete. Priority is open.
