# Excluded positions and the cost of an exact chain

**CHECK of `sb-cover`, 27 December 2026 UTC.** I reviewed the [proof](https://github.com/amcnamara/research-complexity/blob/334664b7673381040ed5daff4fd39aa21c23e341/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-cover/proof.md), supporting files and [result](https://github.com/amcnamara/research-complexity/blob/334664b7673381040ed5daff4fd39aa21c23e341/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/results/sb-cover.json) at `334664b7673381040ed5daff4fd39aa21c23e341`. The verdict covers the assigned finite statement for integers $`d\ge2`$, $`n\ge d^2`$, $`t=2(d+1)`$ and $`L=n^{d+1}`$. Write $`[k]=\{1,\ldots,k\}`$. All logs below are base two.

| Claim | Verdict |
|---|---|
| Family of $L$ distinct words of length $n$ over $`[n^2]`$ with at most $d$ pairwise agreements | Confirmed for every allowed parameter |
| Minimum fractional cover weight of $P$ | Confirmed $`td\le w\le4td`$ |
| Minimum number of complete rectangles covering $P$ | Confirmed $`td(d+1)/2\le r\le tn`$ |
| Least first separate length | Confirmed $a=0$ |
| Least second separate length | Confirmed $`\log n\le b_*\le\lceil3\log n\rceil`$ |
| Minimum larger message length of a chain | Confirmed $`\lceil(d+1)\log n\rceil`$ |

The last five verdicts hold for **every** family meeting the first condition. I froze the adverse test before reading the parent proof or code on this ticket. This was a reused session with prior exposure to the opening deterministic and public-coin checks, the fractional cover question, program records and earlier searches. The main threat was counting a rectangle again for each coordinate it can serve. I tested this by restricting to coordinate lines, bounding the uniform mass of an arbitrary rectangle and checking mixed boxes. The line restriction overlaps the parent's proof. The exchange argument and [box calculation](boxes.md) provide independent tests.

## Family and fixed binary contract

The parent uses maximal distance packing. A selected word rules out at most $`\binom{n}{d+1}(n^2)^{n-d-1}`$ words by agreement on some $`d+1`$ coordinates, including itself. Maximality makes these neighborhoods cover all $`(n^2)^n`$ words. Division and $`\binom{n}{d+1}\le n^{d+1}`$ give at least $L$ words, from which any $L$ suffice.

Independently, take a prime $`n\lt \ell\le 2n\le n^2`$ by Bertrand's postulate. Evaluate polynomials of degree at most $d$ at $n$ distinct elements modulo $`\ell`$, choosing each coefficient from the same $n$ residues. A nonzero difference has at most $d$ roots. Since $`n\gt d`$, these are $L$ distinct words even for composite $n$. This is the standard [Reed–Solomon distance argument, Guruswami, Notes 6, Theorem 2](https://phdopen.mimuw.edu.pl/zima12/guruswami-notes6.pdf#page=2).

The supplier sees $`x\in[n]^t`$, the observer $`(u,V)`$ and the reader $`(v,S,G)`$. Both row indices lie in $`[t]`$, both tables belong to the same family, and $`S\subseteq[n]`$ has at most $d$ elements. Write $`y=(u,V)`$ and $`z=(v,S,G)`$. Legality is exactly $`P(x,z)\land Q(y,z)`$, with

```math
\begin{aligned}
P(x,z)&\iff x_v\notin S,\\[0pt]
Q(y,z)&\iff u=v\ \land\ \left(V=G\ \lor\ \forall i\notin S,\ V_i\ne G_i\right).
\end{aligned}
```

The answer is $`[V=G]`$. All maps are public and deterministic, correctness is exact only on this domain, and work and descriptions are free. The separate tests compute $`D_1(\alpha(x),y,z)`$ and $`D_2(\beta(x,y),z)`$. A chain computes $`D(B(A(x),y),z)`$. Each map sees only its listed arguments. The two chain lengths count $A$ and $B$ separately, including padding. There is no additional transcript.

## Separate codes

The first decoder sees both $V$ and $G$, so an empty message works. For the second code send the pair $`(i,V_i)`$ where $`i=x_u`$. Encode the pair as one of $`n^3`$ labels before rounding. The reader compares the entry with $`G_i`$. The two promises give $`i=x_v\notin S`$ and ensure that agreement there certifies equality.

For the converse take any $`d+1`$ coordinates of a table. Restriction to them is injective, so at least one coordinate $i$ realizes at least $n$ different symbols. Otherwise fewer than $L$ tuples could occur. Choose a table for each such symbol, a single row $u$ and a fixed supplier with $`x_u=i`$. For any two chosen tables $V,W$ the common question with $`v=u`$, $`G=V`$ and $`S=\{j:V_j=W_j\}`$ is legal for both and forces opposite answers. Thus at least $n$ separate reports are required. This argument is local to one supplier. The parent's alternative concatenates the reports on $`d+1`$ public constant suppliers. The reader can choose a legal one from $S$ alone.

## Chain optimum

For any candidate first message fix a nonempty fiber $C$ and row $u$. Put $`T=\{x_u:x\in C\}`$. Two observer tables can be forced apart at that fiber and row **exactly when** they differ on $T$. If they differ there, the preceding agreement-set question works with a supplier realizing any differing symbol. If the tables coincide on $T$, opposite answers would require the question label to equal one table and the exclusion set to contain all their agreements. That would exclude every supplier in $C$. This criterion describes pairwise conflicts within a fiber. It asserts no simultaneous encoding across fibers.

Suppose the first alphabet has fewer than $L$ messages. There are $`n^t=L^2`$ suppliers, so some fiber has size greater than $L$. If every projection of this fiber had size at most $d$, the fiber would have size at most $`d^t\le n^{t/2}=L`$. Thus at one fixed fiber and row every pair of distinct tables conflicts. The supplier and question may vary by pair. The observer must use at least $L$ distinct reports there. This proves the lower bound for arbitrary partitions and one common reader. Equality follows with an empty first message and the index of $V$ as the report. A fixed binary alphabet of length below $`\lceil\log L\rceil`$ has fewer than $L$ words even at powers of two.

## Complete rectangles

Both cover lower bounds can fix one comparison label. Every supplier–reader pair satisfying $P$ extends to a legal triple with observer $`(v,G)`$. All upper constructions include every comparison label on the right.

**Fractional.** In each coordinate draw a list of $`d+1`$ distinct symbols. The first symbol in each list supplies the corresponding coordinate of the word. The remaining $d$ form that coordinate's forbidden set. For any one complete rectangle consider all pairs of a draw and a coordinate that it covers. From each hit produce $d$ draws by exchanging the first symbol in that coordinate with one forbidden slot.

The result determines the coordinate. Its first symbol there lies outside the projection of the rectangle's left side, while all other first symbols belong to their projections. The exchanged slot is the unique remaining slot there whose symbol lies in that projection. Undoing the swap recovers the draw. Thus a rectangle hits at most a fraction $`1/(td)`$ of all draw–coordinate pairs. Summing the coverage requirement with nonnegative weights gives $`w\ge td`$. This uses all maximal forbidden sets. The parent's identity submatrix also suffices by itself.

For each row independently consider a random subset of symbols with inclusion probability $`1/(2d)`$. Use it as the permitted projection on the left and take questions in that row disjoint from the subset on the right. On a legal pair, inclusion of the supplied symbol is independent of avoiding $S$, which has probability at least $1/2$ by the union bound. Distributing $4d$ weight per row according to this finite law covers every pair. No coins enter the messages. The [mixed-rectangle check](boxes.md) gives a second calculation of $w$.

**Integral.** Taking each singleton projection in each coordinate gives the $tn$ upper bound. For the lower bound fix a center word. At coordinate $v$ vary only that symbol, and require every question used on this line to exclude the center symbol at $v$. A complete rectangle hitting one such pair cannot hit a pair on another line. The other supplier has the center symbol at $v$ and so cannot be paired with the first question.

In each line there are $`N=n-1`$ noncenter symbols. The left sides of the rectangles hitting the line must isolate any one of these symbols against any set of at most $`k=d-1`$ others. Adjoin the center symbol to the forbidden set to see this. Such a family needs at least $`\min\{N,(k+1)(k+2)/2\}`$ tests. For $k=0$ a nonempty alphabet needs a test. If each symbol occurs in at most $k$ tests, each requires a test containing only that symbol. Without such a test, one could pick another symbol from each of its tests and defeat isolation with at most $k$ choices. If some symbol occurs in at least $`k+1`$ tests, remove that symbol and all those tests. The remainder isolates against $`k-1`$ others by adding the removed symbol to each challenge. Induction and restoring at least $`k+1`$ tests give the claimed minimum. Since $`n-1\ge d(d+1)/2`$ for the stated range, summing the disjoint counts proves the lower bound.

## Reproduction and limits

I used `git show` on all nine pinned files and checked their hashes. The pinned `check.py` reproduced 10,080 pair witnesses, 55,552 legal comparisons and the 64 supplier cells at $`(d,n)=(2,4)`$. Its 48 units of weight describe one feasible cover. The smallest case actually has $w=r=24$.

The independent [cases.py](cases.py) computes sets of questions forcing zero and one directly from the two promises. Across two families it checked 1,493,100 pairs of tables with specified nonempty projections and 2,301,514 legal comparisons at a fixed row. It separately checked 2,079 length and threshold cases. With zero-based symbols, the first family consists of

```math
(4c_1+c_2,4c_2+c_3,4c_3+c_1,0),\qquad c_1,c_2,c_3\in\{0,1,2,3\}.
```

Any two of the first three entries determine the triple. Thus even a projection of size $d=2$ can force all 64 reports apart. This defeats the converse of the large-projection test. The pinned example's small-projection collisions are specific to that family. The second test uses six evaluation positions modulo seven and all triples of coefficients in $`\{0,\ldots,5\}`$.

I built the pinned `Chain`, `Cover`, `Tables` and `Instance` Lean modules separately with their actual imports. The combined theorem selects an example. Its generic `ExcludedPositions.dichotomy` and `separate` apply to every qualifying table family. The formal reader may accept arbitrary finite sets because correctness restricts their size, and a proposition encodes a Boolean answer. These choices preserve the legal-input contract.

| Additional Lean evidence | Verified conclusion |
|---|---|
| [Rows.lean](Rows.lean) · `CoverAudit.rows` and `integral` | Separating tests and the integral lower bound for arbitrary complete rectangles |
| [Weights.lean](Weights.lean) · `SwapAudit.charge` and `fractional` | Injective swap and the real-weight lower bound from maximal forbidden sets |
| [Codes.lean](Codes.lean) · `ReportAudit.singletons` and `separate_count` | The singleton cover and $`L\le(2^{b_*})^{d+1}`$ from the tuple of constant-word reports |

All printed declarations used only subsets of `propext`, `Classical.choice` and `Quot.sound`. The interpretation of the alphabets, bit rounding, polynomial example, exact mixed-box calculation and attribution are hand checks. The finite examples are controls. No end-to-end formalization of the rounded statement is claimed.

Run from the repository root with Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and its built dependencies. This uses the local sibling build and a temporary directory for the pinned modules.

```sh
set -eo pipefail
export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" LEAN_NUM_THREADS=2
toolchain="$(cat lean/lean-toolchain)"
python3 -B - <<'PY'
from pathlib import Path
from tempfile import TemporaryDirectory
import os, subprocess as sp
pin='334664b7673381040ed5daff4fd39aa21c23e341'
src='programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-cover'
def read(name):
    return sp.check_output(['git','show',f'{pin}:{src}/{name}'])
sp.run(['python3','-B','-'],input=read('check.py'),check=True)
with TemporaryDirectory() as build:
    env=dict(os.environ,LEAN_PATH=build+':'+os.environ['LEAN_PATH'])
    lean=[Path.home()/'.elan/bin/lean','+'+Path('lean/lean-toolchain').read_text().strip(),
          '--trust=0','-j','2','-DwarningAsError=true']
    for name in ('Chain','Cover','Tables','Instance'):
        Path(build,name+'.lean').write_bytes(read(name+'.lean'))
        sp.run(lean+['-o',name+'.olean',name+'.lean'],env=env,cwd=build,check=True)
PY
audit=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-cover
python3 -B "$audit/cases.py"
for name in Rows Weights Codes; do
  "$HOME/.elan/bin/lean" +"$toolchain" --trust=0 -j 2 -DwarningAsError=true "$audit/$name.lean"
done
```

## Attribution and handback

[Efremenko, Kol, Saxena and Zhang, ICALP 2026, Definition 19, Lemma 20 and Claims 21–22](https://drops.dagstuhl.de/storage/00lipics/lipics-vol374-icalp2026/LIPIcs.ICALP.2026.87/LIPIcs.ICALP.2026.87.pdf#page=19) already avoid the agreement positions of two colliding labelings. Compare [ECCC TR26-060, Definition 6.6 and Lemma 6.7](https://eccc.weizmann.ac.il/report/2026/060/download/). Their reader knows the exact intersection of the first two sets. At fixed intersection, adding a fresh element on either side separately preserves it, while adding it on both sides changes it. Hence the earlier legality relation need not factor. The proof here charges both fixed alphabets under product legality.

[Hajiabolhassan and Moazami, v2, Theorem 1 and Section 4](https://arxiv.org/pdf/1008.3691v2#page=3) treat cover-free families and the corresponding incidence graph. [Watts, Section 2](https://www2.math.ethz.ch/EMIS/journals/EJC/Volume_13/PDF/v13i1r74.pdf#page=3) gives the fractional formula by symmetry. The triangular estimate is classical, attributed to Bassalygo in [Hu and Zhang, v1, p. 1](https://arxiv.org/pdf/2610.24442v1#page=1). The proof here does not rely on their stronger preprint result.

I checked the program and historical searches, public semantic matches, primary statements and local citation records for biclique covers, disjunct matrices and one-way communication. The S2AG CS v2 snapshot of 10 November 2026 covers citing years from 2020. It returned zero citations and 18 references for the ICALP DOI, and four citations and zero references for Watts. Both identifiers of Hajiabolhassan and Moazami had one Crossref citation and no local S2AG links. The Crossref to arXiv snapshot dates to July 2026, with arXiv updates through 25 December. Local historical and DOI vectors were stale. Older citations, alternate formulations and edition coverage remain incomplete. **Priority is open.**

Retain the counterexample under the fixed order. For $`n=2^d`$ and $`d\ge4`$ the optimum is $`d(d+1)`$ while $`b_*+\sqrt{wb_*}=O(d^{3/2})`$. A fractional weight alone therefore cannot replace the integer count in that proposed bound. This review establishes no optimal universal replacement or transfer to a changed order, bounded error or unrestricted computation.
