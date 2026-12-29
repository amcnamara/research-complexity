# A linear tail with no pairs on either side

The [paired transversal](transversal.md) has two potential weaknesses. The equal-sum compression is visible in its short words, and proper prefixes may reveal the parity locally. The following test removes both weaknesses. The [one-bit cut observer](cuts.md) still handles the whole test with **zero changes**, on either sign, for all choices made after that observer.

Use $`n=\Theta(P)`$ with a sufficiently small constant. Make $n$ carrier blocks and three families $I,J,H$ of $n$ control blocks each, all of length six. In each block use fresh $z,w$ and the six entries

```math
 (z,w,z+w,\ z+b,w+b,z+w+b).
```

At control $j$ set $`b=y_j`$. All carriers have $`b=u`$, where

```math
 \sum_{I\cup J}y_j=0,\qquad u=\sum_{J\cup H}y_j .
```

These equations specify the homogeneous direction space $K$ of length $`24n`$. Use two translates. In the positive case keep these equations. In the negative case replace the first zero by one. Closed entries require zero. Open entries allow both values. The negative projection is nonempty, even though **every** tested prefix is negative.

### A single irreducible factor for the pair test

Each block at $`b=0`$ has three nonzero local words of weight four. At $`b=1`$ every word has weight three. No weight-one or weight-two word is possible. Within a block no two coordinate functionals coincide, since $z,w,b$ range freely there. Distinct blocks have distinct coordinate functionals by the private $z,w$. No coordinate is constant. Thus none of the [four rules](pairs.md#what-the-circuit-reduces) applies initially.

Take $z,w$ at every block as information positions and also $`z+y_j`$ at every control except one in $I$ whose $y$ is determined by the others. This gives $`11n-1`$ independent positions. In the systematic graph the $`z+w`$ coordinate connects the two private positions, and the $`w+y_j`$ coordinate connects them to the third information position when present. All other entries attach to these positions. The omitted control's $`z+y_j`$ connects its block to every other block in $`I\cup J`$, while a carrier's $`z+u`$ connects it to every block in $`J\cup H`$. Hence the whole graph is connected. A Cartesian decomposition would split the information positions and their systematic formulas with no crossing edge. This rules it out. There are linearly many disjoint short dependencies in this single factor.

### Adversarial transversals and two fixed signs

At each carrier independently choose $`(\alpha,\beta)\in\mathbb F_2^2`$. Keep the three positions

```math
 z+\alpha u,\qquad w+\beta u,\qquad z+w+(\alpha+\beta)u
```

closed and open the other three. Reach this transversal in any order. Now in any order open **one more** of the kept three at each of any subset of the carriers. No control opens. Thus there are $`4^n`$ transversal choices and a subsequent tail of $n$ single steps. All masks are independent. A supported direction must vanish on all the controls, hence has $`u=0`$. The two remaining closed positions per carrier determine $z,w$ as zero. Thus the [moving necessity test](../l3-dependent-switches/laws.md#dependence-and-the-two-endpoints) succeeds at every nonempty prefix individually. On the actual paths the zero solution works for the first translate, and the control equation is impossible for the second. At every tail rank $`3n\le r\le4n`$ the chance that a uniform $r$-set has these properties of placement is at most $`(6n/(24n))^r`$ by avoiding the controls alone. Every next choice must avoid many positions to stay in the displayed test. None of the argument conditions the circuit on this rare event.

### Support propagation through linear arity fails on the whole tail

Consider **all** projections of the affine space onto subsets of at most $`n-1`$ positions. A propagation step removes a value at one position if, in some such projection containing it, no tuple with that value respects the current lists in the projection. Even with unlimited rounds, at every tail word both values survive at every one of the original $`3n`$ opened positions.

To see this, shrink each fourth opening back to zero. These smaller lists already support every value they contain in every test. For the negative translate change $y$ in one entirely untested $I$ block to one. For either translate, to choose $u$ freely use an entirely untested $H$ block. Set all other control variables to zero, and at each carrier take $`z=\alpha u,w=\beta u`$. Every kept position is zero and every opposite one equals $u$. This supplies both possibilities and also supports all closed values on the tested positions. A supported subfamily survives starting from any larger lists. Thus allowing a local pass to fix the fourth openings does not resolve the original ambiguity. This argument uses individual projection tests with single-position lists. It does not cover retaining joint relations from one test to the next.

### Exponential lists after propagation, also on negatives

Use a [terminal](../l3-dependent-switches/windows.md#what-is-supplied-at-one-terminal) relaxing a union of $g$ out of $B$ bins in an arbitrary partition, imposing the exterior lists even after propagation. Take $`g\to\infty`$, $`g\le B=O(g\ell)`$. Choose at most $`\lfloor g/2\rfloor`$ bins covering all six positions of a single control in $I$. This is possible eventually. Within the remaining allowance choose bins covering both of the first two kept positions at many carriers. Indeed a uniform $`\lfloor g/2\rfloor`$-subset of **all** bins covers both positions with probability at least $`\Omega((g/B)^2)`$, also if they share a bin. Take the union of these two choices and pad to $g$ bins. Some such terminal covers both positions at $`k=\Omega(n(g/B)^2)`$ carriers.

At that terminal obtain a point by using the free $I$ control for the parity defect if needed and zero elsewhere. For each counted carrier, change $z,w$ together by one. This leaves its third kept entry unchanged and changes the first two only inside the terminal, with the opposite entries allowed either way even after propagation. The $k$ differences are independent on the terminal. Thus the projected list has at least $`2^k`$ points for either sign, simultaneously for every tail rank in the sense that **every** partition has an overflowing terminal there. For $`B=O(g)`$ this is exponential in $P$, and for $`B=O(g\ell)`$ it exceeds every polynomial. The conclusion is about the list premise, not a lower bound for general terminal computations.

### Common escape and physical placement

Use six-position nodes with one edge bit $b$, repeated-equality nodes for $u$, and parity nodes. The two parity checks share just the one partial sum over $J$. More explicitly first sum each control family by a separate tree, require the $I$ and $J$ sums equal and pass their common value to the sum with the $H$ bit. Fan this result out to the carriers. All matching uses one bit per edge and the node dimensions are at most three. The [cut argument](cuts.md#why-greedy-reductions-suffice-on-the-whole-tree-class) therefore eliminates the whole space, with no signs or incidence order supplied.

For the actual [disagreement installation](transversal.md#realizing-the-family-inside-the-disagreement), use $`24n`$ marked independent receivers in traversal order, controls by family first. Generate $z,w$ and the control bit at a block and pass these for six locations. Keep the two running sums by equality and local addition. One way to enforce the homogeneous first parity without restricting any base equation is to generate its last control by that running sum. Pass $u$ through the carrier locations. Insert the six contributions at the corresponding receivers. For the negative translate put at the base right sides the six-position difference for $`y=1,z=w=0`$ at one $I$ control. This shifts just the first parity. The extra network stays homogeneous on both translates, so setting its contributions to zero still works in the base regional feasibility argument. The base parity right sides are the only changed constants. Retain the same translation at the unused rigid core edge and the same label allocation. This uses constantly many extra variables per traversal visit, changes no graph or charge, and has fixed detector data along each path. A variable contributing to a permission is equated to the displayed contribution through its own private tree. The all-zero closed value is a real allowed port. Every opening changes just its other port. Common edge-address translations preserve the argument.
