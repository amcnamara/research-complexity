# Independent check of one late selector bit

**Confirmed under `reuse` for the three assigned statements.**
The source is `tape-reuse-bit` at
`76a66bce8b3664a6714ee823c2746c92bfbcd58b`. The [language](https://github.com/amcnamara/research-complexity/blob/76a66bce8b3664a6714ee823c2746c92bfbcd58b/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-reuse-bit/bit.md)
tests the parity of a matching between $x$ and $y$. Selector zero
uses identity. Selector one pairs the two halves of $x$ with the even
and odd positions of $y$, respectively.

| Statement | Verdict and scope |
| --- | --- |
| Deterministic, selector last | Confirmed for independent uniform $x,y$ and all sufficiently large even $m$. The maximum over the two continuations counts one actual run. Arbitrary common preparation depending only on $m$ is allowed. |
| Deterministic, selector immediately after the delimiter | Confirmed in linear total time from blank, including malformed words. |
| One binary guess, selector last | Confirmed for sound and complete recognition in linear total time on every branch from blank. A mismatching guess rejects. |

In the first row let $`d=\lceil\log_2 m\rceil`$,
$`L=\lceil\log_2(2d)\rceil`$, and let $`g\ge1`$ bits encode
a work symbol. The [independent proof](proof.md) gives, for each
fixed machine and for every valid common preparation,

```math
 \Pr_{x,y}\left[\max(M_0,M_1)\lt\frac{m^2}{2^{20}g\,dL}\right]
 \le 2^{-m/(64d)} .
```

Both costs start just after the delimiter advance and include unit
work-head motion during holds and after input ends. Exactness on
every continuation, a fixed control and alphabet, one two-way work
head and one separate pausable one-way input with permanent marker
are the hypotheses here. No clock, position readout, supplied
length or reset is used. The machine gives a single verdict at halt.
The bound concerns the maximum. It leaves open which continuation
pays and how much is paid before the selector. I give no verdict on other
assertions in the parent, general branching models or later revisions.

## Prior exposure and independent test

I had reviewed alternating blocks, suffix movement, five-port order,
the polynomial-source deadline, the late shifted inner product and
the affine-line suffix. I knew some sprint and supervisor records on
crossing sequences, projections, rectangles, delayed choice and
prefix preparation. The earlier shifted inner product was particularly
relevant. I did not recall a review of these exact alternatives and
tail. For this ticket I used the permitted startup files and the
addressed show and claim before freezing. The original exposure
and adverse test are in the published review metadata.

On 27 December 2026 I froze at 09:35:19 UTC and pinned at 09:35:43 UTC.
The three default files were `bit.md`, `controls.md` and `check.py`.
I checked the digests against their Git objects. There was no parent
result record at that pin. Before opening the proof text I checkpointed
my choice of a doubling walk, two sparse cuts about the median of the
first word's advance positions, exterior reconstruction and same-order
tracks for both halves. The parent also uses the doubling walk.
The [second proof](proof.md#two-sparse-boundaries) and the
[finite controls](sweeps.py) differ in their implementation of the
cuts, counting and scans. I developed the full details after reading
the source.

I tried to keep both matchings intact by grouping positions according
to permutation cycles. At $m=8$ the set $`\{0,1,2,4\}`$ is invariant.
Giving it the same side on both words splits zero matching edges.
But two adjacent pairs of first-word positions then change sides.
Such changes require physical crossings even when a symbol is held.
This is the missing cost in the proposed cycle layout.

## Audit of the pinned lower bound

**Routing.** In [equation (2)](https://github.com/amcnamara/research-complexity/blob/76a66bce8b3664a6714ee823c2746c92bfbcd58b/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-reuse-bit/bit.md#routing-the-two-matchings),
each step takes the shuffle matching, returns on the identity and
refreshes the low bit. A uniform index is preserved because each
target has exactly two incoming source and bit pairs. The three
comparison costs have expectations $`F_1/m`$, $`F_0/m`$ and
$`R/m`$. For the last one, either endpoint of each changed pair
occurs with probability $`1/m`$ and the refresh flips with probability
one half. After $d$ steps, every target occurs from every start
with probability at least $`2^{-d}\ge1/(2m)`$. If no label has
more than half the first word, at least half of the possible targets differ
from the start in label. The probability of a change is therefore
at least $`1/4`$. Thus $`F_0+F_1+R\ge m/(4d)`$.
This calculation applies to the labels of a single chosen execution.
It needs no probability law on those labels.

**Crossings and their encoding.** In [equation (3)](https://github.com/amcnamara/research-complexity/blob/76a66bce8b3664a6714ee823c2746c92bfbcd58b/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-reuse-bit/bit.md#short-records-on-wide-tiles)
a tile has width $`W=\lfloor m/(64g)\rfloor`$. For each fixed
offset an advance belongs to its old tile. A change counted in $R$
requires a crossing in a disjoint step interval starting at the earlier
advance. The last advance of $y$ cannot use the new symbol exposed
by that step. Draining an early decision adds no work moves. Therefore
the two runs have common data labels, including on pauses leading
up to the last advance.

Write $s$ for the parent's crossing allowance, $q$ for the finite
control count including halt states, and
$`s=\lfloor\epsilon m/(dL)\rfloor`$ with $`\epsilon=1/1024`$.
Weakly increasing consumed counts from zero through $`4m`$ have
at most $`\binom{4m+s}{s}`$ encodings for each length up to $s$.
Offset and direction fix every landing cell relative to the common
initial head. Directions, post-step controls and three possible front
symbols therefore give the claimed upper bound per selector,

```math
 U=2W(s+1)(6q)^s\binom{4m+s}{s}.
```

The binomial term costs at most
$`s(\log_2(dL)+O_\epsilon(1))`$ bits for large $m$. Since
$`\log_2(dL)/L\to1`$, this gives
$`\log_2 U\le m/(512d)`$ eventually. Repeated crossings with
zero cursor increment, including moves on the marker, fit the same
count. My proof instead sends cursor gaps using unary quotients
and fixed-width remainders.

**Concentration.** If one tile owns more than half the $x$ advances,
the parent separates its visits before and after the advance past
$x$. Its earlier label now differs from every $y$ label. The extra
snapshot costs $`gW\le m/64`$ and the cut location and boundary
fields cost $`O_M(\log m)`$. Even if the head is elsewhere at the
cut, the contents of this tile suffice for a later change of donor.
For simultaneous events take the snapshot after writing the old cell.
There is a linear number of split pairs in this case, so paying a
linear snapshot here is justified. My [exterior argument](proof.md#an-interval-with-more-than-half-of-the-first-word)
uses injectivity after $x$ and two nearby boundaries instead.

**Recombination.** For [the rectangle argument](https://github.com/amcnamara/research-complexity/blob/76a66bce8b3664a6714ee823c2746c92bfbcd58b/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-reuse-bit/bit.md#pasting-and-the-signed-rectangle),
one donor serves every visit to a given label. No other tile writes
its cells. A crossing changes the old cell and fixes the next head,
state and cursor. The exposed symbol covers the possibility of a
held read across several visits. A change of donor within a tile is
covered by the snapshot. A mixed run may take different amounts of
time. Correctness applies to the mixed data under the same selector.

A two-coloring separates at least half of the split edges by averaging.
Their disjoint endpoints occur on opposite sides, and all other terms
are functions of one side. The signed sum in the parent cancels
off-diagonal terms by flipping one coordinate. Equivalently, adding
four corner values eliminates the internal terms, and the translated
endpoint spans are orthogonal. Either way $t$ separated edges leave
at most $`2^{2m-t}`$ data pairs for a record.

**Same pair and offset.** In the concentrated case $`t\ge m/4`$.
For $`F_b\ge m/(16d)`$ the ordinary case gives $`t\ge m/(32d)`$.
Summing over all records of both selectors on the original
$`2^{2m}`$ denominator gives [equation (4)](https://github.com/amcnamara/research-complexity/blob/76a66bce8b3664a6714ee823c2746c92bfbcd58b/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-reuse-bit/bit.md#one-exceptional-set-and-one-paid-run).
Outside that exception, two counts at most $s$ at the same offset
would imply $`F_0+F_1+R\le 3m/(16d)`$ with no heavy tile.
This contradicts equation (2). Summing over offsets counts each
unit move once on its own path, so
$`2\max(M_0,M_1)\ge W(s+1)`$. The expensive continuation is
allowed to depend on both data words.

## Both linear total-time bounds

The [parent's scans](https://github.com/amcnamara/research-complexity/blob/76a66bce8b3664a6714ee823c2746c92bfbcd58b/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-reuse-bit/controls.md) put two consecutive
$x$ bits in a cell for selector zero, and the corresponding bits of
opposite halves for selector one. Both allow a forward scan reading
$y$ in pairs. The first and last cell flags can coexist at $m=2$.

My [transition table](sweeps.py) instead lays out $x$ identically
for both choices. Only the scan of $y$ changes. Here is the complete
resource argument, with $N$ the actual input length.

1. On a blank tape place a left sentinel. Parse header ones in pairs,
   adding one work cell per complete pair. Reject if the delimiter is
   absent, there are zero pairs, or a pair is incomplete. At the
   delimiter place a right sentinel after the $`h=m/2`$ cells.
   Walk back to the first cell using the left sentinel while holding
   the input. Read the early selector or take the sole guessed bit.
2. Fill lane zero of all $h$ cells in order, rewind, and fill lane
   one in the same order. Cell $j$ now holds $`x_j,x_{h+j}`$.
   Rewind before $y$.
3. With selector zero consume one bit per cell against lane zero,
   rewind, then consume one per cell against lane one. With selector
   one consume two consecutive bits per cell, first against lane
   zero, then against lane one. Keep the running parity in the control.
   For this second case the partners of $`x_j,x_{h+j}`$ are exactly
   $`y_{2j},y_{2j+1}`$.
4. Reject at any missing bit. For the early format require the marker
   immediately after $y$. For the late format require exactly the
   guessed bit followed by the marker. Surplus input rejects. After
   successful validation accept just for parity one. Thus every
   accepting branch is sound and every member has a correct guess.
   The two runs may already have different controls before reading $y$.

There are at most $N$ input advances. Each of at most four returns
takes at most $`h+2`$ transitions with input held. Initialization,
a possible guess, and the terminating step cost at most three more.
Consequently the total is at most $`3N+12`$ on either format and
on every branch. An invalid header stops within $`N+2`$ steps.
The transition function has only finite phases, flags and bits and
sees only the scanned symbols. Counters and head coordinates in the
test harness monitor the run. They never enter the transition.
An invalid header can reject before branching. If exactly one choice
is desired even on malformed headers, the machine can make that
choice at initialization and retain it in one flag.

## Verification and limits

* [Routes.lean](Routes.lean) counts all routes by a doubling recurrence.
  `BitReview.routes` includes possible repeated endpoints at lengths
  between consecutive powers of two. `BitReview.light` proves the
  source inequality from the at-most-half label condition written as
  a per-index disagreement count. `BitReview.cut` handles a quarter
  to three quarters split under the stated bound on neighboring
  changes. The input hypotheses include $`m=2h\gt0`$ and
  $`m\le2^d\le2m`$. The three declarations report only `propext`,
  `Classical.choice` and `Quot.sound`. The connection to executions,
  record costs, rectangle bound, limiting estimates and linear-time
  implementation are hand proofs.
* [cuts.py](cuts.py) checked all 349,524 binary first-word labelings
  through even $m=18$. It minimizes the sum of the two matching
  disagreements over second-word labels independently at each target.
  Of 338,788 balanced cases, 84 allowed both matchings intact.
  In all such cases some adjacent pair changed. It also used a
  separate toy control for each small fixed $m$, with prepared cells,
  data-dependent holds and arithmetic done on the marker. For
  $m=2,4,6$ all 68,736 path and cut choices grouped into 1,224 records.
  In 577 records both projections varied. In 1,099 records durations
  varied. Every Cartesian product reconstructed the original record
  class and obeyed the count. On 4,200 concentrated intervals through
  $m=8$, the exterior description determined $x$. Omitting the held
  symbol gave 947 ambiguous descriptions and omitting the snapshot
  gave 199.
* [sweeps.py](sweeps.py) tested both placements and both guesses
  on all 131,071 words of lengths zero through 16, on all 139,808
  valid tails through even $m=8$, and on 270 longer cases including
  truncations, extra bits and headers up to $m=1024$. All 813,447
  executions agreed with direct indexing and met the step bound.
* The [pinned test](https://github.com/amcnamara/research-complexity/blob/76a66bce8b3664a6714ee823c2746c92bfbcd58b/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-reuse-bit/check.py) reproduced 32,767 short
  words, 139,808 additional format tests, 73,787 labelings and
  3,616,964 route cases. These finite checks can expose incorrect
  transitions or counts. They do not establish the asymptotic tail.

From the repository root with built dependencies in the sibling
`math` checkout, I used Lean 4.19.0 with mathlib
`c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
set -eo pipefail
d=programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-check-bit
rev=76a66bce8b3664a6714ee823c2746c92bfbcd58b
parent=programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-reuse-bit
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
(cd lean && "$HOME/.elan/bin/lean" -t0 -j2 -DwarningAsError=true "../$d/Routes.lean")
git show "$rev:$parent/check.py" | python3 -B -
python3 -B "$d/cuts.py"
python3 -B "$d/sweeps.py"
```

## Prior work and scope for reassessment

[Maass, Theorem 3.1, pp. 687–688](https://igi-web.tugraz.at/PDF/25.pdf#page=13)
already routes along doubling and doubling-plus-one at power-of-two
lengths to force many changes for equal halves. This is direct
precedent for the combinatorial step. [Theorem 4.1, p. 692](https://igi-web.tugraz.at/PDF/25.pdf#page=18)
also separates linear nondeterministic time from subquadratic
deterministic time on one work tape with one-way input, using the
complement of a different language. The theorem does not specify a
single binary guess or this uniform two-continuation movement tail.
[Raspaud, Sýkora and Vrt’o, Theorem 2.1](https://www.numdam.org/article/ITA_1995__29_6_509_0.pdf#page=7)
places the power-of-two graph estimate in the classical de Bruijn
cutwidth literature.

The present check concerns a particular pair of matchings, every
sufficiently large even length and the cost of keeping both options
available until one final bit. The evidence supports the deterministic
claim under `reuse`. Reassess before transferring it if the data
positions can depend on the selector or on independent guesses,
or if a time or position channel is added. This review leaves
priority open.

I searched the program index for late selectors, inner products and
shuffle exchange. It located the current family and the earlier
shifted question. I used only the pinned files for the parent review.
I also searched the public semantic index, academic titles and the
web for one-way input, one work tape, limited nondeterminism, shuffle
exchange and de Bruijn cuts. The offline graph includes S2AG CS v2
of 10 November 2026 with citing years from 2020, Crossref to arXiv
of July 2026 and arXiv records through 25 December 2026.
Bidirectional citation queries resolved [Maass's STOC version](https://doi.org/10.1145/800057.808706)
and [the cutwidth paper](https://doi.org/10.1051/ita/1995290605091),
with incomplete references. Neither [the AMS identifier](https://doi.org/10.1090/S0002-9947-1985-0808746-4)
nor [the JSTOR identifier](https://doi.org/10.2307/2000238) resolved
locally. I inspected the journal scan for the theorem numbers above.
Coverage of earlier citations and other editions is incomplete.
