# Deterministic review of the erased-query movement bound

**Confirmed under `online`.** I checked [equation (8)](https://github.com/amcnamara/research-complexity/blob/c5d406f07184d9442e08a01a52454af20279c827/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-online-replies/movement.md#movement-theorem)
of `tape-online-replies` at `c5d406f07184d9442e08a01a52454af20279c827`.
For every fixed deterministic machine and the stated polynomial
bounds $`Q,G\ge1`$, there are $`a,c\gt0`$ such that, for all
sufficiently large $n$,

```math
 \Pr\!\left[\mathcal Q,\ M\le a n^2/(\log_2 n)^{3/2}\right]
 \le 2^{-c n/\sqrt{\log_2 n}} .
```

The [alternative proof](proof.md) permits $`c=1/256`$ with
sufficiently small $a$. The inputs are independent uniform pairs.
The sole verdict is the parity of $`z_i x_t`$ over positive
power-of-two lags, including lag one. Exactness is required on
every input. The work tape starts blank, and all unit work moves
through halt count, including input stalls and marker work.

**This is joint probability.** The length cap applies to submitted
words on the run being counted. The last unfinished word can be
arbitrarily long. Empty submissions and arbitrarily many calls
are allowed. At every covered length both reply indicators must
have the stated real vector norm bound for every partition of
positions. A call erases the only pending word. Its contents and
length cannot otherwise be observed. The predicate is stateless
and fixed by length. There is no call counter, position sensor,
reset or clock. These hypotheses matter to local replay.

I give no verdict on prediction with error, random choices,
particular catalogue prices, other target languages or transfers
to other models. A conditional probability given a rare cap event
would require additional information.

## Independence and adverse test

On 27 December 2026 I claimed this ticket at 09:53:58 UTC, froze at
09:54:12 UTC and pinned at 09:54:42 UTC. The default pin contains
ten files including the result record. I checked their digests
against the Git objects and used only the portions relevant to
the assigned theorem. The exact test and exposure accompany the
published result.

I previously checked alternating blocks, suffix movement, five-port
order, a polynomial-source deadline, the late shifted inner product,
the affine-line suffix and the late one-bit shuffle. I knew some
sprint and supervisor records and had used tape crossings,
projections, signed rectangles and inner products. An earlier index
search had shown the name of a replies factor file. I did not recall
reviewing the proof or precise verdict of this statement. On this
ticket only the authorized startup material and the addressed show
and claim preceded the freeze.

I tried to use a word spanning arbitrarily many crossings, a sparse
reply at an adaptively chosen length, repeated local calls or an
unfinished tail to avoid the price. I also targeted binary rank loss
from cancellations, Hamming-weight layers, nonpowers of two and
tape positions taking most advances. The frozen plan was to separate
visits and test the product of actual replies. After reading the
source I developed a different description using the first call
per visit, a cover instead of a canonical partition, and a direct
triangular certificate with a free parameter in the induction.
It shares the parent's basic split, reply product and dyadic recursion.

## Checking the pinned derivation

### Histories and the real reply tests

I checked [the two choices of cut](https://github.com/amcnamara/research-complexity/blob/c5d406f07184d9442e08a01a52454af20279c827/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-online-replies/visits.md#geometry-and-ordinary-fields).
Write $`p=\lfloor\log_2 n\rfloor`$, $`k=2^{p-1}`$,
$`t=\lceil n/64\rceil`$ and let the move budget be $`T=wc_0`$.
Every $w$ boundaries include one crossed at most $`c_0`$ times.
The old work position assigns the entire input pair. With quantiles
$L,R$ of the first $k$ advances at ranks $t$ and $`k-t+1`$,
a separation of at least $w$ gives a cut with at least $t$ on each
side. Otherwise the two prefix boundaries enclose at most $`3w`$
cells and at least $`k-2(t-1)\ge7n/32`$ advances. Save the strip
after the last prefix write. If the stop and a crossing coincide,
the departing step owns the call and the write. Save the post-step
state and landing position. Without a crossing at the stop the
advance reaching $k$ has not tested the suffix.

The [pending-word fields](https://github.com/amcnamara/research-complexity/blob/c5d406f07184d9442e08a01a52454af20279c827/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-online-replies/visits.md#pending-words-across-visits)
distinguish empty, never submitted and later submitted words.
Equal lengths and answers at successive junctions need not mean
the same submission. The continuation flag distinguishes an
intervening erasure followed by a rebuild. A live word spanning many
visits has a single final length and reply. Its nondecreasing lengths
give the assigned positions, including empty fragments. A word
abandoned at halt cannot later produce any information.

For [equation (7)](https://github.com/amcnamara/research-complexity/blob/c5d406f07184d9442e08a01a52454af20279c827/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-online-replies/visits.md#exact-form-of-a-class)
both directions work. On the projection of one side, its local
work cells, consumed symbols and held exit symbol fix its next
visit once the entering control and head are supplied. The held
symbol propagates through empty visits. If the buffer enters
nonempty and is submitted, the recorded reply drives that first
submission. Later calls start from an erasure and use only local
actions. If an entering word is never submitted, it cannot affect
the transitions. The end of the visit follows from the physical
crossing, stop or halt. Hence query fragments are functions of
the projection even if the unseen entering strings differ.

Conversely replay one donor per side. The outer cells at the stop
come from the continuation donor and the inner cells agree by the
snapshot. The recorded tests give exactly the needed replies on
the mixed words, for either outcome. All other submissions match
local histories. The cap and recorded move subtotals survive. In the
wide case the skipped boundaries up to the chosen one lie within
the left donor's region. The first quantile is fixed there and the
second by the right donor. In the narrow case the skipped closer
boundaries lie inside the strip and their recorded interval ends at
the stop. Exterior counts fix the quantile ranks within the strip.
These checks preserve the canonical choice. The deterministic
bound can also avoid the last requirement by covering inputs with
larger constant-verdict sets, as in my proof.

### Rank, factors and summation

In [the rank calculation](https://github.com/amcnamara/research-complexity/blob/c5d406f07184d9442e08a01a52454af20279c827/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-online-replies/factors.md#rank-estimates-used-below),
the leading $`2^p`$ square is block lower triangular. The two child
ranks sum to at most its rank. In the opposite-half block restrict
to relative positions with differing labels. The resulting diagonal
is all ones and entries below vanish, since the lag would be strictly
between consecutive powers of two. This lower bounds rank by
the absolute difference of the two label counts. If $v$ is parent
variance, $s$ the mean child variance and $`d_0=v-s`$, then
$`2(v^2-s^2)=2d_0(v+s)\le d_0`$ because $`0\le s\le v\le1/4`$.
Together these facts give the pinned induction. The leading side
fractions are both at least $`1/64`$ in the wide case, sufficient
for its $`n/(256\sqrt p)`$ rank estimate. In the narrow case
the $k$-shifted copy of the interior prefix positions gives rank
at least $`7n/32`$.

For [equations (2)–(4)](https://github.com/amcnamara/research-complexity/blob/c5d406f07184d9442e08a01a52454af20279c827/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-online-replies/factors.md#charging-true-answers),
a rank $r$ binary bilinear form on a rectangle of dimensions $m,l$
has sign matrix with squared operator norm $`ml\,2^{-r}`$.
Rows with different characters are orthogonal and every character
in the image has $`m2^{-r}`$ preimages. Separate substitution
preserves the vector norm bound. Tensoring multiplies prices even
for dependent fragments. Inserting the local signs and the two
projection indicators and applying Cauchy–Schwarz gives the asserted
$`2^{-r/2}`$ loss times the product of prices and the square root
of the projection densities. This last factor cannot be replaced
by the square root of the mass without further justification.

The [finite count](https://github.com/amcnamara/research-complexity/blob/c5d406f07184d9442e08a01a52454af20279c827/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-online-replies/movement.md#finite-bound-and-price)
allows four oriented edges, five exposed symbols and weakly
increasing consumed counts. At most $`c_0`$ or $`2c_0+1`$
junctions can each start one charged word. The strip costs at most
$`3wg`$ bits for $g$ bits per work symbol. For the assigned polynomial
case an independent coarse estimate suffices. With
$`w=\lfloor n/(256g)\rfloor`$ and
$`c_0=\lfloor\epsilon n/(\log_2 n)^{3/2}\rfloor`$, all fields
and log prices together, excluding the strip, cost at most
$`C(c_0+2)\log_2 n`$ bits for a fixed $C$. Choose $`\epsilon`$
small compared with $`1/(512C)`$. This fits the wide decay
$`n/(512\sqrt p)`$. The strip costs at most $`3n/256`$ against
$`7n/64`$ decay. Taking $a$ small enough that the proposed move
threshold is at most $`wc_0`$ proves the claimed order with its
non-strict inequality.

## Reproduction and limits

[The new Lean file](Pivots.lean) verifies `ReplyReview.across` and
`ReplyReview.triangular`. For every Boolean labeling on an interval
of length $`2^p`$, $`p\gt0`$, it gives an ordered list of pivots with
diagonal ones and zeros above the diagonal, of length at least
$`2^p u(1-u)/\sqrt p`$ for side fraction $u$. The implication
from that pattern to rank is by hand. The [pinned Lean file](https://github.com/amcnamara/research-complexity/blob/c5d406f07184d9442e08a01a52454af20279c827/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-online-replies/Factors.lean)
checks tensor coordinate and squared-norm products and the vector
estimate assuming the scalar spectral bound. The five printed
axiom lists use only `propext`, `Classical.choice` and `Quot.sound`.
Neither file formalizes the tape, oracle, probability, or asymptotic
argument.

* The [parent replay](https://github.com/amcnamara/research-complexity/blob/c5d406f07184d9442e08a01a52454af20279c827/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-online-replies/histories.py) reproduced 8,192
  paths, 156 records and 19,056 combinations, including 10,864
  excluded by the replies. Dropping just negative tests admitted
  4,408 false combinations and dropping just positive tests admitted
  5,280. This test fixes the ordinary visit boundaries.
* [My replay](audit.py) checks the pivot pattern and rank separately.
  It ran 132,084 cuts, including every labeling for lengths 2 through
  16, Hamming-weight balls, long runs, alternating cuts and samples
  up to 256 positions. This includes nonpowers of two. It checked
  the variance estimate with integer squares.
* The same file simulates a finite control for lags one, two and four,
  exact at all tested lengths 4, 5 and 6. It exercises a blank work
  tape, held symbols, submission on a move, local erasures, empty
  submissions, marker work, a prefix switch and an unfinished word
  longer than the cap. The stateless predicate is parity. For either
  answer and every partition, unit coordinate vectors indexed by
  each side's parity, with one side adjusted by the desired reply,
  give price one. The cap was six. Of 5,376 inputs, 4,032 passed
  the cap. The rest were tallied separately. Across the split
  choices there were 4,000 distinct records with 43,344 subsequent
  local calls counted across their paths. All 10,080 combinations
  agreed with the tests and the mass estimate held for each record.
  Omitting either polarity admitted 336 false combinations for
  that omission. These finite controls do not establish the
  unbounded-length theorem.

Run from the checkout root with the built packages in the sibling
`math` checkout. I used Lean 4.19.0 with mathlib
`c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
d=programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-check-replies
set -eo pipefail
rev=c5d406f07184d9442e08a01a52454af20279c827
parent=programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-online-replies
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
git show "$rev:$parent/Factors.lean" | (cd lean && "$HOME/.elan/bin/lean" -j2 -t0 -DwarningAsError=true --stdin)
git show "$rev:$parent/histories.py" | python3 -B -
(cd lean && "$HOME/.elan/bin/lean" -t0 -j2 -DwarningAsError=true "../$d/Pivots.lean")
python3 -B "$d/audit.py"
```

## Comparison and reassessment

The closest composition precedent I found is
[Cheung, Hatami, Hosseini and Shirley, 22 November 2022, pp. 7–8](https://morganfshirley.com/papers/gamma-2-separation.pdf#page=7).
They multiply the indicators for actual outcomes along an equality
protocol path and use submultiplicativity of the factorization norm.
Here each tape record first has to determine a split and separate
functions for the pieces of each query, even across erasures and
a transfer of the work tape. The relevant quantity is the number of
transfers, which can be much smaller than the number of submissions.

[Clifford, Jalsenius and Sach, section 4.2](https://theoryofcomputing.org/articles/v015a002/v015a002.pdf#page=15)
use the power-of-two lag pattern for streaming outputs.
[Cam, Gavoille, Le Borgne and Martiel, v2, Theorem 3](https://arxiv.org/pdf/2606.07110v2#page=9)
compare choices within sections and between sections of graph
products. The triangular argument here checks the entries from all
dyadic lags, including the extra entries arising from carries.
[Beame, Saks, Sun and Vee, Lemma 6.1](https://homes.cs.washington.edu/~beame/papers/randomts.pdf#page=26)
provide a bilinear counting precedent. For the norm see also
[Lee, Shraibman and Špalek, Theorem 9](https://www.cs.columbia.edu/~tl2383/dpt.pdf#page=7).
The single-verdict tape conclusion above is a deduction for the
specified machine. Priority remains open.

I searched the program index for adaptive replies, dyadic lags and
factorization, the public semantic index for oracle protocols and the
academic graph for the cited titles. The program search located the
current family and the related masked-aggregation question. The
offline coverage includes S2AG CS v2 on 10 November 2026 with citing
years since 2020, Crossref to arXiv in July 2026 and arXiv metadata
through 25 December 2026. Bidirectional citation lookups resolved
the [journal record for the equality paper](https://doi.org/10.1007/s00037-025-00278-3)
but missed the [conference DOI](https://doi.org/10.4230/LIPIcs.CCC.2023.1).
The [streaming preprint](https://arxiv.org/abs/1412.6935) resolved with
no local citation edges and the [journal DOI](https://doi.org/10.4086/toc.2019.v015a002)
did not resolve. The graph found the rank-width preprint with
incomplete citation data. The source locators above specify the
versions checked. I did not assume all editions coincide.

Retain this evidence for the deterministic `online` question.
Reassess before applying the argument if partial words are readable,
a submission fails to erase the buffer, the predicate has persistent
state, or the price is known only for a preferred split or polarity.
