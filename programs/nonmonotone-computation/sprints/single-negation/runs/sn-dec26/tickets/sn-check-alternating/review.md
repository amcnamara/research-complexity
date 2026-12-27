# CHECK of finite extraction for alternating compositions

**All three comparisons are confirmed** at the [assigned revision](https://github.com/amcnamara/research-complexity/blob/c7e2740f09dbed2d35c4006295564e47436d2da5/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/reports/2026-12-27-015846-staffing.md#L3) `3b8ac43697bb651373fdc06509e7a8b0f3c77249` of `sn-alternating-copies`.

| Outer function | Verdict for every length |
|---|---|
| OR of $r$ ANDs on disjoint rows of size $r$, every integer $`r\ge2`$ | Confirmed. $`S_0(f)\le 2c+2^d`$. |
| $`z_1\lor(z_2\land z_3)`$ | Confirmed. $`S_0(f)\le 2c+2^d`$. |
| Every increasing nonconstant $G$ other than AND or OR on a subset, including when some coordinates are unused | Confirmed. $`S_0(f)\le\max\{c+2^d,(2n+1)(2c+1)\}`$. |

The [hypotheses](https://github.com/amcnamara/research-complexity/blob/3b8ac43697bb651373fdc06509e7a8b0f3c77249/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-alternating-copies/statement.md) include the **supplied** four positive circuits with joint cost at most $c$, $`m=a+b+1+d`$, disjointness at every raw input, global intersection for all opposite short sets, and both coverages. A short set counts distinct indices. The target is one nonconstant increasing $f$ on the full $n$-cube. Redesign is unrestricted and nonuniform. There is no unresolved imported hardness premise. The availability of these presentations at low cost from arbitrary one-NOT sources remains open. The conclusion supplies no general deletion theorem.

## Independence and record

I froze my test and exposure at 02:03:35 UTC on 27 December 2026. Earlier checks of pairs, adjacent budgets, signed lists, three, one pair, cells, six, code, gain, clip, sharing and misses exposed me to duality, projections, two-sided short proofs, counting distinct labels and outer compositions. Before this ticket I had also seen the subject of a report describing extraction for two distinct minimal true sets. The frozen record gives the full disclosure.

I derived [a second route](derivation.md) and wrote [the selection lemma](Choose.lean) before reading the pinned mathematical argument. I knew from the supervisor's post-freeze instructions that the general claim overlaps a supervisor result. The post-freeze revision check also showed that an extra replay for a shorter list had been added. I used the eight original files from `git show`. An intermediate change to `formal.py` was [separated from the reviewed files](https://github.com/amcnamara/research-complexity/commit/3fe54dcb6780718ddf36c35d9210f6ddecdef022). All eight pinned digests matched main again. The later supplementary proof and stronger list bound are outside my verdict.

## Checks on the pinned implications

**Three words.** In [the two tests](https://github.com/amcnamara/research-complexity/blob/3b8ac43697bb651373fdc06509e7a8b0f3c77249/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-alternating-copies/interval.md#restriction-and-the-two-tests) the parent uses $`U(P(X))`$ above the target and $`V^*(P(X))=\neg V(\overline{P(X)})`$ below. At a false input the right proof lies in $`Q(\bar X)\subseteq\overline{P(X)}`$, so positivity of $V$ makes the lower test zero. At a true input where it errs, the whole complement is accepted by $V$. If it had size at most $b$ it would be a short right proof disjoint from a short left one. That argument needs the intersection condition away from the two bank images. Similarly a false positive of the first test needs at least $`a+1`$ labels on the left.

With $w$ a false word accepted in the first test and $u$ a true word missed in the second, the ordered endpoints $`(w,0,0)`$ and $`(w,u,1)`$ contain $`(w,u,z)`$ between them for every $z$. The target there is $`f(z)`$. The gap in the **same** bank has at most $`(a+d)-(a+1)=d-1`$ positions. A constant bank cannot distinguish the two signs, since their short proofs would then be disjoint. Thus both failures are impossible when $`d=0`$ or $`d=1`$. A zero proof budget on either side is impossible here as well. Both signs occur, so an empty proof would have to meet an opposite proof.

For gap size $t$, the parent's [subset circuit](https://github.com/amcnamara/research-complexity/blob/3b8ac43697bb651373fdc06509e7a8b0f3c77249/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-alternating-copies/interval.md#gate-count) pays for $`2^t-1-t`$ nontrivial conjunctions and at most $`2^t-1`$ ORs. Intermediate conjunctions can be shared even when only some final terms are used. The sum fits within $`2^d`$ and the restricted bank costs at most $c$. Each early exit uses at most two circuits capped by $c$, including when fresh copies are needed. Dualization exchanges AND with OR and exchanges the constants at zero extra cost. Only the successful circuit is built.

My separate proof uses $`\neg V(Q(\bar X))`$ for the lower test, realizable by dualizing both $Q$ and $V$. It can give a different answer when the inclusion is strict. My table uses two cofactors at each variable. Both routes have the required price.

**Square.** Two rows suffice. Keep one position in the first and two in the second. The remaining entries of these rows are top words, and later rows are all bottom words. This also works for $`r=2`$. On the right side each constant must be complemented in the abstract input to $Q$. Substituting in the already complemented right image performs this automatically. No mixed label is assumed to depend on a single row.

**General outer function.** In [the grouped construction](https://github.com/amcnamara/research-complexity/blob/3b8ac43697bb651373fdc06509e7a8b0f3c77249/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-alternating-copies/outer.md), a nonsingleton minimal true set $T$ and a position $i$ in it omitted by another true set give three groups. In the parent's order, they are the outside of $T$, the remainder of $T$ and $i$. The patterns $`010,011,110,001`$ give $`0,1,1,0`$. Both zeros are proper subsets of $T$, the first one is $T$ and the other contains the alternative true set. This proves all three identities in (9), including the two sections where a test input varies on the full cube.

When both errors occur on a common pair the preceding interval argument applies. Otherwise each false–true pair is handled by one or both of the corresponding tests. The parent's nested AND/OR construction preserves every previously removed answer by attaching tests in reverse order. The product of the two surviving cardinalities is initially less than $`2^{2n+1}`$ and halves at each step. No membership test for the surviving sets is charged or needed. My [finite selection proof](derivation.md#an-arbitrary-mixed-outer-function) discards the tests of one kind at the end. This agrees with the idea in the [supervisor argument](https://github.com/amcnamara/research-complexity/blob/7dad13720eedd71d7d4ab074553834a98587141e/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/reports/outer-functions.md), which also uses the extremal words of $f$. Count the general implication once. I did not review the stronger numerical bound in that report.

## Independent adverse tests

[adverse.py](adverse.py) checks the following facts.

* An ordered low and high input gives six possible patterns at each index, from positivity of $P$, reversed order of $`Q(\bar X)`$ and disjointness. Up to simultaneous permutation there are 1,715 patterns of banks with one through seven labels, representing 335,922 ordered assignments of patterns to indices. The high left and low right supports must share an index. With one such marker, let both tests accept its presence or any oversize set. Across 10,395 choices of patterns and positive budgets, the two versions of the upper endpoint test differed 4,107 times. The pinned tests both erred in 235 cases. The alternative test also erred in 45 of those. Neither error pair was possible for deficits zero and one. For deficits two through four the maximum numbers of switching positions were one through three. All 730 assignments inside the selected intervals passed the positive table check. The enumeration is exhaustive for endpoint patterns and uses these specific tests throughout.
* A square on two-bit words has a repeated output, a mixed raw label, constant bits and a strictly smaller right image than the left complement. For the AND, OR and projection seeds the checks covered 768 raw inputs, ten anchor pairs and 40 surviving words. The pinned lower test fails on each selected high word while the alternative lower test succeeds. For this fixture every resulting three-position cofactor circuit uses 14 gates beyond the bank.
* On all 19,683 three-by-three tables of row marks, column marks or both, all 151,632 possible sequences of eligible choices passed. Of these, 46,656 used both kinds of choices. Keeping just the side that completed its cover was sound.
* A negative control has $`a=b=d=1`$ and four labels. With the target false and true respectively the left support is $`\{2,3\}`$ and $`\{1,2,3\}`$, while the right image is $`\{1\}`$ and the empty set. The left test accepts label one or any oversized set. The right accepts label one or four. All enabled short pairs meet. Yet label four alone is a short right proof disjoint from label one and is the complement of the high left support. The conclusion of the upper error count in (4) fails. A separate control with a shared constant label on both sides shows why disjointness matters. These are failures of proof steps under weakened assumptions.

## Formal and computational scope

[The formal record](formal.md) identifies the exact definitions and replay. Lean 4.19.0 checked `ProjectionCheck.tripleBound`, `gridBound` and `outerBound` using the pinned `Alternating.alternating` and `Alternating.grouped`. The new file derives the group identities, substitutions, finite enumeration and distinct label convention. The link from the four physical circuits to those semantic assumptions is explained by hand. [Choose.lean](Choose.lean) independently checks the finite cover selection. No dependency on a later supplement is needed.

I replayed the pinned [formal runner](https://github.com/amcnamara/research-complexity/blob/3b8ac43697bb651373fdc06509e7a8b0f3c77249/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-alternating-copies/formal.py) and [finite checks](https://github.com/amcnamara/research-complexity/blob/3b8ac43697bb651373fdc06509e7a8b0f3c77249/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-alternating-copies/check.py). They reproduced the seven printed axiom lists, all contained in `propext`, `Classical.choice` and `Quot.sound`, plus 86,406 group choices, 1,658,880 alternating and 7,630,848 majority raw input checks, and 5,636 final nested decisions. Finite tests do not establish the universal costs.

## Related evidence

[Kardeş v1, Lemma 2.1 and Remark 2.2](https://arxiv.org/pdf/2612.00464v1#page=4) already use the ternary restrictions to eliminate a unary NOT. In the notation of that remark interchange the first two arguments to obtain the four patterns above. [Cruz, TR26-361](https://eccc.weizmann.ac.il/report/2026/361/download/#page=1) concerns a disjunction of at least $`2^q`$ independent copies with $q$ NOTs. I checked its indexed abstract. The live report site returned a temporary service error. [Jukna v3, Lemma 1](https://arxiv.org/pdf/2207.08701v3#page=7) relates circuit terms to supports of minimal true words. The cost here concerns two families of bounded-size label sets with a global intersection guarantee. [Ko's tournament argument for selectors](https://urresearch.rochester.edu/fileDownloadForInstitutionalItem.action?itemFileId=1909&itemId=1545#page=4) is a related use of nonuniform choices. The table here has two different sides and permits two marks per entry.

The [earlier analysis of copies](https://github.com/amcnamara/research-complexity/blob/f7eeaf9332d3e5d8b33e5a93c9695b45cca5c482/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-growing-copies/axes.md) discusses a bound on the number of newly present labels at one step of a disjunction. Here the two endpoints bound a common set of possible positions. The [earlier deficit question](https://github.com/amcnamara/research-complexity/blob/80e5dd1911e2ac2ce7ebef117a2b09b966783c68/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-proof-deficit/result.md) for general presentations of a single function remains distinct. No general transformation from a short-proof presentation of a single copy to one of its composition was checked.

I searched program, historical, full-text and academic indices for composition, short proofs, selectors and bipartite tournaments. I checked references and citations where resolved for `2207.08701`, `10.1016/j.dam.2024.09.023`, `10.1016/0022-0000(83)90013-2` and `2612.00464`. The historical index flagged stale data. The snapshot includes S2AG CS v2 of 2026-11-10 with citing years from 2020, partial July 2026 Crossref links, arXiv metadata through 2026-12-25 and selected OpenAlex updates. The Cruz title was unresolved locally. Priority is open.

## Replay from the checkout root

```sh
set -eo pipefail
r=3b8ac43697bb651373fdc06509e7a8b0f3c77249
s=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26
d=$s/tickets/sn-check-alternating
p=$s/tickets/sn-alternating-copies
python3 -B -Werror "$d/adverse.py"
node graph/github_math.cjs "$d/"*.md
```

```sh
set -eo pipefail
r=3b8ac43697bb651373fdc06509e7a8b0f3c77249
s=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26
d=$s/tickets/sn-check-alternating
p=$s/tickets/sn-alternating-copies
export PATH="$HOME/.elan/bin:$PATH"
(cd lean && lean --version)
python3 -B - "$r" "$p" "$d" <<'PY'
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess, sys

rev, parent, ticket = sys.argv[1:]
with TemporaryDirectory(dir=ticket) as replay:
    for name in ("formal.py", "Interval.lean", "Outer.lean", "check.py"):
        blob = subprocess.check_output(["git", "show", f"{rev}:{parent}/{name}"])
        (Path(replay) / name).write_bytes(blob)
    for test in ("formal.py", "check.py"):
        subprocess.run([sys.executable, "-B", "-Werror", test], cwd=replay, check=True)
PY
```

See [the projection replay](formal.md#reproduce) and [the independent selection replay](derivation.md#checked-finite-selection-lemma) for the new Lean files. After publication run `node --test graph/test_markdown_math.cjs`.
