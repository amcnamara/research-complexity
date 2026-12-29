# A grid router that reads at most four records

The construction uses aligned squares called cells below. They are auxiliary subdivisions **inside** the original boxes. The three-port limit applies only to the boxes. We need to add a single traversal to a crowded cell without changing labels accessed through the other traversals.

## Cell records and physical labels

Let $m$ be a positive integer. Give each side $m$ potential terminals, indexed $0$ through $`m-1`$ in increasing physical coordinates. Add one extra input for the exterior inlet in its cell only. For addressing reserve that index in every cell. The record at each terminal says absent, present unmatched with its direction, or present with direction and the index of its mate. A mate is always reciprocal and pairs one input with one output. Adjacent cells agree on presence and have opposite directions at the same slot. The records need not specify a planar matching.

The following adaptation of [the group router](https://github.com/amcnamara/research-complexity/blob/c9f40db8f4e92956dafb3ecf50a2f07bad4f385f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-minority-budget/flow.md#from-graphs-to-labels) has one full triangle of sign $`+1`$ per unmatched input and one of sign $`-1`$ per unmatched output. Every full triangle's southwest label is $0$. Each physical label uses a list of at most four record addresses **fixed by its coordinates**. No change to unlisted records alone can alter that label. This last property includes records absent in the original layout.

Use [the side-108 tiles](https://github.com/amcnamara/research-complexity/blob/7e8f08f8cc78cff5452dce7d0e92332558a20bee/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-correction-count/geometry.md#a-finite-tile-alphabet) as units. At a used side the port occupies offsets $`53,54`$ with $`01`$ for an input and $`10`$ for an output read counterclockwise. Other wall vertices have label $2$. Blank, single-turn and through tiles realize absence or one transiting path. Crossings join adjacent inputs to adjacent outputs by disjoint turns, possibly changing path partners. No such tile has a full face. A single ended tile uses the ring replacement for one signed full face of southwest label zero. This construction needs the signed terminal counts. It imposes no terminal connectivity claim on the resulting colours.

Number the terminals $v$ starting from zero by side in order south, north, west, east, then the inlet. Use tile coordinates increasing east and north starting from zero. Put

```math
N=4m+1,\qquad H=N+2,\qquad U=8m+16,\qquad c(v)=m+2+v .
```

A cell has $U$ tiles on a side. A present terminal reaches $`(c(v),H)`$ from the wall by the following route, reversed for an output. Read the table going outward from that central tile, north to the turn row and then as specified. Each segment takes unit steps.

| Terminal | Turn row | Outward continuation |
|---|---|---|
| South slot $j$ | $`H+1+j`$ | West to column $`2+j`$, then south to the wall |
| North slot $j$ | $`H+1+m+j`$ | West to column $`2+j`$, then north to the wall |
| Inlet | $`H+1+2m`$ | East to column $`U-1`$, then south to the corner |
| West or east slot $j$ | $`H+2+2m+j`$ | Directly to the corresponding wall |

For a matched input $v$ and output $w$, go south from $`(c(v),H)`$ to row $`1+v`$, across to column $`c(w)`$, then north to $`(c(w),H)`$. Leave every unmatched end at its central tile. Blank all remaining space. The bottom eastern corner of the inlet cell uses the [special inlet and the tile immediately to its east](https://github.com/amcnamara/research-complexity/blob/7e8f08f8cc78cff5452dce7d0e92332558a20bee/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-correction-count/geometry.md#a-finite-tile-alphabet), in place of an ordinary bottom entrance and blank neighbor. This gives the only exterior $`01`$ and no extra face or seam port.

Turn rows for the south slots end below those for the north slots. Their shared outer columns therefore have disjoint vertical segments. West and east runs sharing a row point away from one another since all west central columns are smaller. The inlet leg stays below their rows. All central columns are distinct. Below $H$ each matched input uses its own row, and every turning column is dedicated to one terminal. Thus all remaining overlaps are ordinary crossings, and every endpoint is alone. Subdivision walls match exactly, even across cells. All coordinates fit since $`c(v)\le5m+2`$ and the highest turn row is $`7m+4`$.

## Fixed observations

Pick a canonical incident cell and tile at shared vertices. The special inlet and its immediate neighbor have fixed fills at public positions. Else use two lists of potential records.

* The tile's column identifies either one central terminal, up to two peripheral terminals (south and north), or the inlet leg. Other columns need no vertical information. Given a central terminal's own record one knows its turn and the row of its matching arc, also for an output since its input mate is named.
* The tile's row identifies either a possible matched input, one turn, or a west and east pair of turns. The matched input's record names the entire horizontal span. There is no need to read its partner's record.

Use the union, including all inactive candidates. The state of this tile and hence the label follow from at most four records, even if the other records change. Orientations and turns may use the numerical mate index. No rank in the list of currently active slots enters the coordinates.

## Physical checks

Run `python3 -B routes.py` in this directory with Python 3.10 or later and assertions enabled. [The audit](routes.py) reruns [the constant tile check](https://github.com/amcnamara/research-complexity/blob/7e8f08f8cc78cff5452dce7d0e92332558a20bee/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-correction-count/tiles.py) over the $`81`$ states, inlet, neighbor and detached diagonal. It compares the inverse rule with explicit path expansion at every tile in $`80`$ seeded examples for $`m=1,4,8,16`$, checking possible record counts, end locations, signs and corner conditions. There are $`581146`$ ordinary, $`18926`$ crossing and $`248`$ terminal tiles in this test. These finite examples supplement the general routing argument.
