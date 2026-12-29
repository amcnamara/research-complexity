# A successor bit can switch both sides of a conjunction

[Control](../../../../../../CONTROL.md) · [Earlier printed tests](https://github.com/amcnamara/research-complexity/blob/a88b85e1895c63454c88bb560c146370e79d0ade/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-crossings/sections.md#printed-variables) · [Finite edge equations](Guards.lean) · [Printed examples](switches.py)

**Additional hypothesis supplied on the full promise.** Take any two distinct free name bits $`i,j`$ from either map, and any free successor bit $k$ outside their rows. Write $`z_i,z_j,z_k`$ for their values. For either polarity of each literal, a setting of **only the remaining control pins** gives the colour

```math
(z_i\oplus a\oplus z_k)\land(z_j\oplus b\oplus z_k),\qquad a,b\in\{0,1\}.
\qquad (\mathrm{S})
```

This holds for every joint assignment of all the data pins. There are also settings giving the static signed conjunction (replace $`z_k`$ by zero), and every single projection. All graphs in these tests have exactly the edges of one path of four or five steps from zero. Thus even the smaller unique promise requires all the answers. No assumption on a mixed input is needed.

The [earlier tests](https://github.com/amcnamara/research-complexity/blob/a88b85e1895c63454c88bb560c146370e79d0ade/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-crossings/sections.md) supply both projections but reserve their two-bit and three-bit settings for successor data. They provide the clock, offset blocks and early observation used below. The additional step here is to make the *existence of the final edge* enforce two values simultaneously. The two values can be required on opposite ends of **one and the same** row. In particular the family allows a predecessor pair to change the accepted corner from $11$ to $00$ as a successor bit changes. For each fixed successor the requirement on those two predecessor bits is still just a signed conjunction.

## Print and available pins

Use the [one-based fixed-length convention](https://github.com/amcnamara/research-complexity/blob/a88b85e1895c63454c88bb560c146370e79d0ade/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-crossings/pins.md). At vertex width $m$ the name width is $`\ell=\lceil\log_2(m+1)\rceil`$ and the print length is $`N=2m(6+2\ell)`$ with arities, both names and truth tables. Coordinates 1 through 24 are for the colour, clock and guards. Reserve eight disjoint blocks of $`D=2^r`$ coordinates, numbered zero through seven, with first labels $`B+hD`$ for $`0\le h\le7`$. Here $`r\ge1`$, $B$ is a multiple of $D$, $`B\ge25`$ and $`B+8D-1\le m`$. Require at least three other coordinates. These other coordinates are data rows. The low $r$ bits of **both** names of every data row in each map are free. Thus the count per map is

```math
n=2r(m-24-8D).
```

The construction works with these parameters even at widths where the most significant name bit has very few legal settings. For example for $`m\ge64`$ take

```math
r=\max\{1,\ell-\lceil\log_2\ell\rceil-4\},\qquad B=D\lceil25/D\rceil .
```

When $`r=1`$ there is room since $`B=26`$. Otherwise $`D\le2^\ell/(16\ell)\le m/(8\ell)`$, and $`B\lt25+D`$. Thus $`m-24-8D\ge3`$ and all the blocks fit. In particular $`2n=N-O(m\log\ell)`$. For the [original layout](https://github.com/amcnamara/research-complexity/blob/a88b85e1895c63454c88bb560c146370e79d0ade/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-crossings/sections.md#printed-variables) one can instead keep its 30 reserved coordinates and eleven blocks, setting the surplus rows to zero. This supplies (S) with exactly its original data pins, at every width where that layout fits with at least three data rows.

Each name with a free offset refers to a whole aligned block selected by its fixed high bits. Blocks zero and seven have value zero everywhere. A data record using no bits reads these two blocks with OR. A record using one field reads a programmed block there and a zero block on the unused side, with OR and the names in increasing order. Two used fields read separate programmed blocks in increasing order with AND. All other unused records are zero. Auxiliary rows have arity at most two with names sorted and tables permuted accordingly. Each equation below reads the opposite vertex, with no evaluation of another output in the same step.

## Clock and the switch

For a proposed reciprocal edge write primed coordinates for the head and unprimed ones for the tail. Each primed left side specifies a row of $S$ and each unprimed one a row of $P$. The colour $c$ and five clock bits have equations

```math
\begin{aligned}
c'&=t_4,\quad c=0,\qquad t'_1=1,\quad t'_2=t_1,\\[0pt]
t'_j&=t_{j-1}\land t_{j-2}\quad(3\le j\le5),\\[0pt]
t_j&=t'_{j+1}\quad(1\le j\le4),\quad t_5=0.
\end{aligned}
```

The possible steps go from time $p$ to $`p+1`$, $`0\le p\le4`$, where the first $p$ clock bits are one. Indeed $`t_5=0`$ and $`t_j=t_j\land t_{j-1}`$ for $`2\le j\le4`$. These are the [earlier clock equations](https://github.com/amcnamara/research-complexity/blob/a88b85e1895c63454c88bb560c146370e79d0ade/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-crossings/sections.md#clock).

Use the row $E$ of $k$ for an [early observation](https://github.com/amcnamara/research-complexity/blob/a88b85e1895c63454c88bb560c146370e79d0ade/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-crossings/sections.md#holding-a-successor-observation-without-stray-edges). In the selected successor field use block one. At an offset whose requested bit is one put $`w'=1,\ w=t'_2`$ and otherwise put zeros. For a static test, use all zeros in this block and any third row for $E$. Write $`K=z_k`$ in the first case and $`K=0`$ in the second. The resulting $`E'=t_1 K`$ uses the convention that products are AND. The predecessor row at $E$ uses block two, all of whose positions have $`w'=t_2 E,\ w=t'_4 E'`$. Hence $`E=t_2 E`$.

For each literal $L$ of $E$ use four new coordinates as in the earlier observation.

```math
\begin{aligned}
a'&=t_2\land\neg u,&v&=a',&g'&=v\land L(E),&u&=g'\land\neg L(E'),\\[0pt]
v'&=t_1,&a&=t'_4,&u'&=0,&g&=t'_4\land L(E').
\end{aligned}
```

The local $a$ here is a guard coordinate. The first line forces $`u=t_2\land\neg u\land L(E)\land\neg L(E')`$. Together the two guards force $`E=t_2 E'`$ and each $`u=0`$. This yields $`E(p)=[p\ge2]K`$. At time $p$, $`v=[p\ge2]`$, $`a=[p\ge3]`$ and $`g=[p\ge3]L(K)`$. Each block-two bit has value $`[p\ge3]K`$. These formulas match the two ends of every consecutive pair of steps.

## Late values from either map

For each of the one or two rows $d$ selected by $`i,j`$, define $`A_d`$ as the conjunction of its requested successor literals, including their polarities and the XOR with $K$. Define $`B_d`$ the same way for its predecessor literals. Empty conjunctions have value one. The goal is

```math
d'=t_3 A_d,\qquad d=t_4 B_d .
```

Use blocks three and four for the successor contributions and five and six for the predecessor contributions. Within one map and one field, the offset fixes all requested low bits of that field. Consequently their conjunction after the signed shifts is a Boolean function $`L_z(K)`$ of just one bit, possibly constant. This covers two pins within one name. Use a different block per contributing field, combining two fields by the data row's AND. For an empty side use a single field with constant-one contribution. At most two blocks are needed per map since there are at most two selected pins and at most two rows.

For the successor contribution at offset $z$ put $`w'=t_2 L_z(E),\ w=t'_4 L_z(E')`$. These agree on a vertex value $`[p\ge3] L_z(K)`$ and yield the desired $`d'`$. For a predecessor contribution put $`w'=t_4 L_z(E),\ w=0`$. This yields the desired $d$ and vanishes at every vertex before time five. On the first four steps $`d=0`$. The fourth head already contains $`A_d`$.

## The two requirements on the final edge

For each such row introduce five guard coordinates $`h,w,u,g,v`$. Use the following equations, with disjoint coordinates for different rows.

```math
\begin{aligned}
h'&=t_4\land\neg h, & h&=h'\land\neg d',\\[0pt]
w'&=t_4\land\neg v, & u&=w',\\[0pt]
g'&=u\land\neg d, & v&=g',\\[0pt]
u'&=t_3,\quad v'=0,& w&=g=0 .
\end{aligned}
```

Eliminating the auxiliary values gives $`h=t_4\land\neg h\land\neg d'`$ and $`v=t_4\land\neg v\land\neg d`$. When $`t_4=0`$ both are zero. When $`t_4=1`$ both equations are consistent exactly when $`d=d'=1`$, again with $`h=v=0`$. The other values are then forced. In particular $u$ is one at time four, matching $`u'`$ on the preceding step. The coordinates $`h,w`$ can be one only at the fifth head. No extra row is needed to combine the tests. Existence of a reciprocal edge already takes the conjunction across all coordinates.

The first four steps are unique and consistent by the forced values above. On the fifth, every selected row must have $`A_d=B_d=1`$. This ensures the tail data agree with the fourth head, and all remaining coordinates are forced. If any condition fails, the guard equations exclude **every** possible edge at this time. Since every mutual edge has one of these clock steps, the full graph has exactly this one path and isolated words elsewhere. Its first tail is zero, $`P(0)=0`$ directly from the equations, and the first head is nonzero. Its last vertex is red exactly when the fifth edge exists. The same construction with just one requested literal and $`K=0`$ gives a projection. The reserved budget is $`1+5+8+2\cdot5=24`$ coordinates.

## Verification scope

[Guards.lean](Guards.lean) checks the clock classification and the two reduced guard systems with Lean 4.19.0 and no axioms. The derivation of those systems, width and path assembly are hand arguments. [switches.py](switches.py) changes the low name positions in actual zero-padded records, decodes them, and checks the specified edges, endpoint, strict source and colour for 10,752 settings at $`r=1`$ and 92,160 at $`r=2`$. The settings include every eligible pair, switch, sign and value at three data rows with a deterministic fill of the remaining pins. It also checks 753 widths at and adjacent to powers of two. The path test alone would miss an unrelated component. The all-edge argument above is needed independently.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gate-attribution
python3 -B -Werror "$d/switches.py"
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Guards.lean")
```
