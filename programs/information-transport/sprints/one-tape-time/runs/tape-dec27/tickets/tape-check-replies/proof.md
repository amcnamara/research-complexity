# Checking just the first submission of each visit

This is an alternative proof of the deterministic joint bound. It uses
the parent's idea of multiplying tests of the recorded replies. It
allows overlapping sets of inputs and charges the first submission
of a visit even when that call is local. There is no need to record
whether the final unfinished word will be submitted.

Fix the machine in the question. The two component bits of each
input pair are independent and fair, as are different pairs. The
required bit on every input is

```math
 F=z^{\mathsf T} A x \pmod 2,\qquad
 A_{it}=[i-t\text{ is a positive integer power of two, including }1].
```

The work tape starts blank. The input can pause and has a permanent
marker. The one work head moves at most one cell per step, writing
only at the departing cell. The machine can append one bit to an
invisible buffer, submit it for a stateless answer with erasure,
or do neither. The buffer starts empty. No clock, position, length,
call number, reset or other observation is provided. A computed
answer can be retained in a draining state until reaching the marker
without any work movement or buffer operation. This does not change
the number $M$ of work moves or the event $`\mathcal Q`$ that all
submitted lengths are at most $Q$. The later proof counts moves
through halt, including all pauses and marker work.

## Two types of position split

Use binary logarithms. Let $`\ell=\log_2 n`$, $`p=\lfloor\ell\rfloor`$,
$`b=2^p`$, $`k=b/2`$, and use $`g\ge1`$ bits for a work symbol. Put

```math
 w=\lfloor n/(128g)\rfloor,\qquad
 T=a n^2/\ell^{3/2},\qquad c=\lfloor T/w\rfloor .
```

The constant $`0\lt a\le1`$ will be chosen last. Consider an actual
run with $`M\le T`$ satisfying $`\mathcal Q`$, for sufficiently large
$n$. Partition the work tape into tiles of $w$ consecutive cells.
A unit move crosses a tile boundary for exactly one of the $w$ shifts,
so some shift gives at most $c$ crossings in total. Assign each input
pair to the old work position at the advance past it.

1. **One heavy tile.** Suppose some tile contains the assigned
   positions of at least half the first $k$ pairs. Split the run just
   after the advance past pair $`k-1`$. Up through this step give
   the tile to side one and all other cells to side two. Then give
   the entire continuation to side two. Record the tile contents at
   the split, after the write. Side one consumes a set $S$ of at
   least $`k/2`$ positions contained in $`[0,k)`$.
2. **A boundary.** Otherwise take tiles from left to right until
   they cover at least $`k/4`$ assigned positions of the first $k$
   pairs. They cover fewer than $`3k/4`$. Give the left half-line to
   side one, the right to side two, through halt. The set $S$ of
   positions consumed by side one and its complement each contain
   at least $`k/4`$ of the first $k$ positions.

Use the owner of the departing cell for the full step, including any
input advance, write and query operation. End visits at crossings
between owners, the split in the heavy case, and halt. At the split
start a new visit even if the owner stays the same. A crossing on
the split step needs only this one division. The number of visits
is at most $`c+2`$. A terminal empty visit may be omitted.

## A triangular certificate for the crossing rank

Give the entire pair at each position its side in the split. Keep
in $A$ only entries whose row and column positions are on opposite
sides, setting the others to zero. Call the resulting matrix $D$.
All ranks in this section are over the binary field. For the heavy
case, take columns $S$ and rows $`k+S`$ in increasing order.
The diagonal has lag $k$. Entries below it have lag strictly between
$k$ and $`2k`$, so they vanish. Thus

```math
 r=\mathop{\mathrm{rank}}\nolimits D\ \ge |S|\ \ge k/2\gt n/8.
```

For the boundary case, restrict to the leading $`b\times b`$ square.
Here is a constructive estimate on any dyadic interval of length
$`2^j`$ and side-one fraction $u$. Build a unit lower triangular
submatrix, ordering rows and columns as needed. A singleton gives
the empty list. At a larger node, take the longer of these two lists.

* Concatenate the lists from its two children, in time order. A row
  from the first half cannot have positive lag relative to a column
  from the second.
* Take each offset where the two halves differ in side. Use the row
  from the second half and the column from the first at this offset.
  List these pivots in decreasing order of offsets. Each diagonal lag
  is the half length. Above the diagonal the lag is strictly between
  that length and twice that length.

Write $`\rho`$ for the resulting size divided by interval length.
For child fractions $`u_0,u_1`$ and normalized sizes
$`\rho_0,\rho_1`$ this gives

```math
 \rho\ge(\rho_0+\rho_1)/2,\qquad
 \rho\ge |u_0-u_1|/2.
```

Let $`V(u)=u(1-u)`$. For any fixed $`s\gt0`$, induction gives

```math
 sV(u)\le (1/4+js^2)\rho .
```

At a leaf $`V(u)=0`$. If $`\rho\ge s`$, the universal bound
$`V(u)\le1/4`$ suffices. Otherwise decompose $`V(u)`$ as the
average of the child variances plus $`((u_0-u_1)/2)^2`$.
The last term is at most $`\rho^2\le s\rho`$. Multiplication by
$s$ and the average of the child inequalities finish this step.
Choosing $`s=1/(2\sqrt p)`$ at the root gives
$`V(u)\le\sqrt p\,\rho`$. Both fractions are at least $`1/8`$,
so

```math
 r\ge b\,\rho\ge \frac{7b}{64\sqrt p}
 \ge \frac{n}{32\sqrt\ell}.
```

[Pivots.lean](Pivots.lean) verifies the existence of the ordered
pivots and this variance estimate as `ReplyReview.triangular`.
A list with the indicated diagonal ones and upper zeros has distinct
row indices and distinct column indices. Repeating either would put
a diagonal one above the diagonal. The elementary fact that a unit
triangular matrix is invertible gives the rank interpretation.

## What to record

Use only records that occur on runs under consideration. Record the
type of split, its coordinates relative to the starting head and the
verdict. Include the tile image only for the heavy case. For each
visit record its owner, entry and exit control, relative head position,
cursor and exposed input symbol at both ends and its ending event.
Use the state and landing cell **after** the departing step. Include
halting status. A visit consuming $`[i,j)`$ can also read position $j$,
which is fixed by its exit field. Repeated empty visits transfer the
same held symbol. The cursor saturates at $n$ on the permanent marker.

Include the following two additional fields per visit.

* Record the length of the buffer at exit, truncated to
  $`\lfloor Q\rfloor+1`$. This last value denotes any overflow.
  The entry length is given by the preceding exit, or zero at the start.
* Record whether the visit makes any submission. If so record the
  **first** submission's length and reply, even on an empty query
  or a submission on the final step of the visit.

Before the first submission the incoming contents cannot be read.
After it all remaining submissions in that visit are on words formed
entirely inside the visit. They can be evaluated locally, with no
charge per call. This includes empty calls and repetitions. If a
visit with no submission leaves an overflow, no later submission on
that run is possible. The same holds for overflow after the last
submission of a visit. A terminal abandoned word may be arbitrarily
long.

The recorded lengths determine the partition of every recorded first
query into pieces. After the preceding visit that made any submission,
start with its residual word, formed there after its last erasure.
If there is no such visit start empty. Append the contributions of
intervening visits without submissions, then the current contribution
up to this first submission. Successive length differences, ending
at the recorded query length, specify each interval of query positions.
All relevant lengths are exact because a later submission rules out
overflow. This partitions positions between the two sides, allowing
either side to contribute nothing. There is at most one indicator
to charge per visit.

## A cover by constant-verdict sets

For one realized record, let $U$ and $V$ be the projections of the
realizing data onto side one and side two. Each side's contributions
to all the recorded queries are functions of that side's projection
and the record. To see this, compare two realizing runs with the same
projection on that side.

At a visit entrance the control and head are recorded. The work cells
on that side start blank, then inherit all writes from its earlier
visits. A departure writes only the old cell. In the heavy case the
new owner at the split also has the recorded tile image, even if the
head is elsewhere when the split occurs. A crossing coinciding with
the split is handled after its write. At a visit with the same input
projection, the consumed pairs and the held endpoint symbol suffice
for every read. The entering word need not agree. Before any submission
it cannot affect a transition. Its first answer, if requested, agrees
by the record. From then on the buffer starts empty after each erasure,
so all further local answers agree by determinism and statelessness.
The first relevant crossing, prefix stop or halt ends the visit in
both histories. Thus their locally appended fragments agree, with
no elapsed step count. This induction also covers a visit consisting
entirely of marker work.

Denote the separate functions for recorded first submission $j$
by $`\phi_j(u),\psi_j(v)`$ and its answer indicator by $`C_j`$.
Take the following set, with $s$ such submissions,

```math
 E=\left\{(u,v)\in U\times V:
        \prod_{j=1}^{s} C_j(\phi_j(u),\psi_j(v))=1\right\}.
```

All realizing inputs belong to $E$. Conversely every pair in $E$
has the recorded **verdict**. Take an actual donor of each projection
and replay that side's visits. The control, work cells and cursor
match by the same induction. A held symbol agrees with the input
that will consume it because all intervening empty visits have the
same endpoint symbol. Until the first submission each visit can
follow its donor without reading the incoming buffer. At that
submission the actual assembled word is the concatenation of the
recorded pieces supplied by the two donors. The test in $E$ gives
precisely the donor's reply, including when it is zero. Later calls
of the visit use exactly their donor's words. A final unfinished
buffer never affects the machine. Hence all transitions through halt
are valid. Exactness on arbitrary inputs makes $F$ constant on $E$.

It suffices that these sets cover the runs being counted. A mixture
need not select the same shift, be fast, or have the same duration.
This avoids any canonical selection requirement. It would be unsafe
to replace $E$ by the full rectangle while ignoring the answer tests.

## Fourier estimate on each set

Write $`u=(z_S,x_S)`$, $`v=(x_{S^c},z_{S^c})`$. Terms internal
to either side are functions $`f(u),h(v)`$. Over the binary field,

```math
 F=f(u)+h(v)+u^{\mathsf T}Bv,\qquad
 B=\begin{pmatrix}
 A[S,S^c]&0\\[0pt]0&A[S^c,S]^{\mathsf T}
 \end{pmatrix}.
```

The two off-diagonal blocks of $D$ have disjoint row and column sets.
Their ranks add, and transposition preserves rank. Thus $B$ has
rank $r$. Tensor the two factor vectors of the recorded answer
indicators after separate substitution by the local functions. Use
scalar one for the empty product. Multiply the left vector by
$`{\bf1}_U(-1)^{f(u)}`$ and the right by $`{\bf1}_V(-1)^{h(v)}`$,
using zero off the projections. The resulting real vectors $`X_u,Y_v`$
have product of maximum norms at most $`G^s`$. Finite-dimensional
spans suffice. This argument uses no independence between submissions.

Take the normalized Fourier coefficients
$`\widehat X(\xi)=\mathbb E_u (-1)^{u\cdot\xi}X_u`$. Since $F$
is constant on $E$, its mass under the original uniform law satisfies

```math
 \begin{aligned}
 \Pr[E]^2
 &=\left|\mathbb E_v\langle\widehat X(Bv),Y_v\rangle\right|^2\\[0pt]
 &\le \mathbb E_v\|\widehat X(Bv)\|_2^2\,
       \mathbb E_v\|Y_v\|_2^2\\[0pt]
 &\le 2^{-r}\sum_\xi\|\widehat X(\xi)\|_2^2\,
       \mathbb E_v\|Y_v\|_2^2\\[0pt]
 &=2^{-r}\mathbb E_u\|X_u\|_2^2\,\mathbb E_v\|Y_v\|_2^2
 \le 2^{-r}G^{2s}.
 \end{aligned}
```

Indeed $`Bv`$ is uniform on a subspace of size $`2^r`$. The last
identity is coordinatewise Parseval, obtained by summing the binary
characters, which cancel at every nonzero difference.

## Summing the cover

The absolute work coordinates relative to the initial head are at
most $T$ in magnitude, and a recorded boundary is at distance at
most $`T+w+1`$. State and symbol fields have constant size, cursors
are at most $n$, and query lengths in the record are polynomially
bounded. With $`s\le c+2`$, polynomial $G$ also contributes at most
$`O((c+2)\ell)`$ bits to the logarithm of the sum of prices.
Thus there is a constant $C$ depending only on the fixed machine
and polynomial bounds such that

```math
 \Pr[\mathcal Q,\ M\le T]\le
 2^{C(c+2)\ell-n/(64\sqrt\ell)}
 +2^{C(c+2)\ell+wg-n/16}.
```

The first term counts the boundary case and the second the heavy
case. Every set is measured on the original data law even though
different records use different splits. No conditioning on the cap
or speed occurs.

Eventually $`w\ge n/(256g)`$. Hence
$`C(c+2)\ell\le256gCa\,n/\sqrt\ell+2C\ell`$. Fix $a$ small enough
that this is at most $`n/(128\sqrt\ell)`$ for all sufficiently
large $n$. Since $`wg\le n/128`$, the sum is then at most
$`2^{-n/(256\sqrt\ell)}`$ for all sufficiently large $n$. This
proves the requested joint tail.
