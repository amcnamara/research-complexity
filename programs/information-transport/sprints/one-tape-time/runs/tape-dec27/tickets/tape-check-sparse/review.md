# Independent review of the sparse predicate probability bound

**Confirmed.** For the assigned model, with $`\ell=\log_2(n+2)`$, some fixed $`a,b\gt0`$ give, for every sufficiently large $n$,

```math
\Pr\left[\exists\text{ accepting path with }
\max(D,L)\le a\,n^{2-\nu}/\ell^{3/2}\right]\le 2^{-b n/\sqrt\ell}.
```

The probability is over independent fair pair bits. The existential quantifier is inside the event. The same path must meet both budgets, counting repeated submissions in $L$ and excluding its abandoned tail. The argument uses soundness on every input and needs no bound on the number or length of accepting histories.

## Scope and independence

I checked the [opening statement](https://github.com/amcnamara/research-complexity/blob/7e4d062c93aae59d650dee78e2fa4ee44606634d/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-online-sparse/result.md), the relevant [visit and rectangle proof](https://github.com/amcnamara/research-complexity/blob/7e4d062c93aae59d650dee78e2fa4ee44606634d/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-online-sparse/replay.md) and the [count and scale estimates](https://github.com/amcnamara/research-complexity/blob/7e4d062c93aae59d650dee78e2fa4ee44606634d/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-online-sparse/joint.md#from-names-to-the-joint-bound) of `tape-online-sparse` at `7e4d062c93aae59d650dee78e2fa4ee44606634d`. The linked result preserves the default directory and result pin, with eight SHA-256 digests. This verdict concerns only the displayed event and the stated [model and hypotheses](proof.md#claim-and-conventions).

On 27 December 2026 UTC I claimed at 11:06:30, froze my test and prior exposure at 11:06:48 and pinned at 11:07:23. I completed the deferred reading after freezing. I served in earlier checks of alternating blocks, suffix movement, order, source deadlines, late inner product, affine lines, one-bit shuffle, erased adaptive replies, address edits, limited choices and interval measures. In particular I knew the earlier deterministic replay problem, crossing arguments and the need to account for adaptive boundaries. I had seen sprint material and earlier index matches. I did not recall checking this exact sparse tail statement. The full original disclosure accompanies the linked review.

My frozen challenge was that common replies might exclude enough mixed histories to invalidate the rectangle argument, especially with many guesses, large rare words, hidden fragment lengths, empty replies or uncharged abandoned tails. Before opening the pinned proof I recorded a projection index for one owner's fragments, a split by work coordinates or strip capture, and a rank argument using the diagonal blocks and the triangle across halves. These overlap the source's ideas. After reading it I therefore checked two different steps in the [independent derivation](proof.md).

* Stop dividing an interval when the two child densities differ sufficiently. A variance calculation gives many mismatches in disjoint blocks. Select one orientation, obtain an explicit triangular minor, and use orthogonal sign rows on each slice. This avoids relying on the stated graph rank analogy.
* Track the first submission in each submitting visit. Record its incoming pieces using the preceding visit with a submission, specifically its **last** erasure. This bypasses the published live-name convention. Whole local scripts from a single donor per owner stay together.

## Audit of the pinned proof

**Ordinary visits.** The mixed binary rank is the sum of the ranks in the two off-diagonal blocks. The difference-span argument bounds the mass of an all-positive product by $`2^{-r}`$ at rank $r$. In the source induction, the average child variance $s$ and the squared half-density deviation $d$ are nonnegative with $`s+d\le1/4`$, so $`2(s+d)^2-2s^2=2d(2s+d)\le d`$. The across-halves differences indeed give independent pivots, since the diagonal lag is a power of two with no larger allowable lag below it in that square. The leading dyadic square has size at least $`n/2`$. The wide split has both fractions at least $`1/64`$ there, sufficient for the source's $`n/(256\sqrt{\lfloor\log_2 n\rfloor})`$ bound.

**Snapshot.** With $`k=2^{\lfloor\log_2 n\rfloor-1}`$, at least $`k-2(\lceil n/64\rceil-1)\ge7n/32`$ prefix positions belong to the interior in the narrow case. The matching positions $k$ places later belong to the continuation owner. That owner has the exterior tape from its own prefix visits. The saved interior, head and state suffice at the switch, including a simultaneous crossing. Writes belong to the departing cell. The cursor reaches $k$ on an advance that has yet to read the next symbol. At all crossings the held pair links repeated observations to its eventual consumer, even across visits with no advance.

**Submissions.** A nonempty pending word submitted later identifies one occurrence across consecutive junctions until the next erasure. Lengths at these junctions with the two endpoints determine each owner's ordered slots, including empty pieces. A continuation flag distinguishes an unbroken word from an erased and rebuilt one. Submitting on a crossing step uses the departing visit. An empty buffer carries no information about earlier erased calls. A permanently abandoned tail has no later effect. The number of named submissions is bounded by the number of junctions and their lengths sum to at most $L$.

**Common replies and guesses.** At length $m$, a nonempty row of the sparse relation identifies its full row argument. All other rows have the common reply in every column. Thus $`K_m+1`$ classes suffice, even when $`K_m=0`$ or the designated reply changes with $m$. Refine by all these classes at once. Each projected input can use any one complete retained donor, preserving that donor's private choices across its visits. Adaptive calls after an erasure are local until another word spans visits. Every mixed input so obtained accepts. Soundness applies even when the mixed history exceeds the original budget. There is no multiplication by ambiguity.

**Scale.** With $`w=\lfloor n/(256g)\rfloor`$ and $g$ bits per cell, the source saves at most $`3n/256`$ strip bits against linear rank. For the question's cutoff $`Z=a n^{2-\nu}/\ell^{3/2}`$, both resources are at most $`n^2`$ and $`Z/n\to\infty`$. There are $`O(1+Z/n)`$ junctions. Concavity bounds the index cost, apart from constant fields per occurrence, by $`O(\ell (Z/n)^{1-\nu} Z^\nu)=O(a n/\sqrt\ell)`$. The ordinary fields fit the same budget, with constants independent of $a$ for sufficiently large $n$ at fixed $a$. A sufficiently small $a$ leaves the required negative exponent, also after summing over possible move counts. Integral row classes suffice. I found no failed premise for this implication.

## Controls and verification

[audit.py](audit.py) tests all 65,772 colorings satisfying the balance condition at lengths 2, 4, 8 and 16. It checks the number of selected pairs and the diagonal and zero triangle of the resulting minor by integer arithmetic.

For the buffer, the test uses a predicate whose sole exceptional word at positive length $m$ is $`0^m`$, with the exceptional bit alternating by length. The empty reply is fixed. It enumerates 18 local scripts in each of three visits, including a subsequent append determined by an earlier reply, and uses three owner patterns. It compares all ordered pairs with matching fields and at least one submission. Counts below are comparisons across patterns, including equal donors.

| Record | With equal projection labels | Of these, different per-visit call counts | Mismatches admitted by omitting labels |
| --- | ---: | ---: | ---: |
| First calls | 715,117 | 371,982 | 20,001 |
| Source junctions | 3,232,267 | 2,726,948 | 64,425 |

Every comparison with equal labels preserved the expected replies. The following three-visit control explains the source continuation flag. Use owners zero, one, zero. In one history append zero, do nothing in the middle visit, then append one and submit. In the second append one, append zero and submit in the middle visit, rebuild with zero there, then append one and submit in the last visit. At each junction both histories report one carried bit, two eventual bits and the same eventual reply. Mistaking the rebuild for a continuation classifies both as default rows for a single word. Mixing the outer visits of the first with the middle visit of the second now submits `00` instead of `10` at the middle step, reversing its reply. The actual records distinguish these cases.

The four-visit strip control includes a paused pair at a crossing, variable work writes, private bits, a pending word at the stop and a suffix that reads the strip and submits. All 11,264 pairs matching the full fields replayed, including 3,584 combinations different from either donor. Omitting the snapshot led to 11,264 mismatches among 22,528 pairs. Omitting the held pair led to 33,792 among 45,056. These examples test specific pasting rules. They make no universal minimality claim.

**Formal boundary.** [Stops.lean](Stops.lean) proves the density-to-disagreement estimate, the stopped count and its balanced specialization. All three declarations report `propext`, `Classical.choice` and `Quot.sound`. In [First.lean](First.lean), `afterFirst` and `endWord` are axiom-free. `replayOK` and `budget` report `propext` and `Quot.sound`. The scripts assume true donor replies and, for replay, the correct tracked replies on the mixed script. The link from common projection labels to those replies, the tape simulation, the triangular minor, the rectangle and the asymptotic count are hand arguments. The finite controls do not establish the general theorem.

Run from the repository root with Python 3, Lean 4.19.0 and the built sibling math checkout at `91b68df91670a08e2adc8891dca1a78130329f1c`.

```sh
d=programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-check-sparse
python3 -B "$d/audit.py"
node graph/github_math.cjs "$d/proof.md" "$d/review.md"
libs="$(python3 -B - <<'PY'
from pathlib import Path
import json,subprocess
math=Path('../math').resolve()
libs=[]
for pkg in json.loads((math/'lake-manifest.json').read_text())['packages']:
    p=math/'.lake/packages'/pkg['name']
    assert subprocess.check_output(['git','-C',str(p),'rev-parse','HEAD'],text=True).strip()==pkg['rev']
    if pkg["name"]=="mathlib": assert pkg["rev"]=="c44e0c8ee63ca166450922a373c7409c5d26b00b"
    libs.append(str(p/'.lake/build/lib/lean'))
print(':'.join(libs))
PY
)"
export LEAN_PATH="$libs"
here="$PWD/$d"
cd lean && "$HOME/.elan/bin/lean" -t0 -j2 -DwarningAsError=true "$here/Stops.lean"
"$HOME/.elan/bin/lean" -t0 -j2 -DwarningAsError=true "$here/First.lean"
```

## Comparison and limits

* [Maass, 1985, pp. 677–679 and Theorem 3.3](https://igi-web.tugraz.at/PDF/25.pdf#page=3) treats nondeterminism with one work tape and separate one-way input for iterated polydromes. That time separation does not price an adaptive sequence of erased sparse queries. [Kuželka, September 2026 preprint, Theorem 1](https://arxiv.org/pdf/2609.32959v1#page=2) studies counts on unary inputs under a maximum over running times. Here the quantity is the mass of inputs admitting any cheap sound acceptance, with unrestricted ambiguity.
* [Clifford, Jalsenius and Sach, 2019, Section 4.2](https://theoryofcomputing.org/articles/v015a002/v015a002.pdf#page=15) and the [2014 preprint](https://arxiv.org/pdf/1412.6935#page=16) use the dyadic lag pattern to get information from a stream of outputs. Here there is one delayed parity. A product of compatible inputs is what allows testing many selected pairs using just that bit.
* [Cam, Gavoille, Le Borgne and Martiel, preprint v2, 1 December 2026, Theorem 3](https://arxiv.org/pdf/2606.07110v2#page=9) bound the binary cut rank of Cartesian graph products. The directed lag matrix also has shifts with binary carries. Adding entries can lower binary rank. The triangle check is needed to transfer the geometry. The independent stopping argument directly constructs the minor.
* [Cheraghchi, Hirahara, Myrisiotis and Yoshida, STACS 2021, Theorem 16](https://drops.dagstuhl.de/storage/00lipics/lipics-vol187-stacs2021/LIPIcs.STACS.2021.23/LIPIcs.STACS.2021.23.pdf#page=11) address randomized circuit-size testing with arbitrary oracle and queries of subpolynomial length. The target, soundness requirement and restriction on replies here differ. The present count permits long submissions and prices the sum of their lengths.

Searches covered sparse and erased oracle queries, nondeterministic tape crossings, dyadic parity, multi-partition rectangles and cut rank. The program index returned the pinned parent. The historical index had stale vectors and used lexical retrieval. I also checked the public index and web sources. Offline title and reference checks used S2AG CS v2 of 10 November 2026 with citing years since 2020, July 2026 Crossref links and arXiv updates through 25 December 2026. I checked both citation directions, including the Maass conference and journal identifiers, streaming preprint and journal, graph preprint, and STACS and journal identifiers. The graph missed several journal or proceedings identifiers and had incomplete references. I used the primary editions linked above without assuming all editions are identical. **Priority remains open.**

The decision under `online` is to accept the stated probability estimate for the independent pair stream. Its premise is a cardinality bound on one reply class per length. This check makes no claim about movement alone, a matching construction, further joint or catalogue tradeoffs, or the separate raw truth-table task. An application there still needs to supply the input structure and the corresponding one-bit rectangle obstruction. Recheck any change to the model or the pinned argument.
