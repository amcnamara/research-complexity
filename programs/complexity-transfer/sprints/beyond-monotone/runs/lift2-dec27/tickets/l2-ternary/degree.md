# A short Bob test blocks the direct free-edge degree argument

**Gadget · independent of the circuit obstruction.** Here is a quantified limit for the [bundle method](https://github.com/amcnamara/research-complexity/blob/75ba91ea830b3f5c949cc4d1e80ead170776a9dd/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-products/bundle.md) applied to a **single cell per edge** on any simple subcubic graph. The method seeks a common Alice restriction for the whole rectangle DAG. It realizes every logical word by compatible representatives and expresses a covering inference by low-degree polynomials supported on the child images. The following obstruction applies when, after fixing Alice, the common bits on her wildcard edges are the independent logical variables. It also gives tests of other parameterizations. It does **not** give an upper bound on general DAGs.

Use the search rules of [the transport note](transport.md). A physical assignment always comes from the full product. For the degree argument we examine only pairs with all cells passing. The rule allowing an edge failure anywhere remains in force.

## An admissible prefix, chosen before seeing any restriction

Ask Bob whether any vertex has **every incident letter binary** on his side and those bits have the wrong parity. If so, take his first such vertex in a fixed order and record his incident letters. Call this part $`B_{v,b}`$. Otherwise take part $`B_0`$. This partitions all Bob words into at most $`4n+1`$ parts on an $n$-vertex host of maximum degree three. It is independent of Alice and of any future choice of coordinates.

This is a legitimate prefix for **any** full solver. Use a binary tree on its nonempty parts with Bob-only splits. On a hit, read Alice's letters on that star. Return a failed incident edge if one occurs, else the vertex. At $`B_0`$ enter the old root unchanged, using permitted enlargement. For an explicit binary cover, put the old root in place of that leaf, or leave it as the only root when there is no other part. If the part itself is needed, insert a node covered twice by the old root. At most $`4n`$ internal splits for the parts, $`4n`$ trees of fewer than $`2^7`$ nodes each and one extra node suffice. All physical costs are additive. Other failures, even if not inspected, do not invalidate a correct local answer.

## Exact obstruction

Fix **any** Alice word $x$. Form $`A=A(x)`$, the spanning subgraph of her wildcard edges. XOR the contributions of her fixed binary edges into the charges, giving $c'$ of odd total. Every Boolean assignment $z$ to the edges of $A$ has at least one all-passing Bob representative. On those edges Bob must give the indicated bits. Elsewhere Bob may give the fixed bit or wildcard. The remaining relation on $z$ is precisely vertex search on $`(A,c')`$.

Use the [rational degree convention](https://github.com/amcnamara/research-complexity/blob/75ba91ea830b3f5c949cc4d1e80ead170776a9dd/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-synth/degree.md). Let $p$ be the least degree cap for deriving one from literal-product indicators of Boolean subcubes admitting a common valid answer. Inferences are linear combinations and multiplication by one variable. There is no Boolean reduction rule.

Suppose multilinear polynomials of degree at most $d$ sum to one, one per part of the Bob test, supported on logical words having **some** compatible representative in that part. Signed weights summing to one on each fiber, as used in low-degree recovery, would suffice. Even arbitrary summands with just the indicated support property are covered. Then

```math
p\le \max(8,d).
\qquad (6)
```

Thus for **every** Alice choice giving degree above eight the partition defeats recovery at **every** cap strictly below the degree. This includes arbitrarily biased selectors and deletion of representatives. The conclusion requires a full logical cube at the root.

### Proof

Fix an odd-charge connected component $C$ of $A$, and let $a$ count its degree-three vertices. Each of these has three wildcard edges at Alice and **no further physical incidence**. Bob sees all three bits on every compatible representative. Therefore the part $`B_0`$ is supported on assignments satisfying all $a$ prescribed parity equations. The incidence rows have binary rank at least $`a-1`$, since a zero sum of rows is a cut without crossing edges, hence the empty set or the entire component. If the equations are inconsistent, the part is empty on the compatible domain.

A nonzero multilinear polynomial of degree at most $d$ on $m$ bits is nonzero on at least $`2^{m-d}`$ inputs. Fix any maximal-degree monomial. Every restriction outside its variables leaves its coefficient intact and thus at least one nonzero evaluation. The affine support above has at most $`2^{m-a+1}`$ points. Consequently if the no-hit summand is nonzero then $`d\ge a-1`$.

Each hit summand is supported on a **single wrong-pattern cube** or is zero. The binary Bob tuple must agree with all fixed incident Alice bits and specify all incident wildcard variables. A nonzero multilinear polynomial supported on a cube factors into its indicator times its restriction in the remaining variables, by uniqueness on the Boolean cube. Degrees add since these variables are disjoint. Hence each hit summand is derivable at its own degree from an axiom by multiplying monomials and combining. If the no-hit summand vanishes we derive one at degree $d$.

It remains to compare $`a-1`$ with $p$. On an isolated odd vertex $`p=0`$. Otherwise let $l$ count leaves of $C$. The number $f$ of edges outside a spanning tree is

```math
f=|E(C)|-|V(C)|+1=(a-l)/2+1,\qquad
p\le f+3\le \lfloor a/2\rfloor+4 .
\qquad (7)
```

For the middle inequality, branch on the $f$ off-tree bits. At a fixed branch write $I$ for its indicator. Root the tree and propagate inward. At a nonroot derive $I$ times the literal specifying the **wrong** bit on its parent edge, given the forced child bits and fixed off-tree bits. Expand over assignments to child edges. Any wrong child supplies its already derived indicator, multiplied by literals on the other tree edges of the star. When all children agree the vertex itself supplies the axiom, multiplied just by missing off-tree literals. Sum these disjoint terms. At the root the forced child bits violate the equation by odd total, giving $I$ by the same calculation without a parent. Multiplication by $`1-z_i`$ uses subtraction after multiplication by $`z_i`$. No variable is multiplied twice in these identities. Sum over the branches for one. This proves (7) without a size assertion.

For $`a\ge9`$ the last bound in (7) is at most $`a-1`$. For $`a\le8`$ it is at most eight. This proves (6). In particular a linear-degree premise forces a linear number of **Bob-visible** checks on each odd component. The earlier [many-cell argument](https://github.com/amcnamara/research-complexity/blob/75ba91ea830b3f5c949cc4d1e80ead170776a9dd/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-products/bundle.md#2-one-low-degree-inference-from-an-overlapping-cover) has other physical letters on the same stars. Bob need not see every star where Alice erases one cell per logical edge.

## What happens to the narrow-cube step

One cannot insist that the no-hit child at the test be handled by the same small subcubes as in a literal repetition of the projection argument. At the fixed Alice word, **any** Boolean subcube in the no-hit image must fix every variable incident to a counted vertex. Flipping even one free incident bit violates the equation there. Thus every nonempty such cube fixes at least $`\lceil 3a/2\rceil`$ bits. A projected list of narrower cubes representing only compatible columns of this part must have empty image. If instead a projection deletes the no-hit branch entirely or covers its inputs by the hit branches, the support argument for the hit summands still applies. This reasoning concerns the **exact part or its subsets**, not an arbitrary enlarged child. An inference that first discards the test by enlargement need not supply any of these weights.

## Other encodings and the cost of hiding stars

Let $z$ instead index a Boolean cube of $m$ logical bits, with a nonempty set of compatible representatives for each $z$ at a fixed Alice input. The test is still made on physical Bob letters. Suppose every hit part forces a logical answer determined by at most $w$ logical coordinates, in the sense that its image is included in a union of valid-answer cylinders on the same $w$ coordinates for that part. Different cylinders may use different answers. If the logical degree $p$ exceeds $`d+w`$, then **any** recovery of degree $d$ for this partition requires

```math
|\{z:\text{some representative is in }B_0\}|\ \ge\ 2^{m-d}.
\qquad (8)
```

Indeed split a hit summand by restricting to the $w$ coordinates and multiplying each restriction by its assignment indicator. This costs degree at most $`d+w`$ without a quotient rule. Each nonzero term is derivable as above. The no-hit summand must therefore be nonzero. Apply the support count. In particular if avoiding the test forces affine equations of rank $r$ on $z$, one needs $`r\le d`$ and consistency.

For example, put an independent bit with optional fixed flips down each edge path of a subdivision of a simple cubic logical graph on $t$ vertices with odd charge. Interior checks are satisfied, and the original stars carry the logical equations. Extra edges can have fixed contributions. At fixed Alice every wire with a varying bit must be wildcard, so each trivalent representative in a subcubic physical host is fully binary for Bob. At least one such star always fails. The no-hit image is empty. More generally if $h$ of these original equations may be hidden from this argument, the other $`t-h`$ still have rank at least $`t-h-1`$ on a connected source. Under the hit hypothesis of (8), at least $`t-d-1`$ equations must then be hidden. This is a limit on a **direct degree recovery strategy** even if one adapts the chosen subdivision to the solver. It does not restrict (1)–(2), which use a hard ternary game as a black box and never freeze all its Alice letters to recover polynomials.

The earlier [rigidity calculation](https://github.com/amcnamara/research-complexity/blob/75ba91ea830b3f5c949cc4d1e80ead170776a9dd/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-products/rigidity.md) and [one-erasure version](https://github.com/amcnamara/research-complexity/blob/75ba91ea830b3f5c949cc4d1e80ead170776a9dd/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-products/one-row.md) concern maps out of a high-degree source with fixed output lists. Here there need be no map from that source. Conversely (6) does not rule out low-degree inferences designed only for special covers, a different logical parameterization evading (8), or methods that use both sides without freezing Alice. In particular it is possible to append this prefix to a difficult DAG while retaining a difficult enlarged child. The test alone proves no subexponential unrestricted upper bound.
