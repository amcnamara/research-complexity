# Order elimination for the direct grid

Fix the [three-name grid](https://github.com/amcnamara/research-complexity/blob/f7b97b91586ae220bc5232f376214b3cb1caca4e/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-fo/grid.md) and its [history rules](https://github.com/amcnamara/research-complexity/blob/f7b97b91586ae220bc5232f376214b3cb1caca4e/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-fo/machine.md). The following change preserves truth **for each** finite digraph and each linear order when that order is supplied by its immediate successor. No variable, relation symbol or point needs to be added.

## The only comparison that mattered

$E$ is arbitrary. The auxiliary $S$ is the immediate successor of one linear order of the whole carrier, with no edge from last to first. This is a semantic condition. The argument does not certify an arbitrary input relation as such a successor.

Read binary products in traversal order. $`d(P)`$ is the diagonal of the domain of $P$. Use the same three-name operations as before. In particular $`d(P)=I\cap PU`$ with equality $I$ and full relation $U$, converse interchanges arguments, and $`(PQ)(x,y)`$ binds $z$ in the conjunction of $`P(x,z)`$ and $`Q(z,y)`$. Each factor may bind the third available name in its own scope. [ThreeNames.correct](https://github.com/amcnamara/research-complexity/blob/f7b97b91586ae220bc5232f376214b3cb1caca4e/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-fo/Form.lean) was proved for arbitrary relations so the second one can be $S$.

Drop the old linear-order axioms. Replace the definition of immediate succession by $S$. The sole remaining comparison says that every horizontal link increases the auxiliary order. Replace that comparison by the following two inclusions, where $C$ is the successor **of blocks** and $H$ is the horizontal link.

```math
d(H)\subseteq d(C),\qquad HC\subseteq CH. \qquad (1)
```

Here $`A=d(E\cap S)`$ marks the block starts, $K$ is the fixed block length, $R$ marks the right border and

```math
C=AS^K A,\qquad N=AS^2EA,\qquad H=(A\setminus R)N.
```

These terms use neither transitive closure nor numerical positions. In particular $C$ includes the link between the end of one column and the beginning of the next. Using only the vertical links within columns would lose the force of the test.

## Shift lemma

The old partition clauses, independent of any comparison of distant points, require each start to have $`K-1`$ following points, no other start among those points, and every vertex to belong to such an interval. Thus $C$ is one finite successor on $A$. The northwest singleton condition excludes the empty case.

Number the starts from $0$ to $m$ in this traversal **for the proof**. If $`H(i,j)`$ then $`i\lt m`$ by the first inclusion. If $`j\lt m`$ the second gives $`H(i+1,j+1)`$, since $C$ is functional. By induction we can shift by any $k$ with $`j+k\le m`$. Were $`j\le i`$, shifting by $`m-i`$ would produce a horizontal link out of the last start, contradicting the first inclusion. Hence every horizontal link strictly increases. Even without assuming functionality of $H$ this proves the required implication.

In fact the links all jump the same distance if $H$ has unique predecessors. Shift any two links so that their targets are the last start. Their sources there must be equal, giving the same original distance. These are `shift`, `increasing` and `equal_jump` in [Shift.lean](Shift.lean).

## Exact equivalence

The new sentence now implies every old grid and history clause in the unique underlying order. To recall why this forces path support, the fixed block walks use every vertex of a block once and end at offset two. Partial injectivity of $E$ leaves only links from those ends into starts. At block level the horizontal map has domain all nonright cells and range all nonleft cells. The shift lemma makes it a system of finite chains. The vertical map $`V=(A\setminus B)C`$ from nonbottom to nontop cells increases as well. It preserves the left border both ways and the unique top left cell gives just one chain of row starts. It preserves the right border too. With $`HV=VH`$, top and bottom constant along rows, the adjacent rows are aligned all the way to their common last column.

The right-end map $`W=RN`$ links exactly nonbottom right ends to nontop left ends. On rows numbered $0$ through $t$ it gives $`1\le w(i)\le t`$ for $`i\lt t`$. The retained equation $`WV=VW`$ gives $`w(i+1)=w(i)+1`$ for $`i+1\lt t`$, forcing $`w(i)=i+1`$. There is no wrap for $`t=0`$. This leaves a single row-major path after expansion, even on the class of arbitrary digraphs.

Conversely, **every** old model has consecutive blocks down each column, because $V$ takes one full block step. Increasing horizontal links put those columns in left-to-right order. At height $`h\ge1`$, the horizontal relation on ranks is exactly

```math
H(i,j)\quad\Longleftrightarrow\quad j=i+h\ \land\ j\le m.
```

Thus $`i\lt m`$ on each link, and whenever $`j\lt m`$ the shifted link exists. Both inclusions hold by `canonical` in [Shift.lean](Shift.lean). This direction is specific to the rectangular encoding. The local test would reject some increasing relations on unrelated structures.

All data predicates depend only on the unchanged block, horizontal and vertical terms. The same history witnesses therefore work in both directions. The equivalence is pointwise, so it also preserves the number of accepting traversals on a fixed directed path and the counterexample exchanging the two first ranks.

## Necessity and replay

Take a blank machine accepting immediately with no ordinary transition. A zero-step model is a single block, marked on all four borders. Add a block with top and bottom set, neither left nor right, blank symbol, no origin, no markers, no head, and the accepting stop tag. Join its tail back to its own start. Every local transition test passes on that extra component. There are no vertical links there.

* If the extra block comes last in $C$, its horizontal self-link has no following block and passes the shift inclusion. Only the domain inclusion fails.
* If it comes first, the domain inclusion holds. Only the shift inclusion fails.
* Five extra blocks in a horizontal cycle followed by the genuine block even have the size for one transition, although this machine has no such history. Dropping both conditions would admit a spurious exact size.

A separate threat survives even the new conditions if the equation on $W$ is deleted. On a genuine two-step history link row zero to row two and row one to itself. This leaves the middle row as a detached cycle. Only the wrap equation fails.

[direct.py](direct.py) adapts the pinned compiler. It checks the names of the four removed clauses and raises an error if any comparison survives outside the exact old successor term. The implementation uses the earlier printer's second relation slot as $S$ with only consecutive pairs as input. [check_grid.py](check_grid.py) parses the expanded term tree and verifies that rewriting the atomic token to $S$ is reversible. It also exercises the examples above, both legal two-step histories, a state splice, rank exchanges, 102 permutations of row-end links and every permutation of five full columns in a fixed two-step history. Reordering columns leaves the machine tests untouched. Only the identity passed both inclusions. Exactly 23 permutations failed just the shift inclusion and 96 failed both. The checked two-tape sentence had 2,081,204 characters.

Run `python3 -B check_grid.py` from this directory with assertions enabled. The imports use `grid.py`, `geometry.py`, `machine.py` and `replay.py` from the sibling `logic-symmetry-fo` at the revision linked above. From the repository’s `lean` directory, pass the path of `Shift.lean` to `lean -t0 -DwarningAsError=true` under the pinned Lean 4.19.0. All four theorems passed with axioms `propext` and `Quot.sound`. These formalize the rank argument. The transfer from grid models to the premises is by hand.
