# Changing the order between copies

**Confirmed for all three parts of the assigned statement.** This is a
CHECK of `tape-reuse-order` for the `reuse` obligation. For the stated
unary header, five modular maps and fixed tail, the conclusions are as
follows.

* For every fixed exact deterministic decider, there exist $`c,d\gt0`$
  such that for all sufficiently large $m$ at most a $`2^{-dm}`$ fraction
  of uniform seeds cost at most $`c(4m+1)^2`$ work-head moves. Charge from
  first arrival after the delimiter through halt, including movement
  after reaching the endmarker.
* A fixed deterministic machine takes $`O(N^2)`$ total time on all
  inputs of actual length $N$. The identity and reversal variants
  each take $O(N)$, with the same malformed-input requirement.
* For every $m$ and data cut, the three full membership matrices agree
  up to independent row and column permutations at that cut.

The [independent derivation](derivation.md) specifies the language,
machine, constants and time accounting. This gives a separation for
**one final decision**. Even the entire collection of individually
reindexed matrices loses relevant information about the order.

## Independence and source

I previously reviewed the alternating blocks and deterministic suffix
motion in this sprint. That exposed me to the baseline, program records,
supervisor summaries, fixed-cut matrices, delayed comparisons, splicing
and the issue of paused input. I recognized the modular shears. I did
not recall a proof or verdict for this claim. The board records the
full exposure and adverse test frozen at 07:25:09 UTC on 27 December
2026 before the deferred reading. I developed the concentration versus
dispersion argument and the two-image frequency test before opening the
parent files. I refined the constants and checked the parent's record
after pinning.

The supervisor's alignment receipt identified the source. The default
parent pin at `7537ff71260e96a50c3e106df94b4b73373e31ee` contains
[order.md](https://github.com/amcnamara/research-complexity/blob/7537ff71260e96a50c3e106df94b4b73373e31ee/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-reuse-order/order.md)
and [order.py](https://github.com/amcnamara/research-complexity/blob/7537ff71260e96a50c3e106df94b4b73373e31ee/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-reuse-order/order.py).
I inspected both with `git show` and verified both SHA-256 digests.
This verdict excludes later work, other languages, nondeterministic
claims and any transfer to circuit minimization.

## Audit of the pinned proof

**Expansion and order.** [Hoory, Linial and Wigderson, Construction 8.1
and Theorem 8.2, p. 503](https://webusers.imj-prg.fr/~julien.marche/Ref_GL_GT/LinialHooryWigderson_expander_survey.pdf#page=65)
use the same four maps and their inverses for every positive modulus,
counting loops and multiple edges. The stated unnormalized eigenvalue
bound is $`5\sqrt2`$. The survey distinguishes this statement from the
weaker estimate it proves in detail. Centering each color indicator
and summing gives at least $`(8-5\sqrt2)p/2`$ directed disagreements
for $`p=k^2`$ when each color has at most $p/2$ vertices. Divide by two
for the forward count $E$. The four paths through each bundle imply
$`E\le4(R+F)`$, where $R$ counts within-bundle changes and $F$ counts
mismatches of corresponding ports. This yields the parent's
$`R+F\gt p/20`$. My direct Fourier proof needs only
$`p\le448(R+F)`$ and avoids reliance on the sharper spectral estimate.

**What the record fixes.** At fixed $m$ a deterministic machine has a
common configuration just after the header. The input can advance only
once past each data bit. A legal word requires a test of the marker,
since an extra symbol must be rejected. The parent's choice of a shifted
partition captures all post-header movement with at most one boundary
per move across the set of shifts. Every $h$-th local advance ends a
label, with $`h=\lfloor p/2\rfloor`$. Counting that step in the old
label handles a simultaneous mark and crossing. The stored contents
are those of the departing tile **after** the write. They allow a
change of donor at the mark even if the head returns much later.
A mark without a crossing also records the new offset.

The record determines the consumed intervals and their tile labels.
A visit may read its exit position without advancing. The arrival
symbol fixes exactly this possible overlap, even through zero-advance
visits. The new state and entry position agree and no absent tile can
change. Thus the visits of one donor per label can be pasted through
halt. The mixed input must be accepted even if it is slower. A split
first-to-middle pair then fixes a distinct seed bit across the entire
record class. A different third copy cannot repair unequal values.

**Costs.** In the parent's notation there are at most
$`s=\lfloor3m/h\rfloor\le180`$ marks for $`k\ge2`$. With crossing
allowance $a$ there are at most $r=a+s$ events. The nondecreasing
consumed counts use at most $`\binom{3m+r}{r}`$ choices. A mark has
one snapshot and at most $w$ possible offsets at tile width $w$.
The five event types, state and three arriving symbols explain the
factor $`(15q)^r`$ for $q$ states. There are at most $r$ label
changes. Hence the parent's record count $U$ gives at most
$`U2^{r-p/20}`$ as a fraction of seeds. The displayed limiting
estimate follows with $`3m\le60p`$ and the elementary binomial bound.
Taking $w$ and $a$ to be sufficiently small positive constant
fractions of $p$, rounded down, makes $`\log_2 U+r\lt p/40`$
eventually, while $`wa=\Omega(N^2)`$. This avoids a separate logarithmic
payment for each crossing time.

**Independent adverse test.** I first sought a single work boundary
balancing the source bits. Such a boundary need not exist for clustered
advances. The [two cases](derivation.md#two-cases-for-a-fixed-record)
address that failure. Save the contents of just one overloaded interval
after the first block and reconstruct the other intervals. If none is
overloaded, keep a single donor per physical interval throughout the
run. This avoids the parent's local marks. Both cases are exponentially
small after summing over records. With the explicit weaker estimate one
may take $d=1/17920$ and a sufficiently small machine-dependent $c$.

**Algorithms and matrices.** Each cyclic unit rotation is possible with
a one-bit carry and full sweeps. The unary header bounds the work area
even on a failed parse. There are $`4k^2-2k`$ rotations, including
self-rotations, and all auxiliary tally operations fit the same quadratic
time bound. The [cut maps](derivation.md#explicit-permutations-of-entire-matrices)
act on complete blocks. At a cut inside the middle copy, permute both
outer copies. Else undo the middle permutation on the side containing
it. This gives bijections on all rows and columns directly.

## Checks and replay

From the checkout root run the following.

```sh
r=programs/information-transport/sprints/one-tape-time/runs/tape-dec27
d="$r/tickets/tape-check-order"
rev=7537ff71260e96a50c3e106df94b4b73373e31ee
git show "$rev:$r/tickets/tape-reuse-order/order.py" | python3 -B -
python3 -B "$d/audit.py"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -t0 -DwarningAsError=true "../$d/Order.lean")
node graph/github_math.cjs "$d/derivation.md" "$d/review.md"
```

The parent replay passed rotations and projections through $m=500$,
327,680 binary assignment pairs, 678,570 local partitions and the
small-set expansion tests for $k=2,3,4$.

[Independent tests](audit.py) gave these results.

| Test | Coverage and result |
|---|---|
| Two-image map | 89,216 distinct outputs counted by modulus through $k=128$. Giving both cones the diagonal creates a collision already at $k=8$. |
| Full matrices | 24,447 symbolic cuts for the three orders, including nontrivial grids. All 1,749,408 entries through $m=5$ and the degree distributions including zeros agreed. |
| Header and data | 98,301 word and order pairs through length 14, 1,353 basis seeds and 32,940 truncations, extensions or single-bit changes passed. This is a functional replay. The time accounting is by hand. |
| Adversarial record | A finite machine compares three identical eight-bit blocks, sometimes holding the checked bit across a crossing. It also sweeps on the marker. At two widths and five local caps, 16,896 ordered splices with distinct donors passed, including 10,752 mixtures different from either donor, counting multiplicities. There were 2,304 simultaneous marks and crossings. |
| Erasures | Omitting arriving symbols admitted 270,336 failed pairings among 456,192 trials. Omitting saved tile contents admitted 23,040 among 52,736. Erasure changes the groups of compatible donors. These are controls for the splice argument. |

[Lean 4.19.0](Order.lean) with zero trust and fatal warnings verified
`OrderReview.two_images` using `propext`, `Classical.choice` and
`Quot.sound`, and `OrderReview.order` using `propext` and `Quot.sound`.
These prove disjointness modulo the grid size for the specified signed
images, and the label inequality for four permutations of a vertex list.
Fourier analysis, grid bijectivity, machine semantics, the record count,
the algorithms and the matrix maps remain hand arguments.

## Antecedents and decision

[Maass, pp. 677 and 679](https://igi-web.tugraz.at/PDF/25.pdf#page=5)
studies polydromes and credits Galil with suggesting a two-dimensional
expander implemented by multiple sweeps for a related lower bound.
The citation on [p. 692, item 4](https://igi-web.tugraz.at/PDF/25.pdf#page=18)
is to Gabber and Galil. [Galil, Kannan and Szemerédi](https://www.sciencedirect.com/science/article/pii/0022000089900366)
relate graph separators to simulation. [Dvir and Wigderson, Corollary
1.5](https://theoryofcomputing.org/articles/v006a012/v006a012.pdf#page=5)
give a quadratic online nondeterministic simulation bound. Here a
fixed order and a uniform slice of legal inputs require movement from
the end of a common header, with a single final output. The reviewed
claim also includes two controls with the same individual cut matrices.

The shared program index, public semantic search and offline title
and citation searches offer partial coverage. The snapshots include
S2AG computer science through 10 November 2026 with citing years from
2020, Crossref to arXiv links through July 2026 and arXiv metadata
through 25 December 2026. Citation lookup located the Maass conference
paper, the expander survey and Dvir–Wigderson, but missed
`10.1016/0022-0000(89)90036-6`. I used the publisher's abstract for
the separator comparison. I claim no priority.

For `reuse`, the control rules out predicting motion from separately
reindexed cuts alone. A further test would need a condition retaining
how successive cuts fit together on the actual target language. This
proof uses forced equality of separated copies to invalidate a mixed
word. A sparse family of accepted words inside a larger language need
not have that property.
