# Delaying the return until the crossing is nearly fixed

In the [single-face model and notation](cone.md) put

```math
K=W-2,\qquad g=\lfloor W/16\rfloor,\qquad M=8g-6.
```

**Bound.** At least $`K+g`$ adaptive vertex probes are necessary, with arbitrary positions and no supplied face. The new part is a gain of $g$ over the one-way construction. A reader that presses the first path to a definite crossing can still miss the return. A reader that checks many possible turns pays for those checks before learning the crossing. Both completions have exactly one positive face and no other full face. This is a partial bound for the last-probe question.

## Geometry

Retain the left reference lift through $`x=W`$ and replace its right extension. With $`x=W+d`$ and $`0\le d\le W`$ use

```math
m_d=F-\lfloor d/2\rfloor,\qquad
B_d(y)=\min(r,\max(-r,\min(y-W+\lfloor d/2\rfloor,H-y-\lfloor d/2\rfloor))).
```

Here $`F=3W/2`$ and $`r=\min(W-d,y,H-y)`$. This agrees at the seam by upper clipping. The two affine pieces with floors have edge differences at most one, including on the diagonal. Clamping and taking minima preserve the bound. Take colours modulo three after adding two. The two stopping grids of [the first construction](cone.md) are still available, since at a stop on the seam the next column is unchanged at the rows used by the switch.

Take a path of the first construction reaching column $W$. On the right choose a turn distance
```math
D\in\{2g,2g+6,\ldots,M\}.
```
There are $g$ possible distances. Continue the lower path to $D$ at heights $i_d$ indexed by distance from the seam, with

```math
i_d\in I_d=[W/2+1,m_d-2],\qquad i_{d+1}\in\{i_d,i_d-1\}.
```

The lower switch subtracts $`2-(d\bmod2)`$. In the same columns a return path starts at $`j_D=m_D+1`$, moving left, staying or rising one at each step, with $`j_d\ge m_d+1`$. Thus

```math
j_d\le R_D(d)=F+1+D/2-d.
```

The upper switch adds $`2-(d\bmod2)`$. Include that switch down through distance zero or just through distance one. The two choices have their only full faces in columns of cells $`W-1`$ and $W$ respectively.

To see this, at $`0\le d\le D`$ the three rows surrounding either switch use the respective unclipped expressions. For the lower one the rows are between $`W/2`$ and $`m_d`$. For the upper one they are between $`m_d`$ and $`R_D(d)+1\le H-\lfloor d/2\rfloor`$. Here $`D+6\le W/2`$. No edge can have switches of both kinds, since the peak moves at most one and the same-column separation is at least three. The inside table of [Cone.lean](Cone.lean) applies unchanged below the peak and with colours negated above. The change of direction refers to the order of construction, with heights in **both** paths level or decreasing by one in increasing column order.

At the left end of the upper path, let the right column of the stopping strip have switch size $s$ at row $j$. Relative to the reference there the other vertices used by its incident triangles have values $0,1,-1$ at rows $`j,j-1,j+1`$ respectively. This includes column $`W-1`$ at $`j,j+1`$ when $`j\ge F+1`$, the only rows of that column needed. At $`s=2`$ the upper right face of the cell below row $j$ is positive. At $`s=1`$ the lower left face of the cell at row $j$ is positive. The other incident faces are nonfull in each case. See `returning` in [Bridge.lean](Bridge.lean).

## Joining to the unchanged columns

Set $`i=i_D`$ and $`\ell(y)=y-W+D/2`$. For columns at distances $`D+z`$, $`0\le z\le6`$, use the lift

```math
G_z(y)=\min(B_{D+z}(y),\max(\ell(y)+z-3,\ell(i)+i-2-y)).
```

At $`z=0`$ the lift is below $`B_D`$ by zero below $i$, two at $i$, three from $`i+1`$ through $`m_D`$, one at $`m_D+1`$ and zero thereafter. Thus the colours agree with the two switches. At $`z=6`$ it agrees with the reference everywhere. For the bottom clipping region use $`2i-W+D/2-2-y\ge-y`$. On the top and bottom boundaries the formula gives zero. The extra two affine pieces have absolute edge changes at most one. In particular the one with slope one in each coordinate is constant on the diagonal. Hence no full face occurs in this join. Continue with the reference beyond it.

For each $D$ mark all places where the join colours differ from the reference, **and** the sites on the upper path $`j_d=R_D(d)`$ for $`0\le d\lt D`$. For any choices of the lower path, these marked sets are pairwise disjoint. The joins have disjoint interiors and the upper paths have distinct heights at any shared distance. If $`E\ge D+6`$, the upper path from $E$ passes through the join for $D$ only at unchanged places. Indeed, at $`y=R_E(D+z)`$ the excess of $`\ell(y)+z-3`$ over the upper raw expression is $`E-D-1-\lceil z/2\rceil\ge0`$ for $`0\le z\le5`$. That row lies in the unclipped upper range. The scalar join identities and the disjointness calculation are checked in [Bridge.lean](Bridge.lean).

## Transcript

First run the [one-way adversary](cone.md) on the left through the seam. Count as $a$ the probes at possible path sites there, including any repetitions. Answer other requests with the fixed exterior or the reference. Count by $b$ the requests in $`I_d`$ at distances $`1\le d\le M`$ and by $c$ all remaining requests. Budget $`K+g-1`$.

If $`b+c\ge g`$ before or at the first time $`a+b=K-1`$, keep the initial rule forever. Then $`a\le K-1`$ throughout. If the threshold $`a+b=K-1`$ is never reached the same bound holds. In either case use the two original stops.

Otherwise, immediately after $`a+b=K-1`$ with $`b+c\lt g`$, the following choices are possible.

1. Choose a single surviving path all the way to distance $M$ that avoids every one of the $b$ probes. At least $`K-a=b+1`$ seam heights are reachable from the left. Work back from $`I_M`$ to $`I_0`$ avoiding the $b$ probes. From a nonempty eligible set $S$ at $d$ one may use $`I_{d-1}\cap(S\cup(S+1))`$ at the preceding layer before deleting that layer's probes. When the interval grows, $`\max S+1`$ is an extra height. When it stays fixed one retains at least $S$. The number missing never exceeds the number of deletions so far, at most $b$. All the intervals have more than $b$ entries. Hence at least one reachable seam height works.
2. Choose one of the $g$ turns with no earlier request in its marked set. This exists by disjointness, since none of the $a$ probes could hit a mark and $`b+c\lt g`$. Fix the lower path only through this turn and fix the join. At least the marked upper path works. Retain as forbidden every previous probe on a possible upper path strictly before $D$. There are at most $c$ such probes.
3. Maintain a nonempty family of upper paths through distance zero avoiding all forbidden sites. When asked for a potential upper site strictly before $D$, forbid it and answer with the reference if this leaves any path. Otherwise all paths use the site, so give its switched colour. All other labels are fixed.

The last rule never has to give a switched colour on the seam. At a step left the reachable nonempty set $S$ grows to $`S\cup(S+1)`$, gaining at least one site, and the moving lower cutoff discards at most $`m_{d-1}-m_d`$. Subtract forbidden sites as well. This inequality is `advance` in [Bridge.lean](Bridge.lean). Summation gives at least

```math
1+D/2-c-u
```

reachable seam sites after $u$ further probes. Since at most $`g-c`$ more probes are allowed, at least two sites are available before any of them. Choose any surviving upper path and compare the two stopping choices. They agree everywhere except the final unread switch on the seam. This also covers a reader stopping immediately at the change of rules.

## Size and tests

Store the paths by listing at most $`O(H)`$ pairs of coordinates. Membership, lift evaluation and fixed-modulus reduction have total cost $`O(HP)`$ bounded fan-in gates and $`O(HP\log(HP+1))`$ printed bits for $`P=\lceil\log_2(H+1)\rceil`$. This applies to each completion. It is polynomial for polynomial side lengths and can be exponential in coordinate length.

[Replay](bridge.py) checks 24 transcripts at $`W=576,1152`$, each using the full budget. They include early probes at all but one turn, upper rays, low entrances and the whole width of the original reachable interval one column left of the seam. There were 20 turns, 21,960 probes including 7,960 away from the seam, and two forced upper replies. Each completion was compared against every reply and scanned in full for signed faces, 48 grids and 318,504,960 triangles with multiplicity. The online argument, global geometry and representation size are hand proofs.
