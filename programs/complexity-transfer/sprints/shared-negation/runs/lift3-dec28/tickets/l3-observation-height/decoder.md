# What must a decoder pay for a short observation history?

Use the [fixed comparison](../../../../SPRINT.md) at `c060812c806717c8acbca153a2de1d39121b3dfc`. Take all $`P=16v`$ ports of the ordered split graph with its first-core singleton charge. A positive contains the tuples of some binary edge assignment. A negative is contained in the word of tuples satisfying the local charge equations for some common two-entry tables on the edges. Require both closures exactly. Other answers are free. Circuits are nonuniform. Count each physical binary AND and OR once, and in signed circuits each unary NOT including input complements. Reuse, inputs, constants, wires, fan-out and depth are free.

Let $H$ be a vector computed by a joint monotone DAG of size $s$. It must determine the required answer with no side information. Its **height** $h$ counts the maximum number of strict vector changes on an increasing chain of raw words. Chains can include gap words. A monotone **rank** is an integer function increasing weakly on raw words and strictly on every comparable pair with different vectors. Its width is maximum minus minimum. The minimum width without a computation requirement is $h$, by counting changes on a longest chain ending at the argument. Ranks and decoders are different tasks. A decoder sees just the vector.

## Near the largest possible decoder cost

For every such $H$ and power of two $M\ge2$ with $`2\log_2 M\le15v-19`$, there is another sufficient observation of size $`s+O(P+M)`$ and height at most $`h+4`$. Every decoder of the new vector needs

```math
 k_{\rm dec}\ \ge\ \log_2 M,\qquad
 b_{\rm dec}\ \ge\ 2M-2
```

unary NOTs and binary gates respectively. In fact $`2M-1`$ specified coordinates are each individually indispensable. This holds even after all dispensable outputs are dropped. The added part costs at most three changes **on its active face**, which has a rank of width three with linear-size positive cuts. No lifting premise is used.

**Expose one genuine host decision.** Choose one vertex $o$. Let $F$ be the AND of the all-zero tuple bits everywhere else and the four tuple bits at its neighbors having just the edge to $o$ set to one. At $`F=1`$ the answer is the OR $a$ of the sixteen port bits at $o$. Every enabled tuple there extends by setting all nonincident edges to zero. When its row is empty, choose constant tables giving the correct local sums except at $o$. This is possible since the prescribed singleton charge plus a defect at $o$ is even and is the incidence sum of edge bits on a spanning tree. Thus **all** these words have a required answer. The $`15v-19`$ remaining ports off $o$ and off the defining conjunction vary freely and independently. No charge or labelled edge is changed.

Give $F$ and run the old observation on $`(x_i\lor F)_i`$. When $`F=0`$ this is the old observation. When $`F=1`$ it is constant. On the free ports $z$ construct a monotone unary integer $T$ attaining every value from zero through $`M-1`$. On the active face give all positive unary thresholds of

```math
 Y=2T+a,\qquad
 [Y\ge 2j]=[T\ge j],\qquad
 [Y\ge 2j+1]=[T\ge j+1]\lor([T\ge j]\land a).\qquad (1)
```

Use the endpoint constants as necessary. AND each of these outputs with $F$. Hence a decoder can select the old answer off the face and parity of $Y$ on it. Monotone circuits are used up to the observation wires.

**Three changes.** Use $`\log_2 M`$ pairs of free ports to represent binary digits. Set $u$ if each pair has a one, and $b$ if some pair has two. When $b$ holds take $`T=M-1`$. Otherwise use the represented integer when $u$ holds, and zero when it fails. For each $`1\le j\lt M`$ the positive test is $`b\lor(u\land [\text{digit word}\ge j])`$ using the second wire of each pair as the digit. All comparisons together need only $`O(M)`$ gates. From an integer prefix $p$ and next bit $e$, thresholds for $`2p+e`$ follow by (1), with one shared list at each length and a geometric sum of lengths.

On comparable words with the same $u,b$, the integer is fixed. In the valid region each pair has exactly one high bit and cannot change. Thus $`u+b+a`$ is a width-three rank on this face with cheap monotone thresholds. Along any full input chain there is at most one entry to the face, proving the height estimate. More generally if the old vector has a rank of width $r$ with cheap cuts, use that rank below the face and $`r+1+u+b+a`$ on it, normalizing its minimum to zero. Thresholds up to $r$ are ORed with $F$ and higher ones gated by $F$.

**Forced cost.** Choose one valid encoding for each $T$ and independently vary $a$. On this set the observed vectors form a genuine increasing chain in **message coordinates**, with all other outputs fixed. Every pair of successive values differs only in the next threshold and has opposite required answers. Hence every threshold must be used, and the binary bound follows by counting incoming wires in a connected output cone, including all unary gates on both sides of that count. The actual NOT-input word of a decoder is lexicographically nondecreasing on these messages. At the first differing input all earlier NOT supplies agree. Each of the $`M-1`$ falls in the required answer strictly increases that word. This gives the claimed NOT count even at unbounded size, the usual [Markov argument in Fischer, Theorem 4.1](https://engineering.yale.edu/application/files/8117/3688/9867/tr1104.pdf#page=16). Distinct represented integers need not be comparable on **physical** inputs.

The added decision alone attains this price up to the binary constant. Select $T$ by balanced search on the even thresholds with one NOT per depth. OR the active flags AND their upper-half comparisons to route each level with this bit and its complement. Select the corresponding odd threshold at the leaf. The cost is $`O(M)`$ gates and $`\log_2 M`$ NOTs. No free copy of $a$ reaches the decoder.

## Price on the full graph

For a concrete starting vector use the [reviewed width-seven decision](../l3-review-windows/review.md) at `1f42985a23d9f3b842688c7f2759ab1c7040c197`. It has $`s_0=O(P^6)`$ and $`k_0\le\lceil\log_2 P\rceil-17`$ NOTs eventually. The [monotone record](../l3-interfaces/order.md#what-the-test-leaves-open) at `8d4425deedf43343a0c29b6b954e6a9be75ac714` gives the unary thresholds of $`2p+f`$, with $p$ the integer of the actual NOT inputs and $f$ the answer. Guess $p$ at each comparison, freeze all uses of the NOT outputs and sweep the producers backwards, combining by OR on a guessed zero and AND on a guessed one. A first discrepancy decides and a full match gives the chosen tail, the cut answer or one. This costs at most $`s_0`$ per threshold including the sweep and uses no NOTs. Thus $`s=O(P^7)`$, $`h\le2^{k_0+1}-1`$. The two branches can be concatenated into one signed search. Pad the old record with the next even separator by appending $F$ and make its earlier coordinates one on the face by OR with $F$. Then concatenate the new thresholds. The single integer on the face starts at $`2^{k_0+1}`$ and therefore has the right parity. Binary search on the even thresholds takes $`\lceil\log_2(2^{k_0}+M)\rceil`$ NOTs and linear cost in the length of the record.

Take $M$ the largest power of two at most $`P^8/256`$. The joint monotone observation and an actual decoder fit within $`P^8`$ eventually. For example new digit comparisons cost at most $`4M`$, clipping them by validity costs at most $`2M`$, and (1) with its gates by $F$ costs at most $`4M`$. The remaining old observation, guard, input masking and old thresholds cost $`O(P^7)`$. The combined search uses fewer than $`2(M+2^{k_0})`$ padded leaves, at most five gates per internal node including the shared level NOT allowance, and two per leaf. This particular observation requires $`8\log_2 P-O(1)`$ decoder NOTs. This has the largest possible leading coefficient since $`w\le P^8+P+2`$ distinct observed bits admit an unrestricted decoder with at most $`\lceil\log_2(w+1)\rceil`$ NOTs. For example select their weight by binary search and recover every complement by a threshold on the other bits at this weight. Use these signs in any exact truth table.

The construction charges only a constant additive height over **any** starting vector, at the stated additive size cost. A starting circuit already at the exact cap need not have that slack. The example within the cap starts from a vector of linear height. Deleting outputs alone cannot save a new threshold. Allowing a redesign of the measurement can replace all new thresholds by the single bit $a$ on the face. In particular this gives no NOT lower bound on a redesigned host decision.
