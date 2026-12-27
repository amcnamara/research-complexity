# Independent check of the suffix movement bound

## Scope and method

This checks the statement of `tape-dec27/tape-check-suffix` for `tape-update`
and obligation `update`. The earlier alternating-block review exposed me to the
sprint, the opening assignments, the baseline and background literature.
I froze the new test before consulting the parent for this assignment.
The post-freeze board and commit subjects identified a splicing argument and
a stationary-symbol check. I worked out the following bounds and tested them
before opening the parent's proof files.

A fast row can leave all its bits in the local tape. My proposed test using
only the configuration just after the row therefore gives too much freedom.
Instead I include **all later visits** and allow the entire later input read
inside a chosen region to vary. The exterior remains fixed. I count the
possible first rows of those variations, even when future requests repeat
the same row.

Throughout, logs are binary. Use the assigned $N=2^n$, integral $S\ge n^2$
with $S\log S=o(N)$, and the exact parameters

```math
\begin{aligned}
 L&=\lfloor\log S\rfloor,\quad H=\lceil\log L\rceil,\quad w=2^{3H},\\[0pt]
 R&=2^{\lceil\log(1024SH)\rceil},\quad
 D=w\left\lfloor S(L-10H)/w\right\rfloor,\quad d=\lfloor D/R\rfloor,\\[0pt]
 1&\le k\le\min\{SH/(64L),N/(2R)\}.
\end{aligned}
```

All inequalities below apply eventually, uniformly over eligible $k$.
We have $w=\Theta(L^3)$, $R=\Theta(SH)$, $D\sim SL$, $D+R=o(N)$,
and $R=o(D)$. In particular $w\mid R$, $R\mid N$ and $D\ge3R$.
The $D$ independent fair bits of $X$ give $d$ complete consecutive rows
of $R$ bits and possibly a remainder. The table is $X$, then $N-kR-D$
zeros, then the $k$ requested complete rows in order. Independently of
$X$ the indices are independent uniform draws from $[d]$ with replacement.

The machine has fixed deterministic finite control. It sees only the
table bits on a pausable one-way input followed by a permanent end marker.
Its single two-way work head reads and writes the current cell over a
fixed finite alphabet before moving at most one cell. It has no clock,
absolute coordinates, oracle or reset. Allow any entry control, tape and
head location depending on the length and prefix alone. Require an exact
final decision on every suffix of each such prefix. Count only work-head
moves $T$ from arrival before the first suffix read through halt, with
zero moves charged after an early answer.

## Every sample has a small circuit

Use increasing binary addresses. Compute the table in three fields.
The lowest $3H$ address bits select one position in a tile of $w$ bits.
The next $\log(R/w)$ bits select its tile in a row. The remaining bits
select a row. Write $A=\lceil D/R\rceil$, $U=D/w$, $b=L-6H$,
$q=\lceil w/b\rceil$ and $t=\lceil\log\max(A,k)\rceil$.

* Generate all minterms of the low and middle fields, and of the lowest
  $t$ bits of the row selector. With negations shared, building a binary
  tree of prefixes for a field of $h$ bits needs at most $2\cdot2^h$ AND
  gates. Charge two constants and $n$ NOT gates.
* Partition the low minterms into $q$ groups of size at most $b$. Within
  each group form all subset disjunctions, adding one term to a smaller
  subset for each nonempty subset. This costs at most $q2^b$ gates.
  Each of the $U$ stored tiles selects one wire from each group and joins
  them with at most $q-1$ OR gates. Thus the private tile cost is at most

```math
 U(q-1)\le D/b\le S-\frac{4SH}{L-6H}.
```

* Gate each tile by its middle minterm and OR within each row for at
  most $2U$ gates. Missing tiles give zero in the final partial row.
  Since $A,k\le N/(2R)$, the first $A$ and last $k$ row numbers have
  respectively all zeros and all ones above their lowest $t$ bits.
  The two high tests cost at most $2n$. Intersect the appropriate test
  with a low selector minterm for each occurrence, gate its row value,
  and OR the outputs. This costs at most $3(A+k)$ gates. Suffix
  occurrences use the same complete row wires, even on repeated requests.
  No row numbers appear as extra inputs.

The other costs, beyond the private tile joins, sum to at most

```math
 2+3n+2w+2R/w+2\cdot2^t+q2^b+2U+3(A+k)
 \le 7k+o(SH/L).
```

Indeed $2^t\le2(A+k)$, $A=O(L/H)$, $q=O(L^2)$,
$2^b\le S/L^6$, $U=O(S/L^2)$ and $n\le\sqrt S$. Thus the other
costs fit inside the saving since $7k\le7SH/(64L)$. This uses only
binary AND and OR, unary NOT, free inputs and output selection, and
unrestricted fan-out. Charging each constant once suffices even under
the unit-cost convention.

## A typical prefix has few accepted continuations

For the upper count give the two constants away. Remove unused gates and
traverse the circuit from its output in depth-first order, fixing an order
on each pair of inputs. On the first visit to a gate emit a fresh-gate tag
and two type bits and recurse on its predecessors. On a reference to an
input, constant or previously visited gate emit a reference tag and a
name in $L+2$ bits, using discovery order for gates. There are at most
$S+n+2\le 2^{L+2}$ names. With $s$ visited gates there are at most
$2s+1$ visits including the root and hence at most $s+1$ references.
This includes a bare output wire. The type bits specify arities, so
decoding needs no second list of edges. Counting even all shorter codes
bounds the log of the YES catalogue by

```math
 C=4S+2+(S+1)(L+2),\qquad C-D\le R/32.
```

The last inequality uses $D\ge S(L-10H)-w$ and $R\ge1024SH$.
Let $Y_X$ be **all** accepting $kR$-bit suffixes of the prescribed prefix
for the chosen constant convention. Exactness on all suffixes matters.
Different $X$ give disjoint sets of full tables, so

```math
 \Pr_X[|Y_X|\gt 2^{R/8}]\le 2^{C-D-R/8}\le 2^{-3R/32}.
```

Fix a prefix outside this exception. On a sampled path there is no halt
before an unread whole row. A rejection would contradict the construction.
An acceptance would permit at least $2^R$ suffixes by varying that row.
A halt partway through the last row is allowed.

## One view covers the cheap next rows

Let $g\ge1$ be a fixed bit width for a work symbol and take

```math
 B=\lfloor D/(256g)\rfloor\ge SL/(1024g),\qquad
 c_M=1/(4096g).
```

Call a run short if $T\lt c_M kSL$, so $T\lt kB/4$. For each row start
immediately on arrival, before any read of its first bit. Charge the
work moves up to arrival at the next row or the end marker, or halt if
earlier. Include moves on transitions advancing the input. These charges
are disjoint and at most $T$ in total. A row costing fewer than $B$ moves
is cheap. On a short run more than half of the rows are cheap.

At entry to a row, fix the row number, control and the $4B+1$ work symbols
within distance $2B$ of the head. Call this the view. It costs at most
$D/32$ bits eventually, including the $O(\log k+1)$ bits for row and
control. No choice of absolute origin is needed. The model has no
coordinate or clock information. The prefix preparation and all writes
so far may be arbitrary.

Consider a cheap row of a short run. For each integer $B\le r\lt2B$ take
the segment of radius $r$ around its entry head. Sum the crossing counts
of the two edges of each segment from that entry **through halt**. One
unit move crosses at most one edge in this whole sum. Consequently
some radius has at most $k$ crossings. The current row is read inside
that segment, including all pauses. If the machine halts early before
finishing the row, it has never exited.

For a fixed view, guess the radius and this chronological record of
crossing transitions. Include side and direction, before and after
controls (including halts), before and after input offsets relative to
the suffix, and both corresponding input symbols, with a separate end
marker. Include the count and the final halting side. With a fixed state
width $s_0$ including halt labels, the record costs at most

```math
 \lceil\log B\rceil+\lceil\log(k+1)\rceil+2+
 k\bigl(6+2s_0+2\lceil\log(kR+1)\rceil\bigr)\le R/8.
```

Indeed $\log(kR+1)\le3L$ eventually, $\log B=O(L)$, and
$kL\le R/65536$. Pad unused crossing slots. No elapsed times are needed.

For each view and record, form a set of row strings. Consider every
accepting continuation from that view with arbitrary exterior work
contents and arbitrary remaining input, with the specified record
and no exit before the row is consumed or the machine halts. Project to
the entire first row of this input, including unread bits. The definition
uses neither the actual exterior nor the true prefix. It makes no demand
that the list be computed efficiently.

**Splice test.** For a record realized by our short run, each projected
row gives a suffix in $Y_X$ with that row. Retain the actual past and
the actual exterior pieces after row entry. Use the donor's interior
pieces for all visits. At every crossing the departure cell is written
on the side just simulated. The next head location is fixed by the
crossed edge, and the control and input offset match. On each return
the suspended side still has exactly the contents it left. Induction
over the visits thus gives the prescribed work transitions.

For input consistency, each piece reads a consecutive interval of
positions, possibly a single held position. Assign each read coordinate
its symbol from the chosen piece. Whenever two pieces need the same
coordinate, monotonicity forces it to persist across every intervening
crossing. The record fixes its symbol. The crossing step reads on its
departure side, and a simultaneous advance enters the next coordinate.
Thus one input supports all pieces. If the final halt leaves unread
bits, fill them arbitrarily, retaining the donor's whole current row.
The original input prefix through row entry reaches the same configuration
by determinism. The mixed run therefore accepts. Distinct projected rows
give distinct completions. This proves the set size is at most $2^{R/8}$
for the realized record. The future rows may have changed.

Discard sets larger than that cap, and union the rest over records for
this view. The resulting list has at most $2^{R/4}$ entries. It covers
the current row on **every** short run where that row is cheap. The
radius and record may depend on the future. The list precedes the draw.

## Two counts with multiplicity

For a fixed list the first $d$ complete rows of random $X$ are independent
uniform $R$-bit strings. Let $Z$ count their list hits, counting indices.
A single hit has probability at most $2^{-3R/4}$. The product moment with
base $2^{R/2}$ gives $\mathbb E[2^{RZ/2}]\le2^d$. Therefore the probability
that some view hits at least a quarter of the dictionary indices is at most

```math
 2^{D/32+d-(R/2)\lceil d/4\rceil}\le2^{-D/32}.
```

Here $dR\ge2D/3$ and $d\le D/R$. This union ranges over every possible
local view, including encodings that depend on the entire dictionary.

Now fix $X$ outside both exceptions. Conditional on any past requests,
the view at the next entry is fixed. The next index is independently
uniform. The probability of hitting its view's list is at most $1/4$.
This is where a run selected with knowledge of future requests would
break the argument. Do not condition on shortness. For $Z'$ total hits,
the conditional factor in the moment of $3^{Z'}$ is at most $3/2$.
Every short path has at least $k/2$ hits, so

```math
 \Pr[T\lt c_M kSL]\le
 2^{-3R/32}+2^{-D/32}+3^{-k/2}(3/2)^k
 \le 2^{-\Omega(R)}+(\sqrt{3}/2)^k .
```

This includes $k=1$ and repeated indices. All counts use the original
sampling law, without passing to uniform distinct tables.
