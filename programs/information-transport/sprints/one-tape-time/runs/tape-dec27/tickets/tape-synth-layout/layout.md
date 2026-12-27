# Two linear arrangements with an expanding union

SYNTH · Candidate for REUSE · One data order, fixed equality tests

**Graph answer.** Yes. Each selector has an arrangement with linear total length including the input path, even with one position per coordinate. Their union has constant edge expansion. The expansion also holds on the comparison graph after bundling the copies. On the literal input positions a bundle's internal path edges matter.

**Cost on a tape.** Once the traversal masks are present the two early tests each take linear time on one head. We give an $`O((N+1)\log(N+2))`$ implementation **from blank**, including generation and malformed inputs of actual length $N$. Explicitness of the graphs alone would give no linear time bound.

## A fixed ordered source

Take two copies of $`[n]=\{0,\ldots,n-1\}`$. We need a graph covered by a fixed number $d$ of increasing partial matchings such that for all $`X\subseteq[n]`$ on the left,

```math
|X|\le n/2\quad\Longrightarrow\quad
|\Gamma(X)|\ge(1+\epsilon)|X| \qquad (1)
```

with a fixed $`\epsilon\gt0`$. In an increasing matching, sorting by the left endpoint also sorts by the right endpoint. Empty matchings are allowed.

Use [Bourgain and Yehudayoff, *Monotone expansion*, v1, Lemma 1.1 and Theorem 1.2, pp. 3–5](https://arxiv.org/pdf/1108.2555v1#page=4) as external input. Fix their finite family once. The construction in Section 1 of their paper uses increasing fractional linear maps with rational coefficients near the identity, their inverses, translations and identity, restricting each to arguments and values in the unit interval. Their union expands Lebesgue measure on sets of measure at most half by a factor $`1+\epsilon`$. The coefficients can be cleared to integers. Denominators are positive on the interval after choosing signs, and slopes there are bounded above and away from zero by fixed constants. We use the partial maps of Theorem 1.2 directly.

Divide the interval into $n$ equal cells. For each map list a pair $`(i,j)`$ if the image of cell $i$ overlaps cell $j$ in positive length. Endpoints have measure zero. Applying the theorem to the cells of $X$ gives (1). In each map's list the two indices are nondecreasing when sorted lexicographically. The derivative bounds give a fixed upper bound $B$ on the number of pairs at any single index on either side, by using the inverse bound for a column. Color the list cyclically by $B$ colors. Equal indices form runs of at most $B$ pairs, so each color is an increasing partial matching. Use separate colors for different maps. This fixes $d$, independent of $n$, and we can take $`d\ge 3`$. Multiplicities are harmless.

## One common input order

Complete each layer $`a\in[d]`$ to a perfect matching by pairing the unused left and right indices in increasing order. In that layer **list the original edges first and the added edges second**, each in increasing order of both endpoints. Denote an edge slot by $`v=(a,r)`$ with $`r\in[n]`$, set $`p=dn`$, and use lexicographic slot order. Write $`L(v),R(v)`$ for its endpoints. Each layer sees each endpoint once. The completed graph still satisfies (1).

For $`b=0,1`$ let $`\ell_0=L,\ \ell_1=R`$. Define the permutation $`\sigma_b`$ on slots by moving to the next layer cyclically with the **same** endpoint $`\ell_b`$. At each endpoint this gives a directed cycle of length $d$. For these fixed permutations take

```math
1^p0\,D\,b,\qquad
D=\bigl(z_0(v)\,z_1(v)\,z_2(v)\bigr)_{v}\ (y(v))_{v}.
```

Both streams have the very same slot order. Selector $b$ requires, everywhere,

```math
z_0(v)=y(v),\qquad z_{1+b}(v)=y(\sigma_b v). \qquad (2)
```

Reject malformed inputs, including $p$ not a positive multiple of $d$. No commands, coordinates or masks occur on the input. Each selector accepts $`2^{2p}`$ data words. There are exactly $`2^p`$ common positives $`D(u)`$ specified by $`y=u`$ and all three comparisons. Each seed bit has four occurrences.

The raw graph for one selector has the $`4p`$ data positions, their consecutive path edges including the join between streams, and the required equality edges. Assign the four positions at slot $v$ coordinate $`\ell_b(v)`$. Occupancy is $`4d`$. Every required comparison has length zero. In either stream each layer consists of at most two increasing runs in this coordinate. Total path length per stream is at most $`4dn`$ including resets between runs. The join costs less than $n$. Multiplying coordinates by $`4d`$ and giving coincident positions distinct offsets yields a permutation arrangement with linear total length as well. Thus both graphs are individually cheap even for the given path. The two coordinate assignments differ.

## Expansion survives completion and bundling

On slots take the directed arcs $`v\to\sigma_b v`$ for both selectors and count an arc whenever its endpoints differ in membership. For $`S`$ of size at most $`p/2`$, let $X$ and $Y$ be the left and right endpoints with all incident slots in $S$. Write $`m_L,m_R`$ for the counts of endpoints with both kinds of slots. We have

```math
|S|/d-m_L\le |X|\le |S|/d,\qquad
(1+\epsilon)|X|\le |\Gamma(X)|\le |Y|+m_R\le |S|/d+m_R .
```

Indeed all neighbors of a full left endpoint see at least one selected slot. Each mixed endpoint has a change in its cycle. Thus the number of crossing arcs is at least

```math
m_L+m_R\ge h|S|,\qquad h=\frac{\epsilon}{d(1+\epsilon)}. \qquad (3)
```

This proof allows repeated pairs in the completed source. Forgetting multiplicities costs only a fixed factor.

In the raw union each four-position group is connected by the two internal path edges and the identity comparison. Each slot arc uses a distinct comparison from its port to the target's $y$ position. For $`U`$ of at most $`2p`$ raw positions let $F$ count full groups and $m$ count mixed groups. There are at least $m$ crossing edges internally. Apply (3) to the full groups, of which there are at most $`p/2`$. At most $`4m`$ crossing arcs touch a mixed group by the degree bound. Hence if $C$ edges cross,

```math
C\ge m,\qquad C\ge hF-4m,\qquad
|U|\le4(F+m)\le4(5/h+1)C . \qquad (4)
```

The raw equality edges alone form disjoint stars. The interleaving makes it costly to put their three source ports at different places. It is the slot comparison graph in (3) and the raw union **with** the common path in (4) that expand.

For any common integer line labeling of the raw positions of occupancy at most a fixed $A$, at least $`\Omega(p/A)`$ unit cuts have between one third and two thirds of the positions on either side, by passing the middle third in increments at most $A$. Summing (4) over cuts counts edge length, giving $`\Omega(p^2/A)`$. This includes arbitrary folds and arbitrary common permutations of tape coordinates. Ordering the vertices consecutively gives a quadratic upper bound. An arrangement bound does not by itself charge an arbitrary machine.

## Paid routes when the bit is known early

Use one fixed finite control, a separate pausable one-way binary input with permanent endmarker, one blank local work tape with fixed tracks, and one head. A step writes only the scanned work cell and moves by at most one cell. Count all steps through the sole answer at halt. Move $b$ to just before $D$, or guess one bit at that point and verify it against the final bit in the original format.

Mark one record per $d$ unary symbols and mark both ends. Reject an incomplete or empty header. Each record is a single work cell with a constant number of tracks. Compute $n$ in binary by a sweep carrying a scratch block along with the head. For each layer mark at the record of index $i$ whether endpoint $i$ on the chosen side occurs in the original partial matching. These $d$ masks fit on fixed tracks. Here is a way to generate them without a table.

For a fixed map $`(Ax+B)/(Cx+D)`$ with positive denominator, the sign comparing its value at $`i/n`$ with $`j/n`$ is the sign of

```math
H(i,j)=n(Ai+Bn)-j(Ci+Dn).
```

Start at $`i=j=0`$, stop when either reaches $n$. If $`H(i+1,j)\le0`$, skip the row by incrementing $i$. If $`H(i,j+1)\ge0`$, skip the column by incrementing $j$. Otherwise record the overlap and increment $i$ if $`H(i+1,j+1)\le0`$, increment $j$ if it is nonnegative, and increment both on a tie. These are exactly the sorted positive overlaps because the two lists of interval endpoints increase. Use the cyclic color counter only on overlaps. Move the head's record index with $i$ for a left mask and with $j$ for a right mask. A skipped record keeps zero bits for this map.

Keep $H$ and the two first differences $`An-Cj`$ and $`-Ci-Dn`$. The mixed difference is $`-C`$. All sign tests and updates thus use a bounded number of additions or subtractions on $`O(\log(n+2))`$ bits. Initialize $`H(0,0)=Bn^2`$ by ordinary binary multiplication once per map. A fixed number of parallel scratch tracks suffice. Each sweep over the binary words can return to its marked low end, and shifting the scratch region one cell uses a sweep with a one-symbol carry on each track. The masks and record delimiters stay fixed. This costs $`O(\log(n+2))`$ steps per increment and $`O(\log^2(n+2))`$ per initialization. A moving binary counter can grow by a new high bit on overflow during the first count. Return to the first record between maps. The number of maps is fixed.

Now process the bundles in layer order. In each layer make two forward sweeps, visiting first the marked indices then the unmarked ones, with paid returns. Consume a bundle only at a selected record. Store the identity bit for that layer and put the chosen port bit in the field for the **next** layer of the very same record. Ignore the unused port. Repeat the two-sweep order per layer for $y$, checking both fields. Allow a final guess check, require the marker and answer once. Each field is filled exactly once. One guessed branch can accept precisely when the corresponding selector test holds.

The traversals after mask preparation take $`O(p)`$ steps including returns. Generating masks and counting gives $`O((N+1)\log(N+2))`$ steps from blank on every branch. A valid unary header has already paid for the array on truncated words, a missing bit can cause immediate rejection, and one excess bit suffices for failure. This construction exposes the cost that would be hidden by assuming the increasing runs came with their visitation masks.
