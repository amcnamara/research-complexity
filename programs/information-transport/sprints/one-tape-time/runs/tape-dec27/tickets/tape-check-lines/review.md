# Independent check of the affine-line suffix

**Confirmed for the two assigned deterministic claims under `reuse`.**
I checked [the order and bound (7)](https://github.com/amcnamara/research-complexity/blob/46561ea0ddac350c19ce6f7e928994869eb9850a/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-reuse-many/lines.md#repeated-motion-from-affine-lines)
at `46561ea0ddac350c19ce6f7e928994869eb9850a` of `tape-reuse-many`.
The [separate derivation](proof.md) gives an explicit finite gate budget
and a second way to charge the movement using 193 groups.

* **Inclusion.** Every $X$, $U$ and polynomial basis gives
  $`PZ(U)\in Y`$ at the stated $S$, for every admissible setting with
  the logarithms and field defined. Both the free-constant and the
  no-supplied-constant conventions work. The parent gives an asymptotic
  packing argument. The finite conclusion also uses the explicit count
  in this review.
* **Movement.** Each fixed deterministic machine admits a constant
  $`c_M\gt0`$ such that for all sufficiently large $n$, uniformly
  over the specified $S$, $X$, basis and valid common preparation,

```math
 \Pr_U[T(Z(U))\lt c_M m^{5/2}/\log m]\le 2^{-\lfloor m/64\rfloor}.
```

Here $U$ alone is uniform. The state, head and work tape before
the first suffix test may depend on $`n,S,P`$. The same preparation
must serve every continuation. The only charge is unit motion of
the one work head through halt, including any motion after input ends.
The proof needs exact answers on arbitrary continuations because a
mixed suffix generally has no generating seed. There is no common
entry condition at later slots. I give no verdict on other models,
other orders or later revisions.

## Exposure and test

I froze the test and exposure on 27 December 2026 at 09:02:42 UTC
and made the first owner checkpoint at 09:03:01 UTC. The default
pin at 09:03:16 UTC covers `base.md`, `groups.md`, `lines.md`,
`Groups.lean` and `check.py`. I compared all five file digests with
the pinned Git objects. There was no parent result record at that
revision. The published review metadata contains the original freeze
and pin.

I had previously checked alternating blocks, suffix movement,
five-port order, the polynomial-source deadline and the late
shifted inner product. I knew the sprint, some supervisor summaries
and related lookup, crossing, splicing and projection-count arguments,
including free prefix preparation. I did not recall seeing a proof
or precise verdict for this field-line statement. For this assignment
I used only the authorized startup material and the addressed ticket
before freezing.

I first targeted a possible gate overrun at small positive rounded
lengths, a misaligned bank or a hidden charge for constants. I also
tested the possibility that revisiting a localized copy could avoid
movement when line labels and tails repeat. I planned to price the
whole catalogue while allowing holds, early decisions and marker
work. The shared lookup was part of the frozen test. I developed the
alternative coverage and movement proof after reading the parent.
It uses the parent's idea of substituting visits of a group together.

## Checking the pinned argument

**Wiring and counting.** In [the packing](https://github.com/amcnamara/research-complexity/blob/46561ea0ddac350c19ce6f7e928994869eb9850a/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-reuse-many/base.md#model-and-shared-packing),
$`rm`$ is a power of two in the assigned case. Its final interval
starts on that boundary, so even a long zero gap leaves the slot
and offset fields unchanged. A field multiply uses coefficient
convolution and a fixed linear reduction. A tail selector preserves
the entire address for offsets past the grid. The parent charges
two sets of low indicators. Their subset tables and the high decoders
fit the slack $`4SH/u`$ for large $n$, with $`u=L-6H`$.
High indicators can share all prefixes of the index, with at most
twice the row count at the next power of two.

My [finite count](proof.md#explicit-membership-at-the-given-threshold)
shares the column address and collects rows according to their patterns
in each column group. It includes up to three gates to supply both
constants. The first possible $L$ with a field is 61. At $L=1$
one gets $q=1$, which admits no field. For $`2\le L\le60`$ and
$`65\le L\le70`$, $`D\le0`$. These cases give no defined instance.
At the first admissible power $`S=2^{61}`$, $`m=2^{61}`$,
$`r=2^{60}`$, $b=0$ and $n=121$ give an empty prefix and an
unchanged half of each slot.

Pruning to the output cone and visiting its $j$ gates in depth-first
order spends at most $`j+1`$ references after the $`j-1`$ discovery
edges. The output-on-an-input case is separate. This gives
$`\log |Y|\le SL+O(S)\le D+12SH\le3m`$ eventually.
The last inequality follows from $`D\lt2m`$ and $`SH=o(m)`$.
Thus the bound applies even to a prefix admitting unusually many suffixes.

**Repetition.** In [the incidence calculation](https://github.com/amcnamara/research-complexity/blob/46561ea0ddac350c19ce6f7e928994869eb9850a/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-reuse-many/lines.md#every-sufficiently-large-selection-covers-many-seed-bits),
a set of $d$ points has total intersection count $`qd`$.
The sum of the squared intersections is at most $`qd+d(d-1)`$
by counting ordered pairs. Centering at $`d/q`$ subtracts $`d^2`$.
For $`d\le q^2/4`$, each complete line costs at least
$`(3q/4)^2`$ of this squared deviation, hence there are at most
$`4q/9`$ complete lines. Even including $q$ repetitions per label,
$`4q^2/9\lt K=q^2/2`$.
Thus any $K$ chunks see at least $`h=m/8`$ distinct coordinates,
including when $`m=2q^2`$. My alternative picks $`q/2`$ distinct
labels and counts fresh points as the lines are added. Both bounds
hold for a selection made after observing the trajectory.

**Grouping and replay.** I checked [the grouping proof](https://github.com/amcnamara/research-complexity/blob/46561ea0ddac350c19ce6f7e928994869eb9850a/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-reuse-many/groups.md#from-chunks-to-visits-on-one-execution)
on the deterministic runs through halt. Drain the input without
work moves after any early verdict. Restrict record construction to
fast runs, which fit the parent's $`(rm)^2`$ cutoff. A shift of the
work tiles gives $`WC\le T`$ for width $W$ and $C$ crossings.
Use the head **before** each advance. Each split chunk has a crossing
in its own disjoint interval between advances. A pause elsewhere
followed by a return need not split a chunk.

The parent sorts intact chunks by tile and then position. It drops
fewer than $K$ once, giving $`B\le C+K(G+1)`$ for $`B=q^3`$
and $G$ full groups. A group boundary internal to a tile costs one
mark. The order of visits inside each tile makes each group's
portion consecutive there, even if groups alternate many times
in the run. All advances in the selected windows are included,
also those from split chunks and tails. Every internal mark has
at most two charged snapshots, giving

```math
 \sum_i l_i\le F(C+G+1)+2gWG,\qquad
 F=A_M\lceil\log(2+rm)\rceil,\qquad W=\lfloor h/(32g)\rfloor .
```

Here $g$ bits encode a symbol. The count fields make one group's
record self-delimiting at fixed parameters. Positions are relative
to the common head, so a large prepared tape costs no extra index
bits. A write on departure changes the old tile. A cut records the
updated cells even on a simultaneous crossing. At the next visit
the cells come from the same window, the matching cut, or the common
preparation. The visible symbol at the exit of a visit consuming
$`[i,j)`$ fixes any read of position $j$ across holds until it is
consumed, or forever on the marker. This permits replay in reference
order at unequal durations, including visits left unchanged.

**Exceptional set.** For a fixed record $R$ the consumed positions
are fixed. A prescribed pattern there has probability at most
$`2^{-h}`$ on the original seed law. If the record has $`|S_R|`$
realized patterns and length $`l_R`$, the event that it occurs
on a selected run has probability at most $`|S_R|2^{-h}`$.
For $`\tau=\lfloor h/8\rfloor=\lfloor m/64\rfloor`$,
records with $`|S_R|\lt2^{h-l_R-\tau}`$ therefore cost at most
$`2^{-l_R-\tau}`$ each. Kraft's inequality bounds their union by
$`2^{-\tau}`$. There is no conditioning on a fast trajectory.

On any remaining reference run the independent choices of patterns
give distinct suffixes by disjointness. Exactness bounds their product
by $`|Y_P|`$, where $`Y_P=\{z:Pz\in Y\}`$.
With $`Z=\lceil\log|Y_P|\rceil\le3m`$, I recover equation (6),

```math
 WB h\le WK(h+2Z+2F)+(h+2KF)T .
```

As $`B/K=2q`$ grows, the first term is negligible. Now
$`W,h,K=\Theta_M(m)`$, $`B=\Theta(m^{3/2})`$ and
$`F=\Theta_M(\log m)`$ give the claimed scale on that same run.

## A different check of the charge

I tried concentrating most intact chunks on very few work tiles,
then spreading them across tiles too small to form local groups.
The [second proof](proof.md#partition-of-a-putative-short-run)
cuts each tile with at least $K$ chunks into its own complete windows
and batches smaller tiles whole. Now $`B\le C+2KG+K`$.
It suffices to use $`c_M=1/(2^{23}gA)`$ with $A$ a fixed
metadata allowance and $`W=\lfloor m/(1024g)\rfloor`$.
A putative fast run forces at least 193 groups with records of
length at most $`m/64`$. A direct count of these short strings
bounds the probability of any such record with fewer than
$`2^{m/16}`$ patterns by $`2^{1-3m/64}`$.
Otherwise even restricting substitutions to 193 groups gives

```math
  \log |Y_P|\ge 193m/16\gt 12m .
```

This already contradicts counting arbitrary ordered gate lists.
The two proofs share the local replay principle. They differ in
the coverage argument, treatment of leftover chunks, and catalogue
and record estimates.

## Reproduction and limits

[Cover.lean](Cover.lean) checks `LineReview.intersection` and
`LineReview.cover` for the line family over a finite field, including
the multiplicity of the physical labels. `LineReview.manyShort`
checks the count of short groups from the stated crossing, packing,
visit and size inequalities. Each reports only `propext`,
`Classical.choice` and `Quot.sound`. The pinned `Groups.lean`
checks `ManyOrders.product_charge` and `ManyOrders.motion`
from the corresponding product and charge premises, with `propext`
and `Quot.sound`. The circuits, tape decomposition, replay,
probability and asymptotics remain hand proofs.

* [lookup.py](lookup.py) passed 17,370 integer price checks, including
  32 at $L=61$ and 8,772 with odd $`\log m`$, testing rounding
  boundaries and jumps through $L=8193$. The first draft of the
  generator incorrectly expected positive $D$ at 65 through 70.
  It now checks that these cases are excluded. It evaluated 508
  scaled Boolean circuits at 35,150,592 addresses, testing both
  constant conventions, six defining polynomials through $q=16$,
  an empty prefix bank, no gap and the unchanged tail. It checked 1,270,876
  choices of $`q/2`$ distinct lines through $q=8$.
* [replay.py](replay.py) uses a deterministic parity test on 32
  input bits with prepared cells, data-dependent holds, excursions,
  and a final scan on the marker. All 256 seeds are accepted.
  Four itineraries and all shifts of widths one through three give
  6,144 reference cases. There were 2,304 cases with a simultaneous
  cut and crossing, and 5,376 with interleaving. The program checks
  every product choice and re-executes each distinct word per
  itinerary. All 3,396,608 choices accepted, including 3,388,672
  off the source. There were 2,353,408 distinct off-source words
  summed over itineraries. A separate five-bit early-decision test
  gave 64 safe matches. Omitting the first visit's exit symbol
  gave 128 apparent matches, 64 of which rejected when mixed.
* The pinned `check.py` checked all point sets for $q=2,4$ and 768
  sets each at $q=8,16,32$. Of 118,098 grouping tests, 5,153 had
  simultaneous events and 6,455 had interleavings. The small
  circuits and tapes test mechanisms only. They do not instantiate
  the large threshold or establish the tail estimate.

From the checkout root, with the built packages in the sibling
`math` checkout, the following uses Lean 4.19.0 and mathlib
`c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
set -eo pipefail
d=programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-check-lines
rev=46561ea0ddac350c19ce6f7e928994869eb9850a
parent=programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-reuse-many
LEAN_PATH="$(python3 -B - <<'PY'
from pathlib import Path
import json,subprocess
math=Path('../math').resolve()
libs=[]
for pkg in json.loads((math/'lake-manifest.json').read_text())['packages']:
    p=math/'.lake/packages'/pkg['name']
    assert subprocess.check_output(['git','-C',str(p),'rev-parse','HEAD'],text=True).strip()==pkg['rev']
    libs.append(str(p/'.lake/build/lib/lean'))
print(':'.join(libs))
PY
)"
export LEAN_PATH
git show "$rev:$parent/Groups.lean" | (cd lean && "$HOME/.elan/bin/lean" -t0 -DwarningAsError=true --stdin)
git show "$rev:$parent/check.py" | python3 -B -
(cd lean && "$HOME/.elan/bin/lean" -t0 -j2 -DwarningAsError=true "../$d/Cover.lean")
python3 -B "$d/lookup.py"
python3 -B "$d/replay.py"
```

## Relationship to earlier results

[Thistlethwaite, sections 3–4](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/paper.tex#L97-L188)
already charges one catalogue against independently chosen compatible
windows, with a small-block min-entropy hypothesis.
[Khanukov, sections 2–4](https://github.com/khanukov/mcsp-adaptive-splicing/blob/c98b0f6e4bee36ea14909ed381137e19aa0bcef6/paper.tex#L58-L130)
also bounds the probability of a bad local record directly.
[Sections 6–7](https://github.com/khanukov/mcsp-adaptive-splicing/blob/c98b0f6e4bee36ea14909ed381137e19aa0bcef6/paper.tex#L180-L212)
limit the uniformity needed for inexpensive records by counting
aligned rows. The [preprint is v1.0.2](https://github.com/khanukov/mcsp-adaptive-splicing/blob/c98b0f6e4bee36ea14909ed381137e19aa0bcef6/README.md#L1-L5).
Its [software citation](https://github.com/khanukov/mcsp-adaptive-splicing/blob/c98b0f6e4bee36ea14909ed381137e19aa0bcef6/paper.tex#L333)
is to v1.0.1.

Here the same ordered chunk occurs $q$ times. Even two such
physical chunks carry just $q$ bits together. The useful guarantee
is coverage by a **group** that may span many tiles. We charge
distinct seed positions in one record and pay for displacement
from a common prepared suffix cut with no elapsed-time bound.
Thus for this particular family a one-time $`O(m^2)`$ setup plus
$`O(rm)`$ later work moves cannot cover most seeds, since
$`\sqrt m/\log m`$ diverges. This comparison gives no priority
verdict and no conclusion for unrestricted sequences of orders.
Reassess if the source changes, or if the common preparation,
suffix-wide exactness or work-head accounting changes.

I searched the shared program index for affine lines, permutations,
suffix movement and multi-window splicing. It located the linked
family and related window and reuse records. I used only the
pinned bytes for this verdict. Public semantic search and local
one-tape and MCSP title searches were supplemented with the primary
texts above. The local graph covers S2AG CS v2 on 10 November 2026
with citing years from 2020, Crossref to arXiv in July 2026 and
arXiv metadata through 25 December 2026. Bidirectional lookups
resolved the [earlier journal article](https://doi.org/10.1007/s00224-022-10113-9)
but missed its [conference identifier](https://doi.org/10.4230/LIPIcs.STACS.2021.23)
and the [Thistlethwaite](https://doi.org/10.5281/zenodo.25138444)
and [Khanukov](https://doi.org/10.5281/zenodo.25208675) archive
identifiers. Recent citations and other editions remain incompletely
covered.
