# One equality reply checks a physical certificate

ONLINE · Candidate hand proof · [Earlier deterministic model](../tape-online-replies/visits.md#computation)

## The machine and the quantifiers

Fix one machine, for all lengths $n$. The input presents pairs $`(x_i,z_i)`$ for $`0\le i\lt n`$ with a permanent end marker. It is one way and may pause. The one work head starts on a blank doubly infinite tape with a fixed finite alphabet. Each step can read the held input and work symbols, write the old work cell, move at most one unit on that tape and consume or retain the input. In addition the step can append one bit to a single initially empty invisible word, submit and erase for one Boolean reply, or do neither. The word and its length cannot be read. There is no clock, random access, advice or reset. Every transition, including a private binary choice or a stay, counts. A bit chosen privately can be saved in finite control for the next transition. All paths halt. The only decision at halt is acceptance or rejection.

The target is

```math
F(x,z)=\bigoplus_{0\le i\lt n} z_i
\left(\bigoplus_{e\ge0,\ 2^e\le i} x_{i-2^e}\right).
\qquad (1)
```

The lag set comes from [Clifford, Jalsenius and Sach, §4.2](https://theoryofcomputing.org/articles/v015a002/v015a002.pdf#page=15). Here there is a single delayed decision. We require one accepting path for $`F=1`$ and none for $`F=0`$, on every input. In the constructions even a negative input has exactly one path with a consistent query, which rejects on its computed parity. Use a fixed equal two-bit submission and reject for $`n\le1`$, with no choices.

## First pay for the layout

For $`n\ge2`$ write $`p=\lceil\log_2 n\rceil`$ and $`N=2^p`$. Copy the pairs in order as they arrive, one work cell per pair, keeping a left delimiter. Maintain a binary length counter next to the current copy location on an auxiliary track, pausing the input as needed. Increment, shift the counter one cell and advance. Learn the length only at the marker. Compute $p$ from the bit length of $`n-1`$ and $N$ by a binary shift. Where padding is used, extend the work copy through offset $`2N-1`$ by zero pairs. Keep the input on its marker for the rest of the computation.

Here and below a constant number of tracks uses the product alphabet of the **same** tape. At a marked data cell a delimited scratch interval beside it holds a constant number of $`O(p+1)`$-bit indices and polynomially many scratch bits. Addition, subtraction, comparison and shifting can all be done by a polynomial in $`p+1`$ unit visits, returning to the mark. Shifting the scratch interval right one cell copies from right to left, using bounded head moves per copied symbol. Reverse the order to shift left. Clear the vacated endpoint. This works also for the growing length counter and during physical returns. Thus a sweep over $l$ cells with polynomially many such operations per cell costs $`O((l+1)\,\mathrm{poly}(p+1))`$ steps. The same accounting device was used in [the earlier physical sweeps](../tape-online-price/sweeps.md#exact-schedule-on-one-physical-head) at `3fc7cee8ebf2699d30c5900f57aa85710a4cfa03`.

## A length-dependent matching

For $n$ as above let the slots be the pairs $`(e,t)`$ with $`0\le e\lt p`$, $`0\le t\lt n-2^e`$. Each has destination $`i=t+2^e`$. Their count is

```math
C(n)=\sum_{e=0}^{p-1}(n-2^e)=np-2^p+1 .
\qquad (2)
```

Define a fixed matching for words of length $`2C(n)`$. List the slots in order of $`(t,e)`$ on the first half and in order of $`(i,e)`$ on the second. Match the two occurrences of each slot. This is effective from the word length alone. Indeed $`C(1)=0`$ and $C$ is strictly increasing thereafter, since increasing $n$ adds at least one lag-one term and removes none. Enumerate lengths until the count reaches or passes the required half length. Use the matching above when it exists and consecutive disjoint pairs otherwise, allowing an unmatched last bit at odd lengths. The reply is YES exactly when the two bits on every edge agree. The definition requires no knowledge of the input by the oracle.

* Sweep once in source order. At cell $t$, for each valid $e$ in increasing order append $`x_t`$. Pay for every copy.
* Return to the beginning. Sweep in destination order. At cell $i$, for each valid $e$ in increasing order make one binary choice $`b_{i,e}`$, append it and XOR $`z_i b_{i,e}`$ into a running bit.
* Submit once, then accept just if the reply is YES and the running bit is one.

Both sweeps and the return cost $`O(n\,\mathrm{poly}(p+1))`$ steps on every branch. There are exactly $`C(n)`$ guesses and $`2C(n)`$ appends. Agreement forces every guess to be $`x_{i-2^e}`$. This unique choice sequence makes the running bit (1).

## Ordinary comparison in the given order

Use only the matching $`j\leftrightarrow l+j`$ for every length $`2l`$, $`0\le j\lt l`$. All queries here are even. The ordinary extension rejects odd lengths, or one can use the preceding unused odd-length convention in a matching-only model.

**Direct order.** Change the loop order to lag first in **both** halves. In the first half, for each $`e=0,\ldots,p-1`$ scan the stored tape forward appending $`x_t`$ for $`0\le t\lt n-2^e`$. Return in full each time. Only after all those segments, repeat the same lag order, now guessing one bit for each destination $`2^e\le i\lt n`$ in increasing order, appending it and charging the same parity update as above. Return after every sweep. The two positions of local offset $t$ in the corresponding segments refer to $t$ and $`t+2^e`$. No shift, sorting or reindexing is performed by the oracle. This uses $`2p`$ scans and their returns, with exactly the counts (2) and the same soundness argument.

**Why the guessed length is safe.** The only nondeterministic transition at a scheduled slot has two successors differing in one bit. Neither successor changes the loop control or can leave the slot early. On every path, the deterministic prefix, the known $n$ and the counters force the same segment endpoints, their order, all padding and the final submit. A shorter or longer string is not a path. A misaligned copy either changes a bit and fails equality, or coincides with the required string and supplies exactly the same choices. This includes repeated symbols and all-zero inputs. No full certificate is available as an extra input. Each choice is made and charged locally.

## Fewer guesses by reusing a window

This stronger version still uses **ordinary equality**. Choose an integer group size $`1\le d\le p`$ computable from $p$ by polynomially many bit operations. Group lag exponents consecutively into groups starting at $`a=0,d,2d,\ldots`$. For a group put

```math
s=\min(d,p-a),\quad q=2^a,\quad B=2^s,\quad U=Bq .
```

Then $U$ divides $N$. For this group use successive bases $`v=0,U,\ldots,N-U`$. The window at $v$ is the interval $`[v,v+2U)`$ on the padded data track. Charge exactly the terms with source in $`[v,v+U)`$ for the lags in this group.

1. **Before guessing**, in group order, then base order, append both bits at every position of each window in natural order. Consecutive windows overlap by $U$, so after sweeping one window walk back $U$ to the next base. Return across the used span at each group end. This costs $`O(N)`$ data-cell advances and returns per group, apart from the moving-area overhead.
2. **For the second half**, use exactly the same groups, windows and bit order. Reuse one scratch segment starting at a fixed origin for every window. Each of its $`2U`$ cells holds a guessed pair. The pair at input offset $`jq+r`$, $`0\le j\lt2B`$, $`0\le r\lt q`$, belongs at scratch offset $`2Br+j`$. For each row $j$ make one forward sweep of the segment. At positions congruent to $j$ modulo $`2B`$ guess two bits, append in data-then-request order and store them there. Return across the segment after each row. The complete write order in the query is row order, exactly as in step 1. Only the **work tape storage** is transposed. The $`2B`$ passes including returns cost $`8BU`$ units of scan distance before local overhead.
3. **Compute locally.** For each residue $r$ visit its $`2B`$ consecutive cells. For $`0\le j\lt B`$ and $`0\le e\lt s`$, multiply the data bit at row $j$ by the request bit at row $`j+2^e`$ of this column and add it modulo two. The latter row is strictly below $`2B`$. It represents the original source plus $`q2^e=2^{a+e}`$. Walk to that cell and back holding one bit. The resulting $`O(UB(s+1))`$ work-cell moves per window include a final return to the origin for the next window. There is no trip across the original data layout per small window. All index operations have the moving-area cost described above.
4. Submit once. Require equality and odd accumulated parity. Every guessed bit, including zeros outside the input and all repeated occurrences, is individually fixed by its first-half position. There is exactly one choice sequence satisfying the query. Each term of (1) has one group, source base, residue and row, and every additional lane has a padded zero.

The number of binary guesses and an upper bound on elapsed time are respectively

```math
G=4N\lceil p/d\rceil,\qquad
T=O\!\left(N\lceil p/d\rceil\,2^d\,\mathrm{poly}(p+1)\right).
\qquad (3)
```

Indeed $`\sum_v U=N`$ per group. The query has length $`2G`$ and every path performs all the work. With $`d=\lfloor\log_2(p+1)\rfloor`$, the time is $`n(\log(n+2))^{O(1)}`$ and $`G=O(n\log n/\log\log n)`$ asymptotically. With $`d=\max(1,\lfloor\delta p/2\rfloor)`$ for fixed rational $`0\lt\delta\lt1`$ the bounds are $`O_\delta(n^{1+\delta})`$ time and $`O_\delta(n)`$ guesses. The shorter direct-order proof already gives the requested separation.

## A relaxed affine comparison

If a single affine consistency predicate is permitted, append the true $`x_0,\ldots,x_{n-1}`$ and then guess $`y_1,\ldots,y_{n-1}`$ on the request sweep, appending them and accumulating $`\bigoplus_i z_i y_i`$ for $`i\ge1`$. At length $`2n-1`$ check **all** equations $`y_i=\bigoplus_{2^e\le i} x_{i-2^e}`$ simultaneously. These homogeneous equations define an effective linear subspace. Give unused lengths a constant convention. Again exactly one sequence of $`n-1`$ guesses passes, in near-linear time including the sweeps. For several lags one equation can involve several independent data bits. This relaxed test is not required by either matching construction.

## Audit

Run `python3 -B slots.py` here. [The position audit](slots.py) checks lengths two through 65, finding 63 nonidentity first matchings and the correct ordinary ordering at every length. Through length six it tests 139,848 pairs of data and guess strings, finding exactly one consistent choice per data string, 124 in all. It checks the count against shortened and extended strings. It also checks all 328 group-size layouts at the tested lengths, including 4,532 windows, 54,679 original lag edges, 40,491 padded lanes and 3,280,416 units of scratch fill and return distance. It validates positions and multiplicities. It does not implement a recognition routine or certify the asymptotic transition count.
