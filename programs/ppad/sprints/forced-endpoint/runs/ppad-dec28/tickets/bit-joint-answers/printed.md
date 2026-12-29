# Printing a jointly witnessed question with two inputs per table

**Scope.** On the [cycle family](cycles.md), let $f$ be a fan-in-two circuit with a $d$-bit output coding at most $q$ symbols on vertex labels. One printed instance can present exactly the image of $f$ on the answer set, in the first $d$ coordinates of the new endpoints. No increase beyond locality two is needed. The graph remains a source-valid instance of exact search. Asking for a word that occurs as a whole requires a stronger output contract than separately deciding its forced bits.

## Two related traces

For $r$ blocks of length $n$, let $x$ denote the $nr$ data bits and $`g_z`$ the comparison update from [the family](cycles.md#the-family). Evaluate $f$ with the tags of $`A_x`$ and $`B_x`$ respectively. Let $X$ hold $x$ and the gate values for both evaluations. Include output wires if necessary so that $L(X),R(X)$ are projections for the two results. Define $G$ on this register by simultaneously applying $`g_z`$ to the data and updating each gate from its old input positions. Every coordinate of $G$ has locality at most two. Outputs on inconsistent traces are defined by the same tables.

A fixed point of $G$ consists of $`x\in T_z`$ and its unique correct traces by topological induction. Every such pair is fixed. Set $o$ to the all-zero register and $H$ to the correct trace register for $`a=g_z(0)`$, so $G(H)=H$. These constants are obtained directly during printing. In general $`G(o)\ne H`$.

## The maps

A vertex is $`(u,c,t,X,Y)`$, where $u$ is a $d$-bit prefix and $Y$ is a second register of the same width as $X$. Let $`[e:P,Q]`$ mean $P$ if bit $e$ is one and $Q$ otherwise, applied coordinatewise. The input prefix is ignored. Print

```math
\begin{aligned} S'(u,c,t,X,Y)&=([c:R(X),L(H)],1,c,[c:X,H],G(X)),\\[0pt]
P'(u,c,t,X,Y)&=([t:L(X),0],c\land t,0,[t:Y,o],[t:G(o),o]).\end{aligned}
```

Each switch uses one tag and at most one other old bit because its alternative is constant. In particular $G(X)$ is written **without** conditioning on a tag. The predecessor reads the stored $Y$ directly. Gating an actual two-input update by a third bit could have exceeded the target locality.

The distinguished source is $`s'=(0,0,0,o,o)`$. Put

```math
A'_X=(L(X),1,0,X,G(o)),\qquad B'_X=(R(X),1,1,X,G(X)).
```

The sole mutual edge from blue in the internal tag $c$ is $`s'\to A'_H`$, with $`P'(s')=s'`$. Every other mutual edge must run from tag $(1,0)$ to tag $(1,1)$, since every successor has first tag one and the predecessor always sets the second tag to zero. Starting at a red tag with first register $X$ forces the target to be $`B'_X`$. Applying $P'$ forces the original vertex to be $`(L(X),1,0,G(X),G(o))`$. Thus $G(X)=X$ is necessary. Conversely for each such $X$ the edge $`A'_X\to B'_X`$ is mutual. In particular $`A'_H`$ has the **same** prefix and last register on both incidents, so it is internal. Unused tags, stale traces and wrong output bits create no further endpoints.

Every eligible endpoint therefore has the prescribed prefix, and every original answer occurs exactly once. Deleting the added fields recovers the original label. This proof uses $c$ to distinguish phases of the copy construction. The observable prefix $u$ determines the external colour bits. Both source validity and the all-answer correspondence are checked abstractly in [Printed.lean](Printed.lean) for arbitrary $G,L,R$ and any fixed $H$.

## Length, consistency and access

Let $`W=nr+d+g+1`$, where $g$ is the gate count of $f$. The two evaluations need $O(W)$ bits. The vertex width is $O(W)$ and the complete fixed-width table and wiring description uses $`O(W\log(W+1))`$ bits. The builder evaluates the traces of $a$ once and lists constant-size truth tables with names. Even sequential scans for each wire take polynomial time, for example $`O(W^2\log^2(W+1))`$ with a topologically ordered gate list. Reading the returned prefix costs $O(d)$. For a truth table on $h$ arguments, direct multiplexer trees use $`O(d2^h)`$ gates. Arbitrary functions in the free model can have exponential descriptions. For the threshold test on one block, comparisons, a prefix OR and indexing the first failure use $`O(n\log(n+1))`$ gates. Literal blocks can be exposed by direct coordinate copies or permutation.

**Keeping repeated strings consistent.** When the question is submitted through a private builder, the following optional marking makes the query syntax recoverable from the printout. Let $M$ be the unmarked width, including output wires. Append $CM$ marker bits for a sufficiently large fixed integer $C$. A self-delimiting code of $n,r,d,q$ and the circuit list, including output indices, fits in $`O(M\log M)`$ bits under a fixed binary encoding, with $`q\le2^d`$. Pad the code to $`CM\lfloor\log_2 M\rfloor`$ bits. Each marker output of the successor copies one of the first $`2^{\lfloor\log_2 M\rfloor}`$ marker inputs, with the name selected by one chunk of code. All predecessor marker outputs are zero. This adds only $O(M)$ coordinates with locality one. In any mutual pair the first vertex must have zero markers by the predecessor, and the second then does as well by the successor. Old edges lift uniquely.

The total width recovers $M$, and the marker names recover the requested function and input format. Thus equal marked strings cannot demand distinct replies under a single rule on functions. The original index is also recoverable if needed, since the data rows of $G$ identify the unique modified position in each block. A deterministic rule valid for every index therefore defines one completion on the whole marked family. It can be extended by any valid answers elsewhere. For the support-limited common projection below $n$ positions, evaluating the question at the prescribed partial view is polynomial given the support. For fixed $n$, $q\lt n$ and support of constant size, one can also intersect the images on the $B$ vertices across the constantly many choices on touched blocks. The intersection is nonempty because even the $B$ sets alone have the required intersection property. Syntax, including the support in a bounded-support template, can be checked by reprinting. There is no general claim that finding a common symbol for an arbitrary circuit is efficient.

**Which output is owed?** With a joint reply contract on the new prefix, exactly $`f(E_z)`$ is available, even if it has several values. With only free mixed symbols, unused symbols can be returned whenever there is disagreement. With $d$ separate forced-bit calls the coordinates may come from different endpoints. Neither weaker contract realizes the joint oracle for general $d$. The [cost theorem](cycles.md#exact-list-and-membership-costs) assumes only the reply is disclosed. Direct access to the printed question can leak the original instance or information about $a$ in the constants. It is outside that bound.
