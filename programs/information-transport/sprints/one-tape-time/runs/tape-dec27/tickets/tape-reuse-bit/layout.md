# A tape layout for computing both parities

**Upper bound.** For the [late-bit language](bit.md) a fixed deterministic machine uses

```math
O(1+N^2/\log(2+N))
```

total time on every input of actual length $`N`$, starting from blank. In particular time is $`O(m^2/\log m)`$ on well-formed inputs for every even $`m`$. Both parities can be ready before seeing the selector. This rules out a quadratic movement bound for these two orders and leaves a factor of order $`\log\log m`$ from (1).

A good layout must serve two needs. Consecutive input bits should be cheap to place, and each second-word bit should be near both of its possible first-word partners. The construction makes ordinary contiguous chunks the units of placement. It controls the **sum** of distances between chunks that have to interact. No worst-case bandwidth bound on every such pair is required.

## A position that moves one step under a shift

Let $`d=\lceil\log m\rceil`$, $`w=\lfloor d/3\rfloor`$ and $`l=\lceil\log w\rceil`$. We can restrict to sufficiently large lengths. In a binary word of $`w`$ bits, let $`J`$ be the starting position of the leftmost lexicographically least contiguous subword of length $`l`$. The positions start at zero.

**Claim.** On uniform words every specified position wins with probability $`O(1/w)`$, including the two endpoints.

Fix a candidate subword. The chance it consists of zeros is $`2^{-l}\le1/w`$. Otherwise its first one occurs at some place $`a`$ counting from one, with probability $`2^{-a}`$ for $`1\le a\le l`$. If this candidate wins then no length-$`l`$ candidate begins with $`a`$ zeros.

Among the positions $`0,\ldots,w-l`$ remove the candidate's $`l`$ sites. At least one remaining interval has length at least $`(w-2l)/2`$. Inside it choose two disjoint intervals of length $`\lfloor w/8\rfloor`$ each. They are independent of each other and of the candidate. In either interval count occurrences of the pattern $`10^a`$ completely inside it. Any such occurrence gives a legal competitor beginning with $`a`$ zeros. The expected count $`\nu`$ is at least $`c w/2^a`$ for an absolute $`c\gt0`$, since $`l=o(w)`$. Two different overlapping occurrences are impossible, and disjoint ones are independent, so the variance is at most $`\nu`$. The probability of no occurrence is at most $`\min(1,1/\nu)`$ by the second moment about the mean. Thus the desired probability is at most

```math
2^{-l}+\sum_{a=1}^l 2^{-a}\left(\frac{2^a}{cw}\right)^2
=O(1/w)
```

since $`2^l\le2w`$. This argument permits ties.

Shift a window of $`w`$ bits one place forward on any longer string. Unless the old winner was the first candidate or the new winner is the last candidate, both select the same physical subword. Its position in the window decreases by one. Leftmost tie breaking gives the same order on the overlapping candidates.

## From shifting a fraction to moving a work head

For an index $`i\in[0,m)`$ write $`P(i)=\lfloor 2^w i/m\rfloor`$ on exactly $`w`$ bits. Initially give it bucket $`J(P(i))`$. Each prefix has at most $`m/2^w+1`$ preimages, so every bucket has $`O(m/w)`$ indices by the claim. To compare $`i`$ with $`j=\pi_1(i)`$, use

```math
\frac{j}{m}=\left\{\frac{2i}{m}\right\}+\frac{\lfloor2i/m\rfloor}{m}
```

where braces denote fractional part. The first term has prefix given by the next window in the binary fraction for $`i/m`$, using trailing zeros at dyadic rationals. The correction is zero or $`1/m`$. The second-half indices have distinct first terms spaced $`2/m`$ apart, so the correction changes the prefix at only $`O(2^w)`$ indices, at most one per prefix boundary. The shuffle is bijective. The endpoint events for either window therefore cost at most $`O(m/w+2^w)`$ indices by the claim, including the possible corrections. This argument does not require $`m`$ to be a power of two.

Group ordinary consecutive indices into chunks of $`B=2^{\lfloor d/4\rfloor}`$, shortening the last if necessary. Give each chunk the bucket of its first index. At most $`O(B2^w)`$ indices change bucket, since a chunk on which the prefix varies straddles a boundary. This spoils at most twice as many shuffled pairs. Because $`B2^w=o(m/d)`$, we have both properties below.

1. Each bucket contains $`O(m/d)`$ indices even after padding the last chunk.
2. Except for $`O(m/d)`$ indices $`i`$, the chunks of $`i`$ and $`\pi_1(i)`$ are in consecutive buckets.

Lay out the chunks by increasing bucket and then increasing original chunk number. Each has $`B`$ work cells with a constant number of tracks. Thus ordinary and shuffled partners use chunks with combined span $`O(m/d)`$ for all but $`O(m/d)`$ pairs. Here span includes both endpoint chunks and all chunks between them. Even the exceptional span is $`O(m)`$.

## Uniform implementation and total cost

Check the header, count $`m`$ in binary, and perform range calculations in a scratch region. Use an ordinary carry counter, paying even $`O(d)`$ steps per header symbol if convenient. There are $`t=\lceil m/B\rceil`$ chunk slots. Mark their ends and use separate tracks for the two data words and temporary traversal flags. The layout need not be given as advice.

* To locate an original chunk number, compute its key (bucket, number). Enumerate all $`t`$ keys to find the rank by counting smaller keys. All arithmetic, including division for $`P`$, and the subword comparisons use $`\mathrm{poly}(d)`$ steps per key on one tape in the scratch region. Binary long division by $`m`$ is sufficient. A complete traversal of the work region can mark a given rank or a specified position in it in $`O(m\,\mathrm{poly}(d))`$ steps. For instance translate a separate $`O(d)`$-cell counter track one position at a time along that traversal, using local sweeps and keeping the data on other tracks. Returning and clearing temporary marks fits the same cost. Preparing the region by counting its $`tB`$ cells is within this budget as well.
* Place each chunk of $`x`$ by one rank calculation, a traversal with input paused, and a local sequential write. Likewise place each chunk of $`y`$ in the other track at the same original chunk number, accumulating the identity parity on arrival. Reject if the input runs out. No traversal receives a remote address for free.
* For $`j`$ in the current chunk of $`y`$, its shuffled partner is $`i=\lfloor j/2\rfloor+(j\bmod2)m/2`$. The even and odd subsequences each request a consecutive interval of at most $`B/2`$ indices from $`x`$. Each such interval meets at most two original chunks. Thus at most four ranges of pairs need to be processed per current chunk. Use a constant number of the above rank calculations and traversals to mark the two physical endpoint chunks and the first and last positions in each range.
* For each pair sweep the span of these two chunks, holding only the two indicated bits and running parity in control. Use flags on the two tracks for the current positions, moving them forward by one on $`x`$ and two on $`y`$ between pairs. A return sweep and bounded local steps suffice. Stop at the designated last pair. This works within one chunk too. The cost per pair after marking the range is at most a constant times the span. Movement and stationary computation both count.

The total for the paired traversals is $`O(m\cdot m/d+(m/d)\cdot m)`$. The setup, all placement and all rank and flag preparation together cost at most $`O(tm\,\mathrm{poly}(d))=o(m^2/d)`$ because $`B`$ grows exponentially in $`d`$. Reading the selector, checking for the marker and issuing the final bit complete the computation. Reject malformed suffixes and drain if necessary. Even a truncated suffix after a valid header has $`N\ge m`$, so this cost fits the stated worst-case bound. A missing delimiter or an invalid header needs only counting and draining. Bounded small sizes can use the [direct evaluation](controls.md).

## Comparison and checks

The use of zero runs and locations in shuffle layouts has close precedent in [Kleitman, Leighton, Lepley and Miller, JCSS 26 (1983), `3, Lemmas 3–6](https://www.cs.cmu.edu/~glmiller/Publications/KLLM83.pdf#page=5). Their graph uses cyclic strings and the principal objective is VLSI area. Here the key is computed from one short prefix of a rational address, ties are allowed, the layout is rounded to whole input chunks and the cost includes transporting the indices on a tape. The argument above is self-contained. Priority for the graph ingredients is not claimed.

Run `python3 -B layout.py` here. It checks the sliding rule on 131,068 extended windows, 768 chunk layouts through length 512 and shuffled-pair evaluation on 69,904 data pairs. It prints the sum of physical spans in four further examples. This simulation uses direct indexing to check the order and counts. The implementation on one tape and the asymptotic bounds are hand proofs.
