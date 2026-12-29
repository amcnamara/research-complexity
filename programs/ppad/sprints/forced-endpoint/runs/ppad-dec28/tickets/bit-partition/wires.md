# The cost of sending the predecessor map first

Keep the [partition, public format and common output convention](partition.md). The following bounds are for deterministic exact communication on the same promise with $m$-bit vertices. For a one-way protocol only the receiver outputs. Measures for both directions refer to one message, with no free length signal.

| Model | Full unary problem | One entirely promised unary product, $`m=4n+1`$, $`n\ge4`$ |
|---|---|---|
| Interactive, common bit | $`\Theta(m)`$ | $`n+2`$ |
| Successor holder to predecessor holder | $`\Theta(m)`$ | $`\lceil\log_2(2^n+n^2)\rceil`$ |
| Predecessor holder to successor holder | $`\Theta(m\log m)`$ | $`\lceil\log_2(2^n+n!)\rceil`$ |

Thus the direction of a one-way transfer can cost a factor of $`\Theta(\log m)`$ even when every genuine edge lies on a path of length at most two on the hard product. The last cost is linear in the printed length $N$.

## Why three successor values suffice for affine maps

Let $`A=\{a:P(S(a))=a\}`$ be the set of tails, and $`B=\{a:S(P(a))=a\}`$ the set of heads. Suppose both compositions preserve threefold XOR. Then $A$ and $B$ are each closed under that operation. This hypothesis holds for affine maps over the binary field, in particular for all unary maps, since a constant, copy or complemented copy preserves threefold XOR. Source validity gives $`0\in A\setminus B`$.

Alice can send $`u=S(0),v=S(u),w=S(v)`$ in $3m$ bits. Bob knows $`u\in B`$ and tests $`P(v)=u`$. Failure makes $u$ a sink. On success $`u\in A`$ and $`v\in B`$. He tests $`P(w)=v`$. Failure makes $v$ a sink, necessarily distinct from zero since $`0\notin B`$.

If both tests succeed, $`u,v\in A\cap B`$. They are distinct because $`P(u)=0`$ and $`P(v)=u\ne0`$. Hence $`a=u\oplus v`$ is nonzero. It is in $A$ by closure applied to $`0,u,v`$. If it were in $B$, closure on $`a,u,v`$ would give $`0\in B`$. Thus $a$ is a source. In every branch the first bit of the identified vertex must be the required colour, regardless of the other components. Bob can return that bit for a total of $`3m+1`$. This is a transcript partition using only the promised output guarantee. No promise test is charged.

The computation uses three local map evaluations on Alice's side and at most two on Bob's. Reading all unary records and using indexed access takes $`O(N)`$ bit work with $`O(\log(m+1))`$ bits charged per addressed word, plus $`O(m)`$ workspace bits for the vertices. Even sequential rescans to fetch an input bit cost at most $`O(mN)`$ for fixed $K$. The separate [unary product](partition.md) forces $`\Omega(m)`$ in either of the first two models.

**Boundary.** On three bits $(c,t,r)$ set

```math
S=(t,r\land\neg t,\neg t\land\neg r),\qquad P=(0,c,t).
```

Now $`P(S(c,t,r))=(0,t,r\land\neg t)`$. Thus the whole graph apart from isolates is $`000\to001\to010\to100`$. Both tests succeed and the required bit is red, while $`001\oplus010=011`$ is an isolated blue vertex. This defeats the closure inference at locality two. It leaves open other short partitions there.

## Putting the two directions on one product

Add an $n$-bit block $r$ to the [cyclic construction](partition.md). The coordinates are $(c,t,w,f,r)$. A set row or column uses its previous rule on the first four blocks and outputs $\mathbf0$ on the last. Add one row per ordered pair of indices $i,j$ and one column per permutation $\pi$ of the $n$ indices. Let $`e_i`$ be the $i$-th unit vector. The added maps are

```math
S_{i,j}=(t_i,e_i,\mathbf0,\mathbf0,t_i e_j),\qquad
P_\pi=(0,(r_{\pi(k)})_{k=0}^{n-1},\mathbf0,\mathbf0,\mathbf0).
```

All products in these maps are copies or constants. No private parameter is an extra input wire. Both types are recoverable from local records. A permutation column reads from the last block, and a probe row has a unit vector in the second block. Writing, reading and recognizing these forms, given membership in the product, cost $`O(N)`$ bit work with indexed words. No type information is exchanged for free.

Every first edge goes from zero to a blue nonzero $u$ with the last three blocks zero. All predecessors send both zero and $u$ to zero. The complete colour matrix, with red one, is

```math
\begin{pmatrix}
 D(x,y)&0\\[0pt]
 0&[\,\pi(i)=j\,]
\end{pmatrix}.
```

Indeed in either off-diagonal block the composite $`P\circ S`$ is identically zero, so only the first edge exists. For a probe against a permutation, put $`h=\pi^{-1}(j)`$. The only possible tails have $`c=0`$ and $`w=f=r=\mathbf0`$, with $`t=t_i e_h`$. The zero block always works. A nonzero block requires $`t_i=1`$, hence $`h=i`$ and $`t=e_i`$. In that case the extra tail is exactly $u$, and its successor $`(1,e_i,\mathbf0,\mathbf0,e_j)`$ is red. This verifies every crossed input used in the lower bounds.

## Exact costs

On a full product, two different row functions must have different messages when Alice alone transmits. Sending the index of the function suffices. The column statement is symmetric. This counts fixed-length messages or prefix-free transcripts with lengths charged.

* The set block contributes $`2^n`$ distinct nonzero rows and as many distinct nonzero columns. A singleton in the opposite argument distinguishes different sets.
* Different permutations differ on some $i$, so a probe distinguishes them. Different probes at the same $i$ have disjoint nonempty supports. For different first indices, prescribe the first requested image and choose a different available image for the second index avoiding its requested one. This works for $`n\ge3`$ and extends to a permutation.
* The off-diagonal zeros separate the nonzero functions from different blocks. Thus the one-way counts are exactly those in the table. Permutation indexing can use successive ranks among unused symbols in lexicographic order. Storing the available list takes $`O(n\log n)`$ bits and storing the index takes $`O(n\log n)`$ bits. Even repeated scans and schoolbook mixed-radix arithmetic fit $`O(n^3\log^2 n)`$ local bit work, in either direction. The set indices, probe indices, mode offsets, and local final tests fit that budget too. The ceiling in each cost includes the mode.

For interactive protocols the set block alone meets at least $`2^{n+1}-1`$ leaves by the two ranks in [the first argument](partition.md). A red rectangle hitting the permutation block cannot hit the set block, since one of its crossed cells would be blue. Two different requests at the same index need distinct red leaves for successful permutations. Thus more than $`2^{n+1}`$ leaves are required. Alice can send one mode bit and $n$ further bits, enough because $`n^2\le2^n`$ for $`n\ge4`$. Bob sends one answer bit. This proves $`n+2`$ exactly. The encoding and decision here use $`O(N)`$ local bit work with indexed words.

Finally $`\log_2(n!)=\Theta(n\log n)`$ by counting just the largest half of the factors for the lower bound. Pad with forced zeros up to three further coordinates to handle every sufficiently large $m$. Sending Bob's complete printed half always suffices for receiver-only communication. This proves the last full-problem bound, which also holds for any larger fixed cap allowing unary maps. No such reverse one-way bound applies to a protocol free to choose its speaker.

## Scope of the checks

[Affine.lean](Affine.lean) proves threefold XOR preservation for unary outputs and the additional source claim for affine compositions. [Wires.lean](Wires.lean) checks the first edge, every possible tail in the permutation block for injective wiring, and separation of different columns. The mixed blocks, counting, transcript costs, and the interpretation of local records are hand derivations. [check.py](check.py) tests the joined products at $n=3,4,5$, including the two off-diagonal blocks. It first checks that the printed predecessor is constant zero outside $t$, then tests every remaining possible tail and counts the distinct rows and columns. The sizes are $`17\times14`$, $`32\times40`$ and $`57\times152`$. The three-bit boundary uses all eight vertices.
