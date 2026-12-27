# Can one route by the parity of a large cut?

This is the falsification test frozen for `lift2-dec27/l2-check` before proof disclosure. I worked out the test after the freeze. For a set $S$ of vertices let $`P_S`$ be the parity of its defects. It equals the public charge sum on $S$ plus the parity of the $k$ crossing edge values. All sums are modulo two.

## The shortcut works for XOR

For a gadget that adds a local Alice bit and a local Bob bit, write $`P_S=A_S+B_S`$ by giving the charge to Alice. Each summand is additive on disjoint vertex sets, since internal edges cancel. Recursively bisect the vertex set. Keep one rectangle per orientation $a$ at each set $S$, given by $`A_S=a`$ and $`B_S=1+a`$. The root needs only the full rectangle, since $`A_V=1`$ and $`B_V=0`$.

At an internal set with halves $L,R$, split this rectangle by $`A_L=b`$. Cover each resulting rectangle by the two stored children for $(L,b)$ and $`(R,a+b)`$. Indeed Alice's two values are fixed and exactly one half has odd parity. The stored children may forget all other history. A singleton names its vertex. For $`v\ge2`$ there are at most $`4v-3`$ stored rectangles and $`2(2v-3)`$ intermediate ones, at most $`8v-9`$ nodes in total.

## The two actual gadgets make that test expensive

Freeze all noncrossing inputs and discard the known charge offset. Suppose a nonempty rectangle fixes the remaining parity. Pick a row $`x_0`$ in it. Let $D$ be the span of the row differences from $`x_0`$, of dimension $r$. There are at most $`2^r`$ rows.

* **Index.** For $`k\ge1`$, write a column as two strings of $k$ bits $u$ and $`u+d`$. Its parity function is $`\sum_i u_i+x\cdot d`$. Thus $`d\in D^\perp`$, and each such $d$ fixes the parity of $u$. The rectangle contains at most $`2^r 2^{k-r}2^{k-1}=2^{2k-1}`$ pairs. Each color contains $`2^{3k-1}`$ pairs. Exactly $`2^k`$ rectangles per color suffice and are necessary, by covering one row at a time.
* **Inner product.** Concatenate the $k$ two-bit blocks. Each column lies in $`D^\perp\subseteq\mathbb F_2^{2k}`$. For parity zero the maximum area is $`2^{2k}`$, attained by the zero row. For parity one we must also have $`x_0\cdot y=1`$, which, when feasible, halves the allowed columns. The maximum area is $`2^{2k-1}`$, attained by a single nonzero row. There are $`(2^{2k}-1)2^{2k-1}`$ odd pairs, so their exact cover number is $`2^{2k}-1`$.

The bounds allow overlaps. A balanced first split in an expander has linearly many crossing edges. For either gadget, gathering the inputs into rectangles that certify the split parity would cost exponentially many nodes.

## Why the test cannot prove the requested lower bound

For **either** gadget on **any** graph of maximum degree $`D_0`$ and odd total charge there is a valid DAG in which **every** rectangle allows both parities of **every** cut of size above $`2D_0`$. Its size may be exponential. This rules out demanding even a single such certificate in an arbitrary DAG.

Choose a reference row $a$ on which each edge can vary independently with Bob's input. Use address zero everywhere for Index and the first unit vector everywhere for inner product. Let $`B_p(x)`$ be all columns giving a defect at vertex $p$ on row $x$.

1. Use binary unions of row sets to cover the full product by $`\{x,a\}\times Y`$ for all Alice rows $x$, where $Y$ denotes all columns.
2. For each $x$, cover the columns by the nonempty intersections $`B_p(x)\cap B_q(a)`$, taking all pairs of vertices $p,q$. Odd total charge guarantees a defect on each row, so the intersections cover. Use a binary tree of column unions, retaining both rows.
3. For each intersection take two sinks. The first admits all rows agreeing with $x$ at the star of $p$, and all columns in $`B_p(x)`$. It names $p$. The second uses $a,q$ in the same manner. They cover the intersection rectangle. Sinks with the same local data can be reused.

At an intersection rectangle, row $a$ leaves a crossing edge outside both stars free to vary with Bob. Each ancestor in the union trees contains at least one such rectangle. At a sink, inputs off the one star are entirely free. Thus the property holds even at the enlarged and shared sinks. The relevant lower bound must control arbitrary covers directly.

## Finite check

Run `python3 -B parity.py` in this directory. For one and two crossing edges, [the script](parity.py) enumerates all nonempty row subsets and intersects their permissible columns for each color. Ordered by parity zero then one, maximum areas are $(2,2)$ and $(8,8)$ for Index, $(4,2)$ and $(16,8)$ for inner product. It also checks the unit-vector restriction.

On a six-vertex path with charges $`(0,1,1,0,1,0)`$ the alternating cut is the only cut up to complementation with more than four edges. The script checks every binary cover, root, shared sink label and both cut values at every node by exact sets. Index uses 2,329 nodes including 26 sinks on 32,768 pairs. Inner product uses 66,634 nodes including 75 sinks on 1,048,576 pairs. These are example sizes. No optimality or priority claim is made.
