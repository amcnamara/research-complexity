# One graph and one involution for every failed placement

Use [the full address and truthful bits](table.md#inputs-and-cost). Number comparisons by the [Lean table](Cover.lean), starting at zero. For arbitrarily large vertex lengths $m$ there is **one** valid graph of locality eleven and **one** change of its address with the following property. For every placement missing a row, every exact deterministic fixed sequence on that description satisfies

```math
D+\log_2 w=\Omega(m).
\qquad (1)
```

Here $D$ counts distinct repeated physical positions, regardless of multiplicity. The change is a linear involution with at most **two** inputs per output, extended by identity on every suffix. Hence even selecting the layout after both the graph and the address change are known cannot avoid the test. For a single prescribed failed row, locality six suffices. All endpoints are blue.

The construction below gives the actual words. [The cut argument](cuts.md) proves (1) and supplies the auxiliary graphs. [recipes.py](recipes.py) implements the proposals and checks the differences at the level of the 144 true observations.

## Data and change of coordinates

Use an auxiliary bipartite graph on $n$ vertices with $`f=O(n)`$ edges. Write $`L(x)_e=x_u`$, $`R(x)_e=x_v`$ for the left and right coordinates at $`e=(u,v)`$, and $`\delta x=L(x)\oplus R(x)`$. Parallel edges may have separate positions. Write the vertex fields in decreasing significance as

```math
(c,g,r,s,U,W,Z,Q,T,h),\qquad
(1,1,5,1,n,f,f,n,f,3)\text{ bits},\qquad m=11+2n+3f .
```

Here $c$ is the colour, $r$ the comparison number, $s$ a band and $h$ the tag. All tested tile indices have $`c=0,g=1,h=4`$. Assign actual corners
$`X=A+16i+a,\ Y=1+16j+b`$ with the specified [type and selector](table.md#interior-comparisons). Both indices are below $N$. They lie well inside the array by the two leading bits. The low padding of $A$ leaves all the payload bits intact and $`1+b=16`$ carries only into tag four. Thus the positions of $`U,W,Z,Q,T`$ in the fields shifted by four are literal address bits, for every type.

On the **entire** word cube change just these fields, using stars for physical fields. For example $`X_U`$ means read the $U$ positions of the horizontal coordinate shifted down by four, without any decoding or promise test.

```math
\begin{aligned}
Y_U^*&=Y_U\oplus X_U, & Y_W^*&=Y_W\oplus X_W, & Y_Q^*&=Y_Q\oplus X_Q,\\[0pt]
X_T^*&=X_T\oplus L(X_Q), & Y_T^*&=Y_T\oplus R(X_Q).
\end{aligned}
```

No changed bit is a control. This proves the involution and both row bounds, and zero and the first bit are fixed. A high-degree vertex can supply linearly many controls. Nothing is appended by the change. In each test below the only varying physical slots are one copy each of $`x\in\{0,1\}^n`$ and $`z\in\{0,1\}^f`$. Call $`z=\delta x`$ consistency.

## Local proposals

Copy any field without an explicit update. For $`c=0,g=0`$ set the low tag bit to one in the successor, zero in the predecessor. At the source the payload rules below have no effect, so $`S(0)=1,P(1)=P(0)=0`$. For $`c=0,g=1`$ implement the tag or band arrows below. A tag arrow $`u\to v`$ means the successor changes tag $`4+u`$ to $`4+v`$ and the predecessor does the reverse at $`4+v`$. Unassigned directions keep their tag. Each list is injective as a partial map. For $`c=1`$ keep tag and band. Modes 26 through 31 have no special rules.

The $W$ and $Z$ rules depend on the mode and tag even outside the blue test part. They never change a colour, component bit $g$ or mode. At a red tag at least one direction copies everything, so only a loop can be mutual. Extra blue components cause no promise issue. Directions that keep their own tag cannot match a different tag. Discard loops for routing.

### Eighteen tests by one conditional arrow

Use $`s=0,\ U=x,\ W=z,\ Z=Q=T=0`$ at both tile indices. The physical variables are $`X_U,X_W`$. Print all common arrows and the additional arrow in both maps. Only at its tail, in the successor, overwrite $W$ by $`\delta U`$. The predecessor copies $W$ throughout. The additional arrow is mutual exactly for consistency. In the other case neither of its putative ends at this payload can acquire a substitute via the overwrite, since a mutual predecessor would have to preserve $W$. Common arrows remain mutual. Offsets $`-2,2`$ are already outside the local three indices.

| Row | Type | Common | Additional | Full at consistency |
|---:|---|---|---|---|
| 0 | $B$ | | $`-2\to0`$ | yes |
| 1 | $B$ | $`-1\to1`$ | $`-2\to0`$ | yes |
| 3 | $L$ | $`-1\to1,0\to-2`$ | $`-2\to0`$ | no |
| 4 | $T$ | $`1\to0`$ | $`0\to1`$ | no |
| 6 | $R$ | $`-2\to1`$ | $`0\to2`$ | yes |
| 7 | $R$ | | $`0\to2`$ | yes |
| 8 | $T$ | | $`2\to0`$ | yes |
| 9 | $T$ | $`1\to-2`$ | $`2\to0`$ | yes |
| 11 | $R$ | $`0\to1`$ | $`1\to0`$ | no |
| 12 | $B$ | $`-2\to0,1\to-1`$ | $`0\to-2`$ | no |
| 14 | $L$ | $`1\to-1`$ | $`0\to-2`$ | yes |
| 15 | $L$ | | $`0\to-2`$ | yes |
| 16 | $B$ | | $`-1\to0`$ | yes |
| 17 | $L$ | | $`0\to-1`$ | yes |
| 18 | $R$ | | $`0\to1`$ | yes |
| 19 | $T$ | | $`1\to0`$ | yes |
| 22 | $L$ | $`0\to-2`$ | $`-2\to0`$ | no |
| 23 | $B$ | $`-2\to0`$ | $`0\to-2`$ | no |

### Four tests by moving the mate

Again take equal indices with $`U=x,W=z`$, now with $`Z=\mathbf1`$ and $`s=Q=T=0`$. In modes 21 and 25 use type $T$ and arrow $`1\to0`$. Add $`2\to-1`$ only in mode 21. In the successor at tags five and seven set $`Z=\neg(W\oplus\delta U)`$ bitwise. In the predecessor at tags four and six set $`Z=\mathbf1`$. Elsewhere copy $Z$. These tag tests need only the high and low tag bits.

The only mutual edge on the moving pair starts at tag five with $`Z=\mathbf1`$ and ends at tag four with $`Z=\neg(z\oplus\delta x)`$, for each choice of the other fields in this component. At consistency the middle receives its entry. Otherwise the actual head is strictly below the three-index window because a bit above the tag has decreased. The middle no longer receives an entry from any alternative tail. The common arrow, when present, still goes from tag six to tag three at $`Z=\mathbf1`$. The extra reset at tag six is in its unused direction. Tag seven can only produce a loop or isolation.

Modes 20 and 24 use type $R$ and reverse these two recipes respectively, exchanging predecessor and successor on the tag arrows and $Z$ rules. Thus $`0\to1`$ becomes a lower remote tail entering tag five when consistency fails. Mode 20 retains $`-1\to2`$. The source convention at $`g=0`$ is unchanged. All four modes are full exactly at consistency.

### Four tests by crossing the diagonal

Use only tag four for the band arrows. For each payload pair the two bands, directing them from zero to one for $R,B$ and one to zero for $T,L$. Thus each vertex on the starting band proposes its partner as successor and the partner proposes it back as predecessor. Keep the other directions fixed.

Both tested indices use the same band $s$ from the table, with $`U=W=Z=0,\ Q=x`$. In the horizontal and vertical indices set the last payload fields to

```math
X_T=z\oplus L(x),\qquad Y_T=R(x).
```

The only varying physical slots are now $`X_Q=x,X_T^*=z`$. Both $`Y_Q^*,Y_T^*`$ vanish. The indices coincide exactly at consistency. Otherwise their distance is at least eight. Use only the indicated order for a no word.

| Row | Type | Band | No order | Support at yes | Symmetric difference |
|---:|---|---:|---|---|---|
| 2 | $T$ | 0 | $`i\lt j`$ | $`74,77`$ | $`33,34`$ |
| 5 | $L$ | 0 | $`i\lt j`$ | $`137,138`$ | $`42,45`$ |
| 10 | $B$ | 1 | $`i\gt j`$ | $`6,9`$ | $`101,102`$ |
| 13 | $R$ | 0 | $`i\gt j`$ | $`69,70`$ | $`110,113`$ |

For example in mode 13 the row at $j$ starts to the left of $i$ and goes to the higher band, so the middle sees a straight horizontal crossing. The local columns have no incoming arrows. Mode 5 reverses this direction. For modes 10 and 2 the column at $i$ comes from the other band and reaches the diagonal only after traversing row $j$. The adjacent rows or columns with tags three and five never carry another route. The nearest possible turn is outside this window. At consistency the same side is active alone. The wrong order is deliberately left out of the comparison.

## All supplied labels and cost

In each row the two indicated patterns have opposite membership and the symmetric difference of their true shell words is **exactly** that row. This is a finite substitution in [the port rule](https://github.com/amcnamara/research-complexity/blob/bc0d2b9b7b74a50442873a4890338c38ac7cb78e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-simplex/geometry.md#the-directed-grid) and [tile filling](https://github.com/amcnamara/research-complexity/blob/bc0d2b9b7b74a50442873a4890338c38ac7cb78e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-simplex/geometry.md#filling-a-tile). Compute the predecessor of each of the three columns and successor of each of the three rows, with absent directions replaced by self. Take the two seam marks of each active side, fill the tiles and read all 72 positions. [recipes.py](recipes.py) performs this directly from mutual proposals, including both signs and both values of the consistency test. The descriptions above show why the offsets, remote directions and hence the two label words are independent of $m,x,z$ once the case is specified. Any subset missing the row therefore has a single truthful suffix throughout the two cases, even if every bit outside the row is supplied. In a through mode nothing requires an answer on the third case with that suffix.

Tag outputs use at most $`2+5+3`$ names. Band updates may also read the old band. Each $W$ bit uses at most five mode bits, three tag bits, the old bit and two $U$ bits. Each $Z$ bit uses at most five mode bits, two tag bits, that $Z$ bit, its $W$ bit and two $U$ bits. The maximum is eleven. Hardwiring the mode saves five names for one prescribed row. The proposal and recoding descriptions and actual labeller have the [charged sizes](table.md#inputs-and-cost). The auxiliary graph is part of the wiring. There is no evaluation of the global consistency predicate inside a single proposal output.
