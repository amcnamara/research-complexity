# Directed comparisons work locally but ordered transport needs exponential width

**Candidate obstruction for the positive product $`w=ab`$.** The earlier [complementary-table construction](https://github.com/amcnamara/research-complexity/blob/e31188d28ab4d4057ea30893667b7fe9f825dc01/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-bare/words.md) uses the disagreement of two private bits. Represent it by the two directed signals

```math
D(p,q)=p(1-q),\qquad D(q,p)=q(1-p).
```

Each is a positive product after separate private input maps. Both orientations can be used at the comparison gates. There is a geometric obstruction to combining the gates in the same order as before. It persists under arbitrary internal maps, duplication and extra depth subject to the precise transmission conditions below.

## A valid gate

For any common monotone Boolean operation, if the first output exceeds the second then some argument on the first side exceeds its mate on the second. This implements splits for AND and OR. Complementation of a literal reverses the required orientation. For the word comparison let Alice and Bob have bits $`p,q`$ and strings $`X,Y`$. For a fixed comparison word $t$, put $`e=1[X=t]`$, $`f=1[Y=t]`$. A rule with input $`D(pe,qf)`$ and outputs $`D(e,f)`$ and zero fails precisely on

```math
p=1,\quad q=0,\quad X=Y=t.
```

A one on the incoming lane requires $`p=e=1`$ and $`qf=0`$. A failure requires $`f=1`$ as well. This proves both directions and allows arbitrary simultaneous changes on the two sides. Interchange sides for the other lane. Splitting $p$ by the OR over $t$ of the guarded bits and splitting the equality tests by AND over their literal matches therefore work with directed products. The unsolved task for such a scheme is routing all those copies to the appropriate further tests.

## Why adjacent exchange fails

Use any number of physical rows of the original triangle. A physical one that must propagate goes to one of its two children, so the horizontal coordinate changes by zero or one. If a path starts strictly to the left of a second path and ends on or to its right, they meet. At a meeting of paths on private pairs $`(x,y)`$ and $`(y,z)`$, the **same physical site must be one on $`(y,y)`$**. Its Alice factor is one there by the second path, and its Bob factor by the first. If the diagonal assignment has only zeros at the exit and no permitted interior failure, this is impossible by downward propagation.

For example, let $y$ be any two-bit word. Obtain $x$ by flipping its second bit and $z$ by flipping its first bit. One input pair $`(x,y)`$ requires only the second disagreement, the next $`(y,z)`$ only the first. Both bits change on $`(x,z)`$. Any exact swap of two disjoint ordered bundles with the indicated activated entrances, reversed exits and no other output ones requires a meeting, and the diagonal has neither disagreement. Varying $y$ tests both signs on each lane. The obstruction holds even if the swap can depend on all private inputs through arbitrary product functions and there is no designated exchange center.

The same difficulty already occurs for an ordered comparison of a parent with two children. Arrange the two directed parent entrances in fixed order. Choose a middle parent bit so that changing it in the first pair activates the left entrance and changing it in the second activates the right entrance. Use $`x,y,z`$ above for the child words, with the second child on the right. Neither pair can report the parent rule since some child differs. On the middle diagonal there is no parent difference that could license a failure. Exact child exits and the fixed order force the forbidden meeting. Thus the individually valid gates do not give such an ordered combined gate.

## Many histories, including arbitrary numbers of copies

Take the XOR source with $h$ downward steps, using all private binary inputs. A history $P$ is a choice of left or right at every step. Write $`m_P`$ for its site mask including the apex and the bottom. The pair $`(x,x\oplus m_P)`$ has exactly that path of false sites. The only possible answer is its last site. Diagonal inputs have only the apex condition as answer.

Here is an explicit class of reductions ruled out. Use separate product-valued maps into the physical triangle. Require the following of an interval of physical rows ending at a common row $T$.

1. For every history and every $x$, there is a path of ones on $`(x,x\oplus m_P)`$ transmitting the history through those rows. Choose one such path per pair and history.
2. Diagonal inputs have no ones in the interval. It suffices that the final row have none on the diagonal and that no rule thereabove in this interval can report a failure on the diagonal. For example this follows if logical apex failures are confined to initialization and all remaining physical answers must certify non-apex labels.
3. Order the histories by a fixed order of the two branches at each prefix. For consecutive histories $`P,Q`$ in that order, their paths on $`(x,y)`$ and $`(y,z)`$ with $`y=x\oplus m_P`$, $`z=y\oplus m_Q`$ are strictly ordered left to right at some row of the interval. The row can depend on the pair. In particular this holds if the two branches at the first divergence are sent to ordered disjoint intervals. There is **no** requirement on the order of copies after reconvergence.

Then row $T$ must have width at least $`2^h`$. List the histories in order as $`P_1,\ldots,P_{2^h}`$. Start with any private word $`x_0`$ and set

```math
x_i=x_{i-1}\oplus m_{P_i}.
```

Choose the transmitting path for each consecutive pair of words. Two consecutive paths cannot meet because their shared middle word gives an all-zero diagonal in this interval. Once strictly ordered they remain strictly ordered to the last row. Consequently their final coordinates form a strictly increasing sequence of length $`2^h`$. This proof needs no independence among the paths and imposes no limit on the number of earlier rows. Even if the order test in condition 3 holds only on a subsequence with the same consecutive-pair property, the width must be at least the length of that chain.

For positions grouped in single intervals by logical site at every logical row, in ordinary left-to-right order, there is a contradiction already at $`h=3`$. The paths with steps $`011`$ and $`100`$ start in the indicated order after one step and end at positions two and one. They cannot be transmitted in that order through the same interval. This strengthens a test of one local exchange because internal routing can now be entirely different for each private word.

## What this excludes

These results rule out a direct ordered transport of the previous XOR witness, even with many lanes per bit. They do not apply to an arbitrary legal term identity on the positive product itself. Nor must an arbitrary reduction route inputs by the designated logical histories, preserve the split order, or finish all possible diagonal outputs before the routing starts. An unrestricted lower bound would need to handle those freedoms or use a different witness.

[Ordered.lean](Ordered.lean) checks the directed gates, the mixed-input assertion and the width argument assuming the chosen paths, first comparisons and diagonal zeros. Its last theorem takes $`m+1`$ paths with the final coordinates less than $W$ and concludes $`m+1\le W`$. The construction of the logical history list and its application to reductions are by hand. [The finite replay](ordered.py) tests 149,792 guarded cases, all sign choices of the two-bit example, 87,380 path pairs up to eight steps and the concatenations through height twelve. This is my own follow-up to the XOR argument. Independent review and priority remain open.
