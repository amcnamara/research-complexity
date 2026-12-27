# Implication reversals select exactly the charged component up to a constant

Let $H$ be the raw cubic graph of [WIDTH's matched family](https://github.com/amcnamara/research-complexity/blob/b17b22d8af279e640c0116c137e3d3ed8b77ec4f/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-width/width.md#preserving-the-exact-width-with-four-occurrences), with singleton charge at $o$. Keep every clause of $R(N)$, including all copies, enforcers, grouped triples and padding. For each variable $x$ the value is the product of private bits $`x_A,x_B`$. Fix **any** list of reversals of implication ports only. Write $D$ for the set of raw edges with at least one named link and $C$ for the component of $o$ in $H-D$, including $o$ even if isolated. Put $`n=|V(C)|`$.

Let $S$ be optimal clause search on the promised rectangle. Write $P(C)$ for the optimal size for finding a defective **vertex** of $C$ with the same singleton charge and full independent products on its remaining edges. In both problems count all physical nodes of a binary rectangle DAG, including sinks. Children cover the parent and may overlap or enlarge. A sink must have one legal answer throughout. Neither randomness nor an extra transcript is allowed. Then unconditionally

```math
P(C)\le S\le 1024 P(C).
```

The constant is a convenient budget. There is no optimization claim for it. Repeated ports, both orientations of a link, many links of one edge and reversals outside $C$ have no further effect on this comparison.

## What a miss guarantees

Use the [port and clause notation](https://github.com/amcnamara/research-complexity/blob/f4a807302bbf9d9db9d8b1365f8577299579111a/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-reversals/threshold.md#promise-and-labels). A link $`u\to v`$ has clause $`I=\neg u\lor v\lor\neg t`$. Both parties must miss their private tests. The party not assigned the zero at $v$ tests just $u=t=1$. Thus on the promise, $u=1$ forces that party's private $t$ bit to zero. It does **not** by itself follow that $u=0$. A bad enforcer is possible. All the misses together are separate constraints on the two sides.

For the lower bound duplicate each private input bit on a surviving edge of $C$ onto all four copies. Set both sides of every other copy to zero and all remaining bits to one. This witnesses feasibility for every list. It keeps all new clauses true and all uncharged vertices outside $C$ correct. Any failed clause identifies a defective vertex of $C$. Separate preimages preserve the full root, all covers, arbitrary reuse and every common sink label. Empty preimages can be removed, bypassing a parent with a single useful child.

## Lifting a search back to the full promise

Pick one representative copy of each surviving edge in $C$. From an arbitrary promised input read just these representatives as separate local inputs to the optimum graph for $C$. Take its preimages within the promise. A vertex sink guarantees wrong parity there on the three-bit word consisting of the representatives and zeros for the deleted edges. We must still produce a legal **occurrence**. The graph below never assumes a passing helper. Every rectangle is intersected with the original promise.

A product query uses two internal nodes and has three exits. Test Alice's bit, then Bob's if needed. At one both bits equal one. At either zero exit we know a side whose bit is zero. Keep this orientation whenever zero is required. A child may forget constraints if it contains the whole incoming case.

### Two local failures

* For an oriented descent $u=1$, $`v_\sigma=0`$ in the directed copy cycle, test $t$. At one use $I$ as a sink. At zero report an enforcer failure. With $t=0$, use the [43-node construction](https://github.com/amcnamara/research-complexity/blob/f4a807302bbf9d9db9d8b1365f8577299579111a/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-reversals/sizes.md#the-mixed-row). It tests $b$, then $c$ when $b=0$. If $b=c=0$ it tests $d$ to return $R$ or $S$. In the other branches it tests $a$ for $P$ or $Q$ at zero and shares one $d$ test for $T$ or $U$ at one. Only the condition $t=0$ is needed.
* For each link use **two** such 43-node graphs, one on the whole promise with $`t_A=0`$ and one with $`t_B=0`$. A product zero in general is a union of rectangles. Within an orientation the exit is shared over both possible zero sides of $v$. Including both oriented descents, this costs $2(2+1)+2\cdot43=92$ nodes per link.
* At the source $u$ of a named link, the entire rectangle $u=1$ within the promise permits the single forced orientation of $t=0$ identified above. Here 43 nodes suffice without reading $v$ or testing $t$.

### State count per incident raw edge

For a surviving edge, include the states $x=1$, $`y_\sigma=0`$ for each distinct ordered pair of copies and each side. Route along the directed cycle from $x$ to $y$. At distance one use the corresponding descent. At distance two or three query the successor of $x$. Its zero exit is a descent at $x$ and its one exit shortens the distance. This gives a DAG ordered by distance. Count the four descent gadgets and the eight states per longer distance with two internal nodes each, for $4\cdot92+16\cdot2=400$ nodes.

For a deleted edge, fix one named source $u$. Whenever a copy $x$ is one, follow successors toward $u$. Test each next product and on zero take an oriented descent, otherwise move forward. Reaching $u=1$ gives the named exit above. Only the three links outside the outgoing link of $u$ need descent gadgets. The total is $3\cdot92+3\cdot2+43=325$ nodes. The case of a single named link is the full worst budget even if there are more. For each raw edge use its graphs once across all vertex sinks.

### Paying for the reported star

At a vertex sink query the at most three representative products, using at most $2(1+3+9)=26$ internal nodes. With all three positions present there are at most 14 nonempty outcomes. A wrong word with $j$ zeros has at most $`2^j`$ outcomes. Summing gives $8+3\cdot2=14$ at the charged star and $3\cdot4+1=13$ elsewhere. With fewer queries even the full ternary bound is at most nine.

For the now known wrong word, check the three copies actually used in its clause. Stop at the first mismatch. If the required bit was one, the representative is one and the tested copy has an oriented zero. If zero on a surviving edge, the representative has an oriented zero and the tested copy is one. On a deleted edge a mismatch means that the tested copy is one. These are exactly the states already paid for. If all match, return this copied original. There are at most $2(1+2+4)=14$ internal test nodes and at most eight successful leaves per word outcome. The total additional cost per original sink is at most $26+14\cdot22=334$. There is no need to check a grouped or padding clause. Every exit described supplies an actual violation even if these other clauses have also failed.

Each vertex of $C$ can be the sole defect, by putting ones along a path from $o$ to that vertex and zeros elsewhere. Thus $s=P(C)$ has at least $n$ sinks and $s\ge2n-1$ by edge counting. At most $`3n-|E(C)|\le2n+1`$ distinct raw edges touch the component, subtracting at least the second count for every retained internal edge. For $n\ge2$ this gives

```math
S\le335s+400(2n+1)\le(335+400\cdot5/3)s\lt1024s.
```

For $n=1$, $s=1$. With no representatives the wrong word is fixed at $000$. Three deleted-edge graphs and one occurrence check cost $3\cdot325+22=997$ nodes. All arguments concern the complete promised product and every legal sink. No restriction on the number of touched edges is needed.
