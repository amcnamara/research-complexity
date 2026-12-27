# Why changing the order costs quadratic movement

This is an independent proof of the assigned statement for `tape-check-order`.
It uses **one label per physical tape interval for the entire run**. If too
many first-copy bits go to one interval, there is a separate counting
argument at the end of that copy. The expansion estimate below is weaker
than the classical spectral bound and has a short direct proof.

## Model and claim

For each $`m\ge1`$ the header $`1^m0`$ fixes the length $`N=4m+1`$.
Write $`k=\lfloor\sqrt{m/5}\rfloor`$ and $`p=k^2`$. The first $5p$ bits
of a seed form bundles of five. Within a bundle use ports numbered
zero through four. The bit at index $`5(ka+b)+j`$ goes to port $j$ of
the vertex $`T_j(a,b)`$ in the middle copy. On the grid
$`(\mathbb Z/k\mathbb Z)^2`$ the maps are

```math
\begin{aligned}
 T_0(a,b)&=(a,b),\\[0pt]
 T_1(a,b)&=(a+2b,b), & T_2(a,b)&=(a+2b+1,b),\\[0pt]
 T_3(a,b)&=(a,b+2a), & T_4(a,b)&=(a,b+2a+1).
\end{aligned}
```

Each map has an inverse by subtraction. The permutation $`P_m`$ fixes
the tail, and for $k=0$ it fixes everything. The data must equal
$`xP_m(x)x`$ for one binary seed $x$ of length $m$.

Use a fixed exact deterministic decider for the union of these words.
The separate binary input stays or advances and ends in a permanent
marker. The single initially blank two-way work tape has a fixed finite
alphabet. A transition sees the current symbols, can write its current
work cell and moves each head by at most one. There is no clock, supplied
length, reset, oracle or absolute addressing. One bit at halt decides
membership, including for malformed words.

For uniform $x$ let $T$ count all work moves from first arrival beyond
the header through halt. We prove that for some $`c,d\gt0`$ and all
sufficiently large $m$,

```math
 \Pr[T\le cN^2]\le 2^{-dm}.
```

The last sections give the all-input time bounds and explicit row and
column permutations. Only the lower bound needs large $m$. In that
argument use $`5p\le m\lt5(k+1)^2\le20p`$ and $`N\le81p`$.

## A direct estimate for the four shears

Use the mean square norm on the grid and let $f$ be any mean-zero
function. Put

```math
 V=\lVert f\rVert_2^2,\qquad
 D_j=\lVert f\circ T_j-f\rVert_2^2,\qquad D=\sum_{j=1}^4 D_j .
```

**Claim.** $`V\le28D`$ for every modulus $`k\ge1`$.

Expand $f$ in the characters $`\exp(2\pi i(xa+yb)/k)`$. These form an
orthonormal basis by summing geometric progressions. Write $`a_z`$ for
the coefficient at frequency $z=(x,y)$ with centered integer representatives
of the residues. Zero has coefficient zero. The energies of unit translations
in the two coordinates sum to at most $2D$. Indeed, compare $`f\circ T_1`$
with $`f\circ T_2`$ using the bijection $`T_1`$, and do the same for
$`T_3,T_4`$. In each comparison insert $f$ and use the squared triangle
bound. The same sum in the frequency basis is

```math
 \sum_z |a_z|^2\left(4\sin^2(\pi x/k)+4\sin^2(\pi y/k)\right).
```

Call a nonzero frequency small when $`8\max(|x|,|y|)\le k`$.
Outside this square the multiplier is at least
$`4\sin^2(\pi/8)=2-\sqrt2\gt1/2`$. The mass $G$ on small frequencies
therefore satisfies $`V-G\le4D`$.

Give each small frequency two images, one for each choice of sign.

```math
 (x,y)\longmapsto
 \begin{cases}
 (x,y\pm2x)& |x|\ge |y|,\\[0pt]
 (x\pm2y,y)& |x|\lt |y|.
 \end{cases}
```

The first pair lands in the region where the second coordinate is at
least as large in absolute value as the first. The second pair lands
where the first is strictly larger. Within each region the unchanged
coordinate and the sign of the new coordinate relative to it recover
the branch and the original point. Nothing wraps since every output
coordinate has magnitude at most $`3k/8`$. Thus **all** images are
distinct modulo $k$, including on the diagonals. This is
`OrderReview.two_images` in [Order.lean](Order.lean).

Each transformation on frequencies is a transpose of a linear shear
$`T_1,T_3`$ or its inverse. For any such transpose $S$ the sum of
$`|a_z-a_{Sz}|^2`$ over all frequencies equals the corresponding $`D_j`$
by orthogonality and reindexing. Inverting a permutation preserves that
sum. Consequently the sum over the selected pairs of source and image
is at most $`2(D_1+D_3)`$. Apply
$`|a|^2\le(3/2)|b|^2+3|a-b|^2`$ to each pair. Distinctness gives

```math
 2G\le(3/2)V+6D,\qquad
 2V\le(3/2)V+14D .
```

This proves the claim. It uses no primality or simplicity of the graph.

## What the order forces for many labels

Give each data position an arbitrary label. Let $`A(v,j),B(v,j)`$ be
the labels at physical vertex $v$, port $j$, in the first and middle
copies. Write $`C(v)=A(v,0)`$. Suppose no color of $C$ occurs more
than $p/2$ times. Define three counts.

* $E$ counts forward pairs $`(v,j)`$ with $`1\le j\le4`$ and
  $`C(v)\ne C(T_jv)`$.
* $R$ counts adjacent changes **inside** first and middle bundles.
* $F$ counts ports $`(v,j)`$ with $`0\le j\le4`$ and
  $`A(v,j)\ne B(T_jv,j)`$.

Sum the preceding estimate over the centered indicators of the colors.
If the proportions are $`u_i`$, total variance is
$`1-\sum_i u_i^2\ge1/2`$. Every differently colored forward pair
contributes twice to the summed energy before normalization. Hence
$`1/2\le 28(2E/p)`$.

To compare $E$ with $R,F$, start at the source's port zero, walk along
its bundle to port $j$, follow the actual matching pair, walk back to
port zero of that middle bundle and use its identity match. A change
of endpoint color requires at least one discrepancy. For each fixed
nonzero port, destinations form a permutation. Each inner bundle change
is used at most four times, as is each identity mismatch. Each nonzero
mismatch is used once. Thus

```math
 p\le112 E\le448(R+F).
```

The second inequality follows from `OrderReview.order`. Neither the
third copy nor the tail needs to be charged.

## A single record through halt

On a legal input the machine must inspect the endmarker. Otherwise one
extra binary symbol would give the same acceptance at an impossible
length for this header. Immediately after advancing off the delimiter,
before testing the first data bit, the full configuration is common to
all seeds at this $m$. Use that work position as origin. This allows
even very long header processing.

Let $g$ be a fixed positive bit width for encoding a work symbol, and
$q$ the number of states including halts. Set

```math
 w=\lfloor p/(8g)\rfloor,\qquad r=\lfloor\beta p\rfloor
```

for a small fixed $`\beta\gt0`$ to be chosen. Consider runs with
$`T\le wr`$. Cut the tape into intervals of $w$ cells. Each unit
move crosses a boundary in exactly one of the $w$ possible shifts.
Choose a shift with at most $r$ crossings over the **whole** charged
run. Number the tile containing the origin zero and the others in order.

Save the shift and, for every crossing, the direction, new control,
number of data bits consumed and symbol at that new index, including
the marker. Also save the following data at the instant the first
copy ends, before any test of the middle copy.

* The number of crossings so far, including a crossing on the last
  advance of the first copy.
* The control and work position relative to the origin, within $wr$
  of it.

Input indices are nondecreasing from zero to $3m$. Including all these
choices, the number $U$ of records satisfies

```math
 U\le w(r+1)^2 q(2wr+1)(6q)^r\binom{3m+r}{r}.
```

Indeed for each crossing count up to $r$ the weakly increasing index
lists are counted by combinations with repetitions. The factor $6q$
allows two directions and three possible input symbols per state.
Elapsed times and durations of stays cost nothing. Since $`3m\le60p`$,

```math
 \limsup_{m\to\infty}\frac{\log_2 U}{p}
 \le\beta\log_2\!\left(6qe(1+60/\beta)\right).
```

Choose $`\beta\le1/1792`$ so small that this upper bound is strictly
below $`1/1792`$. Eventually $`\log_2 U\le p/1792`$.

Give each bit the label of the tile where the transition **advancing
past it** starts. The record determines these labels. Between crossing
events, consecutive consumed bits belong to the current tile, including
any bit advanced over on its departure step. Empty intervals are allowed.
There are at most $r$ label changes in the entire data stream.

## Two cases for a fixed record

**Concentration.** Suppose one tile handles more than half the first
ports numbered zero. Choose it from the record. Encode the seed by the
first-copy bits assigned elsewhere and this one tile's contents at the
instant the first copy ends. For the fixed record this costs at most
$`m-p/2+gw\le m-3p/8`$ bits, with the integer counts understood.

To see injectivity, two seeds with the same code leave every other tile
identical at that instant. In each visit to another tile, all positions
advanced past there are in the code. If the visit also reads a position
which it leaves unconsumed, the crossing record supplies that symbol.
A visit ending at the first-copy cut reaches a fresh position by an
advance. Every tile starts with common contents. At reentry its head
location and control are fixed by the crossing, and only its own earlier
visits could have changed it. Thus determinism gives the same exterior
contents by induction. The saved tile, head and control now give the
same complete configuration. Feeding both machines the continuation
of one seed would yield the same acceptance, impossible for two
different first copies because the last copy must match. This step
requires exactness on malformed words as well.

**Dispersion.** Otherwise the label estimate applies and $`R\le r`$.
Thus $`F\ge p/448-r\ge3p/1792`$. Each of these $F$ seed bits must be
constant among all runs with this record.

Indeed, select one legal donor run per tile and take from it all the
input bits assigned to that tile. Reproduce its visits, including the
steps that cross out. The entry tile, position and state agree. The
departing step writes only its old cell. While a tile is absent its
contents are unchanged, so it resumes with the right contents at
every return. The input positions advanced past in a visit have its
donor's values. A read on a position still held on exit agrees by the
saved arrival symbol, even across arbitrarily many empty visits.
The last visit reaches the permanent marker or starts there. The
pasted run accepts. This argument also covers work done entirely on
the endmarker. If a mismatched pair varied, choosing different donors
for its two tiles could make the copies disagree. The resulting input
would have the same header and length and would have to be rejected.

Each record therefore contains at most $`2^{m-3p/1792}`$ seeds in
either case. Taking the union gives

```math
 \Pr[T\le wr]\le 2^{-2p/1792}\le 2^{-m/17920}.
```

For all large $m$, $`w\ge p/(16g)`$ and $`r\ge\beta p/2`$.
One may take $`c=\beta/(32g\cdot81^2)`$ and $`d=1/17920`$.
No comparison deadline was imposed.

## Time bounds including malformed input

While reading the initial ones, allocate one work cell per one, marking
the first. Reject zero ones or an endmarker before the delimiter. At the
delimiter finish the right boundary and rewind by ordinary unit moves,
holding input as necessary. The marked workspace now has $m$ data cells.
Use three tracks and bounded sweeps, rejecting any early marker or any
extra bit after the third block. For identity use forward sweeps, with
work-head returns. For reversal, scan the second track backward while
reading the middle block. A final comparison then tests equality in
either control. All of this costs linear time in the actual input length.
The general order can store all three tracks forward.

Use a constant number of additional tracks for flags, unary counters
and a scratch copy. To find the grid, extend a marked prefix by
$`5(2i+1)`$ cells at trial $i$ starting at zero, keeping its previous
endpoint until success. Stop on the first overflow. The sum through
$k$ successful trials is $`5k^2`$. Even including a final trial, there
are $O(m)$ unit extensions. Each takes a bounded number of full sweeps
by maintaining the current cell and unary tallies. Resetting counters
within the same budget suffices. Flag each fifth cell of the core and
each row of $k$ such bundles with the same method. For $k=0$ skip the
grid operations.

On the scratch track select in turn each column $b$ and then each
row $a$. The column flag starts on the first bundle of each row and
advances one bundle per new column. A row can be selected between
consecutive boundary flags. Rotate column ports one and two down by
$2b$ and $2b+1$ units respectively. Rotate row ports three and four
right by $2a$ and $2a+1$ units. In a unit rotation collect the last
selected value in one sweep, then carry and replace in a forward sweep.
The five positions in a bundle need only a finite phase counter.
A unary line index provides two repetitions per unit plus the extra
one on the indicated ports. Copying or consuming each tally unit also
takes at most a bounded number of sweeps. In total there are

```math
 2\sum_{i=0}^{k-1}(4i+1)=4k^2-2k
```

unit rotations. This is exactly the forward placement. The other cells
stay fixed. Compare scratch to the middle and the first track to the
last. The algorithm uses $`O(m^2)`$ steps after parsing, hence
$`O(N^2)`$ on every input of actual length $N$, including failed parses.
Finite tracks can be combined in one fixed alphabet. No action requires
length advice, a jump or a free reset.

## Explicit permutations of entire matrices

Fix $m$, a data cut $`0\le t\le3m`$ and an arbitrary permutation $P$
on a block of $m$ coordinates. For arbitrary data blocks $a,b,c$ send
the triple to the following input of the identity test.

```math
 \begin{cases}
 (a,P^{-1}b,c) & t\le m\ \text{or}\ t\ge 2m,\\[0pt]
 (Pa,b,Pc) & m\lt t\lt 2m .
 \end{cases}
```

Its three components are equal exactly when $b=Pa$ and $c=a$.
Every moved block is wholly on one side of the cut. The maps therefore
factor into independent permutations of all prefix strings and all
suffix strings. This includes the empty side and every zero row and
column. Compose through identity to compare any two of the three orders.

For a side of length $s$, the number of nonzero indices is
$`2^{\min(s,m)}`$ and each such index has degree
$`2^{m-\min(s,m)}`$. Indeed a short side comes from the first or last
copy, and a longer one contains a whole outer copy. The permutations
may depend on the cut. Equality of the individual matrices under this
equivalence thus allows both linear and quadratic time in the same
machine model.
