# Checking the grid bound with a deficit of binary choices

**Confirmed under `reuse`.** I checked the fixed-deficit consequence
of [equation (2)](https://github.com/amcnamara/research-complexity/blob/b1b9beba7e6d5191e05c774844f6c9837c53621f/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-reuse-budget/prediction.md#machine-and-conclusion)
at `b1b9beba7e6d5191e05c774844f6c9837c53621f`. Put $`p=k^2`$, $`m=kp`$ and
$`B=\lfloor(1-\epsilon)k\rfloor`$ for fixed $`0\lt\epsilon\lt1`$.
For all sufficiently large $k$, the assigned law satisfies

```math
 \Pr_{u,b}\!\left[\exists\ \text{accepting path with } M\le a_*kp^2\right]
 \le 2^{-\epsilon k/2}+2^{-c_*p},
 \qquad a_*,c_*\gt0 .
```

The constants depend only on the machine and $`\epsilon`$. The $m$
target bits $u$ are independent and uniform, all five ports are
set from their prescribed targets, and the $k$ selectors $b$ are
independently uniform after all the data. One preparation per header
must serve every continuation. The charge $M$ includes all work
moves after the delimiter through halt, including input pauses
and work on the permanent marker.

Every binary alternative costs one bit, including a choice of
when to branch. The input can only stay or advance and no unread
choice is observable. The finite control sees its state and the
scanned symbols, writes only the old work cell and moves at most
one cell. There is no clock, coordinate query or reset. The
argument uses soundness on **all formatted words** at this header.
It needs no assumption on malformed words. In particular a mixture
of two sampled inputs need not satisfy all five equalities.

## Exposure and method

I claimed the review at 10:28:14 UTC on 27 December 2026, froze
my test and exposure at 10:28:30 and pinned at 10:28:50. The
default pin covers ten files, including the result record. I
verified the digests against the named Git objects.

Earlier assignments covered alternating blocks, suffix movement,
five-port order, the polynomial-source deadline, the late shifted
inner product, the affine-line suffix, the late one-bit shuffle,
erased adaptive replies and prepared address edits. I knew
crossing and projection arguments, delayed selectors, free
preparation and some sprint, supervisor and index material.
**The source uses my earlier five-port estimate.** This is
substantial prior exposure. I did not recall reviewing this
specific probability claim or its proof. Only the allowed startup
material and addressed show and claim preceded the freeze. The
result record preserves the original wording.

I tested whether variable timing or stopping could communicate
additional choices, or a long shared computation at the marker
could avoid paying separately for disagreeing blocks. I recorded
the proposed two-selector test before seeing the proof. In a
subsequent checkpoint before opening the derivation I specified
one common offset for the two paths, a tile snapshot on large
classes and mixing by label. These ideas overlap work already
known in this run.

[My derivation](proof.md) uses two complete paths for a fixed
word of choices. It splits a largest class in every differing
block, even a light block. It bounds the diameter of the cheap
selector set directly. The source instead predicts each bit by
comparing the two separation counts across all offsets. The
paired argument can choose its partition with knowledge of both
futures. It obtains an exceptional seed probability of at most
$`2^{-\beta kp/2}`$ for a fixed positive $`\beta`$ depending on
$`\epsilon`$. This is enough for the assigned estimate and does
not establish a single-history predictor.

## Audit of the pinned argument

### Branches and records

Fix a seed and pad the actual branch list to $B$ bits. Two runs
with that word agree until the last data advance, including the
state update on that step. Induct on steps. Before a branch,
the need to branch is forced by the current local configuration.
At a branch both runs use the same next bit. This induction does
not look at the newly exposed first selector. An early accept
can drain the input without moving the work head or taking
choices. Infinite paths supply no accepting witness. Thus at most
$`2^B`$ data histories matter, even with selector-dependent choices
after the cut.

In [the whole-path record](https://github.com/amcnamara/research-complexity/blob/b1b9beba7e6d5191e05c774844f6c9837c53621f/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-reuse-budget/prediction.md#a-record-for-one-whole-accepting-path)
the tile on the step advancing past a bit owns it. A visit can
see its consumed bits and the held symbol just beyond them.
The record fixes that symbol, including through consecutive empty
visits. Relative head positions suffice on an arbitrary prepared
line. On a simultaneous crossing, write and split, save the
contents **after** the old-cell write. A snapshot can also be
needed for a tile away from the head. Other tiles retain their
own donors and all previous writes.

The [mixing argument](https://github.com/amcnamara/research-complexity/blob/b1b9beba7e6d5191e05c774844f6c9837c53621f/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-reuse-budget/prediction.md#what-exact-soundness-forces)
works for one whole label at a time. Cumulative choice counts
at visit ends fix the segment taken from the padded string, even
when a donor's elapsed time differs. Hence the mixed path stays
within the budget. No upper bound on its time or motion is used.
Soundness forces agreement on each separated **target**, with
one bit charged even when several incoming checked ports are
separated. For $t$ such targets there are at most $`2^{m-t}`$
possible seeds per record.

### Simultaneous exceptional set

For $`C\lt m`$ crossings and $h$ heavy blocks the monotone input
counts have at most $`\binom{7m+C}{C}`$ possibilities. Two directions,
$q$ post-states and three exposed letters cost another
$`(6q)^C`$ possibilities. The weakly increasing choice counts have
at most $`\binom{C+h+1+k}{k}`$ possibilities. Their log is
$`O(k\log(k+1))`$, even if one choice was used very early and the
next at halt. The padded word, selector, extra cut metadata,
offset and crossing count fit in that same order. There is no
factor of $`\log k`$ per crossing from naming positions.

A heavy block separates over $`p/2`$ checked zeroth ports at its
snapshot. With the source's $`W=\lfloor p/(16g)\rfloor`$ for $g$
bits per symbol, $`hgW\le t/8`$. Let
$`F(x)=x\log_2(1+1/x)`$ for positive $x$ and $`F(0)=0`$.
The crossing list costs at most $`L_MmF(C/m)`$ bits by the
binomial estimate, including zero cost for an empty list.
If $`t\gt\theta p+LmF(C/m)`$ with $`L\ge2L_M`$, the union bound
at fixed $`C,t`$ has log at most

```math
 L_MmF(C/m)+O_M(k\log(k+1))-7t/8
 \le -3t/8+O_M(k\log(k+1)).
```

The overhead is $`o(p)`$ and there are polynomially many choices
of $`C,t`$. For $`C\ge m`$ the asserted estimate is automatic with
$`L\ge1`$. Thus [equation (4)](https://github.com/amcnamara/research-complexity/blob/b1b9beba7e6d5191e05c774844f6c9837c53621f/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-reuse-budget/prediction.md#a-simultaneous-seed-bound)
holds on a common good set of seeds. It already covers all
selectors, offsets and accepting paths.

### Expansion and the final probability

For each modulus the [earlier direct proof](https://github.com/amcnamara/research-complexity/blob/6966ce399a53c9731153b4da869d6fde832e0ff5/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-check-order/derivation.md#a-direct-estimate-for-the-four-shears)
bounds the variance by 28 times the sum $D$ of the four normalized
squared differences. I checked the low-frequency step again. The
two unit translations have total energy at most $`2D`$ by subtracting
the two versions of each shear. Outside the small frequency square
the multiplier is at least $`2-\sqrt2\gt1/2`$. Thus if $V$ is total
nonconstant mass and $G$ is small-frequency mass,
$`V-G\le4D`$. On nonzero small frequencies the two images per point
are globally distinct. Ties of absolute coordinates go in one
cone only. No output coordinate exceeds $`3k/8`$ in absolute value.
The squared triangle estimate gives $`2G\le3V/2+6D`$ and hence
$`V\le28D`$.

There is also an external check independent of that proof.
[Hoory, Linial and Wigderson, Construction 8.1 and Theorem 8.2](https://webusers.imj-prg.fr/~julien.marche/Ref_GL_GT/LinialHooryWigderson_expander_survey.pdf#page=65)
give the graph of exactly these four maps and their inverses,
including multiplicities and loops at all moduli. For its adjacency
matrix $A$ and mean-zero real $f$, using uniform inner products,
the same energy equals $`\langle f,(8I-A)f\rangle`$ and is at
least $`(8-5\sqrt2)\lVert f\rVert_2^2`$ by that theorem.
Either estimate suffices.

In a light block each zeroth-port color class has mass at most
one half. Summing the indicator variances gives at least one half,
hence at least $`p/112`$ differing forward edges. Each internally
divided bundle can account for at most four, and every remaining
differing edge forces a separation in the orientation that checks
it. Each target has exactly four incoming forward edges counted
with multiplicity. Thus [equation (5)](https://github.com/amcnamara/research-complexity/blob/b1b9beba7e6d5191e05c774844f6c9837c53621f/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-reuse-budget/prediction.md#from-one-record-to-a-prediction)
holds. The intervals witnessing internal changes of bundle labels
are disjoint across bundles. They charge at most $C$ crossings,
including moves on an earlier advance.

For a wrong prediction, twice the separation count summed over
offsets for the actual orientation dominates the sum for both
orientations. At $`\theta=1/8192`$ the prediction distance therefore
satisfies

```math
 d_H(b,\widehat b)
 \le896\theta+448(2L+1)kF(M/(Wm)).
```

Indeed $`\min(C,m)\le mF(C/m)`$. The crossing counts over all
offsets sum to $M$. Averaging uses the increasing concave $F$,
whose second derivative at positive $x$ is
$`-1/((\ln 2)x(1+x)^2)`$. The first term is less than one
half, so doubling the second suffices for a positive integer
distance. For large $k$ use $`W\ge p/(32g)`$ and
$`F(\lambda x)\le\lambda F(x)`$ for $`\lambda\ge1`$.

Choose $`0\lt\delta\lt1/2`$ with $`H_2(\delta)\le\epsilon/2`$.
Continuity at zero allows a sufficiently small move constant
so that all cheap paths satisfy $`d_H\le\delta k`$. No prediction
uses a selector symbol. With at most $`2^B`$ centers, the uniform
selector fraction on each good seed is at most
$`2^{B-k+kH_2(\delta)}\le 2^{-\epsilon k/2}`$, including the
floor in $B$. The bias argument in [the second proof](proof.md#the-selector-fraction)
verifies the finite volume bound. Adding the seed exception
gives the claim.

## Verification and limits

* [Predict.lean](https://github.com/amcnamara/research-complexity/blob/b1b9beba7e6d5191e05c774844f6c9837c53621f/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-reuse-budget/Predict.lean) checks the finite prediction
  inequality and cover, given the summed expansion and cost
  bounds. I replayed `GridBudget.predictorCover` and its
  dependencies. [Order.lean](https://github.com/amcnamara/research-complexity/blob/6966ce399a53c9731153b4da869d6fde832e0ff5/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-check-order/Order.lean) checks the
  small-frequency injection `OrderReview.two_images` and a
  permutation count.
* [Pair.lean](Pair.lean) checks `BudgetReview.bill` from a
  color inequality and the separation hypotheses, and
  `BudgetReview.projected` from one-label mixing and the two
  sets of checked ports. The labelled tape arguments, Fourier
  estimate, record lengths and probability analysis are hand
  proofs. All printed axioms in the three checks are drawn from
  `propext`, `Classical.choice` and `Quot.sound`.
* The [parent audit](https://github.com/amcnamara/research-complexity/blob/b1b9beba7e6d5191e05c774844f6c9837c53621f/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-reuse-budget/audit.py) reproduced 711 tree shapes and
  172,032 label and difference trials. It also illustrates the
  danger of ignoring the actual counts at visit ends.
* [My simulation](audit.py) uses a finite control for $`k=2`$
  with at most one binary choice. It can guess the first selector
  on seeing the first data bit, guess the second at the marker,
  or take no choice. One alternative affects whether to start
  moving immediately. A bounded control field tracks progress
  relative to the fixed start, updated solely by its own moves.
  The machine has no head sensor. The two work cells per block
  can each hold 24 bits. Checks on the marker revisit both blocks
  in selector-dependent order.
* On all 256 seeds, four selectors and two padded words, 1,024
  runs branched early, 512 late and 512 used no choice. Prefixes
  agreed for each fixed seed and word. Each sampled positive
  had an accepting path. I also checked all 192 single-bit
  changes to the all-zero data over all selectors against the
  equality predicate. These tests cover this finite control,
  with no assertion of the asymptotic probability at side two.
* The initial simulation carried the entire right work symbol at
  each join. Every mixed word then coincided with a donor. To
  test a genuine mixture I used the row-local check available
  when the first selector is guessed to be one. At side two its
  checked images stay within the row. Carrying the row verdict
  suffices, leaving the ignored ports free to differ.
* At all offsets for widths one through five the final audit
  grouped 15,360 paired records into 8,432 classes, including
  1,136 with multiple seeds. The saved tile could be away from
  the head or split on a crossing. All 44,064 replayed mixtures
  matched the assembled step histories and passed the chosen
  orientation checks. Of these, 1,920 lay outside the sampling
  law. Removing the saved tile contents produced 424 groups with
  conflicting values on separated coordinates. A separate check
  verified 91,392 small-frequency images across all moduli from
  2 through 129.

Use the following commands at the checkout root with Lean 4.19.0
and the sibling `math` checkout built. I used mathlib
`c44e0c8ee63ca166450922a373c7409c5d26b00b`. The script reads
the exact parent objects and only imports the helper functions
used by its audit from `layout.py`.

```sh
r=programs/information-transport/sprints/one-tape-time/runs/tape-dec27
d="$r/tickets/tape-check-budget"
rev=b1b9beba7e6d5191e05c774844f6c9837c53621f
parent=programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-reuse-budget
prior=6966ce399a53c9731153b4da869d6fde832e0ff5
set -eo pipefail
python3 -B - "$rev" "$parent" <<'PY'
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess as sp,sys
rev,parent=sys.argv[1:]
with TemporaryDirectory() as tmp:
    for name in ['audit.py','layout.py']:
        Path(tmp,name).write_bytes(sp.check_output(['git','show',rev+':'+parent+'/'+name]))
    sp.run([sys.executable,'-B','audit.py'],cwd=tmp,check=True)
PY
export LEAN_PATH="$(python3 -B - <<'PY'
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
python3 -B "$d/audit.py"
here="$PWD/$d"
cd lean
git show "$rev:$parent/Predict.lean" | "$HOME/.elan/bin/lean" -t0 -j2 -DwarningAsError=true --stdin
git show "$prior:$r/tickets/tape-check-order/Order.lean" | "$HOME/.elan/bin/lean" -t0 -j2 -DwarningAsError=true --stdin
"$HOME/.elan/bin/lean" -t0 -j2 -DwarningAsError=true "$here/Pair.lean"
```

## Comparison and reassessment

[Maass, Transactions AMS 292 (1985), Theorem 4.1, p. 692](https://igi-web.tugraz.at/PDF/25.pdf#page=18)
uses a nondeterministic guess of a defect to separate time bounds
on machines with a single work tape. Here an accepting path must
be sound for a conjunction and every binary choice is counted.
The [string guessing manuscript by Böckenhauer et al., Lemma 1 and Theorem 1](https://citeseerx.ist.psu.edu/document?doi=e56ff36f96e6eeb467e0957920e6ec2ce657188a&repid=rep1&type=pdf#page=6)
uses the entropy bound for Hamming balls. See also
[Boyar et al., section 7, Theorem 7.1 and discussion](https://imada.sdu.dk/u/lenemf/Research/adviceSurvey.pdf#page=16).
The grid problem asks for one verdict. The connection to guessing
comes from proving that a small movement budget restricts the
possible late selectors for a common history.

I searched the program and public semantic indexes, the historical
index and academic titles for limited nondeterminism, one-tape
time, expander graphs and string guessing. The former advice
record `j20-02-advice` also identified the volume argument.
The historical index and some vectors were stale. The local
academic graph includes S2AG CS v2 dated 10 November 2026 with
citing years from 2020, Crossref to arXiv from July 2026 and
arXiv updates through 25 December 2026. I checked references and
citations under the [Maass conference DOI](https://doi.org/10.1145/800057.808706),
[expander survey DOI](https://doi.org/10.1090/S0273-0979-06-01126-8)
and [string guessing journal DOI](https://doi.org/10.1016/j.tcs.2014.06.006).
They had incoming S2AG matches but no outgoing matches. The graph
missed the [Maass journal DOI](https://doi.org/10.1090/S0002-9947-1985-0808746-4).
I read the journal scan for Maass. For string guessing I could
inspect an indexed excerpt and the survey. The report download
was unavailable. I did not verify equivalence of the editions.
Priority remains open.

Retain the stated grid probability bound under `reuse`. Counting
only accepting paths on a completed input would leave the number
of different data histories across selectors uncontrolled.
Likewise a free choice of when to guess could carry information
outside the budget. Any transfer would need both a bound on
those histories and soundness on the mixed formatted inputs.
This review gives no verdict on other budget regimes, upper
constructions, circuit transfers or other parent claims.
