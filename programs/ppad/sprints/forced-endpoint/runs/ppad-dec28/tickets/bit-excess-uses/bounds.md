# Small excess and the length of the distinguished path

Use the [forced-bit conventions](../../../../../../CONTROL.md) at `0f325eaa7ad7e8675514cfd78627ced9a66aa3bd`. Let $F,G$ be the successor and predecessor proposals on $M$ bits, respectively. Each output names at most two inputs. Across both printed maps at most $e$ input coordinates have three uses and the others have at most two. Counting an ignored name still costs a use.

**Candidate bound.** Let $L$ count mutual edges from the distinguished source $`v_0=0`$ through its sink $`v_L`$. In particular $`G(0)=0`$. Then

```math
\begin{aligned} e\le 1 &\quad\Longrightarrow\quad L\le 3M,\\[0pt]
e\le 3 &\quad\Longrightarrow\quad L\le 6M^2+6M . \end{aligned}
```

These inequalities apply on either colour promise and on mixed graphs. They impose no period bound on cycles of the full mutual graph. A path from a source is simple by uniqueness of the predecessor and ends at a sink by finiteness. Other components do not enter the argument.

The [two-read proof](../bit-occurrence/two.md) at `35be748c1f539418f2a954ecfce889e1b1f267cc` counts changed inputs with Hamming distance $d$. For the exceptional set $E$ its inequality becomes

```math
d(Fu,Fv)+d(Gu,Gv)\le 2d(u,v)+\sum_{j\in E}[u_j\ne v_j].
```

The same extra term can recur at every comparison. Even one third use invalidates the concavity step arbitrarily far from both ends of a source path.

**One exceptional coordinate.** Take $`t,h\ge2`$ and $`M=1+t+2h`$. After the colour bit, place $t$ layers of one bit followed by $h$ layers of two bits. Both maps set the colour to zero, so all red vertices are isolated and every endpoint on any component is blue. The map $F$ writes one in the first layer and copies each preceding layer forward. At the transition in width, it copies the last singleton into both bits of the next layer. The map $G$ writes zeros in the final layer and copies back, using the first bit of the next layer to write the last singleton. Only the last singleton has three reads. The five constant rows and $`2M-5`$ unary rows cost $`4M-5`$ truth bits and $`2M-5`$ names, or $`O(M\log M)`$ bits including wiring and arities.

Starting from zero, which $G$ fixes, each mutual edge adds one complete layer to a prefix of ones. At the last word $F$ proposes itself but $G$ removes the final layer. So $`L=t+h`$ and the consecutive distances are $t$ ones followed by $h$ twos. Comparing $`v_{t-1},v_t`$ gives three on the left and only two before the extra term on the right. This [test](controls.py) motivates counting the rows that must remain available to transport varying bits.

## Stabilizing the varying coordinates

Assume $`L\gt 3M`$. For each $`0\le j\le M`$ let $`A_j`$ be the coordinates taking both values in $`v_j,\ldots,v_{L-j}`$. These nested sets are nonempty since the words are distinct. Some $`j\lt M`$ has $`A_j=A_{j+1}=A`$. Write $`m=|A|`$. Call these coordinates active and fix every other coordinate to its common value on the outer interval. This defines a face $D$. The inner interval still witnesses both values of every active coordinate.

In each direction **every active output** needs at least one active input name. Indeed, both inner values occur as that map's outputs on the outer interval. Let $`b_F,b_G`$ count active rows reading two active names in the respective directions, and let $w$ count all active names read in inactive output rows. The total available active occurrences give

```math
2m+b_F+b_G+w\le 2m+e.
```

If $`w\le1`$, every inactive output is constant on $D$ at its prescribed value. It sees at most one free bit, both values of which are tested on the inner interval with its image in the outer interval. Thus **both maps preserve the entire face**. Following $G$ back and $F$ forward puts the entire path in $D$, so its fixed coordinates are zero.

In that case every active row of $G$ reading just one active input is a copy. It is nonconstant on $D$ and fixes zero there. Follow dependencies from these copy rows to their unique parents. A directed cycle of copies would stay zero on the path, since $`G(v_{t+1})=v_t`$ transports every zero around it from the start. So every chain ends at one of the $`b_G`$ remaining rows, called roots. Group each coordinate by its root. For root $a$ and depth $`d_i`$ in its group,

```math
v_t(i)=v_{t+d_i}(a)\qquad(0\le t\le L-d_i),\qquad 0\le d_i\le m-1. \qquad (1)
```

This uses only the predecessor rows. It is here that the source fixed by $G$ matters.

## One extra occurrence

Now $`w\le1`$ and a nonempty active set needs a root. Hence $`b_G=1`$ and $`b_F=0`$. Every active row of $F$ copies or complements one active bit. Follow that dependency from the unique root through a tail of length $u$ to a cycle of length $p$, with $`u+p\le m`$. Its value at times $t$ and $`t+2p`$ agrees whenever $`t\ge u`$ and both times are available. Two turns cancel any complement.

By (1), $`v_u=v_{u+2p}`$ because $`u+2p+m-1\le3M`$. This contradicts simplicity. In particular even a third read reused throughout a long shift cannot by itself evade the linear bound.

## When one direction is affine

For the rest assume $`e\le3`$ and $`L\gt6M^2+6M`$. This section also handles $`w\gt1`$. Orient the path in whichever direction has an affine map on **active outputs** after restricting inputs to $D$, if such a direction exists. Call this map $H$, its opposite $J$, the active map $f$ and the embedding of the active cube into $D$ by the fixed coordinates $`\iota`$. The inactive outputs of $H$ may still be nonlinear.

Lift an active input $x$ to the vector $`\phi(x)`$ consisting of one, all $m$ bits and all square-free quadratic monomials over $`\mathbb F_2`$. This has dimension $`d=1+m+\binom m2`$. The update $`\phi(x)\mapsto\phi(f(x))`$ is linear in these features by affine substitution and $`x_i^2=x_i`$. The two conditions

```math
H(\iota x)=\iota f(x),\qquad J(\iota f(x))=\iota x
```

are linear tests on the same vector. Every two-input truth table is quadratic, and the inputs of $J$ here are affine.

At least $`d+1`$ consecutive words lie in the outer interval. In the chosen orientation take the first lifted word in the linear span of its predecessors on this interval. The span $W$ of those predecessors is invariant under the lifted update, since every generator advances within $W$. Both tests vanish as residuals on the generators, hence throughout $W$. The finite nonempty set of words $`\iota x`$ with $`\phi(x)\in W`$ is closed under $H$, and $J$ inverts it there. Thus it consists of mutual cycles and intersects the source path, impossible.

## The remaining nonlinear rows

Both directions now have a nonaffine active row. Thus $`b_F,b_G\ge1`$, $`w\le1`$ and $`b_F+b_G\le3`$. We can use (1) on the whole path. We will orient the path as $`u_0,\ldots,u_L`$ so its advancing map has just one binary active row, a nonaffine row $a$. Every other active row is a copy or complement. A **unary cycle** here means a cycle of these coordinate dependencies, distinct from a mutual cycle of words.

* If $`b_G=1`$, advance by $G$ from the sink. There are no unary cycles of $G$. Set $P=1$.
* Otherwise $`b_G=2`$ and $`b_F=1`$. Advance by $F$ from the source. Any group in (1) containing a unary cycle coordinate $i$ of $F$ has a common period $`P_i\le 2M`$ on $`[M,L-M]`$. Here a period means equality when both times belong to that interval. Indeed $i$ has twice its cycle length as a period, and (1) expresses every other member $k$ as the same signal shifted by $`d_k-d_i`$ there. If both groups contain such a coordinate, the product of the two periods, at most $`4M^2`$, repeats the whole word in this interval, impossible. Otherwise all unary cycle coordinates belong to one group or there are none. Use that group's period $P$ or take $P=1$ in the empty case.

Consequently $`1\le P\le2M`$ suffices for all unary cycles in the advancing map on $`[M,L-M]`$. Following any unary dependency for at most $`M-1`$ steps reaches a cycle or row $a$. Thus every bit on $`[2M,L-M]`$ is either a signal of period $P$, or a copy or complement of $`y_{t-d}`$ for $`y_t=u_t(a)`$ and $`0\le d\le M-1`$. The same description applies to each input driving $`y_{t+1}`$. There are three cases.

### No feedback

Both inputs to $a$ have period $P$. Then $y$ has period $P$ on $`[2M+1,L-M]`$, and all bits repeat at $`3M,3M+P`$.

### One feedback input

For some $`1\le p\le M`$, and with any complement absorbed into the truth table, the update is

```math
y_{t+p}=f_t(y_t),\qquad 2M\le t,\quad t+p\le L-M,
```

where the unary functions $`f_t`$ repeat with period $P$. Put $`B=pP`$. Starting at any $s$ with $`2M\le s`$ and $`s+3B\le L-M`$, compose $P$ updates spaced $p$ apart. The resulting Boolean unary function is identical on all three successive blocks of length $B$. Its third iterate equals its first. Hence $`y_{s+B}=y_{s+3B}`$. Taking $`s=3M-d`$ for each delay $d$ repeats the entire word at $`3M+B,3M+3B`$. All times fit since $`3B\le6M^2`$.

### Two feedback inputs

There are delays $`1\le p,q\le M`$ and a nonaffine two-bit truth table $T$ such that

```math
y_t=T(y_{t-p},y_{t-q})\qquad (M\le t\le L).
```

In this case the dependency paths to row $a$ never encounter a unary cycle, so the recurrence already holds from time $M$. A nonaffine Boolean table of two inputs is an AND or OR of two literals, as is seen from its odd number of ones.

If one literal is positive, say at delay $p$, then either $`y_t\le y_{t-p}`$ for every update or the reverse inequality holds throughout. Each residue modulo $p$ changes at most once from time $M$ onward. Among the first $`M+1`$ disjoint blocks of $M$ consecutive update times starting at $M$, one contains no change at all. The recurrence propagates agreement with the shift $p$ from that block to the end by induction. Therefore $y$ has period $p$ on $`[M^2+2M,L]`$.

With both literals negative, complementing the whole sequence if necessary gives NOR. A one at $`t\ge M`$ forces zeros at $`t+p,t+q`$, hence a one at $`t+p+q`$ whenever available. For a zero at $`t\ge2M`$, some predecessor at $`t-p`$ or $`t-q`$ is one. Its repeat after $`p+q`$ forces a zero at $`t+p+q`$. This gives period $`p+q`$ on $`[2M,L]`$.

In either case take the resulting period $`R\le2M`$. All bits repeat between $`M^2+3M`$ and $`M^2+3M+RP`$. The latter time is at most $`5M^2+3M\le L-M`$. This last contradiction proves the quadratic bound.

The feature and timing arguments charge neither a query model nor a restriction on access to the printed tables. The [seventeen-use family](tape.md) separates the bounded-excess and zero-excess regimes for lengths. The least constant permitting superpolynomial paths is left between four and seventeen inclusive.
