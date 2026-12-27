# Adverse tests on a full-product map

Run `python3 -B programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-four-way/stars.py`. The [script](stars.py) uses only the standard library. The first local test in [the pairing proof](stars.md) gives a three-way collision with one fresh label. The following construction realizes the ambiguity inside an exact map with single-vertex decoding. It also tests a possible second visit to the very same star.

## An explicit degree-four instance

Use a triangular prism with triangles $ABC$ and $DEF$, charged only at $D$. Its edges are

```math
a=AB,\ b=AC,\ c=BC,\ p=DE,\ q=DF,\ r=DB,\ s=EF,\ x=EA,\ y=FC .
```

Here $x,y$ name edges. Use three addresses. Build one copy of the following template for each of the $`3^9`$ legal rows. Alice enables every edge of a copy precisely when her entire row equals that copy's name. Every Bob pair in it is zero followed by the XOR of the specified cells at the **public copy addresses**. Thus the functions are separate and each difference reads at most three tables. For an inactive copy the addressed host edges are zero.

In a copy keep $s,x,y$ as single edges carrying their respective cells. Introduce a center $W$ and four neighbors $`H_i`$. Connect each neighbor to the indicated source vertices by separate two-edge paths with distinct fresh interiors. The letter in a leg gives the cell copied on both edges. The spoke from $W$ carries the sum of that neighbor's three cells.

| Neighbor | Legs and ends | Spoke |
|---|---|---|
| $`H_0`$ | $a$ to $A$, $b$ to $C$, $c$ to $B$ | $a+b+c$ |
| $`H_1`$ | $a$ to $B$, $p$ to $D$, $q$ to $F$ | $a+p+q$ |
| $`H_2`$ | $b$ to $A$, $q$ to $D$, $r$ to $D$ | $b+q+r$ |
| $`H_3`$ | $c$ to $C$, $p$ to $E$, $r$ to $B$ | $c+p+r$ |

Attach the copies at $D$ as the leaves of a ternary prefix tree of depth nine. Charge its root only. On tree edges Alice selects one precisely along her root-to-row path, Bob gives the constant pair $(0,1)$. The root and internal tree vertices are always correct. In each copy every auxiliary vertex is correct by cancellation. At $W$ each letter appears twice. Each original vertex has precisely the required incident sum in the enabled copy, with the extra one at $D$ implementing its source charge. Thus the host defects are exactly the source defects in the enabled copy. Decode every copy vertex corresponding to a source vertex to that name, and every helper to $C$.

This connected simple host has maximum degree four, 462,550 vertices and 639,696 edges. A copy contributes 23 vertices and 31 edges. The tree contributes 9,841 internal vertices and 29,523 edges. The program checks connectivity and degrees of the template, and compares its exact defect set in active and inactive mode for all 512 possible selected words. This gives 1,024 checks. The tree argument and independence from unused cells establish the full product by hand. Additional subdivisions copying the same selector and cell rule allow arbitrary girth lower bounds, with zero charge at the new vertices and decoder $C$ there.

## Three sole exits

Fix a row, compare the zero word with the three words supported respectively on

```math
\{a,b,c,r\},\qquad\{a,b,c,p\},\qquad\{a,b,c,q\}.
```

These take the sole defect from $D$ to $B,E,F$ respectively. Each comparison retains the incoming spoke $`H_0 W`$ and precisely one other spoke at $W$, in order $`WH_1,WH_2,WH_3`$. The original unaugmented data on arrival are three copies of $(0,1)$ and the fresh data on departure are two copies of $(0,0)$ in **all three cases**. The initial edge and row coincide. With a single direction bit repeated over that step at least two paths have identical complete records. The third cannot be excluded by the row, prior data or fresh data alone. At this star the four functions on unrestricted words are nonzero, sum to zero and have no equal pair. Reading all six labels on arrival as in (1) produces three distinct records.

## A second visit

Now compare zero with support $`\{a,b,c,p,q,r,s\}`$. This moves the defect from $D$ to $B$. All four spokes change. Pair them in order at $W$. At $`H_0,H_1,H_2,H_3`$ put the spoke first and the leg with letter $a,p,b,r$ respectively second. With those fixed orders the following crossing trail occurs. A name such as `1p` is the interior of the leg from $`H_1`$ with letter $p$.

```text
D 1p H1 W H0 0a A 2b H2 W H3 3r B
```

Both visits use the same physical star. The script checks that no edge repeats, every transition works in reverse, and a record started at **either** incoming edge in **either** orientation already sees all six labels. In a full trail record each label is paid for once. If the earlier visit is included in the segment, only two unused incidences remain for the second visit. If it is excluded, the rule depends only on the fresh record and the row.

This example is deliberately expensive. The copy count makes many supports heavy. The tests concern raw retention, using the unrestricted word domain and the actual decoder. They do not assert survival of the template under pruning or realize a violation of (3).

## Other checks

The program enumerated 4,096 ordered quadruples in a three-dimensional binary vector space, including zero entries. It found 168 marked tuples, 8,429 balanced masks on the nonzero positions and tested 67,432 mask and linear-functional combinations. Paired equal vectors always switched together. At marked stars any use forced the full mask. This enumeration tests a finite model of the local equations. The [Lean result](formal.md) works on arbitrary domains.

For the spine example in [the local argument](stars.md), using 100 private labels gave one identical naive record for all 100 exits. This tests a specific arbitrary pairing and local turn encoding. It gives no lower bound on a different coding strategy.
