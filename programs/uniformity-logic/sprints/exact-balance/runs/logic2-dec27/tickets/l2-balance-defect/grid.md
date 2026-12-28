# A fixed rejecting table with sparse data

The [earlier stream argument](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/streams.md#a-single-fixed-table) tested exact feasibility at small levels by parity. Here we use just three tapes, erase after reading, and insert arbitrarily long runs of zero bits between data. A slowly growing square grid suffices. We need compatible distributions only on small sets of **edge variables**. An explicit signed extension will allow us to test much larger sets of **named centres**.

## The actual table

Use the [CLOCK alphabet and encoding](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language). Put $`u(i)=1^i0`$ and $`f(z)=u(|z|)z`$. The six states in order are Start, First, Write, Back, Read, Halt. There are three tapes numbered zero through two. The four symbols in order are blank, bit zero, bit one and delimiter. The input word is empty. These are all simultaneous actions.

1. Start requires blanks. Write delimiters, advance all heads right and go to First.
2. First and Write require blanks at all heads. Choose any subset including tape zero, write a bit on each chosen tape, move those heads right and leave the others unchanged. Require the sum of bits written now to be odd in First and even in Write. Go to Write or Back.
3. In Back move each head left unless at a delimiter, holding there. If all see delimiters move all right and go to Read. Do not write changes.
4. In Read choose any subset including tape zero that sees bits on all chosen tapes. Consume these bits by erasing and moving right. Require even sum among the consumed bits. Leave unchosen tapes unchanged and stay in Read. On three blanks go to Halt, staying. There are no transitions out of Halt.

Here Read uses only the rows with idle heads seeing a bit or blank. [stream.py](stream.py) fixes the row order and gives the literal binary description $e$ by `encode()`. It has 127 rows and 3,486 bits. On a path to Halt the occupied intervals produced by writing have no gaps. The return and reset bring every head to the first slot. At the end every bit must have been read exactly once. The total parity of all writes is odd and that of all reads even. Thus there is **no accepting path**, with any subset choices or length. Erasing ensures that on the intended final configuration the surviving symbols carry no data bits.

Use every sufficiently large integer $a$ as the exponent in

```math
 y=f(e)f(\varepsilon)1^a,\quad
 H=2^a,\quad b=|y|=6974+a,\quad
 \mathrm{bin}(j)=1y,\quad j+1=JH .
```

Here $J$ is the integer with numeral $`1f(e)f(\varepsilon)`$ plus one. These frames are legal. The answer at each is no for the universal test, including initial and final inspections. The exact clock is injective in the positive guess so another guess cannot supply the same accepting time.

## An impossible prescribed stream

Take two sets of vertices $`L_v,R_v`$ with $v$ ranging over a $`q\times q`$ grid in row-major order. Use an edge of colour zero from each left vertex to its right copy, an edge of colour one to the right copy of its eastern neighbour when present, and colour two likewise to the southern neighbour. The graph is connected and has $`m=3q^2-2q`$ edges. Each colour is a strictly increasing partial matching. Assign one bit to each edge. Require odd sum at the first left vertex and even sum at every other vertex, the sum being over incident edges.

Set

```math
 w=\left\lfloor\frac{H-4}{3q^2}\right\rfloor,\qquad N=q^2w,\qquad w\ge1 .
```

At each successive left vertex write its incident bits on their colour tapes. Follow it by $w-1$ writes on exactly those tapes, always bit zero. Read at successive right vertices with precisely the same padding convention there. In increasing order a tape carries the same sequence of edges at both ends. It is idle at vertices missing that colour. Thus matched data occupy every $w$-th slot starting with the first, on **each** tape. Tape zero always operates. There are $N$ writing steps and $N$ reading steps, with $N+1$ left moves of tape zero in between. Including Start, reset and Finish, the price is $`3N+4\le H`$.

For every assignment this defines intended configurations even at a failed equation. Between consecutive configurations a genuine row exists whenever the current equation holds, with no restriction at a different star. Here a star consists of the edges incident to one vertex. Dummy writes and reads satisfy parity unconditionally, and unchosen reads can see bits that belong to a later star. The indexed action at a legal step is determined by its star, the at most three scanned bits and the fixed schedule. Head locations, elapsed moves and control state in these intended configurations are independent of all data. Only the **inner input** and prescribed assignments have been specified. The fixed outer universal machine is unchanged.

## Positive marginals on the edges

Use $`h=\lfloor 2q/3\rfloor`$. For a set $F$ of at most $h$ edges, the graph with these edges deleted has a unique component containing more than half the left vertices. Indeed call a grid row clear if none of its identity and east edges is deleted. Call a column clear using identity and south edges. There are at most $`|F|`$ exceptions of each kind. Each clear line is connected through the identity edges and every clear row intersects every clear column. Their union misses at most $`|F|^2\le4q^2/9`$ left vertices. For nested deletions the majority component for the larger deletion lies in the one for the smaller.

Reverse the required parity at one vertex in that component and take the uniform distribution on full assignments satisfying the modified equations. Solutions exist since the full graph is connected and the modified parity total is even. Set the bits off a spanning tree freely and satisfy the remaining equations in leaf order. Moving the reversed parity along a path avoiding $F$ gives a bijection of solutions by toggling the path edges, leaving the observed bits unchanged. This defines a distribution $`\sigma_F`$ on $F$ independent of that choice. For nested observations use the same reversed vertex, proving restriction consistency. Once an entire star is observed its vertex is isolated after deletion, hence outside the majority component for $`q\ge2`$. Its true equation therefore holds with probability one.

## A signed extension with controlled weights

For $`U\subseteq F`$ let $`\widehat\sigma_U`$ be the full distribution obtained by sampling on $U$ and setting the rest to zero. Define

```math
 \lambda = \sum_{|F|\le h}\ \sum_{U\subseteq F}
             (-1)^{|F|-|U|}\widehat\sigma_U,\qquad
 G=\sum_{i=0}^h \binom{m}{i}2^i .
```

For a test depending on the bits in $D$ with $`|D|\le h`$, its expectation in $`\widehat\sigma_U`$ depends only on $`U\cap D`$. If $F$ contains an edge outside $D$, pairing the two choices of whether to include it in $U$ cancels that inner sum. The remaining terms have $`F\subseteq D`$. Summing first over the supersets of $U$ in $D$ leaves only $U=D$ with coefficient one. Thus the marginal on $D$ is exactly $`\sigma_D`$, including mass one at the empty set. [Marginal.lean](Marginal.lean) verifies the cancellation and recovery for any such test.

There are $G$ terms with signs. For the [copy lemma](copies.md#inputs) sample a pair $`(F,U)`$ uniformly among those terms and then the assignment from $`\widehat\sigma_U`$. Include the pair as part of $x$ but let **only the assignment** affect the labelled square. Take weight $`G(-1)^{|F|-|U|}`$. This produces the signed extension exactly. Its price is bounded by

```math
 G\le(h+1)(2m)^h,\qquad \log_2 G=O(q\log(q+1)) .
```

After labels are forgotten or names permuted there is still no guarantee of nonnegativity on observations seeing more than $h$ bits. The subsequent correction is essential. In particular no probability on the full assignments could have all the displayed star marginals when $`h\ge3`$.

[marginals.py](marginals.py) computes small cases from the equations on each component after deletion, compares every one-edge restriction and explicitly recovers every small assignment probability from the signed sum.
