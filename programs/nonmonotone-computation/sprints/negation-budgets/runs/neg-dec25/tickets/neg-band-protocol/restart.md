# Restarting a protocol with public sets of zeros

Let $f$ be total and monotone on $N$ bits. Its ordinary DAG protocol $P$ must work on **all** pairs with $`f(x)=1,f(y)=0`$, including pairs outside the band. Alice holds $x$ and Bob holds $y$. Identify words with their supports. The ordinary protocol finds a difference. The monotone protocol must find a forward difference, an index in $`x\setminus y`$. A reverse difference lies in $`y\setminus x`$. The requested weights on both sides are $`[a,a+r-1]`$, with $r=H+1$ layers. We allow arbitrary off-band behavior by the compiled circuit. Assume $`1\le r\le N`$ and $`a+r-1\le N`$.

## Accounting convention

At each inner node a deterministic binary communication tree returns either inconsistent or the name of an earlier node or an answer. A leaf answer must be valid for the input pair. For **every** pair in the new domain the root must be consistent, and every move returned by any node must lead to a consistent node. In particular, checking only reachable pairs would be insufficient. Local cost is the maximum depth of a single such tree. Local computation on one party's input is free. An output name at a leaf is fixed by the transcript. The path length in the outer DAG is a separate quantity.

For $k$ inner nodes and local cost $t$, [Krajíček, Definition 2.2 and Theorem 2.3, pp. 8–9](https://www.karlin.mff.cuni.cz/~krajicek/interpol.pdf#page=8) give the circuit cost $`k2^{O(t)}`$ with the paper's convention counting leaves as nodes as well. We use the explicit bound

```math
(k\,2^t+1)2^{t+1}. \qquad (1)
```

See the pinned [communication definition](https://github.com/cslib-community/cslib-frontier/blob/5e232e88820c060d511553d42682003091bc816a/CslibFrontier/Computability/Communication/DagProtocol.lean) and [Solves.exists_monotone_circuit](https://github.com/cslib-community/cslib-frontier/blob/5e232e88820c060d511553d42682003091bc816a/CslibFrontier/Computability/Circuit/DagProtocol.lean#L334). Here $k$ counts only inner nodes and the tree performs membership and routing jointly. Each local tree has at most $`2^t`$ leaf rectangles. For each incoming rectangle naming a node, compile that node's local tree on the rectangle, with OR for Alice and AND for Bob. A step naming a further node uses that leaf's shared gate, a forward answer uses the corresponding variable, and an inconsistent leaf must have an empty side inside the incoming rectangle. This last fact uses the all-pairs condition. One extra tree at the source suffices. This gives binary AND/OR and constants with unrestricted sharing, and (1) is an upper bound. The pinned ordinary version uses `DiffersAt` and yields a De Morgan DAG. In the other direction a binary circuit supplies an ordinary protocol with a constant number of nodes per gate and constant local depth by recording which party sees one at a differing gate. A NOT flips this orientation. At an OR the party seeing one selects a true child, at an AND the party seeing zero selects a false child. Membership is checked by the two gate values. Input answers terminate.

## The public memory

Use a finite acyclic collection of states $q$ with public sets $`W_q\subseteq[N]`$, starting with the empty set. At $q$ require

```math
x\cap W_q=\varnothing,\qquad v=y\setminus W_q.
```

The second expression defines Bob's local word. It stays negative by monotonicity. The first condition makes every forward answer for $x,v$ genuine for $x,y$. Set $`m_q=|y\cap W_q|`$. If $`m_q\ge r`$, then $`|v|\lt a\le |x|`$. Find a forward difference by the following weight routine. At a fixed block of a binary partition of the coordinates require strict excess of Alice's count over Bob's there. Compare the two counts on the left half and follow it if it has strict excess, otherwise follow the right half. Each block checks its own membership, including the public guard. Leaves give forward answers. This costs $O(N)$ inner nodes per public state and $`O(\log N)`$ local bits, with $`O(\log N)`$ outer steps.

If $`m_q\lt r`$, run $P$ on $x,v$. A reverse answer $i$ requires a later public state $q'$ satisfying

```math
x\cap W_{q'}=\varnothing,\qquad (y\cap W_q)\cup\{i\}\subseteq W_{q'}. \qquad (2)
```

Thus $`m_{q'}\gt m_q`$. It suffices to remember the actual ones cleared, possibly by a different set of zeros. One need not preserve earlier names.

Use an entry node for each state and copy each inner node of $P$ and one dispatcher per answer index there. At an entry check the public guard and any specified state restrictions, then Bob sends the weight-test branch bit. At a copied node check the same guard and that the weight branch is inactive, then apply the original local tree with Bob evaluating on $v$. Route answers to dispatchers even if the original root is itself an answer. A dispatcher rechecks the guard, the branch and the difference at $i$. It returns the index if forward, otherwise implements (2). All inconsistent cases return the inconsistent symbol. Take every dispatcher on its entire corresponding domain, or further require an explicitly checked restriction preserved by every incoming edge.

The negative input to $P$ need not lie in the band, which is why full-domain correctness was specified. The closure of $P$, the dispatcher recheck, (2) and the strict excess invariant prove membership and one-step closure on arbitrary pairs in the domain. For an ordinary protocol with $K$ inner nodes and local depth $T$, and $M$ public states, this construction costs

```math
k=O(M(K+N+1)),\qquad t\le \max\{T,O(\log N),L\}+O(1), \qquad (3)
```

where $L$ accounts for routing (2) and extra guards of the variants below. Here the extra guards outside the dispatcher cost only constant bits. The outer path has length $`O(r(K+1)+\log N)`$. Order the states by stage and the nodes within each stage by the source order with entries before calls, then dispatchers, with indices decreasing along edges. This works even if many histories enter one state. With no compression, take $W$ to be the exact cleared set, append $i$ and require $`W\subseteq y`$. This gives $`M=\sum_{j=0}^r {N\choose j}`$ with constant extra local cost.

## A polynomial case at the center

Suppose the reverse answers that can arise with Alice's allowed inputs and any negative Bob input are confined to a public set $R$. To apply the dispatchers at **all** nodes one can require this for every consistent answer step, or first restrict to a source with no other reverse exits. In the latter description one may mark a dispatcher inconsistent when its index is outside $R$ and its direction is reverse, since no source edge can name it there. A sufficient syntactic condition is a De Morgan DAG with negative literals only on $R$, traversed using the orientation from the output toward those literals. More precisely, at every gate require value one for Alice and zero for Bob. This is preserved by descending an OR to a true Alice child or an AND to a false Bob child. At a negative literal the orientation of the underlying bit is reversed. There is no second copy admitting the opposite gate orientation on unreachable pairs in this construction. Assume $`|x\cap R|\le l`$ for the positives being treated.

There is a fixed family of

```math
B=O((l+1)^2\log(2N))
```

subsets of $R$ such that for every $`i\in R\setminus x`$ one contains $i$ and avoids $x$. For $l=0$ take just $R$. Otherwise sample each member with independent inclusion probability $`1/(l+1)`$ per coordinate. The probability to serve any particular index and forbidden set of at most $l$ others is at least $`1/(e(l+1))`$. Union bound over at most $`(N+1)^{l+1}`$ choices and fix the family. This is the elementary disjunct-matrix construction.

At stage $j$ store a collection of $j$ masks from this family. Let $W$ be their union. Require $`m_q\ge j`$ by one local bit from Bob, in addition to the original guard. A reverse answer is outside the union. Alice sends the index of a mask containing it and avoiding $x$, and the union grows by at least one of Bob's ones. No previously chosen mask can be selected again. There is no need to order the masks within a state. We obtain

```math
M\le\sum_{j=0}^{\min(B,r)}{B\choose j},\qquad L\le \lceil\log_2(B+1)\rceil+O(1). \qquad (4)
```

The source may depend arbitrarily on previous changes to Bob's word. With polynomial $K$ and logarithmic $T$, (1) gives a fixed polynomial if $`r\log((l+1)\log(2N))=O(\log N)`$. For example one may take $`r=\lfloor\log_2\log_2\log_2 N\rfloor`$ and $`l=\lfloor N^{1/r}\rfloor`$ at large lengths. All random choices in this note are for existence of a single fixed wiring.

**Total-target application.** Let $R$ have arbitrary size, even linear in $N$. Suppose $f$ has a polynomial De Morgan DAG as above and accepts whenever more than $l$ bits of $R$ are on. A new root asks Alice if her count exceeds $l$. If yes, Bob has at most $l$ there and the weight routine on $R$ gives a forward index. Otherwise invoke (4), checking the sparse-side guard in its nodes. This covers every pair on the central interval, even with dense coordinates outside $R$. In particular one can take any monotone target given by such a signed DAG and OR in the indicated monotone threshold. The resulting function is a different target unless the saturation promise already holds. Swapping players and complementing the words gives the dual criterion. The sparsity condition has no reason to hold for arbitrary targets.

More generally a public dictionary separating potential reverse answers from each allowed Alice input suffices in (4). For example, if the coordinates are partitioned into $B$ blocks and the source only returns reverse answers in blocks on which Alice is entirely zero, one mask per block works. This latter formulation permits many ones on the reverse-coordinate pool as a whole.
