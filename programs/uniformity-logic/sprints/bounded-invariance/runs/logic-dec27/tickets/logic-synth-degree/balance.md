# What the balance test can reuse

Before this transfer, [the receiving assignment](https://github.com/amcnamara/research-complexity/blob/a906b1644548b7b9c110a8b620f38d76114adc0c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/status.json) on `logic-symmetry-degree` proposed testing a single accepting component at degree three. It identified extra cycles, unmarked components and boundary defects as hazards when trading global structure for local checks. The earlier [power construction](https://github.com/amcnamara/research-complexity/blob/cc6f9a8e4bf492ee32b51337698e48f5811e8fde/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-thin/evidence.md) had fixed diameter and unbounded marker degrees. At bounded degree this would bound its size.

The [one-root comparison](locality.md#a-useful-one-root-consequence) is available even for a balance sentence. Above the stated positive population bound, the value at each start is determined by its bounded rooted ball and the total isolate count capped at three. For any given graph one can group starts by these balls and add their votes. **Which multiplicities of balls occur together** is a further constraint on the existence of a balanced graph.

The [exact-size transfer](sizes.md#a-transfer-between-exact-sizes) can realize many votes of both signs by separate copies of rooted patterns. At balance, $`n=2k`$. Its sufficient space condition $`n\ge 2Bk+5`$ fails, and the other points of the copies can spoil the equality. Deleting all unmarked vertices from a balanced witness also has no force when all points are required as witnesses.

## Within the receiving construction

After deriving the size comparison I checked the published [cell construction](https://github.com/amcnamara/research-complexity/blob/48a6cdee567142a1379f1df55ab295b09b95d9f9/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/ports.md). It uses two permutations $h,v$ of a nonempty set of cells, letters and a finite local rule. A cell has $c$ tail positions and $c$ other positions. Checked cells must be disjoint or identical even when other tests fail. If $m$ cells are checked, the receiver derives

```math
 2b\le 2cm\le n .
```

Thus exact half forces coverage and voting at every tail position. This uses a local rule at **all** cells. It can accommodate multiple components. The choice of a rule making all components meaningful is a separate issue.

Test a proposed transfer of this enforcement to a growing minority with two letters. Use the rule at cell $x$

```math
 \ell(x)=0\quad\land\quad \ell(h(x))=1 .
```

No nonempty structure satisfies this rule everywhere. A cell's horizontal image would have to carry both letters. But take two cells with letters zero and one, let $h$ swap them, and take $v$ to be the identity. They commute. Exactly the zero cell passes. The receiver's intended graph has arm parameter $12$, $`c=3+8(12+1)=107`$ and $`n=4c=428`$. The $c$ passing tail positions alone suffice for both thresholds, with all nontail positions false. In the receiver's translation exact half for this rule would contradict the preceding argument. The failure of the minority version occurs already with **well-formed** cells in a connected graph. Disjoint copies keep a quarter of all starts true.

[Replay](cells.py) uses the pinned [generator and block reader](https://github.com/amcnamara/research-complexity/blob/48a6cdee567142a1379f1df55ab295b09b95d9f9/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/ports.py) after checking its file digest. It tests the horizontal and vertical joins of the source and horizontal image, reads the two letters, and checks all actual first positions. The expected set of labels is obtained separately from the encoder. Of the 16 pairs of permutations and letter choices on two cells, four have a passing cell. The repeated example gives

| Cells | Vertices | True | False | Logarithmic cutoff | Square-root cutoff |
|---:|---:|---:|---:|---:|---:|
| 2 | 428 | 107 | 321 | 9 | 21 |
| 4 | 856 | 214 | 642 | 10 | 30 |
| 8 | 1712 | 428 | 1284 | 11 | 42 |

This tests the interface on generated graphs. The assertion that **no** malformed graph attains exact half for that rule uses the receiver's coverage implication. This is no independent verdict on it.

## An unconditional test with no decoding premise

Use the unary predicate for a private leaf of the first point,

```math
 P(x)=(\exists y\,(E(x,y)\land F(y)))\land
             \forall y\,(E(x,y)\to F(y)).
```

Return $`\exists x\exists y\,(x\ne y\land P(x)\land P(y))`$, expanding unary tests by local rebinding. A true start needs two neighbors each adjacent only to it. Neither can itself be a true start, and no such neighbor can serve another start. Therefore $`3b\le n`$ on every simple graph. Exact half is impossible for positive $n$. Conversely disjoint three-vertex paths with up to two extra isolates give $`b=\lfloor n/3\rfloor`$ with maximum degree two. Both sublinear thresholds pass at every sufficiently large size. [Finite checks](transfer.py) also verify the inequality on all 33,867 labelled graphs from one to six vertices.

This separates the existence predicates for particular sentences. It supplies no complexity lower bound for the exact-half problem, nor does an algorithm for sublinear minorities decide whether the full order inspector exists.
