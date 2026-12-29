# Supplying a public triangle at high signed margin

The [earlier grid comparison](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/boxes.md) routes a graph to constant boxes and uses three copies when a face must be supplied. We track all its faces and generalize the number of copies. The coverage cost of the two extra faces can be bounded independently of this number. The direction here is **from** common endpoint colour **to** a box decision with a relative margin.

## Graph and placement

Take explicit Boolean predecessor and successor proposals on $`a\ge1`$ bits with label circuit $F$ and combined gate count $f$. Use mutual arcs only. Vertex zero has its predecessor equal to itself, a distinct successor and a mutual edge to that successor. All other endpoints have label $b$. An endpoint has exactly one actual incidence, with a loop supplying both. There are $`V=2^a`$ vertices. Let $p$ count sinks, $n$ count sources other than zero and $`E=p+n`$. Every arc has one head and one tail, so $`p=n+1`$ and $`E\ge1`$ is odd.

Use [the constant-box placement](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/boxes.md#place-a-labelled-graph-on-constant-boxes) with the [fixed exterior and diagonal](coverage.md). Here are the details relevant to population, side and cost.

* With $`S=36`$ and $`t=2V+2`$, give each $`v\ne0`$ two adjacent bottom boxes in half $`s(v)=F(v)\oplus[v\text{ is a source}]`$. Their global column indices are $`c(v)=2v+s(v)(t+2)`$ and $`c(v)+1`$ for the incoming and outgoing tracks, respectively. Give zero only outgoing column $`t-1`$. Its inlet is a rectangle across columns $`t-1,t`$. An isolated vertex needs no ports. A transit vertex joins its two bottom boxes by one edge. Each endpoint has exactly one used bottom box.
* Run a mutual arc $`u\to v`$ up the outgoing column of $u$, horizontally on row $`u+1`$, and down the incoming column of $v$. Distinct horizontal routes have distinct rows. No other path turns at a turn, and no column of a vertical track is shared with a different vertical track. At a crossing of two through routes, turn each entrance to the adjacent exit. Connectivity may change. The set of entrances, exits and endpoint boxes does not change.
* Use the middle unit edge on each used side, offsets $`17,18`$ in increasing coordinate order. Read an incoming port as $`01`$ in counterclockwise boundary order and an outgoing port as $`10`$. Use $2$ elsewhere on the perimeter. Empty tiles are constant $2$. A one-port tile has interior $2$, with exactly one full triangle incident to the port. It is positive for incoming and negative for outgoing.
* A two-port transit tile contributes zero full triangles. Carry the last binary label forward around the perimeter in a separate cyclic word. It changes only across the ports, since the two port orders are opposite. Copy this word to the first interior ring by nearest-side projection and fill deeper vertices with zero. At a tie the two nearby projections agree since changes are far from the corner. Any full face would need a perimeter $2$. In a boundary cell containing it, the projected side has no change, and all binary labels agree. At a corner cell three vertices are $2$. The same rule works at the inlet of size $`72\times36`$, using bottom offsets $`35,36`$ and top offsets $`17,18`$ with labels $`01`$ in increasing horizontal order. The internal seam of that rectangle contributes no full face.
* At a crossing subdivide the tile into nine tiles of side $`12`$. For each adjacent entrance-exit pair use the two middle side tiles and their shared corner tile. The two paths use opposite corners, all six tiles are disjoint, and their port offsets $`5,6`$ within the middle tile give $`17,18`$ on the outer side. Apply the transit rule along these paths. The other three tiles are blank. The crossings also contribute zero full triangles.

Consequently the $p$ sinks each give one positive face in half $b$. The $n$ other sources each give one negative face in half $`1-b`$. No path length or crossing count appears in the full population. Every occupied box is charged and the charges agree in sign per half. The right sum is $`d_0=p`$ if $`b=1`$ and $`d_0=-n`$ if $`b=0`$. This yields $E$ unanimous signed votes and radius zero. The literal halves can differ.

**Printed cost.** The tile coordinates determine at most one column owner after removing the half offset and dividing by two. Check the resulting vertex and its side, and use the local predecessor or successor to get the height of a vertical route. Positive row $j$ has at most the horizontal arc with tail $`j-1`$, which can be tested directly. All arc and source tests check mutuality using a constant number of evaluations of the proposals. A constant table describes the labels for each tile state. Use either consistent tile at a shared vertex. Division by 36 uses a constant-size remainder per bit. There are $`O(f+a)`$ two-input gates with the geometry constants, and $`O((f+a)\log(f+a+2))`$ bits including indices. No traversal of a connection is performed in producing the description.

## Replication with a single external source

For $`h\ge2`$ let $`J=2^h-1=2k+1`$. Add an $h$-bit high tag, keeping the low $a$ bits for the vertex. Tags $`0,\ldots,J-1`$ are active. Use the original proposals at even tags, swap them at odd tags and loop the entire unused tag $J$. Copy $F$ on the low bits. For each odd active tag $i$, add the arc

```math
 (i,0)\longrightarrow (i+1,0).
```

To do so override the first vertex's successor and the second one's predecessor. Each previously pointed to itself by the original zero-source condition, with no mutual arc at that incidence. The two new proposals are reciprocal and no other proposals change. This works also when there are nonmutual proposals into a zero. The pairs cover exactly the active zeros other than the original. Those zeros become transit vertices, leaving $`(0,0)`$ as the distinguished source.

Every original nonzero endpoint now has $`k+1`$ copies of the same orientation and $k$ with reversed orientation. Every other original nonzero vertex still has zero or two incidences in each active copy. Use the placement above with $`V'=2^hV`$ and $`t'=2V'+2`$. In particular use the **new** orientation to determine the half. The numbers of true positive and negative faces are

```math
 p'=(k+1)p+kn,\qquad n'=(k+1)n+kp.
```

Thus $`p'=n'+1`$, $`n'\ge1`$ and $`p'+n'=JE`$. Both halves contain a charged box for either answer. Reversing the orientation changes both the sign and the assigned half, preserving the vote. The right sum is

```math
 d'=(k+1)d_0-k(1-d_0)=Jd_0-k .
```

For $`d_0\le0`$ it is at most $`-k`$, and for $`d_0\ge1`$ at least $`k+1`$. In particular both half sums are nonzero even at the two closest thresholds.

## The public answer and its two votes

Bottom box $`(t'+2,0)`$ is blank. It would be an incoming column of vertex zero on the right, but zero uses only the inlet. In that box set the vertices at local offsets $`(16,16),(17,17)`$ to $`0,1`$ respectively. The two triangles at their diagonal have words $`021,012`$ on the right. They form one isolated component with opposite signs and opposite votes. No perimeter or charge changes, and no other face can contain both markings. Supply the first triangle. Its address, labels and incident component are public, including for inputs where this vote is wrong.

The extra box is occupied and neutral. Take **any** original nonzero endpoint. It exists by $`p=n+1`$. Its copies at tags zero and one have opposite orientations, so one is in a charged box on the right. Its vertex number $`v'`$ is less than $`2V`$. Its column is $`t'+2+2v'+u`$ with $`u\in\{0,1\}`$ and its row is zero. Thus the required Chebyshev radius is at most $`4V-1`$, independent of $h$. No endpoint need be found to print that radius. All other occupied boxes cover themselves. One can use any allowed $R$ from $`4V-1`$ to $`t'-1`$, including the maximum.

Counting the public component gives the exact totals

```math
 T'=JE+2,\qquad V_b'=JE+1,\qquad V_{1-b}'=1,\qquad
 \mu'=\frac{JE}{JE+2}. \qquad (1)
```

The worst case is $`E=1`$. For a rational target $`a_0/b_0\lt1`$ with $`0\lt a_0\lt b_0`$ it suffices to take $`(b_0-a_0)J\ge2a_0`$. In particular three copies give at least $`3/5`$, and any fixed margin strictly less than one uses a constant tag width. Requiring unanimity would invalidate the added pair.

## Length and radius together

The two tagged proposals compare the tag with constants, test for vertex zero and conditionally swap the original outputs and increment or decrement the tag. These tests and selections need $`O(f+a+h)`$ gates in all, including labels. The grid labeller uses a constant number of these evaluations, so it too has $`O(f+a+h)`$ gates. In the [explicit gate format](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/maps.md#inputs-and-conventions) the two widths are $`\ell(72t')`$ and $`\ell(36t')`$, the geometry header encodes $`36,t',R`$, and the public answer adds the sum of the widths plus one. Thus

```math
 N'=O((f+a+h)\log(f+a+h+2)).
```

All constants and indices can be printed uniformly in this size up to polynomial overhead. For the [control](../../../../../../CONTROL.md) at fixed locality 12, a constant number of gates per output truth table suffices, giving $`f=O(a)`$. Choosing $h$ a positive constant multiple of $a$ gives linear overhead in the original fully padded fixed-width **printed length** up to a fixed factor, because that length already includes $`\Theta(a\log(a+2))`$ wiring bits. Meanwhile the deficit in (1) is at most $`2/(2^h+1)`$.

For any fixed $`\beta\gt0`$, take $h$ a sufficiently large integer multiple of $`a+2`$. Then $`4V-1\le(t')^\beta`$. This proves the same hardness under the additional upper bound $`R\le(t')^\beta`$ when the integer radius is a field we may set. It also gives $`\mu'\ge1-2^{-(N')^\alpha}`$ for any fixed rational $`0\lt\alpha\lt1`$ and all sufficiently large $a$, since $`(N')^\alpha=o(h)`$. Increase the multiplier for the finitely many smaller sizes. This does not cover every superpolynomial radius cap.

The same reduction works even if the radius field must satisfy $`R\le 2^{(\log_2 t')^\delta}`$ for a fixed $`\delta\gt0`$. Choose an integer $`j\ge1`$ with $`j\delta\ge1`$ and use $`h=(a+2)^j`$ up to a fixed multiplier. Since $`\log_2 t'\ge h`$ we have

```math
 R=4V-1\lt2^{a+2}\le2^{h^\delta}\le 2^{(\log_2 t')^\delta}.
```

The printed length grows to $`O((a+2)^j\log(a+2))`$ for the control. Still $`(N')^\alpha=o(h)`$, so the near-unanimity bound survives this extra restriction. This use of larger tags gives polynomial overhead, which can exceed the linear cost for the unrestricted radius.

## Replay

[Copies.lean](Copies.lean) proves the pairing of active zero tags, the count and right-sum formulas, the margin inequality and the distance bound given the numerical hypotheses. Its five printed declarations use at most `propext`, `Classical.choice` and `Quot.sound`. The placement and uniform circuit costs are hand arguments.

[copies.py](copies.py) checks the proposal overrides on all 3,072 legal raw proposal pairs on four vertices at tag widths 2, 3 and 5. For actual layouts it uses the [pinned tile replay](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/routing.py) via `git show`. This inspects the 25 tile states and the double-width inlet once and caches the tile outputs. For every partial injection on four vertices with the prescribed source, both common bits and tag widths 2 and 3, the test checks the unpatched ports and faces, verifies the blank site, counts the two inserted faces, and checks the distance to a charged box. The 156 layouts had 13,364 crossing tiles and 1,332 full faces including the spare pairs. These tests are finite, with no independent review implied. Run from the root with the built sibling Mathlib and the cited Git object available.

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-box-margin
python3 -B "$ticket/copies.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  ~/.elan/bin/lean --threads=1 "../$ticket/Copies.lean"
)
```
