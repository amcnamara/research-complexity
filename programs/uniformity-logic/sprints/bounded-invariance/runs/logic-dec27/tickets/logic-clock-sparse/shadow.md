# Sparse changes to copied rows cannot attain the unit logarithm

CLOCK · [clock obligation](../../../../../../OBLIGATIONS.md) · restriction on actual accepted words

**Decision on counter rows.** A clock which copies almost every old bit at a fixed separation, interrupting the copies for boundaries and for an amortized constant number of changed bits per growing row, cannot supply an infinite progression-free spectrum at the unit coefficient. This remains true if there are pauses and changes of control during copying, and even for a finite menu of much more general reversible operations. The proof only supposes that the actual run *agrees* with an operation for a stretch. It does not assume that the automaton checks or prescribes it.

## Exact restriction

Use the binary [first-arrival records](bounds.md). Consider a raw accepting run of peak $d$ and length $m$ when the eligible set contains no progression for the external unit test. Then it reaches the right marker. Number the arrivals by $r$ as before. A stretch consists of consecutive groups of $b$ front advances. Use the same alignment within the stretch, with no global alignment required. At the endpoints of the groups the gap is the same $`bn`$ bits for some $`n\ge2`$, and the same named head leads. Thus the rear advances by $b$ in each group. Both heads stay on internal bits until possibly the final arrival of a group. Their moves between endpoints can be asynchronous.

Fix a finite auxiliary alphabet of modes $P$ and an operation

```math
\Phi:P\times\Sigma\longrightarrow P\times\Sigma,
\qquad \Sigma=\{0,1\}^b,\qquad D=2^b ,
```

which is a permutation of pairs. The stretch agrees with it if some sequence of modes satisfies $`\Phi(p,a)=(p',y)`$ in each group for the current and next modes, the departing rear block $a$ and the newly exposed front block $y$. The machine need not store the mode. Identity, complementation, arbitrary fixed block permutations and a finite rotating schedule of them are examples. The gap can differ between stretches.

Fix a finite menu of such operations. Let $B$ be its largest bit width $b$. Partition or partially cover the $m$ front advances from first arrival at position one to first arrival at position $m+1$ by disjoint agreeing stretches. Let $u$ be the number of uncovered advances and $s$ the number of stretches. For some fixed $`C\gt0`$ and $`0\lt\theta\lt1`$ depending only on the machine and menu, **every** such choice satisfies, for each integer $`H\ge1`$,

```math
m\le u+d+BHs+C2^{BH}+C2^d\theta^H .
```

In particular there cannot be arbitrarily large eligible words with $`u+s=o(m)`$. In fact every sufficiently large eligible word has $`u+s\ge c m`$ for some fixed $`c\gt0`$. If $`d\le L(m)`$, then $`2^d\le2(m+1)`$. Fix $H$ large enough that the last term is at most $`m/4`$ for large $m$. The other terms apart from $u$ and $BHs$ are $`o(m)`$.

## Why the real control can follow a return

Fix the operation and head order. Write a group as an edge on vertices $`(p,a)`$. There is one edge for each possible next rear block $`a'`$, to $`(p',a')`$ with $`\Phi(p,a)=(p',y)`$. Outdegree and indegree are both $D$. In reverse, the destination and emitted $y$ determine the edge. Every edge stays inside a strongly connected component, by balance.

To an edge assign a function on the **actual control states** with one added absorbing failure state. Supply rear blocks $`a,a'`$ and fresh front block $y$. Demand first arrival after $b$ front advances with exactly $b$ rear advances. A rear move can precede a front move so the first bit of $`a'`$ really can be used. No subsequent rear bit is needed. Stop before any next fresh front read. An earlier halt, excess rear motion, or failure to arrive maps to failure. This function depends only on the edge and the machine. The two blocks lie in the previous queue, disjoint from the fresh $y$, because $`n\ge2`$. States after a terminal move can be retained as states with no further valid move.

For each component fix a finite nonempty path $W$ whose composite function has **minimum image size** among its paths. This minimum is achieved because the sizes are positive integers. If a minimum is achieved by the empty path, any one edge also attains it. Every path containing $W$ has the same minimum size, by composition of functions.

Now take an endpoint after $H$ agreeing groups. Suppose the edge sequence of these groups contains $W$. Ignoring the actual machine, the global rule on a mode and a queue of $n$ blocks is

```math
(p,az)\longmapsto(p',zy)\qquad\text{where }\Phi(p,a)=(p',y).
```

This rule is bijective. The current mode and queue lie on a finite cycle, and the last $H$ groups of the actual stretch are exactly its preceding $H$ moves, even if this spans several circuits. Choose a positive multiple of the circuit long enough to end with these groups. Let $F$ be its actual control function and $G$ that of the last $H$ groups. The present actual state lies in the image of $G$. Every positive power of $F$ ends in $G$, has image contained in that of $G$, and has at least the same image size by minimality. Hence all those images equal the image of $G$. Some two positive powers agree by finiteness. Their exponent difference returns the present state to itself. Failure is absorbing, so cannot be visited. This realizes a positive cycle on the real record with a single tape. The [replay argument](bounds.md) would give a progression.

Consequently the last $H$ groups at each such endpoint must avoid $W$. In particular, we did not infer that a control state recurs merely because a reversible operation on data has returned to its start. The minimum image step is needed.

## Counting endpoints

When $`n\ge H`$, the suffix of $H$ blocks of the present queue gives the last $H$ emitted letters. Together with the current mode and first rear block they specify the unique reversed sequence of edges. In each component choose $R$ so that from any vertex one can reach and traverse the reverse of $W$ within $R$ reverse steps, and take a common maximum over the finitely many choices. The reverse graph has one edge for each supplied letter, so at most

```math
D^H(1-D^{-R})^{\lfloor H/R\rfloor}
```

length-$`H`$ choices avoid that path. This follows by grouping into successive blocks of $R$ steps and forbidding at least one word out of $`D^R`$ from each current vertex. Sum over the finitely many choices of control, head order, mode and first rear block. Giving the remaining $`n-H`$ letters for free, even if the first was already specified, bounds the number of possible endpoints at this gap by $`C_0 2^{bn}\theta^H`$ for fixed constants. For $`n\lt H`$ simply count all records of this gap.

For $`r\ge d`$ every endpoint is a bit record, and there is no repeated record. Sum the bounds geometrically over gaps at most $d$ and over the fixed menu. The small gaps contribute $`O(2^{BH})`$. Charge at most $B$ front advances per endpoint, absorbed into $C$. Ignore the initial positions $`r\lt d`$ at cost at most $d$ advances and ignore the first $`H-1`$ groups of each stretch at cost at most $BHs$ (this allowance also covers a group straddling the initial boundary if needed). This proves the inequality.

## Implications and scope

For the identity operation on bits, take a break for every changed bit or moving boundary. If the number of breaks is $`o(m)`$, the intervening nontrivial constant-gap copy stretches give the forbidden cover, provided also that the advances at gaps below two are negligible. Those advances after position $d$ are bounded by a constant by record uniqueness, and $`d=O(\log m)`$ on eligible words. Binary increment over a complete lap on $w$ bits changes fewer than $`2\cdot2^w`$ bits in all, by summing the number of flips at each position including wrap. Thus merely making the end flags sparse cannot rescue such rows when the total boundary work, including all other phases, is negligible compared with $m$. The argument counts *every* differing physical bit. Representations with a positive density of bit changes require the more general test or another argument.

If $`u+s=O(m/\log_2 m)`$, choose $`H=\lfloor\delta\log_2 m\rfloor`$ for a sufficiently small fixed positive $`\delta`$ with $`B\delta\lt1`$. Then $`u+BHs\le m/3`$ eventually. Either $`d\ge m/3`$ or the last term must be at least a fixed positive fraction of $m$. In both cases $`d\ge(1+\epsilon)\log_2 m-O(1)`$ for some $`\epsilon\gt0`$. This holds along the specified raw accepting words under the no-progression hypothesis.

[Shadow.lean](Shadow.lean) checks the passage from equal images and periodic powers to return of the actual state, avoidance of the absorbing state, and the boundary count for lengths of stretches. Run from `lean/` with `~/.elan/bin/lean -t0 -DwarningAsError=true` and the relative file path. Lean 4.19.0 printed subsets of `propext` and `Quot.sound`. The finite image choices, reverse path count, automaton application and asymptotic statements are hand proofs. The [SYNTAX rate argument](../logic-syntax-rate/weights.md) at `8f535e4d3397f6ec701279cae9ed2f7435829d51` also uses minimum images, for a different relation on independent streams. Here invertibility of the comparison on **data and mode** supplies a specific preceding path on one queue.
