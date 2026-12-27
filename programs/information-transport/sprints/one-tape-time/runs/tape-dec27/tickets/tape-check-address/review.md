# Independent check of the positive address bound

**Confirmed under `update`.** I checked [equation (2)](https://github.com/amcnamara/research-complexity/blob/29149a4b945ab7e52f966b12ce6f75df042bd7f0/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-update-address/address.md#model-and-claim)
of `tape-update-address` at `29149a4b945ab7e52f966b12ce6f75df042bd7f0`.

Fix the deterministic machine, counting terminal states in $Q$.
Choose the array $A$ with $`2^d`$ independent uniform $d$-bit rows.
Let $`c=6Q+2`$, $`e=\lfloor2^{d/(2c)}\rfloor`$ and
$`r=\lceil2^{3d/4}\rceil`$. For all sufficiently large $d$,

```math
 \Pr_A\!\left[\forall\, p\ \text{exact},\quad
   \Pr_{i\ \mathrm{uniform}}\!\left[E_p(i,A[i])\le e\right]
   \lt 2^{-d/4}\right]\ \ge\ 1-2^{-dr/2}.
```

Each preparation can choose the entire two-way work tape, including
infinite advice, the head position and the initial state after
seeing $A$ and $d$. It must use the same configuration before
every query. It must halt with the correct equality verdict on
every $`i\,z`$. Only positives are measured in the inner probability.
There is a single local work head, a fixed alphabet and separate
one-way input with pauses and a persistent marker. There is no
clock, coordinate observation or reset. Charge each site once if
it changes through the answer, even if its symbol is restored.
Elapsed time is unrestricted.

## Exposure and independent test

Claimed at 10:12:31 UTC on 27 December 2026, frozen at 10:12:47
and pinned at 10:13:05. The default pin covers twelve files,
including the result record. I verified their digests. My prior
work in this run covered alternating blocks, suffix motion, five-port
order, a polynomial-source deadline, the late shifted inner product,
the affine-line suffix, the late one-bit shuffle and erased adaptive
replies. I had seen sprint and supervisor material and index results.
That familiarity includes free preparation, crossings and projection
arguments. I did not recall a proof or verdict for the exact claim.
Only the permitted startup files and addressed show and claim preceded
the freeze. The exact exposure and test are in the result record.

I tried to implement a binary decision tree by walking arbitrary
distances on a held bit and using repeated edits of very few cells
to change the route. Before reading the proof I recorded a proposed
test using fixed walks, a bound on destinations across a cut, a
tree of short paths, interval tables and the first $r$ forced rows.
This substantially overlaps the pinned argument. The common failure
of the proposed evasion is that a newly reached event has a last
segment on unchanged symbols. Across a fixed cut, entering state
and held letter determine where that segment must stop.

After reading the proof I developed [a second derivation](proof.md).
It takes only $r$ successful histories. A parent comes from the last
departure from an already active site. A site's rank is its earliest
activation number among the histories. At a cut, count crossing
edges by the child's rank, with a sign for direction and a separate
root contribution. For any two different prefixes, the smallest
rank added between them has an increased count. No parent of
a site in that rank can be newly included.

This gives at most $`(2h+1)^{6Q+1}-1`$ sites for
$`h=2d+e+2`$. The proof records only excursions actually used by
the selected histories. A common description transfers their
acceptance between preparations, even when the selections differ.
No queries on the unused parts of an infinite tape have to be
resolved. A single representative per description fixes $r$ rows
by exactness. This also avoids any cost for naming the addresses.

## Audit of the pinned proof

### Which sites matter

In [the common set argument](https://github.com/amcnamara/research-complexity/blob/29149a4b945ab7e52f966b12ce6f75df042bd7f0/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-update-address/address.md#a-common-finite-set-of-positions)
a jump ends **at the scan for the first event**, before any write
or advance in that event. At a cut the first passage on such a
jump keeps its input letter. There are $`3Q`$ state and letter
choices in each direction, plus one possible unit destination per
direction. A walk that never encounters an event supplies no jump.
The union of destinations across the cut has size at most $c$,
even though the number of crossing walks may be unbounded.

The shortest-path tree selects just one incoming edge per nonroot.
The destination bound therefore bounds its number of crossing
edges. Every cut inside a component left after deleting the path
between the two spatial extremes is crossed by a deleted path edge
in the original order. The cap drops by at least one. The remaining
component's intrinsic diameter is at most the original tree diameter.
With outdegree $`D=3Q+2`$ the undirected degree is at most $`D+1`$,
as required for the recurrence. This yields a polynomial of degree $c$
in the radius for the fixed machine.

With $`n=2d`$ the number of retained fresh steps is at most
$`n+e+1`$. A first change can consume a bit simultaneously.
Repeated scans of a changed site use its original distance bound,
even after restoration. From the last retained scan one unit move
and a single jump suffice for the next fresh event. Use the
**updated** input letter for this restart. When the previous
step moves directly to another event, its jump can have length
zero on the line. The initial segment can start at the original
head. The radius $`2(n+e+1)`$ thus covers the event sites on all
the relevant runs, including marker work. Mere traversal of a
site does not activate it.

### Excursions and cost

For [the gap tables](https://github.com/amcnamara/research-complexity/blob/29149a4b945ab7e52f966b12ce6f75df042bd7f0/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-update-address/address.md#erasing-the-distances)
stop at the landing before reading a listed symbol. It may have
changed since the previous departure. No gap entry can observe
the absolute position or the duration of the excursion. Empty
intervals yield immediate transfers. Returns to the starting
endpoint, including on exterior rays, are possible. A diverging
gap walk or an event within the gap invalidates the simulation.
Neither can block a finite accepting history of cost at most $e$.

For a transition giving the answer, apply its write and test the
budget before accepting. There is no further excursion to simulate
even if that step moves. A stationary step also needs no table.
Advancing on the end marker does not consume a real bit. With
these conventions a repeated simulated configuration, including
the cursor and first-change flags, cannot lead to a first answer.
The gaps are still original at every simulated scan. Thus even
an arbitrarily slow negative query cannot supply a false positive.

For $s$ listed sites, the exact bit charges using
$`b(x)=\lceil\log_2 x\rceil`$ sum to

```math
 (s+1)+s(b(G)+1)+b(Q)+(s+1)6Q\,b(2Q+1)
```

for $G$ work symbols. This fits equation (5) including both rays,
the start mark and the unary terminator.

### Probability

Each realized descriptor of an exact preparation lists a partial
function. If it lists at least $r$ rows, agreement on the first $r$
already has probability $`2^{-dr}`$. Distinct descriptions may give
overlapping events, which the union bound permits. The descriptor
length is $`O_M((2d+e+1)^c)=O_M(2^{d/2})`$. Hence it is at most
$`dr/2`$ eventually. Finally $`r-1\lt2^{3d/4}`$ even when $d$ is a
multiple of four. Dividing by $`2^d`$ gives the requested strict bound
simultaneously for all exact preparations of the sampled array.
There is no averaging over preparations or time bound on negatives.

## Verification and reproduction

[Address.lean](https://github.com/amcnamara/research-complexity/blob/29149a4b945ab7e52f966b12ce6f75df042bd7f0/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-update-address/Address.lean) proves `Address.augment`,
`Address.invariant` and `Address.common` for the abstract frozen
walk and trace. I checked the translation in [the replay notes](https://github.com/amcnamara/research-complexity/blob/29149a4b945ab7e52f966b12ce6f75df042bd7f0/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-update-address/checks.md).
The label contains the state and current letter. On a fresh site
a change takes precedence over a simultaneous advance. A changed
site can restart the walk without following its original transition.
A terminal action can use a dummy successor. [Growth.lean](https://github.com/amcnamara/research-complexity/blob/29149a4b945ab7e52f966b12ce6f75df042bd7f0/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-update-edits/Growth.lean)
at the pinned revision matches the dependency at
`010b88793b983d4a61493ce59a82f215ef4b1d8c` byte for byte.

[Cuts.lean](Cuts.lean) proves `AddressReview.separate`, `encode`
and `capacity`, including the count of padded lists of signed ranks.
The premises are a decreasing rank along parent links and a bound
on nonzero terms at each prefix. The connection to actual transitions,
the replay and both probability arguments are by hand. All printed
axiom lists used only `propext`, `Classical.choice` and `Quot.sound`
or subsets thereof. The checks used Lean 4.19.0 with warnings fatal
and trust level zero. My file uses mathlib
`c44e0c8ee63ca166450922a373c7409c5d26b00b`.

* [The pinned simulation](https://github.com/amcnamara/research-complexity/blob/29149a4b945ab7e52f966b12ce6f75df042bd7f0/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-update-address/replay.py) reproduced 5,746 direct
  runs, including 2,137 divergent runs, and 34,476 budget comparisons.
  All agreed. Using only the initial site lost 1,165 acceptances.
  The `lists` check in [counts.py](https://github.com/amcnamara/research-complexity/blob/29149a4b945ab7e52f966b12ce6f75df042bd7f0/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-update-address/counts.py) found 625 partial
  functions among 65,536 masks on 256 arrays.
* [My test](audit.py) uses one fixed finite control for $`d=2`$.
  The first address bit chooses a direction and the second chooses
  the near or far record. The machine compares proposed bits at
  unchanged cells and carries the comparison to the next station.
  It makes a marker excursion, restores earlier symbols and changes
  a new cell on the answering move. All positives leave just one
  cell different at halt, yet each changes three or four distinct
  cells. This tests the need for a permanent change record.
* I varied absolute positions, corridor lengths and quiet backtracking
  across three layouts of each of the 256 arrays. All 12,288 direct
  decisions agreed with equality. The test enumerated every nonempty
  subset of positives within each budget of three or four, giving
  17,955 selections and 137,892 prefix checks. For each selected
  tree it checked the crossing labels on all integer cuts between
  endpoints and uniqueness of the signed profiles within that tree.
* Grouping within each budget and selection size gave 879 description
  classes. Every class contained all three layout types and met the
  bound $`4^{4-r}`$ on distinct arrays for selection size $r$. Across
  these classes 36,924 checks of forced queries on member tapes
  passed. Dropping the newly exposed letter from the table keys
  gave eight conflicting groups for singleton selections at fixed
  address and budget. This tests the record format. Finite examples
  alone cannot verify the asymptotic statement.

Run from the checkout root with the sibling `math` packages built.
The script reads the parent and its imported Lean dependency as
Git objects. Only the list test is run from the counting file.

```sh
r=programs/information-transport/sprints/one-tape-time/runs/tape-dec27
d="$r/tickets/tape-check-address"
rev=29149a4b945ab7e52f966b12ce6f75df042bd7f0
parent=programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-update-address
set -eo pipefail
python3 -B - "$rev" "$parent" "$r" <<'PY'
from pathlib import Path
from tempfile import TemporaryDirectory
import os,sys,subprocess as sp
rev,parent,run=sys.argv[1:]
def src(p):
    return sp.check_output(['git','show',rev+':'+p])
with TemporaryDirectory() as obj:
    cmd=[Path.home()/'.elan/bin/lean','+leanprover/lean4:v4.19.0','-t0','-j2','-DwarningAsError=true']
    Path(obj,'Growth.lean').write_bytes(src(run+'/tickets/tape-update-edits/Growth.lean'))
    Path(obj,'Address.lean').write_bytes(src(parent+'/Address.lean'))
    sp.run(cmd+['-o','Growth.olean','Growth.lean'],cwd=obj,check=True)
    sp.run(cmd+['Address.lean'],cwd=obj,env={**os.environ,'LEAN_PATH':obj},check=True)
sp.run([sys.executable,'-B','-'],input=src(parent+'/replay.py'),check=True)
sp.run([sys.executable,'-B','-'],input=src(parent+'/counts.py').split(b'def shattering(')[0]+b'lists()\n',check=True)
PY
python3 -B "$d/audit.py"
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
here="$PWD/$d"
cd lean && "$HOME/.elan/bin/lean" -t0 -j2 -DwarningAsError=true "$here/Cuts.lean"
```

## Attribution and scope

The closest active-position argument I found is
[Ďuriš et al., MFCS 2020, Theorem 4](https://drops.dagstuhl.de/storage/00lipics/lipics-vol170-mfcs2020/LIPIcs.MFCS.2020.30/LIPIcs.MFCS.2020.30.pdf#page=5).
They count active points across input traces to show that polynomial
advice suffices for deterministic one-way automata. Both tapes
are one-way in their model. [Küçük, Say and Yakaryılmaz, v2, Lemma 1](https://arxiv.org/pdf/1312.2268v2#page=5)
bound the number of prefix classes in terms of supplied advice
length. Here the advice can be infinite and the machine can both
return and edit. The argument must bound access using only the
number of changed sites and arriving input bits.

[Carton and Dartois, 2021 preprint, Definition 4 and Lemma 5](https://arxiv.org/pdf/2103.15651v1#page=5)
give finite behaviors of two-way automata by entry and exit sides.
These behaviors apply locally with a held letter on a gap that is
never changed. [Chang, ITCS 2024, Proposition 18](https://drops.dagstuhl.de/storage/00lipics/lipics-vol287-itcs2024/LIPIcs.ITCS.2024.26/LIPIcs.ITCS.2024.26.pdf#page=13)
places polynomial neighborhood growth in the context of minor-closed
classes. Both site bounds here are direct. The [Uçan abstract](https://www.researchgate.net/publication/391026208_Multi-Head_Two-Way_Finite_Automata_with_Advice)
concerns multiple advice heads and disputes earlier two-way arguments.
I did not adjudicate that dispute or rely on either result.

I searched the shared program index by text and vectors, the
historical index, public semantic collections and academic titles
for advice tapes, two-way advice heads, edited cells and growth
under cutwidth bounds. The program hits included the earlier
first-edit work. The historical index and some vectors were stale.
The local academic graph covers S2AG CS v2 from 10 November 2026
with citing years since 2020, July 2026 Crossref to arXiv links
and arXiv updates through 25 December 2026. I checked references
and citations using preprint and publication identifiers where
available. The MFCS record had references but no incoming S2AG
hits. The graph resolved Chang's [preprint](https://arxiv.org/abs/2311.06726)
but missed its ITCS DOI. It found the [Frei et al. conference record](https://doi.org/10.1007/978-3-030-81508-0_13)
but missed the [journal DOI](https://doi.org/10.1142/S0129054122440063).
The [Uçan DOI](https://doi.org/10.1142/S0129054125500121) resolved
without local citation edges. I checked versions as cited and
used previews only for these later two-way leads. Priority is open.

Retain the deterministic single-query finding under `update`.
A free transition to an arbitrary child would bypass the cut
bound. A nondeterministic machine could guess a record while the
input waits, so a crossing label would no longer fix the next
event. The proof charges distinct changes anywhere on that run,
including scratch space. It does not force overwriting a particular
live encoding or give a sum across runs. Reuse elsewhere would
require showing that a small description of successful continuations
forces comparable information about the preparation. I give no
verdict on such transfers, other machine models or other parent
claims.
