# A path that changes one vertex per column

Use the [parent square](https://github.com/amcnamara/research-complexity/blob/2292eda5971d24541d7d878beaebf01e55f675f3/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-any-vertices/pairs.md#model-and-upper-bound), $`H=9L=2W`$ with $`8\mid L`$ and $`L\ge128`$. The integer vertices are in $`[0,H]^2`$. Each diagonal runs from upper left to lower right. At $`x=0`$ the colour is one through height three and zero above it. All other exterior vertices have colour two. A full face uses all three colours. Positive means cyclic order $`0,1,2`$ on a counterclockwise traversal. The bit is the side of the sole full triangle, by its interior relative to $`x=W`$. The deterministic reader knows this geometry and exterior, has no supplied face or circuit access, and gets one vertex colour per probe. Include all label preprocessing in the count.

**Partial bound.** At least $`W-2`$ adaptive probes are necessary. The hard instances have exactly one positive and no other full triangle. Both sides remain possible on the same transcript for every strategy using at most $`W-3`$ reads, even if all reads are away from the seam. This improves the leading fraction of the [parent sparse bound](https://github.com/amcnamara/research-complexity/blob/2292eda5971d24541d7d878beaebf01e55f675f3/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-any-vertices/route.md) from one sixth to one half. The family below by itself admits a $`W-2`$ probe test and cannot settle the last seam probe.

## A binary path in three colours

Set $`F=3W/2`$ and
```math
r(x,y)=\min(x,H-x,y,H-y),\qquad
B(x,y)=\min(r(x,y),\max(-r(x,y),y+\lfloor x/2\rfloor-F)).
```

Use the reference colour $`(2+B)\bmod 3`$ for $`x\ge1`$. The exterior at $`x=0`$ is as above. In columns $`1,\ldots,M`$ change the reference at just one height $`j_x`$, subtracting $`2-(x\bmod2)`$ modulo three. Choose

```math
j_1=F,\qquad j_2=F-1,\qquad j_3=F-2,\qquad
j_{x+1}\in\{j_x,j_x-1\}\quad(3\le x\lt M).
```

Stop at $`M=W-1`$ or $`M=W`$. Either gives a unique positive face, the upper right triangle of cell $`(M,j_M-1)`$. No other face is full.

Here is a check of the whole assertion. The unclipped expression changes by at most one on any edge, including the diagonal because the two terms on that edge change in opposite directions. The bounds in the clamp are also one-Lipschitz. Thus triangles untouched by switches in columns from one onwards have integer range at most one. The switched first column has colour two at the bottom, one from height one through $F$, zero above it up to the last interior point and two at the top. Against the exterior no full face occurs. In particular both changes of the symbols one and zero occur away from the transitions involving two.

At each active site and all its neighbours in strips between active columns the clamp leaves the raw expression unchanged wherever the triangle contains an active site. More explicitly, a switched column from three through $W$ uses rows $`j_x-1,j_x,j_x+1`$, within $`[F-x,F-1]`$. The other column of an incident triangle uses only its corresponding three rows because the path stays or decreases by one and the diagonal descends to the right. For column one use rows $`F-1,F,F+1`$ and for column two $`F-2,F-1,F`$ directly. In the stopping strip the right column needs just rows $`j_M-1,j_M`$. The general and stopping range bounds are proved in [Cone.lean](Cone.lean).

For an active pair of columns, subtract a common colour so the first raw value at the first site is zero. The raw words in relative coordinate $y$ are $y$ and $`y+\delta`$, with $`\delta=x\bmod2`$. The first site is at zero with drop $`2-\delta`$, the next is at zero or minus one with drop $`1+\delta`$. The cells that can be affected start at offsets minus two, minus one and zero. Checking the two choices of each parameter gives no full face. At a stop omit the right switch. At offset minus one only the upper right face is full and positive. At offset zero both are nonfull. The declarations `inside` and `terminal` check these finite tables, with counterclockwise triples given by the bottom left, bottom right, top left vertices and the top right, top left, bottom right vertices respectively.

## A reply rule with no shortcut through the side

Maintain all paths through column $W$ that avoid a set of forbidden vertices. On a request at a potential path site answer with the reference colour and forbid the vertex if at least one such path survives. Otherwise every remaining path uses the vertex, so answer with its changed colour and keep the set of paths. Respond with the fixed labels at all other addresses. This rule gives consistent answers even under repetitions. The following count shows why a request on the seam itself is never forced to obtain a changed colour within the budget.

Write $S$ for the nonempty set of reachable heights in one column from three onward, and $T$ for the forbidden heights in the next. The next set is
```math
(S\cup(S-1))\setminus T,
```
of size at least $`|S|+1-|T|`$ because the predecessor of the minimum is new. [Cone.lean](Cone.lean) proves the cardinality inequality in `step`. After each answer a full path still exists, so the calculation applies to every layer of the current forbidden set. Summing from the singleton at column three leaves at least $`W-2-q`$ terminals after $q$ probes. Before the final allowed probe at least two remain. One request in the last column can never exhaust them.

Choose any surviving full path and compare the two stopping choices on that same path. The grids agree everywhere except at the last switched site, which has never been read. They realize the same adaptive transcript and have their unique positives on opposite sides. Conversely the possible last sites are just $`[F-W+1,F-2]`$ on the seam. On this restricted family reading them all distinguishes the stopping choices.

## Size and controls

Use $`P=\lceil\log_2(H+1)\rceil`$. The lexicographically largest surviving sequence of heights has at most $`O(q+1)`$ runs of level or falling steps. Every fall followed by a level step could be interchanged with it to raise the intermediate vertex unless that vertex is forbidden. Each such transition therefore charges a distinct probe. Runs can be stored by interval and initial height. Arithmetic on the input coordinates, reduction modulo three, and comparison to the height within each interval give $`O((q+1)P)`$ bounded fan-in gates with constants and $`O((q+1)P\log((q+1)P+1))`$ printed bits including wire names, for either stopping choice. A worst-budget instance need not be succinct in $P$ under this guarantee.

[cone.py](cone.py) checks 32 actual grids at widths 576 and 1152. The tests include an entire line of off-seam reads, a horizontal segment, attempts to pin either extreme path, repeated reads and an answer-dependent order. In all 10,328 requests lie off the seam. The full indicator scan counts 212,336,640 triangle positions, including both completions in each test. A further 512 paths on a small control square test every continuation from column three. The script reuses the [parent triangle scanner](https://github.com/amcnamara/research-complexity/blob/9c794f62e87c224f76a579eaafe4f90e56bc46b4/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-seam-samples/grid.py) after a digest check. The adaptive induction, construction and gate count are hand arguments. Local Lean declarations pass at trust zero with only `propext`, `Classical.choice` and `Quot.sound` collectively.
