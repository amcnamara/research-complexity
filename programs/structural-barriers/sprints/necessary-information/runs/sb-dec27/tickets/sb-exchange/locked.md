# A width optimum that resists every change of one projection

**Finite control.** Take $p=5,t=4,b=1,h=4$. There is a supplier partition of optimal width two whose common report costs **three bits even after reoptimizing the entire first coordinate** with the other projections held fixed. This includes arbitrary changes of all first sides at once, even without preserving label loads. It suffices to require that the last three projections of each label can only shrink. Replacing the whole profile gives $K=Q=2$.

The construction uses arbitrary words, with no restrictions on routing in the original model. The fixing of projections specifies the proposed exchange. A layout of width one could cover at most 32 of the 256 words. Splitting every axis into two blocks of two gives sixteen boxes, and the reader can decode a two-bit report by the index within its block.

## The partition

Number the letters $0,1,2,3$. In the following table `01` denotes the set of letters zero and one, and similarly for the other pairs. The first side names each of six labels.

| First | Second | Third | Fourth |
|---|---|---|---|
| 01 | 01 | 01 | 12 |
| 23 | 01 | 12 | 01 |
| 02 | 02 | 01 | 01 |
| 13 | 02 | 02 | 02 |
| 03 | 03 | 02 | 01 |
| 12 | 03 | 01 | 02 |

Add two labels per triple in the next table with respective first sides `01` and `23`. This uses 28 labels. Leave any remaining labels empty.

| Second | Third | Fourth |
|---|---|---|
| 01 | 13 | 23 |
| 01 | 23 | 13 |
| 01 | 23 | 23 |
| 01 | 03 | 03 |
| 23 | 03 | 12 |
| 23 | 12 | 03 |
| 23 | 12 | 12 |
| 23 | 03 | 13 |
| 23 | 13 | 03 |
| 12 | 03 | 12 |
| 12 | 12 | 03 |

Among triples starting with zero or one the first four rows cover all except suffixes `01`, `02`, `10`, `20` and `11`. Among triples starting with two or three the next five cover all except suffix `00`. The last two rows handle the first four unfilled suffixes for initial one. At `011` the six-label table already includes labels `01` and `23`. At the seven remaining points of the last three axes the available labels in the two tables together are precisely the sets below.

| Point | Available labels |
|---|---|
| 001 | 01, 02, 03 |
| 002 | 01, 13, 12 |
| 010 | 23, 02, 12 |
| 020 | 23, 13, 03 |
| 111 | 01, 23 |
| 200 | 02, 13 |
| 300 | 03, 12 |

Each set covers the first axis. Assign each word its first covering box in the displayed order. Passing to actual projections can only shrink the choices at the seven points. In particular the tests they impose are necessary even if some of the added labels become empty.

## Why all first projections fail

Identify the six labels with the edges of the complete graph on four vertices. For each first letter, its type restricted to these labels must meet all three perfect matchings and all four stars in the last table. The matchings partition the edges, so at least three labels are needed for each letter. Six labels with two letters each give exactly twelve incidences. Each type therefore contains three edges, no two disjoint, and meets every vertex. Only a star has these properties. If $a_i$ letters use the star at vertex $i$, saturation of every edge gives $a_i+a_j=2$ for all distinct $i,j$. Thus every star occurs once. The six first sides are all pairs under any permitted reallocation.

A two-bit decoder would give four binary rows on four columns realizing every pair. Fix one row. Each column must have a second row agreeing with it, and no second row can agree in two columns, leaving too few rows. Width above two already costs at least three bits. Conversely the original layout admits the eight even-parity rows on each axis since every side has size at most two. The common price under the exchange restriction is exactly three.

[locked.py](locked.py) checks the supplier on all 256 words, the seven sites in the products and after assigning the partition, all 64 restricted first types, the 24 surviving lists at minimum incidence and all 1820 choices of four distinct binary rows. A repeated row already prevents covering one pair. Run `python3 -B locked.py`. This uses the same elementary pair obstruction as the [parent restriction](../sb-residues/restriction.md). Here the tests occur inside an unrestricted width optimizer at the requested parameters. An infinite residue obstruction would need the same incompatibility after **every** choice of the other projections, which fails even at this size.
