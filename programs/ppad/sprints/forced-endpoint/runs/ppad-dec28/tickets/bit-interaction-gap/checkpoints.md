# Entropy along a proposed path

The private-name construction has a large public bank of masks. Can correlated tests save the space needed to reach communication linear in the printed length? For a single equality boundary, even an arbitrary public decoding of both halves has a sharp ceiling. A related bound applies directly to successor paths, including some with disconnected mutual edges.

## Choosing positions without sending a list

Alice's input is one of at most $`2^a`$ possibilities. Each gives a public deterministic word of length $p$ with symbols of $w$ bits. Bob need not know her word. For a prefix $u$, let $`C(u)`$ count Alice inputs whose words start with $u$. Multiplicities are allowed. Fix a positive integer $b$. On her own word $x$, Alice starts at $`i_0=0`$ and repeatedly takes the first later index $j$ with

```math
 2^b C(x_{\le j})\le C(x_{\le i}).
```

Here $i$ is the last index taken. If none remains, stop. Append $`p+1`$ unconditionally as a sentinel. Write $`i_0,\ldots,i_L`$ for the resulting sequence. For each actual drop the count shrinks by a factor at least $`2^b`$ and stays positive. Thus $`1\le L\le 1+\lfloor a/b\rfloor`$. For each consecutive pair $`i=i_k,j=i_{k+1}`$ the parties use the following rule.

* Given $`x_{\le i}`$, one can specify $`x_{\le j-1}`$ using $b$ bits. Among extensions of this prefix to length $`j-1`$, rank the ones whose counts exceed $`2^{-b}C(x_{\le i})`$ in a public order. They are disjoint classes of inputs. There are fewer than $`2^b`$, and the actual extension is on the list.
* A single symbol can cause an arbitrarily large drop. Transmit $`x_j`$ separately if needed. An interval may have no interior positions.

This is a conditional dictionary. In particular the rank is **not** a claim that the parties already agree about the earlier prefix.

## Arbitrarily correlated equality tests

For local words $`x,y`$, suppose $`x_j=y_j`$ precisely for $`1\le j\le t`$, and the answer is any publicly known function of $t$. The parties can learn $t$ itself. Charge every bit of both directions in a deterministic binary tree with a public leaf output and no coins. Everything outside the promise is free.

Send $L$ using $`c=\lceil\log_2(1+\lfloor a/b\rfloor)\rceil`$ bits by transmitting $`L-1`$. Binary search **in the list by ordinal**, with agreement at zero and disagreement at the sentinel. For each midpoint ordinal Alice sends its actual position and symbol. Bob returns the equality bit. The final lower position $i$ satisfies $`i\le t`$, so Bob knows Alice's exact prefix there from his own input. The next position $j$ satisfies $`t\lt j`$. Alice sends both positions and the rank above. Bob decodes, compares through $`j-1`$ and sends $t$ back. With $`u=\lceil\log_2(p+2)\rceil`$ this costs at most

```math
 c+c(u+w+1)+3u+b. \qquad (1)
```

If only the bit is required, one reply bit suffices at the end. The positions and projections may depend on Alice's input through **any** public map. The assertion concerns local word generation followed by the stated equality promise, not arbitrary interactive tests. At $`a=O(m\log m)`$, $`p\le 2^{O(m)}`$, $`w=O(m)`$ and $`b=m`$, (1) is $`O(m\log\log m)`$. The [preceding lower bound](https://github.com/amcnamara/research-complexity/blob/2ae9842a531e56af553fc5d07ea7a5e00553e07f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-private-wiring/prefix.md) realizes this order already for parity. This rules out the entire single-boundary approach at these lengths, including input-dependent reuse of the same private bits across many positions. Just counting independent symbols, $`pw\le a`$ when all Alice words are possible, would cover much less.

## Application to actual maps

Use the [program model](https://github.com/amcnamara/research-complexity/blob/5c2d0dfc37188f59c3e8e969349a1ed67e6923c7/programs/ppad/CONTROL.md) with all successor records at Alice, all predecessor records at Bob. Each side may use arbitrary local computation before or during communication. In the [padded format](https://github.com/amcnamara/research-complexity/blob/2ae9842a531e56af553fc5d07ea7a5e00553e07f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-private-wiring/wiring.md) at cap two, $`a=N/2=m(6+2\lceil\log_2(m+1)\rceil)`$ suffices. Use all legal successor descriptions as a public catalogue. Set $`p=2^m`$ and let $`x_i=S^i(s)`$, with $`x_0=s=0^m`$ kept implicit. No assumption about the rest of the graph is made.

Let $t$ be the largest length of an initial run of true mutual edges on this orbit. Then $`1\le t\lt p`$. A genuine path from a source cannot repeat, since following unique incoming edges back from a repetition would give an incoming edge at the source. Thus $`x_t`$ is a nonzero endpoint. Subsequent proposed edges can fail or resume.

For a checkpoint $i$ on the orbit, Alice sends $`i,x_i`$. Call the reply positive when iterating $P$ from $`x_i`$ first hits $s$ after exactly $i$ steps, with zero accepted by convention. Every $`i\le t`$ tests positive. In this case Bob recovers the entire correct prefix for free from these two fields by reversing the predecessor list. A later positive test is a **false return**. Merely arriving after $i$ steps without checking the first hit would ignore padding by $`P(s)=s`$.

Number the candidate intervals from zero to $`L-1`$ and let $J$ be the one containing $t$, using left-closed, right-open intervals. A trial at $k$ with ends $`i,j`$ proceeds as follows.

1. Alice sends $`i,j,x_i`$, the rank of the extension through $`j-1`$ and the symbol $`x_j`$ if real. Bob tries to decode from the reverse prefix. If the reverse test fails, the prefix has zero count or the rank is invalid, the trial fails.
2. Starting at $i$, Bob checks the predecessor on the proposed edges through $j$, omitting the sentinel. On the first failure he proposes its tail $v$. With no failure the trial fails.
3. Verify the proposed vertex **on the actual descriptions**. Bob sends $v$ and $`P(v)`$. Alice sends $`S(v)`$ and $`[S(P(v))=v]`$. Bob checks $`P(S(v))=v`$, compares the two incidence bits, excludes zero, and replies with acceptance. If accepted, both know the first bit of $v$. A missing proposal can be signalled by offering zero.

A trial at $J$ always succeeds since $`i\le t\lt j`$ and the reconstructed prefix and supplied symbols are exact. Even the last interval contains a tested failure when it is the true interval. A wrong trial can succeed only by producing a real nonzero endpoint. Under the colour promise any such vertex suffices. Mixed instances need no prescribed bit.

## Finding a trial with few false returns

Let $h$ count positive tests at actual checkpoint ordinals strictly above $J$, excluding the sentinel. Neither party needs to know $h$. The following search also works for arbitrary answers after the true interval.

Maintain surviving candidates with weight initially one. If any has at least one quarter of the total, try it. On failure remove it. Otherwise choose a previously untested internal cut $k$ with at least one quarter of the mass on each side, left indices $`\lt k`$ and right indices $`\ge k`$. Test at $`i_k`$. For a negative reply discard the right side. For a positive reply halve the left weights. A cut is tested only once by this rule, regardless of the extra information revealed by trials.

**Existence of the cut.** Normalize the weights to total one. Let $l$ be the first candidate at which cumulative weight reaches $`1/4`$, and $r$ the first at which it exceeds $`3/4`$. Without a heavy candidate $`l\lt r`$. All cuts $`l+1,\ldots,r`$ are balanced. If all were tested, they must all have replied positively since $r$ survives. Across any two successive surviving candidates from $l$ through $r$, at least one such cut halves the earlier weight and leaves the later unchanged. All other updates preserve this inequality or strengthen it. Thus their sum is less than twice the weight at $r$, hence less than $`1/2`$. But by the definitions of $`l,r`$ their sum exceeds $`1/2`$.

**Charge.** Every unsuccessful operation multiplies total mass by at most $`7/8`$. The true candidate survives at weight at least $`2^{-h}`$. If $f$ operations have failed, $`2^{-h}\le L(7/8)^f`$. With a position field of $`u=\lceil\log_2(p+2)\rceil`$, a test costs $`u+m+1`$ and a trial at most $`2u+5m+b+2`$. The ordinal and choice of operation are public from the transcript, breaking ties by least index. Sending $L$ first, a bound on the cost is

```math
 c+(2u+5m+b+2)\left(1+\frac{\log_2 L+h}{\log_2(8/7)}\right). \qquad (2)
```

In particular, with $`b=m`$ this is $`O(m(\log\log m+h))`$. Any class with uniformly $`h=o(\log m)`$ has sublinear communication in $N$. A lower bound linear in $N$ on the full domain needs some promised pairs with $`h=\Omega(\log m)`$ for this very choice of catalogue and positions. In fact only the misleading replies actually queried in the weighted search are charged. This statement permits disconnected paths, arbitrary behaviour on mixed inputs and positive replies after the initial break. It does **not** bound $h$ on all descriptions.

**Local cost.** These are communication bounds. For instance a table of all words, counts and lexicographic lists can be built by enumerating $`2^a`$ codes and generating up to $`2^m`$ proposed edges each, with polynomial work in $N$ per edge. Even sorting by pairwise comparisons of full words and recomputing every prefix by scans costs $`2^{O(a+m)}`$ bit operations and space. These public data depend on length, not the input pair. Sending addresses and testing endpoint validity are charged explicitly. No efficient central transfer is implied.
