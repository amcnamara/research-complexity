# Independent review of the signed vote with a relative margin

CHECK for [alternative](../../../../../../OBLIGATIONS.md) · [Pinned statement](https://github.com/amcnamara/research-complexity/blob/5bf8f43cb9dffb4d47a81bd7e34ef2726935e955/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-signed-margin/result.md#L1-L5) and [placement](https://github.com/amcnamara/research-complexity/blob/5bf8f43cb9dffb4d47a81bd7e34ef2726935e955/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-signed-margin/slots.md#L25-L67) in `bit-signed-margin` at `5bf8f43cb9dffb4d47a81bd7e34ef2726935e955`

Write $`V_i`$ for the number of full triangles voting $i$ before any cancellation. Decide $`V_1\gt V_0`$ under the lower bound in each row on $`\lvert V_1-V_0\rvert/(V_1+V_0)`$. The membership proof allows arbitrary interior labellings given by the printed circuit.

| Required relative margin | Supplied input | Promise classification | Total languages reducing into it |
| --- | --- | --- | --- |
| $`1/P(N)`$ | Board | **Confirmed** Promise-PostBPP-complete | **Confirmed** exactly PostBPP |
| $`1/P(N)`$ | Board and any valid full face | **Confirmed** Promise-PostBPP-complete | **Confirmed** exactly PostBPP |
| Fixed rational $`0\lt\gamma\lt1`$ | Board | **Confirmed** Promise-PostBPP-complete | **Confirmed** exactly PostBPP |
| Fixed rational $`0\lt\gamma\lt1`$ | Board and any valid full face | **Confirmed** Promise-PostBPP-complete | **Confirmed** exactly PostBPP |

The maps are uniform deterministic polynomial-time many-one reductions preserving both promised sides. The postselected tests have positive conditioning probability and conditional error at most $1/3$ on promised inputs. Here $P$ is one fixed known positive polynomial eventually at least two. The length $N$ includes both binary dimensions, the diagonal bit, the full labelling circuit with its wiring and any supplied address. No bound on the density of full faces is needed.

**Decisive test.** I tried a source with just one retained random string. If each discarded tuple added one face of each vote, the signed difference would be unchanged but the relative margin could go to zero. I therefore checked the whole population at the level of individual cell addresses. The pinned layout contributes **zero** faces for every discarded tuple. With replication factor $C$ the minimum relative margin of the hard images is $`(2C-1)/(2C+3)`$. One retained yes string attains it.

**Prior exposure.** Before inspecting this parent I disclosed my earlier check of the signed seam and my familiarity with signed cancellation. I also recorded the prior checks of the endpoint model, agreement and labelled traces, locality two, shared parity, ordered gates, unary mass, the three-to-one comparison and joint choice. I did not recall reviewing these margin claims. The frozen tests covered survival of rare words, the actual denominator, both diagonals, supplied witnesses, exact postselection, print costs and the total-language quantifiers.

## Membership for all four variants

The grid is $`[0,2W]\times[0,H]`$ with $`W\ge4`$ and $`H\ge6`$. Each cell has a southwest to northeast diagonal except that the print chooses either diagonal at $`(W+2,2)`$. The exterior is two except for labels zero and one at $`(W-1,0)`$ and $`(W,0)`$, respectively. A full triangle has one vertex of each label. Counterclockwise order $012$ and its rotations have positive sign. The opposite orders have negative sign. The vote is one for positive right or negative left, zero for the other full faces. No triangle straddles the cut at $x=W$. Classify it by the cell origin, on the right exactly when the first coordinate is at least $W$.

For a check that the population is positive, give the directed edge $01$ value one, $10$ value $-1$, and all others zero. Around a counterclockwise face these values sum to its sign if full and zero otherwise. Interior edges have opposite traversals, including the diagonal under either setting. The exterior has just one contributing edge, from $`(W-1,0)`$ to $`(W,0)`$, contributing one. Thus the raw number $`T=V_1+V_0`$ is odd and positive. The count test below uses **all** full faces. It never subtracts a cancelling pair from $T$.

Let $`u=\ell(2W)`$ and $`v=\ell(H)`$ be binary lengths. Interpret $u+v+1$ independent uniform bits as a cell origin and a face index. Discard out-of-range cells. Select the three corners by the diagonal, testing the exceptional origin $`(W+2,2)`$. Override the boundary, read the two interior bits as $`00,01,10,11\mapsto0,1,2,2`$, and keep exactly the full faces. Each valid address occurs once, including when a dimension is not a power of two. Every supplied legal witness can be ignored for the vote.

Choose a positive integer $p$ given by a polynomial-time computable integer polynomial upper bound for $P(N)$, or take $`p=\lceil1/\gamma\rceil`$ in the constant case. Take $p$ independent guesses and condition on all of them being full with the **same vote**. The counts after conditioning are exactly $`V_0^p,V_1^p`$, since for each bit the selected set is the Cartesian power of its single-guess set. These events are disjoint. The probability of the conditioning event is

```math
\frac{V_0^p+V_1^p}{2^{p(u+v+1)}}\gt0.
```

Let $A$ be the larger count before amplification and $B$ the smaller. The promise gives $`p(A-B)\ge A+B\ge2B`$. At $B=0$ the conditional answer is exact. Otherwise the binomial expansion gives

```math
(A/B)^p\ge(1+2/p)^p\ge1+p(2/p)=3.
```

The conditional error is at most one quarter. All guesses occupy one computation of fixed polynomial length. There is no waiting for a rare event. Malformed prints or invalid supplied addresses can be sent to a fixed always-conditioned output after syntactic and local checks. No margin test is needed.

**Cost of this direction.** With $g$ gates already specified, three copies of the labeller and $O(u+v)$ extra gates suffice per guess for range, side, increment, diagonal, boundary and vote logic. Both outputs of each copy use the given wire indices. A description specialized to this input uses $`G=O(p(g+u+v+1))`$ gates including the agreement test. Including coins, flags, gate descriptions and remapped indices costs $`O(N+G\log(G+2))`$ bits. The uniform machine reads the entire input, can scan the explicit wire list for each lookup, and performs polynomially many bit operations in $N$ and $p$. A supplied address costs $u+v+1$ bits in the fixed-width convention. Even its optional validity check takes only one more face evaluation. The value of $p$ is chosen from the length including that address.

## Hardness from any promised postselected test

Fix the source input. With $n$ fair coin bits, let the test report a keep flag and an answer. A polynomial time bound gives a fixed polynomial coin budget. A branch that reads fewer coins is represented by **all** its suffixes, preserving its probability. Put the coins on a tape and simulate the machine with polynomially many clocked layers of tape cells, holding a halted configuration fixed. The local transition table has constant size for a fixed single-tape simulation. This uniformly prints a two-output bounded fan-in circuit with $f$ gates and all their indices in polynomial time. The input bits have become constants. No decision on the input is needed to print the circuit.

On the source promise, let $A$ count kept words for the correct answer and $B$ those for the other answer. Then $`A\ge1`$ and $`A\ge2B`$ on **either** side. Fix an integer $`t\ge3`$, put $`r=3t`$, $`C=2^t`$, and keep an ordered tuple precisely when all $r$ words are kept and all answers agree. Let $a,b$ be the numbers of retained tuples answering one and zero, respectively. The counts in correct and incorrect order are

```math
D=A^{3t},\qquad m=B^{3t},\qquad D\ge C^3m.
```

Here $D$ is positive. This proves the useful inequality $`D\ge(C+1)m+1`$. For $m=0$ use positivity. For $`m\ge1`$ use $`C^3\ge C+2`$. The construction uses the same tuple circuit whichever side is correct. If no source word is retained, the source promise fails and no preservation requirement applies.

### Every face of the image

Set $`L=2^{rn}`$, $`M=CL`$ and $`W=H=72M`$. Choose the southwest to northeast diagonal at the optional cell. All interior labels default to two. In cell $`(W+2,2)`$ mark the southwest and northeast corners zero and one respectively. For $`0\le i\lt M`$ the low $rn$ bits of $i$ select a tuple. If retained with answer $z$, assign labels $z,1-z$ at $`(W,4i+2)`$ and $`(W,4i+3)`$. Otherwise leave both at two. The last possible height is $4M-1$, below the top.

Write the four corners counterclockwise as $A,B,C',D'$ from the southwest. Faces zero and one have orders $ABC'$ and $AC'D'$. The following table lists all full addresses.

| Cell origin and index | Counterclockwise labels | Vote |
| --- | --- | --- |
| $`(W-1,0),0`$ | $012$ | $0$ |
| $`(W+2,2),0`$ | $021$ | $0$ |
| $`(W+2,2),1`$ | $012$ | $1$ |
| $`(W-1,4i+2),0`$ for a kept position | $`(2,z,1-z)`$ | $z$ |
| $`(W,4i+2),1`$ for a kept position | $`(z,2,1-z)`$ | $z$ |

Every full face requires a zero-one edge. The only candidates are the bottom boundary edge, the marked diagonal and the kept vertical segments. Two unused rows separate successive pairs, a blank row separates the first pair from the bottom, and the marked diagonal is at least two columns from the seam. The table checks every incident triangle. Changing only the optional diagonal removes the two marked faces and changes the denominator by two. The reduction always uses the setting in the table. Both settings were included in the membership check.

Each tuple occurs once for each of $C$ choices of the higher index bits. Summing the table gives

```math
V_1=2Ca+1,\qquad V_0=2Cb+2,\qquad T=2C(D+m)+3.
```

### Raw margin and the witness quantifier

Write $E$ for the number of votes against the correct answer. The fixed faces contribute at most two of these. The singleton test can be made exact. From the inequality on $D$,

```math
(2C+3)E\le(2C+3)(2Cm+2)\le 2T.
```

Indeed the second inequality reduces to $`(2C+1)m+2\le2D`$. Consequently

```math
\frac{T-2E}{T}\ge1-\frac{4}{2C+3}=\frac{2C-1}{2C+3}\gt0.
```

Thus the correct vote wins, including when the source answer is zero. A unique kept yes word yields $`D=1,m=0,E=2`$ and equality. If every discarded tuple instead contributed one of each vote in every copy, this same example would have denominator $2CL+3$ and unchanged numerator $2C-1$. The relative promise could fail arbitrarily badly.

* For fixed rational $`0\lt\gamma\lt1`$, choose a constant $t$ so that $`4/(2C+3)\le1-\gamma`$.
* For $`1/P(N)`$, already $t=3$ gives $`15/19\gt1/2`$. Choose a fixed threshold $`N_0`$ beyond which $`P(N)\ge2`$. Increase $t$ by a fixed amount if necessary so that the dimension header alone has length at least $`N_0`$ even at $n=0$. This works with both conventions for the supplied address.
* For each bare problem output the board. For each supplied problem append the valid public address $`(W+2,2),0`$. This vote is wrong on every yes image. The other marked face is wrong on every no image. Hardness needs one valid address on each image. Membership must tolerate **every** valid address. There is no step that simply deletes a witness while assuming the shorter length satisfies the same margin promise.

### Cost of the hardness map

I checked [the pinned list format](https://github.com/amcnamara/research-complexity/blob/5bf8f43cb9dffb4d47a81bd7e34ef2726935e955/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-signed-margin/slots.md#L43-L67) with arbitrary two-input truth tables, two constant wires and free wire reuse. Conversion to a fixed complete binary Boolean basis costs a constant factor per gate. The coordinate widths are $`u=rn+t+8`$ and $`v=rn+t+7`$, because $`2W=144M`$ and $`H=72M`$. Write $`i=u+v`$ for the number of coordinate inputs here.

The agreement circuit costs $`rf+3(r-1)`$ gates. For each later copy take an XNOR with the first answer, conjoin the later keep bit, and accumulate from the first keep bit. Output the first answer. Use the $rn$ bits of $y$ starting at bit two, numbering from zero. At an active height the quotient by four is the slot index. The circuit sees just the low tuple bits of that index. The high copy bits cause replication without repeated circuit descriptions.

Let $U,V$ test equality to the two marked vertices, and $J$ test that $x=W$, bit one of $y$ is set, $`y\lt4M`$ and the tuple is kept. The two output bits, high first, are

```math
\neg(U\lor V\lor J),\qquad V\lor\big(J\land(z\oplus y_0)\big).
```

At marked vertices these give $00,01$. On the seam the low bit toggles on the upper member of each pair. Elsewhere the high bit is one. Boundary values are supplied separately as prescribed. Accumulating equality against a constant takes one two-input table per bit. The comparison to $4M$ also takes one per bit by scanning low to high and letting a new difference override the previous result. Thus the three equalities cost $3u+2v$, the comparison costs $v$, and the flag and output logic costs eight. In the concrete format the gate count $g$, wire count $I$ and index width $d$ satisfy

```math
g=rf+3(r-1)+3u+3v+8,\quad I=i+g+2,\quad d=\lceil\log_2 I\rceil.
```

Let $`\delta=1`$ if supplied and zero otherwise. Count unary lengths and binary digits for the dimensions, the diagonal bit, both unary gate-list counts with terminators, the four-bit tables, all parent indices, the two output indices and the optional address. This yields

```math
N=4v+3+I+g(4+2d)+2d+\delta(i+1).
```

For $`t\ge3`$ we get $`I\le24t(n+f+2)`$ and

```math
4t+31\le N\le(8+2d)\,24t(n+f+2).
```

The printer does arithmetic on the binary dimensions and rewrites wire indices. It never expands a grid or a tuple table. Even a deterministic implementation scanning each list for every substitution takes polynomial time in the source input length. The optional address has the advertised width and is independent of the correct answer.

## Total languages

For **each** row of the verdict table, a reduction of a total language must land on one of the two promised sides for every input. Its composition with the membership test has positive conditioning probability and bounded conditional error everywhere. The polynomial time and coin bounds compose because the output length of the deterministic map is polynomially bounded. Conversely every PostBPP language supplies a source test with the required properties everywhere, so the hardness map preserves its answer on every input. These two inclusions concern languages reducible into the promise. They impose no decision requirement on off-promise boards.

## Verification and scope

* [Cells.lean](Cells.lean) defines both face orders, marks and the two diagonal settings. `population` sums the two raw contributions in every cell and proves the replication count. [Bias.lean](Bias.lean) checks the disjoint Cartesian powers, the margin inequalities and the singleton equality. `Transfer.gridMargin` combines them. It takes an arbitrary finite coin space, a bijective enumeration of the tuples, the agreement predicate for the slot labels, the source gap and the size conditions. For either correct bit it proves strict victory and the cross-multiplied bound directly on the two rectangle sums.
* [Print.lean](Print.lean) checks slot arithmetic, dimension widths and the total length inequalities for both witness flags. Interpreting the labeller gates, realizing the tuple bijection by binary addresses, the orientation convention, uniform machine compilation and the complexity-class implications are hand arguments. All Lean declarations checked use at most `propext`, `Classical.choice` and `Quot.sound`.
* [census.py](census.py) independently orders positions by label and uses their determinant for sign. It checks every binary guess on 480 small layouts with compressed blank space, recording 3,232 full addresses. In 256 further comparisons varying the four two-bit outputs at the exceptional cell, 32 diagonal flips change the population and all preserve the difference. The 32 singleton controls include both zero and 100 input coins. All-discard layouts are included as negative controls for the source promise.
* I replayed [the pinned slot checks](https://github.com/amcnamara/research-complexity/blob/5bf8f43cb9dffb4d47a81bd7e34ef2726935e955/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-signed-margin/slots.py) on 279 boards, [the tuple and amplification checks](https://github.com/amcnamara/research-complexity/blob/5bf8f43cb9dffb4d47a81bd7e34ef2726935e955/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-signed-margin/margin.py#L8-L32) on 81 tables and 2,400 comparisons, and the pinned [Slots](https://github.com/amcnamara/research-complexity/blob/5bf8f43cb9dffb4d47a81bd7e34ef2726935e955/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-signed-margin/Slots.lean) and [Amplify](https://github.com/amcnamara/research-complexity/blob/5bf8f43cb9dffb4d47a81bd7e34ef2726935e955/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-signed-margin/Amplify.lean) proofs. Finite tests serve as cross-checks. No verdict extends to additional claims in the parent.

### Comparison with prior work

[Hayakawa, v1, 18 December 2026, Section 2.2](https://arxiv.org/pdf/2612.31234v1#page=7) gives the promise, deterministic reduction convention and two-output circuit baseline. [Proposition 1](https://arxiv.org/pdf/2612.31234v1#page=2) represents each retained string by two ground states. Its representation does not account for the three fixed votes on this rectangle. [Bremner, Jozsa and Shepherd, v1, Definition 3](https://arxiv.org/pdf/1005.1407v1#page=5) gives the corresponding uniform total-language convention. The proof here derives the needed error estimates directly.

The oriented cancellation is a planar instance of [Friedl, Ivanyos, Santha and Verhoeven, v1, Definition 8 and Theorems 1–2](https://arxiv.org/pdf/quant-ph/0505185v1#page=5). [Kontogiannis, Panageas, Pollatos and Yan, v3, Section 4, Lemma 4.5](https://arxiv.org/pdf/2609.23879v3#page=28) is prior for endpoint signs. These observations classify signed contributions. The margin also needs the total number of full faces after discarding unselected tuples.

Scoped program, historical, semantic and academic searches covered PostBPP, BPPpath, postselection, signed votes and Sperner counts. The history index and DOI vectors reported staleness. The offline sample covered arXiv release 316 with changes through 25 December 2026, S2AG CS of 10 November 2026 with citing years from 2020, and July 2026 Crossref links. I checked the arXiv records and the journal identifiers for [Friedl et al.](https://doi.org/10.1007/s00224-008-9121-2) and [Bremner et al.](https://doi.org/10.1098/rspa.2010.0301). The latter had 253 S2AG and six Crossref citation matches and seven Crossref references, with possible overlap. The signed geometry records and the recent Hayakawa preprint had empty or unresolved citation links in this sample. I used the linked primary versions. Edition equivalence and priority remain open.

### Reproduction

Run from the checkout root with the pinned Lean 4.19.0 toolchain and the indicated Mathlib build.

```sh
set -eo pipefail
here=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-check-margin
parent=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-signed-margin
pin=5bf8f43cb9dffb4d47a81bd7e34ef2726935e955
pkgs=$HOME/Workspace/math/.lake/packages
test "$(git -C "$pkgs/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
export LEAN_PATH="$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
check_lean_file() {
  "$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" -j 2 --trust=0 -DwarningAsError=true "$@"
}
python3 -B -Werror "$here/census.py"
python3 -B - "$here" <<'PY'
from pathlib import Path
from tempfile import TemporaryDirectory
import os, subprocess, sys
here = Path(sys.argv[1])
lean = [Path.home()/".elan/bin/lean", "+"+Path("lean/lean-toolchain").read_text().strip(),
        "-j", "2", "--trust=0", "-DwarningAsError=true", "--root="+str(here)]
with TemporaryDirectory() as build:
    os.environ["LEAN_PATH"] = build + os.pathsep + os.environ["LEAN_PATH"]
    subprocess.run([*lean, "-o", Path(build)/"Cells.olean", here/"Cells.lean"], check=True)
    subprocess.run([*lean, here/"Bias.lean"], check=True)
PY
check_lean_file "$here/Print.lean"
git show "$pin:$parent/slots.py" | python3 -B -Werror -
git show "$pin:$parent/margin.py" | python3 -B -Werror -c '
import sys
ns = {"__name__": "checks"}
exec(sys.stdin.read(), ns)
ns["powers"]()'
for file in Slots Amplify
do
  git show "$pin:$parent/$file.lean" | check_lean_file --stdin
done
```

**Decision.** Retain the four classifications under `alternative` for this revision. Recheck the raw counts if the labelling, supplied information or denominator changes. The review covers exactly the stated margins, promise reductions and total-language pullbacks.
