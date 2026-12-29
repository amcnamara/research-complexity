# Alternating answers at an equality boundary

**Candidate communication lemma.** Let $`p=2^r`$ with $`r\ge1`$. Alice and Bob respectively have $p$ words $X$ and $Y$ in the alphabet $`Q=\{0,1\}^n`$, so each side has $`np`$ bits. Write $`E_j=[X_j=Y_j]`$ for $`1\le j\le p`$. Require $`t\bmod 2`$ only if $`E=1^t0^{p-t}`$ for some $`0\le t\le p`$. Every other answer is free. Set

```math
 q=2^n,\qquad b=\lfloor n/4\rfloor,\qquad B=2^b,\qquad
 B\ge 2(2n)^p,\qquad n\ge4 .
```

For any deterministic binary protocol with a common output bit at the leaf and arbitrary local processing, the worst cost on promised pairs satisfies

```math
 br+1\ \le\ D\ \le\ (n+1)(r+1). \qquad (1)
```

The proof charges both directions. In particular the lower bound concerns the **parity** of the answer position. The transcript need not identify it.

## Two controls before imposing a partial domain

**Independent private permutations.** In the [earlier probe product](https://github.com/amcnamara/research-complexity/blob/6579feed7ae7e5db0e347673b9cee6129c5e1043/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-partition/wires.md), testing $`\pi(i)=j`$ distinguishes factorially many columns, but a request for $`i,j`$ and one answer bit suffice. The same effect survives simultaneous private relabelling. Let Alice's probe be $`(\sigma(i),\sigma(j))`$ under an arbitrary private permutation $`\sigma`$. On the full product with Bob's $`\pi`$, all pairs remain promised and transmitting the two renamed indices and the bit costs at most $`2\lceil\log_2 n\rceil+1`$. Unary records fit cap two by padding.

**Fully promised equality products.** For *every* nonempty rectangle $`U\times V`$ contained entirely in the prefix promise, there is a protocol of cost at most $`n+\lceil\log_2(p+1)\rceil+1`$. Fix $`U,V`$ publicly. Given $X$, Alice chooses the last position $j$ where some word in $V$ matches $`X_j`$, or zero if none does. Send $j$ and the symbol there, padding at zero. All words in $V$ matching this symbol have the very same prefix of length $j$ as $X$. Bob can choose any such representative, compare the prefix to his own and return the parity of the matching length. Later positions cannot agree. Even scanning the entire public list would use only local processing. Taking this scan literally costs $`O(np\lvert V\rvert)`$ bit work and requires the list. We use this observation only as a communication upper bound on a fixed product.

Thus a lower bound larger than linear in $n$ here has to use promised pairs from across such products. Off-promise cells do not need prescribed bits.

## A deterministic restriction argument

At a transcript maintain a consecutive interval of $k$ live positions, a set $`C\subseteq Q^k`$ with $`|C|\ge q^k/B^2`$, and an Alice input $`A(z)`$ and a Bob input $`F(z)`$ for every $`z\in C`$. Both words agree with $z$ in the interval. Before it all inputs share one fixed prefix. In each position after the interval, **every** Alice value differs from **every** Bob value. The two lists lie in the respective sides of this transcript rectangle. Initially all positions are live, with $`A(z)=F(z)=z`$. Diagonal pairs are promised throughout.

After another $b$ bits one descendant retains at least $`q^k/B^3`$ matched indices $z$, by pigeonhole on the diagonal pairs. Pad early leaves by fixed bits if needed. Each bit cuts just its sender's side, regardless of past interaction. Hence both lists restricted to the retained indices still lie in the corresponding transcript rectangle. This also justifies mixing indices below. If the protocol is specified only on the promise, extend individual message rules arbitrarily elsewhere. Only promised pairs will be used to challenge the answer.

**Halving claim.** For $`k=2h`$ restore the original density threshold on one half within that same transcript. Regard the retained indices as left prefixes $u$ with right fibres $`C_u\subseteq Q^h`$.

1. If any fibre has at least $`q^h/B^2`$ elements, fix $u$ and keep the right half. The fixed prefix grows by $h$.
2. Otherwise call a prefix useful if its fibre contains two words differing in **every** position. Each other nonempty fibre has size at most $`h q^{h-1}`$. Fix one of its words. Every word in that fibre agrees with the fixed one in at least one position, which gives the bound by a union of $h$ slices. The non-useful fibres together account for at most $`h q^{2h-1}\le q^{2h}/(2B^3)`$ indices since $`q\ge B^4`$ and $`B\ge 2h`$. Each useful fibre has size below $`q^h/B^2`$, so there are at least $`q^h/(2B)`$ useful prefixes.
3. For each useful $u$, fix an ordered pair $`a(u),d(u)`$ in its fibre differing in all positions. In each of the $h$ positions choose a bit where the two symbols differ and record the bit index and Alice's bit value. There are at most $`(2n)^h`$ possible records. At least $`q^h/(2B(2n)^h)\ge q^h/B^2`$ prefixes share one record. For each, keep $`A(u,a(u))`$ and $`F(u,d(u))`$. Across any two retained prefixes the indicated bits still differ, so the entire discarded right half now satisfies the suffix requirement. Keep the left half live.

The restrictions are for the lower-bound proof. They give the parties neither communication nor shared randomness. In the third step the new diagonal is still promised, with a shorter equal prefix. In particular a crossed pair used by the argument cannot escape the promise via an accidental equality in the suffix.

After $r$ halvings, at depth $`br`$, one position remains with at least $`q/B^2\ge2`$ symbols. Matching this last symbol and crossing two different symbols give two promised pairs at the same transcript. Their equal prefix lengths differ by exactly one. They require opposite bits. Thus the transcript cannot be a leaf, proving the lower bound in (1).

For the upper bound keep opposite endpoints $`E_0=1`$ and $`E_{p+1}=0`$. Repeatedly test the midpoint by sending Alice's $n$ bits and Bob's equality reply, retaining a subinterval with left value one and right value zero. Both know the positions, and after $`\lceil\log_2(p+1)\rceil=r+1`$ tests or fewer the left position gives the answer on the promise. Even off promise this finds a change from one to zero. If only one player returns a local bit, appending it loses at most one bit in the lower bound.

## Checks and scope

[The small check](prefix.py) enumerates all 50 fully promised nonempty rectangles for alphabet size two at $`p=2`$, and all 65,535 nonempty subsets of a four-by-four grid for the separating-record step with $`h=1`$. Exactly 64,911 have a useful fibre. A recursion over all binary partitions by either party gives common-output depths 2, 2, 2 at alphabet size two and $`p=1,2,3`$, and 3 at alphabet size four and $`p=1`$. These small parameters lie outside (1). With one-bit symbols even the parity of all equality indicators is obtainable with one XOR bit from Alice and one reply. The large alphabet hypothesis matters. Replay with `python3 -B prefix.py` from this directory.

The [Switch relation with equality](https://drops.dagstuhl.de/storage/00lipics/lipics-vol126-stacs2019/LIPIcs.STACS.2019.50/LIPIcs.STACS.2019.50.pdf#page=4) is prior work. Loff and Mukhopadhyay, STACS 2019, Theorem 2, attribute its location lower bound to Grigni and Sipser. A bound for finding a switch on arbitrary inputs does not by its statement force the parity on the restricted pairs above. [Theorem 13](https://drops.dagstuhl.de/storage/00lipics/lipics-vol126-stacs2019/LIPIcs.STACS.2019.50/LIPIcs.STACS.2019.50.pdf#page=9) alone charges just one zero-answer here, by scanning from the left. I used the Switch comparison to guide the restriction argument.

**Attribution after checking the primary proof.** [Grigni and Sipser, sections 4–6](https://www.cs.emory.edu/~mic/papers/2b.pdf#page=6), already use a common diagonal set, traversal by successive bits and a split into two halves. The proof of their Lemma 5.3, using Lemmas 6.1 and 6.2, preserves the prefix promise as well. Prepending a common half adds a fixed length to the boundary. Choosing extensions in disjoint sets at all later positions leaves the boundary unchanged. Thus an output parity can be adjusted by a public offset, and at one live symbol the two parities are distinct. The same proof strategy applies here. Credit the density argument to this earlier work. The differing-bit records above replace the random partition in their proof, at the cost of the explicit size assumption. This deduction and its [Lean verification](formal.md) are separate from the [locality-two realization](wiring.md). Priority of the exact restricted formulation is open.
