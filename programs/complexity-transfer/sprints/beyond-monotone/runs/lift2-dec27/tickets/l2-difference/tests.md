# Tests of the normalization and the all-output condition

The two checks use Python 3.10 or later and the standard library.

```bash
d=programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-difference
python3 -B "$d/tables.py"
python3 -B "$d/cycle.py"
```

## When a fixed swap suffices

If deleting each $`S_h`$ leaves $U$ connected, $`Q_h`$ contains every pattern. At any local table input choose a row with selector $`c_h`$. Its read is admissible. Substituting it in [equation (4)](normalization.md#two-readable-patterns-determine-a-common-local-entry) gives $`b_h=c_h L_h`$. Also $`W_h`$ is empty. Hence, under the other normalization hypotheses, just fixed swaps and a public edge mask suffice and even the lists stay unchanged. The original decoder and the selector function are kept by implementing swaps on Bob's side.

This simplification can fail **at the local interpolation step**. Take two three-cell tables $U,V$, patterns $`Q=\{00,11\}`$, and selector $s(i,j)=[i=0]$ with addresses starting at zero. Let $L$ equal one exactly at

```math
(U,V)=((0,1,1),(0,0,0))\quad\text{or}\quad
((1,0,0),(0,0,0)).
```

It vanishes on both flat admissible patterns. On the first tuple every admissible read uses $s=1$ and on the second every admissible read uses $s=0$. This obeys the single-table edit implication. Indeed a change of $L$ would have an endpoint with $L=1$, where two admissible readers cannot have opposite selectors. But (4) requires common entries one and zero respectively. Even a function of the difference bit alone cannot work. This shows why we keep the whole local tuple when constructing the new entry. It does not exclude a different global normalization using other invariants.

## All Boolean differences for the two-table test

[tables.py](tables.py) considers all 512 selectors on the nine address pairs and all 15 nonempty sets of two-bit admissible patterns. Not every pattern set has to come from a graph. The model has no remaining exterior addresses, so compatibility off the local support is automatic.

Connect two of the 64 table tuples when they differ on only one table and there are two opposite-selector rows reading respectively unchanged admissible patterns on both. The edit law imposes equality of the two values of $L$. The solutions to that law are exactly the assignments of one arbitrary bit per connected component. For each admissible read with pattern $q$ on tuple $A$, the required local common entry is the binary linear form

```math
s(x)L(A)+(s(x)+c) L(\mathrm{flat}(q))
```

in these **free component values**, even when $L$ itself is nonlinear on the table cells. Compare the forms as bit masks, including coincidence of the two components. Test actual nonlinearity by comparing the component indicators with all affine six-bit functions. The run gave the following counts.

| Family | Selector and pattern-set choices | Assignments of component bits summed over choices | Some nonlinear difference | Some required entry differs from the majority swap | Flat values can differ |
|---|---:|---:|---:|---:|---:|
| All admissible sets | 7,680 | 553,487,093,119,700,593,848 | 7,188 | 3,520 | 652 |
| Equal patterns only | 512 | 36,893,488,456,671,058,688 | 512 | 212 | 68 |
| Every pattern | 512 | 36,893,488,147,419,104,600 | 20 | 0 | 68 |

The last three columns count choices for which some solution has the stated property. No two required common entries for the same tuple differed as forms. The large assignment counts come from summing powers of two, with no claim that the script loops over that many truth tables.

**Two-address adverse test.** With one table of length two, both one-bit words admissible, selector the address itself, and difference equal to the AND of the two bits, no edit can change a cell while preserving both opposite rows. For $q=0,q'=1$ the left side of (3) is one at $(0,1)$ and zero at $(1,0)$. These are the disconnected joint fillings. The local edit premise alone cannot supply (3) here. This is a local comparison with the proof for $`M\ge3`$.

## A full map where the common entry changes host defects

[cycle.py](cycle.py) uses a four-cycle source with vertices numbered zero through three and charge one only at zero. Edge $e$ runs from $e$ to $e+1$ modulo four. This is a finite test of the normalization, separate from the expanding cubic family needed for the asymptotic bound.

Make nine tuple vertices per source vertex. For each edge and each of three addresses, connect the endpoint tuples using two binary data trees and a link. On a row the active route joins precisely the selected endpoint tuples for that address. Its data difference is the corresponding cell. A binary tree at vertex zero routes a unit from the charged root to its selected tuple. Decode each data-tree vertex to its incidence vertex and each charge-tree vertex to zero. Tree interiors cancel. At tuple $(0,0)$ of source vertex two attach one extra leaf decoded to two. Its selector enables just that tuple. Give it difference

```math
Y_{1,0}(1-Y_{2,0}).
```

When this contributes it moves a defect from the tuple to the leaf. The common entry on this edge is one only on the full twelve-bit input with table two all zero and every other table all one. It depends on all twelve bits. On this input vertex two is defective on every row, so toggling both incident host parities preserves the decoder even on rows not using the named tuple. Every other common entry is zero.

The script checks simplicity, connectivity, maximum degree three, each support forest, and the remote defect exclusions. Only the extra leaf has a disconnected support deletion, isolating vertex two, already the decoder at both endpoints. Thus the single decoder survives this test. To determine the public mask, use one common table input with only cell $(0,1)$ set, giving sole defects at zero and one in the first two constant rows. Compute the local common bits by (4) over all admissible reads, then impose that mask.

The host has 93 vertices and 125 edges. Over 81 rows and 4,096 independent Bob assignments, the script checks every star in both maps by bit operations on entire columns. The original and new maps had 663,696 and 663,552 defective output occurrences respectively, all valid. They differed in their sets of defective host vertices on exactly 81 of the 331,776 pairs. Thus preserving the answers allowed by the decoder genuinely differs from preserving the original defective names.
