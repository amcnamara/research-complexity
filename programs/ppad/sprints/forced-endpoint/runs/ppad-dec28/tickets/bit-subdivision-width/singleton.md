# One fixed blue edge with all its names free

**Restricted comparison.** Fix a nonzero blue head, say the unit word at the second coordinate. Take all descriptions with successor constant at this word and predecessor zero, allowing arbitrary legal names. Use the full two-name format. Demand that each old name bit occur once in each target map and each table or arity bit once overall. Then the leading coefficient $`5/2`$ is attainable on this family, for either of the two crossing counts. More precisely the construction below has

```math
    n=\frac52 m+O\left(\frac{m\log\log m}{\log m}\right),
    \qquad N=10m\log_2m+O(m\log\log m).
```

It uses positive copies, locality two, exact subdivision with a matching of crossings, and stretch $`O(2^m)`$. Together with [Steps 1 and 3 of the lower bound](proof.md), this makes the leading coefficient sharp for this restricted question. Those steps use just the prescribed total and the mandatory copies here. If placements are optional on this family, the construction before adding the copies takes $`m+o(m)`$ bits. On general instances the [lower bound](proof.md) applies even when omission is allowed. The present upper bound uses the fixed graph essentially.

The main issue is realizing **a single path with no other edges**. A ring of blocks carries nearly $m$ bits. Every physical step shifts the ring by one. The only place a block can change its contents is a fixed group of $`o(m)`$ rows. A small controller performs a depth-first tree traversal by adding or deleting one block at a time or incrementing its value. The [physical implementation](port.md) verifies the controller's two exposed blocks and forces unused blocks to zero on both sides of **each** edge.

## 1. Parameters

All logs are base two. Use sufficiently large $m$, and put

```math
 \begin{aligned}
       k&=2^{\lceil4\log\log m\rceil},&
       c&=\lceil8\log\log m\rceil,\\[0pt]
       g&=\lfloor (m-c)/k\rfloor,&
       r&=m-c-kg,\qquad B=2^g.
 \end{aligned}
```

The $k$ blocks have $g$ bits apiece. The controller stores a tree index $`0\le l\lt2^r`$ with $`0\le r\lt k`$. Each tree has depth $k$ and $B$ children at each nonleaf. Thus there are $`2^{kg+r}=2^{m-c}`$ leaves overall.

Take $D$ a sufficiently large constant times $`\lceil\log m\rceil`$, rounded to an integer. A controller transition takes $`T=2D+5`$ physical steps. Write $`u=D+2`$, so $`T=2u+1`$. The odd number $T$ is coprime to $k$. In these two construction notes $T$ denotes the period, distinct from the total in the lower bound.

## 2. The controller and the ring

At a centre the state is $`(W,Z)`$ where $Z$ is the ring indexed modulo $k$. Each block is in $`[0,B)`$. The controller $W$ carries the tree index and a finite control state specifying the action, depth, routing position and orientation. Include its prescribed mask of live blocks and a prescribed $T$-bit colour word. These are uniquely determined fields. Inactive blocks must equal zero. Every assignment to the live blocks is allowed.

Each move uses just $W$ and the block at position zero to produce $`W'`$ and the block $A$ to be sent on. Write $`R_t`$ for right rotation by $t$, so $`(R_t Z)_i=Z_{i-t}`$. The new ring is

```math
                   Z'=R_T(Z[0\gets A]).
```

The inverse uses just $`W'`$ and $`Z'_T=A`$ and restores the old block at position zero after rotating back. All positions other than the handled block retain their live or inactive status under the rotation. Routing moves keep the handled block unchanged as well.

Here are the underlying tree actions, before inserting the rotations. A node at depth $d$ is identified by the first $d$ logical blocks, indices zero through $`d-1`$. Denote entry and return at the node by $`U_d,V_d`$.

- At $`U_d`$ with $`d\lt k`$, activate block $d$ with value zero and enter $`U_{d+1}`$.
- At $`U_k`$ proceed to $`V_k`$ without changing the logical ring. This passage supplies all the colour changes.
- At $`V_d`$ with $`d\gt0`$, inspect block $`d-1`$. If its value is below $`B-1`$, increment it and enter $`U_d`$. Otherwise erase it, mark it inactive and enter $`V_{d-1}`$.
- From $`V_0`$ go to $`U_0`$ in the next tree if there is one. The last $`V_0`$ is terminal. Prepend a blank origin $O$ with one move to the first $`U_0`$.

These rules visit every node of every tree on entry and return exactly once by induction on the height. In particular, the inverse of arrival at $`U_d`$ for $`d\gt0`$ chooses a descent if the new last block is zero, and otherwise a preceding sibling by decrement. At $`V_d`$ for $`d\lt k`$ the inverse restores $`B-1`$ in the just removed slot. These are inverses for **every** legal configuration, including the rotations below.

### Realizing the prescribed head positions

At orientation $a$ logical block $i$ is at position $`a+i`$ modulo $k$. Each move increases $a$ by $T$. An action handling logical block $j$ leaves with $`a=-j`$ and arrives with $`a=T-j`$. All arrivals into the same node type have the same handled index. For $`U_d`$ this is $`d-1`$ if $`d\gt0`$. For $`V_d`$ this is $d$ if $`d\lt k`$. The empty roots may use any fixed convention when no block is live.

Start each such type at its prescribed arrival orientation and use the least number of idle rotations needed to put its next handled block at zero. Give each move its own successive routing states within the type. There are fewer than $k$ extra moves, by coprimality. At the leaf let the return state $`V_k`$ already have block $`k-1`$ at zero. Extend the idle route at $`U_k`$ to reach that orientation after the final move into $`V_k`$, as specified next. A routing state has a unique inverse step, or the stated inverse action at its entry. In particular there are no unconstrained rotations at a fixed node.

### Exact crossing counts at bounded stretch

A centre has a $T$-position interval from offset $`-u`$ to $u$ in physical time. Its bit at offset $j$ is entry $`-j`$ modulo $T$ of its colour word. All unmentioned entries are blue. Use

```math
         A_* = 2^{c-1}\quad\text{or}\quad 3\cdot2^{c-3}
```

colour excursions at each leaf, where an excursion is four consecutive positions blue, red, red, blue. Fill successive intervals of the $`U_k`$ route in chronological order, at most $`\lfloor T/4\rfloor`$ excursions in each. Use the minimum number of intervals for this capacity, then append fewer than $k$ blank intervals to meet the orientation condition. All intervals meet at blue ends. The physical source and terminal are blue and their possibly incomplete intervals are blank.

Each excursion gives one crossing of each sign, with disjoint endpoints even across interval boundaries. Multiplying by the number of leaves gives respectively $`2^{m-1}`$ or $`3\cdot2^{m-3}`$ in each direction. The number of nodes is at most twice the number of leaves. Each node costs $`O(kT)`$ physical steps apart from the colour intervals, which cost $`O(2^c+kT)`$ per leaf. Since $`kT=O((\log m)^5)`$, the path takes $`O(2^m)`$ steps in all.

## 3. Size at the local interface

Use one centre controller word for the finite state, the $r$ tree bits, live mask and colour word, together with two $g$-bit declarations for positions zero and $T$. See [the two-input proof](port.md) for the two neighbouring reads used when shifting these declarations. There are only $`(\log m)^{O(1)}`$ finite states. In particular the tree index is stored in binary, outside the finite state. The two moves and the local tests are computed by fixed fan-in-two circuits. Decode the state, compare the tree index with its extremes, and decode the next and previous states by the listed cases. Use balanced AND or OR trees for equality tests and carry or borrow prefixes, computing all prefixes of the block for example by shared intervals of lengths that are powers of two. This costs $`O(g\log m)+(\log m)^{O(1)}`$ gates at depth $`O(\log m)`$. No jump table over the contents of a block or over all tree indices is needed.

The choice of $D$ is consistent. For example for $`D=C\lceil\log m\rceil`$ and fixed $`C\ge1`$, the finite state tables have depth $`O(\log\log m+\log C)`$ by balanced decoding. The block circuits have an absolute constant times $`\log m`$ depth independent of $C$. Fix a larger $C$ and pad the depth. Use zero codes for $O$ and its two empty declarations. All masks and patterns are zero at $O$ and its successor.

With the implementation in [port.md](port.md), the number of coordinates beyond the $kg$ data bits is $`O(g\log^2m)+(\log m)^{O(1)}`$. These positions include all guards, the one exceptional transfer of $g$ bits and the trace copies. There is just the indicated directed path plus isolates. After the source flip its initial word is zero. Assign the fixed old head to the terminal. If desired, add one always-zero output bit in both maps. Use value one there for all old isolates and store their old words in designated positions including the colour. The labels of those words cannot be incident. This is a fixed injective embedding preserving zero, colours and both incidence flags.

## 4. Paying for all the literals

Use index zero for colour, $`1,\ldots,kg`$ for data. Each map has $`M=(k-1)g`$ ordinary data outputs. Each of these reads one **fixed** data bit and the mask bit of the sending block. This leaves room for the following variable names.

Let $`\ell=\lceil\log_2m\rceil`$, $`b=\ell-\lceil10\log_2\log_2m\rceil`$. Just above the data indices allocate $k$ aligned ranges of $`2^b`$ positions, one per physical block. Every position of a range duplicates its one mask bit by the very same two-input updates as the mask. This costs $`O(k2^b)=O(m/(\log m)^6)`$ positions including alignment, and copies no old bit. In any mutual pair the updates from the other word fix each duplicate, since they read the original signals. They also give the correct return at the source.

For each ordinary data output name its fixed neighbour first. In the second argument use the fixed high digits of the appropriate range and $b$ different old name bits as the low digits. Any choice works since all positions in the range have the required value on both words of every incidence. This holds in the reverse proposal too, using the sending block for that direction. All names in these records are sorted and distinct. The fixed source flip acts on none of these signals.

In **each** map take the $`4m\ell`$ old name positions in fixed order without repetition. This puts $Mb$ of them in the ordinary data rows. Let $`H=O(m)`$ count old table and optional arity bits, and $`a=\lfloor\log_2m\rfloor`$. Add

```math
              \left\lceil \frac{4m\ell-Mb+H}{2a}\right\rceil
              =\frac32 m+O\left(\frac{m\log\log m}{\log m}\right)
```

rows of identical zero functions in both maps. Fill the low $a$ bits in each of their two names from the remaining name positions, adding the $H$ other bits in the forward map only. Pad the unused places with constants. Use names in $`[0,2^a)`$ and $`[2^a,2^{a+1})`$ respectively. These are legal since $`n\ge 2m`$ for large $m$. Every such output vanishes at both ends of every mutual edge. Use constant arguments for any other padding. This proves the stated width and full length, including the costs of reading two names in each of two maps. The layout depends only on $m$ and the requested offset. All positions charged as copies are literal bit positions, as in the question.

## Checks

[tape.py](tape.py) enumerates all 31,634 valid centre configurations across six small cases with two choices of excursion count. It removes each state on its sole visit, checks the computed inverse and both fresh reads, and verifies the physical colour sequence. It checks 920 distinct control and departing-block combinations at every offset, with scalar masking tested separately. It takes the period as an interface parameter, without constructing a full circuit at the toy depth.

[packing.py](packing.py) serializes 55,128 bulk and reset rows, using seven old widths with and without extra arity bits. It checks the symbolic occurrences, decoded ranges, mask reads and truth tables even on unrestricted bit assignments. It assumes the correctness of the driving mask signals. [Tape.lean](Tape.lean) checks the inverse lifting and local identities detailed in [the implementation proof](port.md). These are component checks. The all-width construction and the assembly of the controller remain hand arguments.
