# One exchange for a block of permissions

**PRODUCT · circuit · candidate.** Fix any binary matrix $A$ with $n$ columns and at most $`Cn`$ rows for fixed $C$. At any one weight interval $`[a,a+g)`$ in the mask $X$, $`0\le a\le n`$, $`16\le g\le\log_2 n`$, prepare one positive circuit **before both the laws and the mark**. Its only inputs are the $n$ permissions. With $`u=\lceil\log_2(n+2)\rceil`$ the common cost will be bounded by

```math
                      n^{7/2}\,2^{3g/2+O(u/\log_2 u)} .                  \qquad (1)
```

For each fixed mark $v$ and any two laws on successes and failures of $`v\in\mathrm{span}(A_X)`$ in the interval, one residual circuit on its outputs costing $`n2^{g+O(\sqrt u)}`$ will have advantage at least $`1/2`$. There is no condition on nullity. See [the terminal queries](laws.md) for the stronger simultaneous assertion and the charge for turning this into one exact decision. All gates are binary AND or OR. Constants, input nodes, wires, depth and fan-out are free.

This uses the [coding and mixing](../l3-shared-amplification/codes.md), [one-step scan](../l3-shared-amplification/scan.md) and [physical price](../l3-shared-amplification/price.md) of WINDOW at `b2eabb6e61424f6eee2ce8777f3eda50d526f4cb`. Its [change of projection](../l3-shared-amplification/change.md) already gives a fixed-mark decision below degree four at small enough logarithmic width. Here the sender evaluates **just the label and one bit** in the original query. More importantly we obtain up to a whole block of future coordinates for all old records at once. Then every version works alone, including when different rank histories meet in one slot. We still process every permission individually. The proof uses [affine sums in the earlier two-law construction](../l3-distinguishing-span/late.md) at `78af04988c394aacc113a1a3e5aae390815cff9f` and [the two changes of basis](../l3-dual-images/fast.md) at `7a15697a0edb11ab287dd0b7770cfdbade5a993f`. These are shared ingredients. The present argument needs no path between projection bases.

## Parameters and random choices

Take $`b=\lceil\sqrt u\rceil`$, let $`s=b^h`$ with integer $`h\ge 1`$ and $`u^2\le s\le\sqrt n`$, and put

```math
 \begin{aligned}
       p&=(16b)^h,\quad \Lambda=8s,\quad
       N=4s\left\lceil(n+\Lambda+3s)/(4s)\right\rceil,\\[0pt]
       f&=2\lceil\sqrt{48u}\rceil,\quad d=f+6,\quad t=32u+1,\\[0pt]
       q_0&=g+d+f+6,\qquad q=q_0+\lceil\log_2(4q_0)\rceil .
 \end{aligned}
```

Thus $`N=O(n)`$, $`16s\le p=s2^{O(u/\log_2 u)}\le n`$ eventually. The extra padding avoids a group overrun. We choose $s$ at the end. Fix a mask and a mark temporarily in the probability analysis. Write $`W_i`$ for the true span enabled through position $i$, $`x_i`$ for its permission count and $`\rho_i`$ for its dimension.

For each outer trial draw $N$ independent uniform binary forms $`C_0`$ on the ambient space. For $Y$ in that space put $`Z=C_0Y`$. Require the first $`\max(0,\rho_i-s)`$ forms onto on $`W_i`$, and the first $`\rho_i+s`$ injective on $`W_i`$ enlarged by $v$ and the next column, omitting a nonexistent column. By union over nonzero functionals or vectors the total failure is at most $`5(n+1)2^{-s}`$. These forms are shared by $p$ versions. Encode each consecutive group of $s$ bits of $Z$ by the [product code with missing flags](../l3-shared-amplification/codes.md#a-positive-decoder-with-missing-flags). Version $j$ keeps position $j$ of every codeword.

We use the following properties of that proof. A fixed linear map from $b$ bits to $`16b`$ bits of distance at least $`2b`$ exists by the binary ball bound. Accept a message on at least $`15b+1`$ matching flags. Under fewer than $b$ faulty positions, with the rest giving only correct values or silence, only the true message can pass. It passes if those other positions all answer. Applying this decoder along the axes in reverse order gives the same two implications under fewer than $`s=b^h`$ faults. At one axis fewer than $`b^{h-1}`$ lines can have $b$ faults, and the induction applies separately to each output slice. Decoding all flags of one group costs at most $`hp2^{O(b)}`$. Correctness permits any dependence of the faulty replies.

Conditional on good common forms use independent choices for each version as follows.

* Use the invertible two-stage mixing $`P_j`$ from [the nested projections](../l3-shared-amplification/codes.md#nested-projections-that-move-only-a-short-boundary), first on blocks of $`4s`$ and then between their midpoints, including both end pieces. Both directions have bandwidth at most $`\Lambda`$. For every prefix and rank index $r$ require the first $r$ mixed forms on $`W_i`$ to have rank at least $`\min(r,\rho_i)-f`$. The [two-stage rank estimate](../l3-shared-amplification/codes.md#why-two-stages-suffice) applies unchanged. Its inputs are the two conditions on the common forms and divisibility of $N$ by $`4s`$. The union bound is $`32(n+1)(N+1)2^{-48u}`$.
* Use $t$ uniform independent lists $E$ of $d$ auxiliary columns in the $N$ base coordinates. At $`r=\rho_i`$ require some list to make the map $`(Y,z)\mapsto (P_j(C_0Y+Ez))_{[r]}`$ from $`W_i\times\mathbb F_2^d`$ onto. Here $`[r]`$ keeps the initial $r$ coordinates. Given the rank event the failure per prefix is at most $`2^{-6t}`$ by testing nonzero functionals on the missing quotient.
* For each name $R$, zero or any base unit, the fiber at $`i,r,j,E`$ is

```math
        Y\in W_i,\qquad z\in\mathbb F_2^d,\qquad
        (P_j(Z+Ez+R))_{[r]}=0 .                                      \qquad (2)
```

Use the boundary $`J_r=(r-\Lambda,r+\Lambda]\cap\mathbb Z`$, padding by zeros. Each of $t$ independent uniform label maps $H$ reads $`(Z_{J_r},z)`$ and gives $q$ bits. Whenever $`\rho_i\le r+g-1`$, the observation is injective on the homogeneous fiber. Indeed a zero observation gives $`z=0`$, then inverse bandwidth forces $Z$ zero up through $`\max(0,r-\Lambda)`$, hence through $`r+\Lambda\ge\rho_i+s`$. This gives $`Y=0`$. The kernel dimension is at most $`g-1+d+f=q_0-7`$. A strict majority of maps must separate its points, with failure at most $`2^{-2t}`$ per prefix, rank and list by union over nonzero vectors and sets of failed maps. Call the separating maps good there. Their separation applies to all right sides, including any sum of names.

Use also independent pairs of random label basis changes within the version as justified below. The choices do not use $X$ or $v$. A version failing any of its requirements has probability at most $`n^{-10}`$ eventually, conditional on good common forms. No condition about other versions' replies enters these events. Fewer than $s$ version failures and good common forms together constitute a good trial. The chance of a bad trial on this fixed mask and mark is bounded by

```math
          5(n+1)2^{-s}+p^s n^{-10s}\le 2^{-s/2}.                      \qquad (3)
```

## The invariant at a position

Require at least $w$ ones through $i$ and at least $`a-w`$ later. Each good version can have different active states $`(w,r)`$ with

```math
     0\le r\le w\le i,\qquad
     0\le x_i-w\le g-1,\qquad
     \rho_i\le r+x_i-w,\qquad r\le\rho_i+d.                            \qquad (4)
```

For each list, name and map the exact table has a presence per label and flags for each value of each data bit realized there. We keep the boundary and auxiliary bits, the encoded bits described above, and **a further consecutive string** of $l$ bits of $Z$ immediately following the boundary. This length will be common to all versions and states at this stage. At every good map require the stored flags bounded above by the exact ones. At $`(x_i,\rho_i)`$ require activation and equality at every good map, for every list including lists that are not onto. At a bad map allow arbitrary data. Gate all readings by completeness, requiring presence and at least one flag per data bit. Thus at good maps every complete row describes a unique actual pair. At an inactive slot give no data. Initialize $`(0,0)`$ with $`l=0`$ and all $`(0,z)`$ for every name, subject to the count guard.

Use addition on affine tables throughout. Project separately to label and to label paired with each data bit. In each projection form by OR both value flags of every linear functional on each summand. Add those flags by the binary parity truth table. For a possible output point require by AND its prescribed value for every functional. The zero functional excludes empty sums. Otherwise this tests the affine hull of the projected sum, by linear separation. Hence on subsets of the true affine projections it stays within the true sum fiber, even when different witnesses supplied different functionals. On full tables of an onto list it gives the full next table by splitting off any preimage of the second right side. Iterate starting with zero, permitting repeated terms. With $L$ data bits the two sign transforms cost $`O((L+1)(q+1)2^q)`$ gates. Splitting on one point bit in the OR transform exchanges it for one functional bit, shifting the sign by their product. Splitting on a functional bit does the reverse with AND. See [the recursions](../l3-dual-images/fast.md#a-sum-operation-with-smaller-intermediate-tables). This argument works also with just **one** linear observation alongside the label.

## Refresh only between blocks

Partition the permission sequence into consecutive blocks of length $s$, shortening the last if necessary. At each block entrance $`l=0`$. Obtain $`l=s`$ for **this same prefix** by the following exchange. It uses just the incoming tables. In particular no inference made during an exchange can be used to answer a query in that exchange.

Fix an active state $`(w,r)`$, list $E$, name $R$ and complete row at a good receiving map in good version $j$. Let its pair be $`(Y,z)`$. Form the query of [equation (3) in the scan](../l3-shared-amplification/scan.md#ask-for-one-new-coordinate),

```math
 B=R+Ez,\qquad Q=B+\iota_{J_r}(Z_{J_r}+B_{J_r}),                     \qquad (5)
```

where extension drops the padded positions. The early coordinates through $`\max(0,r-\Lambda)`$ in $B$ and $Z$ agree by (2) and inverse bandwidth. Thus $Q$ agrees with $Z$ through $`r+\Lambda`$. For **every** sender $k$, and for **each** sender list, $`(Y,0)`$ is in the sender's fiber at $Q$. This last assertion holds even if the sender does not store this solution or have an onto list.

Look at the group containing $`r+\Lambda+1`$ and its successor. For each group independently ask each sender for its one encoded position for $Y$. Demand sender activation and equality of both actual indices. In the sender's tables first gate by original completeness and retain only the label, presence and flags for the **one** encoded bit. At each list and map $`H'`$ add these short tables at $Q$, using $R$, at most $d$ fixed columns of the receiving list and at most $`2\Lambda`$ boundary units. A coefficient is a pair of value flags. It selects either the summand or the zero-name table. Precompute each dense list-column table once per sending table and receiving list. Read the answer at the single sender label

```math
                               H'(Z_{J_r},0).                          \qquad (6)
```

Gate by presence, then take a strict majority over maps separately for each possible bit value, and OR across lists.

**Why no sender boundary is needed in the chain.** In a good sender, at a good sender map the resulting projection at $Q$ is bounded by the projection of (2). At (6) the prescribed pair $`(Y,0)`$ already solves (2) at this right side. Injectivity makes it the only solution with that label. Even when a projected sum filled in a point missing from its inputs, any emitted bit therefore belongs to this very $Y$. If a sender is absent or mismatched it contributes silence. At the true state an onto sender list supplies the full projection for every good sender map, so the voted answers there are exact. An arbitrary next column or mark need not solve the sender equations with a genuine member of $`W_i`$. We retain a separate check for those tests.

Under (3)'s good event decode both whole groups. Each nonfaulty answer concerns the same vector and the same group. By the missing-flag decoder the result has only genuine flags, and at the true state it is exact. Select the $s$ bits starting at $`r+\Lambda+1`$, and drop a receiving row if the extension lacks a value anywhere. This preserves both guarantees for length $s$, including at a true state with a non-onto **receiving** list. No guarantee was required of a colliding receiving map.

## Work inside a block

With $l$ positions of lookahead, $`1\le l\le s`$, produce tables of length $`l-1`$ at the next position. Enable three branches with the destination count guard.

1. Skip at unchanged indices.
2. Given permission for the next column $V$, increase just the count if $V$ is a member. Test it by adding base units for $`C_0V`$ and requiring a complete row with $`z=0`$ and boundary $`(C_0V)_{J_r}`$, OR over labels, vote over maps and OR over lists. At a good map the early coordinates then agree too, so common injectivity on the enlarged space proves membership. At the true state an onto list proves every actual membership.
3. Given permission, increase both indices without a test for independence.

On either copy drop the last lookahead bit. A good destination map is good on the old fiber for this list, since the rank index stays fixed and the old homogeneous fiber is contained in the new one. A true copy needs equality only when the span stays fixed. On an increase of rank index, for each old list and map, destination list $`E'`$, new auxiliary value $c$ and bit $`\lambda`$, build one correction table at $`\lambda C_0V+E'c`$ and add it to each old name in turn, using separate copies of the same correction. Require a complete row with old auxiliary zero. Set $`Y'=Y+\lambda V`$, install $c$ and test

```math
                      (P_j(C_0Y'+E'c+R))_{r+1}=0 .
```

The first $r$ equations follow from the addition. The new boundary shifts right one, consuming the first lookahead bit. All coordinates needed through $`r+1+\Lambda+(l-1)`$ were available through $`r+\Lambda+l`$. Add the known column contributions, including their fixed coded bits, on both value flags. A good old map produces only true destination pairs. At the true rank increment every required $`Y'`$ has the displayed decomposition for some $`Y\in W_i`$, and every good old map of an onto list supplies the needed $`(Y,0)`$ in the correction sum. These arguments apply to the entire remaining string. In particular two routes meeting at the same position and rank now have **identical coordinate conventions**, even if they started the block at different ranks. No refresh inside the block is needed. Discard unused lookahead at the end.

### Moving labels with different coordinate domains

Process a fixed branch separately for each $`\lambda,c`$, old and new list, name and pair of maps. For good endpoint maps differences of any possible surviving pairs have real part in

```math
        D=\{Y\in W_i:(P_j C_0Y)_{[r+1]}=0\}
```

and both auxiliary differences zero. The old and new labels of these differences read **different** windows $`J_r,J_{r+1}`$. Each label is separately injective on $D$ because $D$ with auxiliary zero embeds in both homogeneous fibers. Its dimension is at most $`q_0-7`$. Good destination maps exist in majority here because the count-guarded candidates satisfy $`\rho_{i+1}\le r+1+g-1`$ before the upper rank test.

Use the [basis-pair route](../l3-dual-images/fast.md#route-each-filtered-branch-separately). Reindex old labels by an independent uniform invertible matrix, carry all bits of the new label in another independent uniform basis and overwrite one address bit per stage. A stage gates a row by the two flags of the corresponding bit and ORs the arriving records at each address. Undo the final permutation. Each nonzero difference on $D$ gives two independent uniform nonzero words in these bases. At a cut after $`i'`$ changed bits the probability of zero mixed address difference is at most

```math
 \frac{(2^{q-i'}-1)(2^{i'}-1)}{(2^q-1)^2}\le 2^{-q}.
```

By union over cuts and differences, some collision has probability at most $`q2^{q_0-7-q}\lt 1/64`$. Without a collision the route is exact even on a subset of possible input rows. Vote per bit over $t$ independent basis pairs, then OR over $`\lambda,c`$, then vote over old maps before OR over old lists. Use the same family of pairs throughout one version, independent between versions. Conditional on its other choices, majority failure costs at most $`2^{-2t}`$ per prefix, rank and pair of endpoint lists and maps judged good. This covers all names and branch constants at once. Summing over at most $`(n+1)^2t^4`$ choices and adding the preceding version errors gives the stated $`n^{-10}`$ bound. The change in window does not enter this tail.

### Activation and slots

OR incoming flags at a common destination. Require an incoming branch and one destination list for which **each** name has a majority of maps with some present label. This vote is essential since bad maps can manufacture presence. For a passing list the true projected image contains all projected units and therefore has rank the whole destination index $`r'`$. Hence $`r'\le\rho_{i+1}+d`$. Conversely at true indices an onto list passes. Suppress all data on failure.

For a skip, real rank increases by at most the increase in count slack. For an unchanged-rank inclusion it stays fixed by membership. A rank increment handles any increase by at most one. Thus the lower rank bound in (4) holds before the coverage test, and after that test all of (4) holds. On the true path use a skip on zero, the membership branch on a dependent enabled column and the increment on an independent enabled column. This proves exactness there. Other contributions respect the same upper bound at every good destination map.

Use [physical residue slots](../l3-shared-amplification/scan.md#physical-slots-and-order-of-the-tests) separately per version, modulo $`g+1`$ for count and $`g+d+2`$ for rank. Even before destination count and coverage checks, permission-respecting proposals have counts in $`[x_{i+1}-g,x_{i+1}]`$ and ranks in $`[\rho_{i+1}-g,\rho_{i+1}+d+1]`$. Their diameters are less than the moduli. Carry one-hot indices and gate them by the branch and activation bits. Each destination uses just the indicated residue differences for predecessors. Count guards use positive prefix and suffix threshold tables and index selection. At a refresh require equality of actual indices across matched slots. Neither the choice of a new index nor the definition of a good version depends circularly on an incoming bit. All signed calculations are truth tables on internally obtained positive flags. A missing flag never serves as a zero.
