# How the number of settings changes the rank

Let $K$ be the number of available joint settings in the [exact substitution model](products.md#model), $r$ the joint affine rank, $A$ the real absolute coefficient sum, and $S$ the first-link switch count.

**Threshold.** At $`A=O(S)`$ the minimum rank is $`\Theta(S)`$ for every fixed $K$. For any sequence of available budgets $`K(n)`$, rank $`o(S)`$ at this mass is possible if and only if $`K(n)\to\infty`$. With binary outputs it suffices for their number to tend to infinity arbitrarily slowly. In particular two arbitrary shared Boolean readings still force linear rank.

## Lower estimate

Take $`1\le d`$ and a fixed constant $`C\ge0`$. Suppose $`A\le S2^{Cd}`$ and

```math
K(d+\log_2(K+1))=o(n).
```

Set $`t=\lceil C' K(d+\log_2(K+1))\rceil`$ with $`C'`$ a sufficiently large constant depending only on $C$. Then $`t\ge8K`$ and the size condition $`4096N\le n`$ of [the finite estimate (10)](products.md#finite-bound) holds eventually. The window count satisfies

```math
W\ge \frac{S}{2^{49}t(39+\log_2 t)}
```

since $`N\lt 2^{25}t`$, $`h\le39+\log_2 t`$, $`m\ge h`$ and $`S\lt512mM`$. The lower bound for $A$ in (10) would exceed $`S2^{Cd}`$. Indeed $`2^{t/(2K)-Cd}`$ exceeds $`2^{59}K t(39+\log_2 t)`$ uniformly by increasing $`C'`$. To see uniformity, write $`v=d+\log_2(K+1)\ge2`$. Then $`t\le 2C'Kv`$, so the base-two logarithm of the latter expression is $`O(v+\log_2 C')`$ whereas the former has logarithm at least $`(C'/2-C)v`$.

It follows that $`r\gt (W/64)\min\{1,t\delta\}`$. Equivalently up to constants, the denominator in the rank bound is $`\max\{t,1/\delta\}(39+\log_2 t)`$. Substituting $`\delta=2^{-80}/(K^2\lceil\log_2(K+1)\rceil^2)`$ yields

```math
r=\Omega_C\!\left(
\frac{S}{K\max\{d,K\log_2^2(K+1)\}\log_2(Kd+2)}
\right). \qquad (15)
```

At linear mass set $`d=1`$. The lower bound is $`\Omega(S/(K^2\log_2^3(K+1)))`$ for $`K\log_2(K+1)=o(n)`$, with the implied constant depending on the allowed mass multiple. A bounded subsequence of available settings already rules out $`r=o(S)`$ along the full sequence. This conclusion needs no regularity of the budget as a function of $n$.

## A single list attaining a reciprocal saving

For $`1\le d=o(n)`$ and **any** $K$, the following upper bounds hold together.

```math
A\le S\,2^{O(d)},\qquad r=O\!\left(\frac{S}{K d\log_2(d+2)}\right).
\qquad (16)
```

For fixed $K$ these bounds match in $n,d$. They also match for growing $K$ when $`d\ge K\log_2^2(K+1)`$ and $`Kd=o(n)`$, since then $`\log_2(Kd+2)=\Theta(\log_2(d+2))`$. At $`d=1`$ the upper bound proves the other direction of the threshold, with a quantitative gap for growing $K$.

### Bits of the first link

Use [the earlier batching](../bit-affine-budget/batches.md#group-consecutive-levels-of-switches) at `445f5772c4eb338687d2c400dfc0ed4645c09be7` and [its scale extension](../bit-affine-budget/result.md#how-the-rank-changes-with-the-mass-budget). One step is a switch or a consecutive pair of final comparisons having equal targets. Its discrepancy $`e_v`$ is the XOR of the four switch ports or of the two final wires respectively. A discrepancy of one forces a count failure or a failed comparison. On every assignment the XOR of all discrepancies is one, since the initial number of ones is odd and each nonconstant wire cancels. There are $`S'=S+M/2`$ steps.

Set $`k=\max(1,\lfloor\log_2 d\rfloor)`$, $`b=2^k`$. In each fixed copy group up to $k$ adjacent directions on a sweep, separately for the two sweeps. At each such slab fix all but $k$ label bits including the active directions among those allowed to vary. This gives batches of $b$ positions closed under the slab's switches. Give the final comparisons a slab grouping consecutive positions. Thus the slab and batch counts are

```math
L=512(\lceil m/k\rceil+\lceil(m-1)/k\rceil)+1,\qquad G=LM/b.
```

Process a batch in row order. Its discrepancy $`\Delta`$ is the XOR of the step discrepancies. Internal wires cancel, so it reads at most $4b$ lifted bits. At any intermediate point the prefix discrepancy also needs at most $4b$ bits, since a switch replaces its two current wires by its outgoing pair. Comparisons remove processed positions. These cancellations hold on arbitrary inputs.

### Group and select

Partition the $G$ batches into $`g=\lceil G/K\rceil`$ groups with at most $`K_*=\min(K,G)`$ batches each. Give each group a local order, starting at zero. Take a balanced binary tree whose leaves are the groups. The parity of a node is the XOR of all its batch discrepancies. Expose as affine helpers only the **left-child parity** at each internal node. Their total rank satisfies

```math
r\le g-1\lt G/K.
```

Start at the odd root. At any visited node choose the left child if its parity bit is one and the right child otherwise. The chosen child is always odd. For each group its path is a fixed conjunction of the corresponding affine literals. Exactly one group path holds on every input, and that group has an odd number of odd batches.

Define the joint selector $z(x)$ to be the **local offset** of the first odd batch in the selected group. The output needs $`\lceil\log_2 K_*\rceil`$ bits. Bits of this one output are reused in every group. No group index is supplied by $z$.

### Print the terms

For every batch include its group's path literals and the test that $z$ equals its local offset. Use the same fixed tests throughout the batch. At each step $v$ in that batch let $P$ be one XOR the preceding step discrepancies in that batch. Print the real difference

```math
P-(P\oplus e_v). \qquad (17)
```

Specifically, enumerate the lifted bits for $P$ and the local ports including any comparison target. At most $`4b+9`$ bits suffice. On each setting with $`e_v=1`$ take a unit of the indicated sign with one fixed failed clause as source. Refine it by the path and offset literals just described. The same enumeration is used on every input. The position determines the source test, and no step is chosen after the fact.

On consistent evaluation exactly one batch has both tests true. Its differences telescope from one to $`1\oplus\Delta=0`$. Thus the sum equals one pointwise. The mass before any collection is at most $`S'2^{4b+9}`$. There is no factor of $K$ in this count. Since $`G=O(S/(d\log_2(d+2)))`$, this proves (16).

### Charge the common definitions

The batch parities cost $`O(bG)`$ binary XOR gates. Form the group and tree parities by balanced trees using $`O(G)`$ further gates. Within each group, compute the existence and index of its first odd batch by combining two ordered halves. Keep an existence bit and choose the left index when the left half is nonempty. Pad to the next power of two with empty leaves. A node of height $j$ uses $`O(j)`$ binary gates to choose all index bits in parallel, so summing $`j/2^j`$ gives linear size in the padded group length. Above the groups, multiplex these offsets along the group tree according to the same left parity bits. This costs $`O(g\lceil\log_2 K_*\rceil)=O(G)`$ gates. With one possible offset the output is empty.

This prices the additional selector circuit by $`O(G)`$ gates beyond the parities. The combined definitions have $`O(bG)`$ input incidences and gates of fan-in at most two, and depth $`O(\log n)`$. The only read outputs are the declared affine path bits and the selector. All other names are internal. A signed unit has $`O(d+\log(G+1))`$ literal occurrences, each requiring $`O(\log n)`$ indexed bits. This is an absolute-mass result. Literal occurrences have a separate cost.

For zero affine rank one can instead name the first violated first-link pattern among $`O(S)`$ lifted forbidden patterns with a shared binary index, as in [the earlier helper-count proof](../bit-extensions/projection.md#the-same-definitions-under-both-rules). The present grouping interpolates between these resources while paying for just one list.
