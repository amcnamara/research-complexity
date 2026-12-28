# A factorial family with an empty queried preorder

I checked the [raw lower bound](https://github.com/amcnamara/research-complexity/blob/84c3739a5147a3fcb6eeacae11141b6fa589efd6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-orbits/quotient.md#a-matching-that-survives-the-quotient) by encoding a directed path and a matching with different arms of the same hub. The path fixes the order of the centres under every renaming. This test needs no comparison between queried roots.

Use the [fixed port geometry](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/ports.md#intended-graph) and [one-isolate modification](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/corner.md#changing-the-cell-test). Write $`p=q+10`$ for the arm length with alphabet size $q$, and $`D=2p+1`$ for the length of a hub connection. Use a sufficiently large accepted schedule and one true balanced square with its actual inventory. The fixed radius satisfies $`R=10c(W+5)\gt 2D`$. Take $`2a=2\lfloor k/2\rfloor`$ far-apart **horizontal hubs** as centres. We can use disjoint balls in the same row since $`Rk=o(s)`$. None of these hubs is a checked root. Its three first directions have terminal depth codes $`3,4,5`$, whereas a root has the tail direction with no such terminal. The hubs all lose. The queried preorder is empty.

## Distinguishing three boundary vertices

Start three paths at one such hub.

* Use code $4$ and keep moving to the next horizontal hub.
* Use code $5$ and keep moving to the previous horizontal hub.
* Use code $3$ to reach the root, go to the vertical hub of this cell and then move up successively.

Stop at distance $R$ on each path. The three vertices lie off the tails and have degree one **in the induced ball**. Here is my check for all residues of $R$ modulo $D$.

Ignore pendant paths. Between hubs each connection has length $D$, with no exits except leaves. On either horizontal path the hub $i$ steps away needs at least $i$ horizontal moves, and equality forces exactly the indicated path. On the vertical path the vertical hub $i$ rows up needs $i$ vertical moves and at least two internal connections to get from the horizontal to the vertical hub. Equality again fixes the path. There is no competing route around the square for the portion used, taking $`s\gt 2R+4`$. These arguments apply through the first hub strictly beyond distance $R$. They give shortest paths and uniqueness also at intermediate vertices. Any extra side leaf lies one level farther out. At a horizontal hub away from the start, going to its cell root needs an extra internal connection. At a vertical hub in a positive row, reaching that row's cell root needs a third internal connection. Thus at depth $R$, even when the path stops at a hub, the inward arm off the path starts beyond the ball. This is why the third path was continued beyond the starting vertical hub.

The three selected vertices are distinguished in a single unlabelled centred ball by the **first** directions of their unique shortest paths. It is sufficient to recognize the direction to a shared vertex, with no global labelling of the boundary.

## Recovering the matching

Index the balls temporarily from $1$ to $`2a`$. Identify the boundary point reached via code $4$ in ball $i$ with the corresponding point reached via code $5$ in ball $`i+1`$ for $`1\le i\lt 2a`$. For a permutation $`\sigma`$ of $`1,\ldots,a`$ identify the boundary point reached via code $3$ in ball $i$ with that of ball $`a+\sigma(i)`$ for $`1\le i\le a`$. Require $`\sigma(a)\ne1`$. This prevents the middle consecutive pair from being used twice.

Every merger uses two different degree-one losing vertices. Each pair of copies now shares at most one vertex, and no vertex is shared three ways. Simultaneous extension follows directly. To leave any one copy by an edge outside it, one must first reach a shared boundary vertex within that copy, already costing $R$ steps. Another copy cannot contribute an extra edge between two vertices of the first, as that requires two shared vertices. Thus the union is simple and subcubic, and all reported balls, including all boundary edges, are unchanged. Unused ordinary names can form a separate path and name one stays isolated. This uses the extension convention for the balls and the votes **at queried centres**. Type capacities for the queried centres still hold at the original inventory. There is no requirement that all unqueried vertices in this extension satisfy the inventory.

An orbit equivalence preserves intersections and the codes of the first steps leading to each shared vertex. The incidences of codes $4$ and $5$ recover a directed path, fixing every centre in order. The incidences through code $3$ therefore determine $`\sigma`$. This gives at least

```math
 a!-(a-1)!=2^{\Omega(k\log(k+1))}
```

different raw orbits with the same inventory and empty preorder. These are variable indices before consistency is imposed. This construction gives no lower bound on the number of outcomes with positive mass.

## Checks

[rims.py](rims.py) uses [the port generator](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/ports.py) after checking its pinned bytes. In small periodic grids with arm lengths 11, 12 and 17, it checks the three rays at every depth strictly between $`2D`$ and $`7D`$, respectively 114, 124 and 174 depths per ray. For each arm length at radii $`2D+1`$, $`3D`$ and $`4D-1`$ it tries all 18 allowed matchings on eight balls. It recomputes every full induced ball after the simultaneous mergers and recovers the permutation from named intersections and the first-step codes. All 162 cases passed. These are tests of the port geometry only, with reduced radii and no claim about machine histories.

```sh
python3 -B programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-orbits/rims.py
```
