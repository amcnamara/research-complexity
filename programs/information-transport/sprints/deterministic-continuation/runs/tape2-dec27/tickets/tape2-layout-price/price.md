# Paying for a sound rejection on the original square

**LAYOUT · candidate · [reuse](../../../../../../OBLIGATIONS.md).** Keep the [original tag lengths](gates.md) and the [systematic parent](../tape2-layout/isolate.md). There is a single choice of tags, fixed before the machine, with the following two exact controls. The early search needs only the leading exponent of **one** cone enumeration. A precomputed version needs a shorter common tape and can use it in time linear in its length. Neither cost is moderate.

## Prices and witness

Set

```math
Y=2^{U+16S},\qquad \rho=Y2^{-2r},\qquad h=\log\rho+2,\qquad K=2^{p-1}.
```

The letter $Y$ here denotes a loose upper budget on the YES count. For all sufficiently large lengths $`0\lt h\lt p`$, $`\rho=o(K)`$ and $`\log\rho=(1/2-o(1))U`$. In fact $`\log \rho-p=U+16S-m-r`$ tends to minus infinity. Both $K$ and $`\rho`$ dominate any fixed polynomial in $N$.

| Model | Generation | Physical placement | Time through halt on the square |
|---|---|---|---|
| Fixed machine from blank, no length | $`Y\,\mathrm{poly}(m)`$ per final length, up to a polynomial factor for earlier phases | Keep one seed and compute the required flag by enumeration. Raw input and temporary work take $O(N)$ cells. | $`2^{U+O(S)}`$ including generation |
| Explicit preparation for length only | Same seed search and a further enumeration | $`O(\rho)`$ cells, construction including distant writes costs at most $`(Y+\rho^2)\mathrm{poly}(m)`$ | $`O(\rho)`$ starting with that preparation |

In both rows the remaining time on the square **after the first tag** is $`O(m^2)`$, on one and the same layout for the two answers. Each time estimate also bounds moves and edits separately. The second row changes the starting model. The first row includes arbitrary-word fallback within the same leading exponential order for true MCSP. The second row allows slower fallback.

## Charge the preparation once per gate description up to polynomial factors

Encode circuits reachable from their output. For $`1\le j\le S`$ gates, list discoveries in depth-first order, with types and discovery flags at the pins. There are at most $`2j`$ pins and exactly $`j-1`$ fresh discoveries beyond the root. At most $`j+1`$ references cost $`L+2`$ bits each eventually, since $`S+n+2\le 2^{L+2}`$. Types including constants take at most three bits per gate and flags at most two. Include a direct-output option and a gate count. Even with padding this fits $`U+10S`$ bits for large $n$. Use a fixed parsing order and reject malformed codes, cycles and over-budget descriptions under the chosen constant convention. This is the [reachable cone count](https://github.com/amcnamara/research-complexity/blob/312495a66ce7521d00505a29e55e4032f14eef98/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-reuse-many/base.md) with space to spare.

Each surviving code contributes at most one occurrence of a distinct-tag ending $ab$, found by evaluating just the last $`2m`$ addresses. Different codes for the same edge may all count. This gives a list of at most $Y$ occurrences containing every forbidden pair in at least one order. The argument works for **any** such list covering the graph, with no loss from repetition. In the actual enumeration all operations per description take polynomial time in $m$ on one tape. Store the code and indices, gate values and ending in nearby arrays, using marked cursors and full sweeps as needed.

Use an affine binary parent

```math
C=\{(x,Tx+z):x\in\mathbb F_2^p\},\qquad
T_{ji}=d_{p-1-i+j},\quad 0\le i\lt p,\quad 0\le j\lt r .
```

For uniform independent bits of $d,z$ each occurrence has probability at most $`2^{-2r}`$ of both endpoints lying in $C$. Equal messages with unequal checks cannot both pass. For a nonzero difference of messages, its first nonzero index identifies the last contributing diagonal in each row. That diagonal is fresh as rows increase, so the difference of check vectors is uniform. Translation makes the first vector independently uniform. This is the [standard Toeplitz property](https://www.cslib.io/cslib-frontier/CslibFrontier/Probability/PairwiseIndependentHash/Toeplitz.html).

Fix the bits of $d,z$ in order, preferring zero on ties. At each step compare the two sums over occurrences of the number of completing seeds satisfying the two membership tests. For a fixed occurrence both tests are linear equations on the remaining seed. Eliminate over the binary field, contributing zero if inconsistent and otherwise two to the power of the nullity. The denominators for the two choices are equal. Using the smaller sum preserves the upper bound $`\rho`$ on the conditional expectation. After $`m-1+r`$ steps this gives at most $`\rho`$ internal occurrences. Counting completions adds only polynomial work per description and the sums have $O(m)$ bits. Even dense elimination arrays fit in $`O(m^2)=o(N)`$ cells.

## Bucket rule and exact verdicts

Partition $C$ by the first $h$ message bits. A bucket is dirty if it contains **either** endpoint of any internal occurrence. At most $`2\rho`$ of $`2^h=4\rho`$ buckets are dirty. Take $D$ to consist of every tag of $C$ in the other buckets. Then

```math
|D|\ge 2^{p-1}=K,\qquad \log K=(1/2-o(1))U.
```

There is no edge from any $`a\in D`$ to any different $`b\in C`$. A bit per bucket uses $`4\rho`$ bits, within $`O(SJ)`$ in the **logarithm** of the [necessary width](gates.md) for this format on the true graph. It is essential to mark on **all** qualifying endings, even of words outside the generated family.

At the true endmarker use the following decisions. The machine preserves the input for any unresolved case.

1. For $`a\ne b`$ reject if $`a\in C`$, its bucket is clean and $`b\in C`$. The body can be arbitrary.
2. For $`a=b`$ accept when the body is verified as generated. The [field and lookup circuit](../tape2-layout/tags.md) has size at most $S$ for every repeated tag.
3. Otherwise decide exactly by the full catalogue. A dirty bucket, an unrecognized body with equal tags, or a failed membership on unequal tags can cost the whole fallback. This includes off-square inputs with only one altered bit. Failure of a sufficient test is never a verdict.

These rules give both answers throughout the chosen square. A guessed circuit can witness equality cheaply on that family. Guessing a clean flag or a favorable parent has no soundness guarantee. The proof uses a verified absence of internal occurrences in the whole bucket.

## Blank tape

Use doubling phases as in the [earlier layout](../tape2-layout/layout.md). Keep a raw record. At each prospective length $`2^j`$ large enough for the estimates, pause on the last bit of the first tag after recording it. Compute the seed and use another enumeration to test dirtiness of **only this bucket**. Keep the resulting membership and isolation flag in control. For the diagonal one may even decide the hypothetical word $Faa$ exactly by full cone enumeration here, replacing the sufficient positive check by this exact answer. This also handles an arbitrary body. Evaluating all $N$ entries still takes only $`\mathrm{poly}_\mu(m)`$ time per code since $`N=m^{O_\mu(1)}`$. There is no bitmap to carry between phases.

Prepare the [local second-tag check](../tape2-layout/isolate.md#a-local-test-at-every-cut-of-the-second-tag) and then advance off the first tag. Shift a copy of the diagonal string by one per information bit, XOR the aligned window into an accumulator initialized at $z$ on a one, and compare the final checks. Compare with $a$ and keep a literal record of $b$ throughout. A constant number of sweeps of $O(m)$ cells per bit suffices. On the square the saved flags and comparisons suffice at the marker. If more symbols arrive, resume recording and try the next phase. At small lengths use exhaustive decision and handle any premature marker by the format rule. The sum over phases costs $`2^{U+O(S)}`$, since $U,S$ are nondecreasing and polynomial factors in $N$ are absorbed. The exponential search is charged even if one verdict later needs only a comparison.

## Building the common tape

Now give the interpreter length-only preparation, with the same seed and a literal flag for each bucket. Put $n$ in a delimited header at the origin. Put the directory of flags to its right. To its left reserve work for reading and checking the body. Set $`k=\lfloor h/2\rfloor`$. Use preorder in a complete binary tree of depth $k$. At each internal node write a symbol, the left subtree, a right-child marker followed by the **unary depth of that child** and a terminator, then the right subtree. Each leaf has a special header, a local copy of the parameters and seed and the $`2^{h-k}`$ bitmap cells with that prefix in lexicographic order. Keep marker, unary and payload symbols distinct on a fixed track. The internal records cost $`O((k+1)2^k)`$. Even polynomially many extra cells in $m$ per leaf cost $`o(2^h)`$. The whole directory fits $`O(\rho)`$ cells. A subtree at depth $i$ occupies $`O(2^{h-i})`$ cells uniformly, since each of its leaves pays for at most polynomial overhead and one block.

Creation from blank is also priced. Write the initialized layout in order with a polynomial-size counter and scratch area carried along, with zeros for all dirtiness flags. Enumerate the occurrences once more **beside the origin**. Only an internal occurrence calls for travel to the directory. For each of its two names even a scan carrying the entire address and counting flags costs $`O(\rho)\mathrm{poly}(m)`$, including the return. This happens at most $`2\rho`$ times. Thus placement including the last enumeration takes $`(Y+\rho^2)\mathrm{poly}(m)`$ time. In fact $`\rho^2\le Y`$ eventually since $`4r\ge\log Y`$. This estimate does not charge a directory traversal to every rejected code. The external preparation in the comparison is trusted as a function of length, with no unchecked instance-dependent bits.

## Access with one head

Read and retain the body using the supplied length. For a simple bound one can enumerate the polynomial field moduli, coefficient orders and all seeds in the [generated family](../tape2-layout/tags.md#model-and-sufficient-test). Test agreement with the recorded body by direct computation in $`2^{O(S)}\mathrm{poly}(N)=o(\rho)`$ time since the seed has at most $`S/256`$ bits. Use an independent track on the left and bring the answer in control back to the origin. Length information is paid in the header. This comparison does not need the sharper early diagonal bound.

The order of input arrival matters. **Read the first tag while descending the directory.** Starting at depth $i$ carry the $i$ preceding bits on a movable work track. Read one new bit. For zero take the left child. For one scan right to the first right-child marker of depth $`i+1`$. All earlier such markers inside the left subtree have strictly larger depth. Compare unary fields only through the required depth and the terminator. A fixed head can slide the delimited path by one cell with a sweep and a carried symbol. At a marker, marking off a private copy of the path against the next unary symbols and restoring costs $`O((i+1)^2)`$ including all returns. There is no depth counter in the finite state. Hence the cost to carry the actual prefix to its leaf is at most

```math
O\left(\sum_{i=0}^{k-1}(i+1)^2\,2^{h-i}\right)=O(2^h).
```

Pause the input as required. At the leaf retain the remainder of $a$, test its membership, and find the flag by a local scan with a movable binary counter. Even $`2^{h-k}\mathrm{poly}(m)=o(\rho)`$ time is sufficient. Return to the same leaf header and set up the second tag check **before advancing past** $a$. The preserved body at the left, complete tags at the leaf, and fixed layout markers support exact fallback with no assumed free return. On the square the machine halts locally after $`O(m^2)`$ more time. The whole procedure uses one head, fixed tracks and no implicit random access. Transporting an already recorded long query from the origin was avoided by the order of descent.

## Finite tests

[price.py](price.py) compares elimination against exhaustive seed counts at every conditional choice in 24 small catalogues with forced hits, repetitions and equal messages. It checks 1,376,256 complete words across two bodies including 31,880 early rejections and 1,340,792 fallbacks. The second body includes pairs whose exclusion can be missed if one examines only the generated body. The layout test recovers 8,190 distinct positions over depths through twelve address bits. It checks index arithmetic, subtree sizes and weighted travel. The one-head implementation, upper estimates and soundness proof above are hand arguments.
