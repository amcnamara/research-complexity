# Deadline acceptance on the polynomial source

## Verdict

**Confirmed for both assigned claims.** I checked the [published estimate](https://github.com/amcnamara/research-complexity/blob/c3d2add035fd7eeeb5f0aaaeafdc8a8f81b2ae64/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-source-mass/mass.md)
and [local counting argument](https://github.com/amcnamara/research-complexity/blob/c3d2add035fd7eeeb5f0aaaeafdc8a8f81b2ae64/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-source-mass/local.md)
of `tape-source-mass` at `c3d2add035fd7eeeb5f0aaaeafdc8a8f81b2ae64`.
The default pin covers its directory and result. All 17 file digests
matched the objects at that revision.

1. **Membership is finite and pointwise.** Every coefficient choice in
   the question gives an element of $Y$, for every admissible $n,S$
   and each specified power basis. This uses increasing binary addresses,
   wire zero least significant, free constants, fanout and output choice.
   My circuit uses at most $`34rn^2`$ gates.
2. **Time is a uniform asymptotic conclusion.** For the same source law,
   $`\mathbb E_X p_X\ge1/2`$ and $`p_y\le 2^{-S}`$ for every
   $`y\notin Y`$ imply $`L=\Omega(NS/(n^2\log S))`$.
   The machine has up to $N$ states, fresh local randomness, a pausable
   forward input with permanent marker and one zero-initialized binary
   work tape with a left endpoint. Acceptance is a visit to a final
   state at or before $L$. There is no time or correctness assumption
   after $L$.

This is a statement about probabilities averaged over this particular
source, counting seeds with multiplicity. A positive cap can allow
fast accepting paths even on every word. No exclusion of such paths,
constant-error lower bound, general complexity class consequence or
priority claim follows here. The review covers the two statements in
the assignment. I give no verdict on further claims in the parent
directory.

## Independent test

The linked parent is `tape-source-mass` in `tape-dec27`. The
obligation is `source`. At 07:52:20 UTC on 27 December 2026 I froze the
test and exposure for this assignment. Previous work in this sprint
included the alternating, suffix and order reviews, the baseline and
supervisor summaries mentioning local mass, joint records and small
per-input error. I had seen the polynomial donor and seed distribution
background, including the recent preprints. I did not recall a proof or
precise verdict for this claim. I worked out the [counting argument](derivation.md),
[two counting lemmas](Mask.lean) and small experiments before opening
the parent proof. I wrote [the inversion check](Deadline.lean) after
examining the pinned proof.

My main adverse test was a randomized computation spreading acceptance
among many paths, with mixed paths that could overrun the deadline.
The independent argument uses one shared table of transition choices
indexed by time and observation. It records absolute start and end
times for each visit. A product of admissible local patterns gives a
count of **distinct assignments** at this same deadline. Donor paths
that yield the same assignments earn no additional credit.

An error bound for a fixed input word cannot be applied directly to an
input chosen using the random choices. Instead, build a fixed family
of subsets of input positions from short records. A particular
successful run outside a small exception has a witness in that family.
Fill its positions with fair bits and count the resulting errors.
Sum over the fixed family before averaging over the random choices.
The estimate uses the cap only for words outside $Y$.

## Checking the pinned argument

In the parent's notation write $`f=\lfloor\log_2 S\rfloor`$,
$`k=16\lfloor KP/32\rfloor`$ and $`H=(2f+6)S+f+2`$.
Here $H$ bounds the log of the YES catalogue. My separate derivation
uses different letters and a different selection rule.

**Time and randomness.** A fresh finite response table at each step
gives the right law on any fixed input. The next observation depends
only on earlier steps. Thus arbitrary real transition weights still
give a finite mixture, and only one local response in each time
slice is used on any run. With the time in the proof's control and
no transitions at $L$, the accepted language of a component has both
required inclusions. Each member has a path by $L$, and any acceptance
belongs to the language. Initial acceptance is retained. The auxiliary
drain after acceptance can be removed at the first final state. When
$`65536nL\le Nk`$, the enlarged control has size at most
$`N(L+1)\le2^{3n}`$. This simulation gives no clock to the tested machine.

**Local count.** Suppose fast seeds without a mask attaining (3) had mass above
$`2^{-128n}`$. The parent's restriction to these seeds retains the
full seed count as denominator when bounding bad records. Each color
owns at most $k$ consumed bits. Small projection sets can only cause
a loss on records whose price is below their bit count, where the
row argument covers even partial rows. The charge includes the union
over colors and record lengths. One restricted reference therefore
meets all the needed projection bounds. Its local costs add to at
most $B$, the left side of (1) of the local argument with
$`W=3n`$, $`d=128n`$ and $`b=11e`$ for $e$ defined below. In
particular, the cost of snapshots is included.

For total retained bit count $j$ and charge $c$, deleting a color
whose cost per bit is at least $B/N$ preserves $`Nc\le Bj`$.
If all remaining nonempty colors have lower ratios, every subset
satisfies the ratio. Deleting only while $`j\gt H+k+c`$ preserves
$`j\ge H+1+c`$ since each deletion loses at most $k$ bits. Thus at
termination $`c\le C=\lfloor B(H+k)/(N-B)\rfloor`$. Empty colors
can be dropped. Each change of membership across consecutive input
positions requires a switch involving a selected color, with a
different input cursor for each change. The $15n$ bits charged per
such switch pay for a mask with at most $`t=\lfloor C/(15n)\rfloor`$
changes. This yields at most $`2(N+1)^t`$ possible masks.

The switched visits match absolute times, boundary states, head and
cursor positions and the input symbol following each switch. This
last field handles a pause that sees a bit another visit will consume.
Work contents agree at ownership changes. Thus a choice of one pattern
per selected color works simultaneously with the unchanged complement.
There are at least $`2^{j-c}`$ different assignments. Even removing
all of $Y$ leaves an accepted NO fraction of at least $`2^{-C-1}`$
among independent fair replacements. This contradicts the alleged
exception for the chosen reference.

**Averaging.** For any fixed donor and mask, the expected accepted NO
fraction is at most $`2^{-S}`$ by the hypothesis on each word.
The witness mask may depend on the schedule. Summing the probability
of a fraction at least $`2^{-C-1}`$ over the fixed library gives

```math
  \mathbb E_X p_X\le 2^{-128n}+2^{2+E-S},\qquad E=C+(n+1)t .
```

This is where both the small mask library and the pointwise quantifier
matter. There is no need to identify a single mixed path with high
probability. The [parent controls](https://github.com/amcnamara/research-complexity/blob/c3d2add035fd7eeeb5f0aaaeafdc8a8f81b2ae64/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-source-mass/controls.md)
also exhibit a four-step versus five-step timing failure, equivalent
to my example after complementing the last bit. The independent
probability test below uses different random choices.

**Uniformity and the drain.** For the deadline range above, put
$`e=1+\lfloor\sqrt{n(L+N)k/N}\rfloor`$. The cost bound
$`Bk\le54eN`$ and $`180e\le k`$ give $`10B\le3N`$.
Together with $`40E\le43C`$ and $`C(N-B)\le B(H+k)`$ they give
$`Ek\le83e(H+k)`$. Half completeness forces $`S\le E+4`$.
Since $`k\le16S`$, $`f\ge24`$ and $`S\ge f`$, we have
$`H+k\le4Sf`$. Using $`S\ge8`$ we get
$`k\le1024ef`$. Squaring and using $`e^2N\le4n(L+N)k`$ gives

```math
 Nk\le2^{22}n(L+N)f^2,\qquad NS\lt2^{34}n^2(L+N)f .
```

The second inequality uses $`Sf\lt4096nk`$ from the row parameters.
For larger deadlines the first inequality already follows from
$`Nk\lt65536nL`$. Thus there is no upper restriction on $L$ here.

For an explicit threshold, let $`a=\lfloor\log_2 n\rfloor\ge24`$.
By induction $`2^{16}(21+3a)\le2^a`$. Using $`n\lt2^{a+1}`$ gives
$`2^{35}n^2(21+3a)\le2^{21+3a}\le S`$.
In particular $`f\ge21+3a`$. Since $`2^i/i`$ is nondecreasing for
positive integers, $`2^{35}n^2 f\le2^f\le S`$. This absorbs the
extra $N$ steps and proves $`NS\lt2^{35}n^2 fL`$.
The independent [direct argument](derivation.md) gives
$`L\gt2^{-47}NS/(n^2\log_2 S)`$ already for $`n\ge64`$.

## Verification coverage

### Independent argument

[Mask.lean](Mask.lean) uses lists with multiplicities. On Lean 4.19.0
with zero trust and warnings as errors, `TimedMask.projected` and
`TimedMask.transfer` use only `propext` and `Quot.sound`. The first
bounds a covered event by the fiber size times the number of possible
projections. The second allows the record or subset to depend on the
successful seed for one fixed table of randomness.

For `transfer` use all seeds, the list of cheap records, all decodable
subsets and all fair replacement strings. The function `fast` tests
acceptance by the deadline on the fixed machine choices. On each
nonexceptional success the number of accepting replacements is at
least $1/D$ of all replacements, while at most $1/(2D)$ are in the
catalogue. The conclusion, divided by the seed and replacement counts,
is exactly the required sum of error probabilities with factor $2D$,
plus the sum of record exceptions. Field arithmetic, tape semantics,
the witness construction, estimates on description lengths and
averaging over arbitrary real transition probabilities remain hand
arguments.

[Independent finite checks](audit.py) use integer arithmetic. The
small instances test individual steps outside the asymptotic parameter
range. They do not simulate an exponentially long truth table at the
large thresholds.

* The budget inequalities passed 5,345 cases including both exact
  endpoints at 137 lengths, with jumps in the block width and logarithms.
* Two polynomial bases in each of two small fields gave 2,136 block
  evaluations matching direct Horner evaluation. All 484 tested
  projections meeting the row limit were uniform, counting 960 seed
  occurrences beyond the number of distinct tables.
* In a randomized eight-bit equality example the input can be held,
  the work head can be clamped at zero and the run works on the
  endmarker. All 73,104 timed combinations accepted by the deadline.
  Of these 58,848 changed the word and 14,112 changed more than one
  window. The replay checks initial acceptance at deadline zero and
  deadlines one step before, at and after a possible first hit.
* In the same example, replacing one specified second-copy bit of
  the zero word by a fair bit gives erroneous acceptance probability
  $27/162$. Selecting the bit with knowledge of the random choices
  raises this to $65/162$. The sum over the four fixed choices is
  $108/162$. The test detects the incorrect use of a single fixed
  probability bound after adaptive selection.
* For a three-bit word with middle zero, spend one extra step for a
  one in each outer position. The first tile reads the first bit, the
  second reads the remaining two. The untimed crossing information
  agrees for `100` and `001`, both finishing at step four. Taking
  the slower piece from each gives `101` and takes five steps.
  An arrival time distinguishes the two donors.

### Checking the finite-mixture theorem

I rebuilt the 20 required modules of the [v1.0.1 release](https://github.com/khanukov/mcsp-adaptive-splicing/tree/0e8c140844593eb0e6e868521a9842d5d59e494f)
through `Distribution`, then the nine pinned modules through
[Donor.lean](https://github.com/amcnamara/research-complexity/blob/c3d2add035fd7eeeb5f0aaaeafdc8a8f81b2ae64/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-source-mass/Donor.lean), in isolation.
I verified the release checksums and the dependency checkout revisions
against its manifest, including mathlib
`c44e0c8ee63ca166450922a373c7409c5d26b00b`. The pinned
`Transport.donorError` checks the actual row map and YES inclusion
as well as the scaled real-weight inequality and the price estimate
within the given deadline range.

[Deadline.lean](Deadline.lean) imports this exact theorem.
`TimedMask.deadline` derives the explicit bound above for $`n\ge2^{24}`$
for all deadlines, including the eventual growth step. It uses the
cardinality of the seed type, half completeness multiplied through
by that cardinality, nonnegative real weights summing to one, both
language inclusions for each component, the cap on each NO word
and $`2^S\rho\le1`$. The only reported axioms for both the parent
theorem and this check were `propext`, `Classical.choice` and
`Quot.sound`. The passage from fresh local transition probabilities
to these hypotheses remains a hand argument. This file is a check
using the parent proof. The earlier argument and `Mask.lean` stand
independently of that dependency.

### Replay

From the repository root, the independent checks and the parent
Python controls can be replayed with

```sh
set -eo pipefail
export PATH="$HOME/.elan/bin:$PATH"
r=programs/information-transport/sprints/one-tape-time/runs/tape-dec27
d="$r/tickets/tape-check-mass"
rev=c3d2add035fd7eeeb5f0aaaeafdc8a8f81b2ae64
p="$r/tickets/tape-source-mass"
python3 -B "$d/audit.py"
(cd lean && lean -t0 -DwarningAsError=true "../$d/Mask.lean")
for script in controls guards
do
  git show "$rev:$p/$script.py" | python3 -B -
done
node graph/github_math.cjs "$d/derivation.md" "$d/review.md"
```

Both parent scripts passed. In particular the controls checked 4,480
switch patterns, 82,600 color selections, 6,144 densities and 287
budget instances. Passing a control does not establish a claim beyond
the assignment.

For the linked Lean check, use Lean 4.19.0 in a clean directory
containing the verified release files. Put this directory first on
`LEAN_PATH`, followed by the built dependencies from that release.
With `scratch` set to the path of that directory, run the following
from the repository root using the shell variables above.

```sh
for module in Trim Partial Changes LocalMass Mixture ErrorBound Balance Specialize Donor
do
  git show "$rev:$p/$module.lean" > "${scratch:?}/$module.lean"
done
cp "$d/Deadline.lean" "$scratch/"
cd "$scratch"
for module in Machine Counting Partition Encoding Finite Circuit Arithmetic \
  Source Main Asymptotic Transfer Grid RowTail WordSource Packed Selector \
  Strong Consequences Uniform Distribution Trim Partial Changes LocalMass \
  Mixture ErrorBound Balance Specialize Donor Deadline
do
  lean -t0 -j2 -DwarningAsError=true -o "$module.olean" "$module.lean" || exit 1
done
```

## Prior work and limits

[Khanukov v1.0.1, source circuit and binary-order specialization](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/paper.tex#L213-L256)
gives the same source and a circuit bound of $`64n^2r`$. Its
[seed statement](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/paper.tex#L33-L46)
assumes sound acceptance and counts seeds with fast accepting paths.
[Thistlethwaite, Corollary 3](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/paper.tex#L65-L74)
requires no false positives at any time and at least half completeness
by the budget on every YES input, for a fixed rational threshold exponent.
[Cheraghchi, Hirahara, Myrisiotis and Yoshida, STACS 2021, Theorem 2](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.STACS.2021.23)
give a two-sided-error result for computing the decision problem at a
large exponential threshold. Here even the bottom of the allowed
window, $`S=2^{21}n^3`$, gives $`\Omega(Nn/\log n)`$ with source-average
completeness and a small positive pointwise NO cap by the deadline.

The remaining issue for a larger error cap is the cost of choosing
positions after seeing the schedule and the loss of density even
for those positions. A further test would ask whether some distribution
of replacements independent of the schedule can keep a constant
accepted NO probability against all mixtures with high donor success
at short deadlines. The adaptive example above explains why a single
successful choice per schedule would be insufficient. These counts
also allow nondeterministic paths inside a component. They do not
charge a deterministic work-tape update.

The search included the local programs index, public semantic search,
title and citation queries, and the linked author versions. The local
S2AG computer science snapshot is dated 10 November 2026, with citing
years from 2020. The Crossref to arXiv links extend to July 2026 and
arXiv metadata to 25 December 2026. The journal identifier
`10.1007/s00224-022-10113-9` resolved. The local citation check missed
`10.5281/zenodo.25138444` and `10.5281/zenodo.25208675`. Priority is open.
