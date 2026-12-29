# A two-edge test of the printed decision

**WIDTH · structure · candidate.** Use the [source and colour conventions](../../../../../../CONTROL.md). All positions of the print are available from the beginning. Here is a literal subcube at locality $K=2$ on which the endpoint bit can be an independent-set test, its complement, a constant, or free on some of the assignments. This changes the tags of the [fixed-wiring construction](https://github.com/amcnamara/research-complexity/blob/f90992fdf5beb8fc6144fab6c1637ee5170cade1/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-common-trees/fixed.md#a-family-with-every-assignment-promised). It retains the check and feedback registers. Separate physical colour from the two internal tag bits and give the two proposals independent colour entries.

## Fields

Use an ordered list of $l$ pairs of distinct sites among $n$ sites. Repeated pairs are allowed. Let $`G_e(u)=u_i\land u_j`$ at pair $`e=ij`$, and write $`I(x)=[G(x)=0]`$. In graph terminology $I$ tests whether the sites set to one form an independent set.

Use $`m=3+n+2l`$ vertex bits in order $`(d,t,u,z,h)`$ for colour, two-bit tag, data, checks and feedback. Tag transitions and colour outputs are

| Tag | Successor tag | Predecessor tag | Successor colour | Predecessor colour |
|---|---|---|---|---|
| 00 | 01 | 00 | $a$ | $0$ |
| 01 | 10 | 00 | $b$ | $0$ |
| 10 | 00 | 01 | $0$ | $c$ |
| 11 | 00 | 00 | $0$ | $0$ |

The successor data output at site $i$ has table $`(0,x_i,0,0)`$ on the tag. The other outputs are

```math
(S_z,S_h)=(0,z\land\neg h),\qquad
(P_u,P_z,P_h)=(0,G(u),h).
```

All vector operations here are componentwise. Equations define total proposals even on labels with inconsistent checks. No rule reads the colour. Each output reads at most two bits.

In the fixed-width binary print take two ordered, distinct names per record of width $`w=\lceil\log_2 m\rceil`$ each, then four truth bits in lexicographic order. Use increasing indices starting at zero. Use ignored inputs for smaller supports and print all $m$ successor records followed by all $m$ predecessor records. Thus $`N=2m(2w+4)`$. For each fixed list, **only** the $`n+3`$ positions $`(x,a,b,c)`$ vary, each once. No tests of equality between varying positions define this cube. In particular the two entries $a,b$ in **one** record are independent. The two names of a data output remain printed even when its table is zero. The location of each variable and every bit of wiring is fixed across the two colours. Higher fixed locality permits the same rules with extra ignored arguments. In a padded truth table use just one varying row per free bit by naming extra fixed-zero registers, as detailed below.

## Complete graph

Put $`s=0^m`$, $`A_d=(d,01,0,0,0)`$ and $`B_b=(b,10,x,0,0)`$. The entire edge list is

```math
s\longrightarrow A_a,\qquad
A_c\longrightarrow B_b\quad\text{if and only if } I(x)=1.
```

Indeed, $`P(s)=P(S(s))=s`$ and $`S(s)=A_a\ne s`$. At a mutual tail $`v=P(S(v))`$, the tag must be 00 or 01. The data vanish, and feedback requires $`h=z\land\neg h`$, possible exactly for $`z=h=0`$. At tag 00 the predecessor of the proposal restores colour zero and zero checks since $`G(0)=0`$. At 01 it restores $c$ and $`G(x)`$. These equalities characterize the tails in both directions. All other incidences are excluded. See [Edges.lean](Edges.lean) for the symbolic proof for arbitrary $G$ satisfying $`G(0)=0`$.

| Condition | Endpoints besides $s$ | Required output |
|---|---|---|
| $`I(x)=0`$ | $`A_a`$ | $a$ |
| $`I(x)=1`$ and $`a=c`$ | $`B_b`$ | $b$ |
| $`I(x)=1`$ and $`a\ne c`$ | $`A_a,A_c,B_b`$ | Either bit independently on each print |

In the last row the second edge is detached and the two middle-tag vertices have opposite colours. Counting only the path from the source would miss them. Every promised assignment has just one other endpoint. The source path has length at most two, which is minimal for this obstruction. If its length were always one then on promise the first bit of $`S(0^m)`$ alone would answer in this format.

## The cheap rule

The ordinary Boolean formula

```math
(\neg I(x)\land a)\lor(I(x)\land b)
```

works throughout the promised part, with size $`O(n+l)`$ even charging both copies of the test separately. A DAG can reuse that test. The formula chooses $b$ on mixed prints. Selecting $a$ there also works by replacing the test with $`I(x)\land[a=c]`$. Every other assignment of mixed answers is allowed. On the slice $`a=b`$ even a single printed bit $a$ suffices, regardless of how hard it is to detect the second edge.

Two other slices will matter. Setting $`(a,b,c)=(0,1,0)`$ forces $I$ and setting $`(a,b,c)=(1,0,1)`$ forces its complement. Both slices contain only promised prints. These are **constant pins** of the physical colour entries. No rule has to notice which pins are used. For any graph with an edge, the empty set and the two ends of that edge give opposite required answers at the same pins.

For fixed $`K\gt2`$ if every table must have exactly $K$ arguments, add $`K-2`$ final registers with both proposals constantly zero. Use these as the extra names. Reproduce each varying rule only on the row block where these additional inputs are all zero, setting the other blocks to fixed zeros. Every mutual edge has these registers zero at both ends, so this leaves the listed graph unchanged apart from isolated vertices. The zero source is preserved. Reprint the indices at the new width. There is still only one free position per variable.
