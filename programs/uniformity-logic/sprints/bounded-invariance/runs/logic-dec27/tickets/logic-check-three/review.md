# CHECK · Three heads at the unit logarithm

**Confirmed for the assigned implication under [syntax](../../../../../../OBLIGATIONS.md).**
Fix a deterministic finite control $A$ with three named heads on one immutable binary word.
All start at position zero. A step uses only the state and the three scanned symbols,
updates the state and simultaneously stays or advances one per head, clipped at
the right marker. The markers are at $0$ and $`m+1`$. No other storage or sensing
is available. Halts are terminal. Span is the largest position minus the smallest.
Take $`G(m)`$ to be the greatest span over **all**
words of length $m$ and **all** configurations, including rejection, halts and loops.
For each fixed integer $`b\ge0`$ I obtain

```math
\left(\forall m\ge0,\quad G(m)\le\lceil\log_2(m+2)\rceil+b\right)
\quad\Longrightarrow\quad \sup_m G(m)\lt\infty .
```

I checked [the theorem in unit.md](https://github.com/amcnamara/research-complexity/blob/d68e9910d951af4f923ad27930edfe81718a9a8e/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-syntax-three/unit.md) of `logic-syntax-three`
at `d68e9910d951af4f923ad27930edfe81718a9a8e`. I verified the full pin against `git show`.
Only the implication above receives a verdict. The subsequence strengthening,
sensing, algorithms, other variants and priority are outside this check.

**Prior exposure.** I have already reviewed the path, square-root, gap, forward power, forward squared-logarithmic, logarithmic, fixed-machine rate and indexed counting claims for this program, and the three-name successor and two-variable spectrum claims. I know the two-head checked-window and padding methods and have seen related program summaries. This is material exposure to the two-head setting and logarithmic questions. I do not recall independently checking this exact three-head unit-logarithm implication.

**Frozen challenge.** Could the middle head address enough offsets to sustain
a counter through exponentially many windows? At span $g$ the raw count has
a factor of order $g$ beyond the binary contents. I tested shortcuts at first hits,
especially erasure across ties, leadership changes, stalls and marker arrivals.
The proof below pays for the extra factor by restricting the *starting* intervals
in two ways. The same gain threshold limits both their length and the fraction
of contents that allow such a gain.

## First hits and legal cuts

Once any head reaches the right marker, the maximum stays fixed and the minimum
cannot decrease. On a first hit of a new positive span the last destination can
therefore be replaced by a bit, even on the empty input or in a terminal state.
The step sees only pre-move symbols. A shortest first hit cannot use a repeated
[relative record](https://github.com/amcnamara/research-complexity/blob/d68e9910d951af4f923ad27930edfe81718a9a8e/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-syntax-three/windows.md) on the resulting bit path.
Keep the state, the three named offsets from the minimum and the **entire**
closed interval with any left marker. Delete between equal records and append
the suffix beyond the later maximum to the earlier maximum. All future reads
in the overlap agree, and a cell dropped at the rear can never be read again.
Ties and order changes preserve this argument. A repeated left marker forces
translation zero. The same construction realizes every finite path with fresh
bits supplied only at a new maximum. Keeping just scanned bits fails in
[the cut test](checks.py) at offsets $`(0,0,2)`$ on intervals `000` and `010`.

Suppose spans are unbounded under the cap. For a common supply of distinct
records, assign to each reachable vertex the ordered pairs whose signed
position difference is unbounded above on descendants. Choose an inclusion-minimal
nonempty such set $P$ at one vertex. Every descendant still having a nonempty
set has exactly $P$. There are infinitely many such descendants. Finitely
many would have only finitely many exits, each leading to bounded span.
Their finitely branching shortest-path tree gives an infinite simple ray.
Spans tend to infinity by finiteness at bounded span. A head bounded by $z$
would give arbitrarily large spans $g$ on words of length at most $`g+z`$,
contradicting the cap. Every sufficiently late pair of current extremes
(front minus rear) belongs to $P$, since each omitted difference is uniformly
bounded above throughout these descendants. Thus every such pair can still
gain any prescribed amount in its **own** signed difference.

On bits project to the finite graph of control and three current bits.
Stays retain symbols and movers may receive arbitrary bits. After deleting
a fixed initial segment the projection stays in one strongly connected
component $F$. Let $a$ be the realizing prefix length through this new start,
$q$ the number of states and set $`T=2^d`$, $`D=d+b+1`$. At any of the first
$T$ predecessor cuts, every legal bit replay of at most $D$ steps obeys
the same ceiling $D$. Its required length $m$ satisfies

```math
m+2\le a+T+D+2\le 2^{d+1}
```

for all large $d$. At equality the ceiling logarithm is $`d+1`$.
The slack absorbs the fixed prefix and all added moves even across a jump.
This is where the cap on every word matters.

## Fixed small gaps

A placement is the triple of named offsets above the minimum.
Fix a threshold $`R_0`$ for the smaller sorted adjacent gap.
Below span $`d-H`$ the number of such cuts is $`O_A(R_0 2^{d-H})`$
by simplicity, since each span has $`O(R_0)`$ named placements here.
The subscript allows constants depending on the fixed machine and cap.
Fix a positive integer $H$. In the remaining strip through $D$ it suffices
to exclude $`\delta 2^g`$ occurrences of one placement at span $g$ along a
subsequence for any fixed $`\delta\gt0`$. We have $`T\le 2^H 2^g`$ there.

For this part of [the placement argument](https://github.com/amcnamara/research-complexity/blob/d68e9910d951af4f923ad27930edfe81718a9a8e/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-syntax-three/placements.md)
pass to a fixed order with a fixed close gap, possibly zero. Keep the close
pair on a shared stream and the singleton on another, allowing arbitrary
internal order changes. Between groups the separation tends to infinity.
Every real bit continuation projects to this relaxation. Only finitely many
initial group records occur, retaining each group's interval and offsets,
the extreme names and control. Each used record admits a gain
$`K=H+b+2`$ by the property of $P$. Fix a witness at each such record,
with a common length bound $`B\ge1`$. Now choose a large fixed block length $n$.
Eventually $`n+B`$ is below the separation and at most $D$.

Discard the last $`r=\lfloor\delta n/(4\cdot 2^H)\rfloor`$ occurrences per
block of $n$ cuts, or all when fewer, including the partial block. At least $`\delta 2^g/2`$
remain. Each has $r$ later returns within the block. Equality of named offsets
forces every head to advance the same $p$ positions between the two cuts.
For each $p$ at most $q$ returns are possible by simplicity.
Using only the first $p$ old bits after the rear group's front, mark $p$ if
some path of at most $n$ steps achieves this translation and ends with a
group record having a witness. Fix one such path by a deterministic rule.
No head can have used a later bit in its group. The witness now prescribes
a forbidden next block of $B$ rear bits, padded if necessary. A match would
realize both paths on one word by supplying the front group's fresh bits,
forcing $`g+K\gt D`$.

In some residue modulo $B$ there are at least $`\lfloor r/(qB)\rfloor`$
marks. In each residue the tested blocks are disjoint and the decision to
test precedes exposure of that block. Conditional on the past, surviving
each next test costs a factor $`1-2^{-B}`$ at most. Induction on the quota
bounds the number of eligible records at this placement by

```math
q\,2^{g+1} B(1-2^{-B})^{\lfloor r/(qB)\rfloor}.
```

Choose $n$ large enough to contradict the retained count. All probabilities
count completions among possible intervals with the fixed local data.
The actual path may be adversarial. For fixed $H$ the strip thus costs
$`o(T)`$. Sending $H$ large proves the same for all gaps below $`R_0`$.

## Two probability checks for separated heads

Fix an order $`U,V,W`$ from rear to front. Weight each edge of $F$ by
the advance of $W$ minus that of $U$. Without a positive cycle, erasing
cycles bounds this signed difference from above along the ray, so this
order can be ignored above a fixed span. Otherwise give $U,V$ independent
fair bit strings consumed only on advances, with fresh choices free at $W$.
The following checks of [the two estimates](https://github.com/amcnamara/research-complexity/blob/d68e9910d951af4f923ad27930edfe81718a9a8e/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-syntax-three/critical.md)
allow paths selected with full knowledge of both strings.

### A. Joining paths

Let $`p(j)`$ be the maximum over starts of the supremum over finite horizons
of the probability of some gain at least $j$. The rate
$`\lambda=\liminf_{j\to\infty}(-\ln p(j))/j`$ is finite and nonnegative
by prescribing repetitions of a positive cycle. For any $`\eta\gt0`$,
$`p(j)\le e^{-\rho j}`$ eventually, where $`\rho=\max(0,\lambda-\eta)`$.

Direct multiplication of successes fails. In the abstract graph with one
vertex and two unit-gain loops consuming a zero from either stream separately,
the available gain is the sum of the two leading zero counts. Summing the
geometric tails gives

```math
p(j)=\frac{j+2}{2^{j+1}},\qquad
\frac{p(j)^2}{p(2j)}=\frac{(j+2)^2}{4(j+1)}.
```

This tests the joining estimate alone. The loss can grow with $j$.

Here is a direct bound in terms of the two input costs. Each event asks for
existence of a path with given endpoints, a minimum gain and a finite step bound.
The first path ends where the second starts. Let $x,y$ be the positive masses
of these events and $z$ the mass of their concatenation. Pad both strings to the sum of
the horizons. Fix the first string and let $Z$ be the maximum conditional
probability of the concatenation over prefixes of the second. Summing over
disjoint first crossings and averaging gives $`\Pr(Z\ge t)\le z/t`$.
Now fix the second string. At each first prefix the conditional mean of $Z$
over first-string completions dominates the concatenation probability
conditional on this prefix and **any** second prefix, by independence.
Every success of the first piece has a certifying rectangle of prefixes.
On this fixed rectangle the unread bits give conditional probability at
least $y$ for the concatenation. First crossings of the conditional means
at $y$ therefore give $`xy\le\mathbb E Z`$. This avoids treating the chosen
pair of prefix lengths as a stopping time. Splitting the tail integral
at $`xy/2`$ gives

```math
xy\le \mathbb E Z\le xy/2+z\ln(2/(xy)),\qquad
-\ln z\le u+v+\ln(3+2u+2v)
```

where $`u=-\ln x`$ and $`v=-\ln y`$. The last step uses $`2\ln 2\lt3`$.
Compare the successive one-coordinate bounds in
[Cairoli, Theorem 1, proof](https://www.numdam.org/item/SPS_1970__4__1_0.pdf#page=4).

Along a sequence of targets $L$ attaining the lower limit, take a finite horizon
retaining half of $`p(L)`$, choose a common endpoint losing at most the number
of vertices as a factor, then join a fixed path back to the start. Closure has bounded weight loss
and adds at most $`O_F(\ln(L+2))`$ to the cost. Thus some return of target
$`J=L-O_F(1)`$ within a finite horizon $N$ has cost
$`u_0\le(\lambda+o(1))J`$. Doubling both target and horizon gives costs
satisfying

```math
u_{i+1}\le 2u_i+\ln(3+4u_i),\qquad
u_i+\ln(1+u_0)+(i+2)\ln 4
\le 2^i\big(u_0+\ln(1+u_0)+2\ln4\big).
```

[Costs.lean](Costs.lean) proves the second bound from the first by induction,
using $`1+u_i\le4^i(1+u_0)`$. Fix **one** large $J$ so every normalized
cost $`u_i/(2^i J)`$ is at most $`\lambda+\eta/4`$. With a large fixed integer
$M$, choose $i$ so $`M\le j/(2^iJ)\lt2M`$ and round this ratio up.
Joining that many returns costs at most
$`(1+1/M)(\lambda+\eta/4)j+O_M(\ln(j+2))`$ in at most $`(1+1/M)jN/J`$ steps.
Choose $M$ so the linear coefficient is below $`\lambda+\eta/2`$.
Prepending a fixed path from an arbitrary vertex and increasing the target by
its bounded loss proves the required lower mass $`p=e^{-(\lambda+\eta)j}`$
within $`B=\lceil Cj\rceil`$ steps for all large $j$, uniformly in the start.

### B. Marks determined by prefixes

At a cell indexed by two prefix lengths, the mark and forbidden set of next
$B$-bit pairs depend only on those prefixes. The set has relative size at
least $p$. A matching uses distinct row and column indices. Suppose a marked
matching has size $r$. Restrict both indices modulo $B$, conditioning on the
initial remainders, so subsequent blocks are disjoint letters on each side.
At each mark classify row letters by the fraction of column letters they
forbid. Some class $`[2^{-i},2^{1-i})`$, $`0\le i\le B`$, contributes at least
$`p/(B+1)`$ to the mean. Choose one by a fixed rule. In that class at least
a fraction $`\alpha=p2^{i-1}/(B+1)`$ of row letters are good, each forbidding
at least $`\beta=2^{-i-1}`$ of the column letters. Some residue pair and
class retain a matching of size $`m_*\ge r/(B^2(B+1))`$.

For each fixed choice of residues and class, use two separate scans.

* Given all columns, at each row try the first marked unreserved column
  if one exists. Reserve it on a good row letter. With $`a'`$ trials and
  $s$ reservations, the score $`L=(1-\beta)^s/(1-\alpha\beta)^{a'}`$
  has mean at most one by conditioning before each row.
* Given all rows, use the first good marked row at each column having one.
  If any chosen cell hits, score zero. Otherwise score $`M'=(1-\beta)^{-v}`$
  for $v$ such columns. This also has mean at most one. This choice uses
  no knowledge of reservations.

Every reserved column has a good mark, so $`v\ge s`$. The tried rows and
reserved columns cover all marks of this class, giving $`2a'\ge a'+s\ge m_*`$.
[Reservations.lean](Reservations.lean) checks these deterministic scan facts.
On no hit, $`\sqrt{LM'}\ge(1-\alpha\beta)^{-m_*/4}`$. Cauchy–Schwarz gives
$`\mathbb E\sqrt{LM'}\le1`$ without any independence between scans.
Using $`\alpha\beta=p/(4(B+1))`$ and summing over choices bounds the
probability of a matching of size at least $r$ with no hit by

```math
B^2(B+1)\exp\left(-\frac{pr}{16B^2(B+1)^2}\right).
```

This argument needs no union bound over matchings chosen after exposure.

## Counting median advances

The median rises by zero or one even through ties. Every $q$ steps some
head must advance, since otherwise a record would repeat. The position sum
differs from three times the median by at most $D$ at both ends. Thus at
least $`T/(4q)`$ median advances occur for large $d$.

Count predecessor cuts by order and smaller gap in $`[R,2R)`$ for dyadic
$R$ large enough and $`2R\le D`$. For each relevant order take

```math
h=\frac{1}{\lambda+(\ln 2)/2},\qquad
\eta=\frac{\ln 2}{4},\qquad
\epsilon=\frac{h\ln 2}{16}.
```

Then $`0\lt\epsilon\le1/8`$,
$`h(\lambda+\eta)=1-4\epsilon`$ and
$`h(\rho+\ln 2)\ge1+4\epsilon`$, even for zero rate.
Use $`j=\lceil h\ln R\rceil`$, $B$ from A, $`n=\lfloor R/4\rfloor`$
and $`J'=\lceil4\log_2 R\rceil`$. Below span $`D-J'`$ there are
$`O_A(R2^{D-J'})`$ cuts, allowing $`O(R)`$ placements per span.
Within each block of $n$ steps and each remaining span discard the last
$`\lceil R^{1-\epsilon}\rceil`$ counted advances or all if fewer.
This costs $`O_A(T R^{-\epsilon}\ln R)`$. Each retained start has at least
$`R^{1-\epsilon}`$ later advances at precisely its span $g$ in the block.

After fixing the placement, state and scanned bits, the next $`n+B\lt R`$
bits strictly after each of $U,V$ are disjoint old substrings. Neither
touches the following head's initial position. They are independent fair
strings when counting all interval fillings. In this horizon every path
uses them in order and can choose fresh bits beyond $W$.
Mark $`(x,y)`$ if a path in $F$ of at most $n$ steps achieves advances
$`(x,y,x)`$. Select a path from those prefixes alone. Forbid all next
$B$-bit pairs enabling gain $j$ within $B$ steps from its endpoint, of
mass at least $p$ by A. At each later return equality of span gives equal
extreme advances, hence a mark. A hit at **any** mark gives a legal replay
on one word. The marked part has weight zero. Consequently $`g+j\le D`$
and the original starting vertex admits gain $j$ within $`n+B`$ steps.
The fraction passing the latter test is at most $`e^{-\rho j}`$ by A,
charged once at the start.

The returns have distinct $y$ because each precedes a middle advance.
Between returns with equal $x$ both extremes must have stayed fixed.
To bound the multiplicity, park their symbols and consider a solo scan
by the middle head. Until release there are at most $`2q`$ pairs of
control and middle bit. From any pair allowing an eventual outer move,
a shortest route to one costs at most $`L=2q+1`$ steps. Prescribing at
most $L$ fresh middle bits therefore forces a release before $L$ more
solo advances with probability at least $`2^{-L}`$. From a pair without
such a route the required eventual release is impossible. The actual
ray must release, since all heads diverge. Even a distant release projects
to this one-stream test because only scanned symbols are observed.

Iterate after each $L$ solo advances, consuming nothing on stays. From a
fixed starting index with room for $s$ advances, the fraction sustaining
them with release still possible is at most
$`(1-2^{-L})^{\lfloor s/L\rfloor}`$. Sum over at most $`n+1`$ indices
and the finitely many initial control and bit choices. Taking
$`s=\lceil H_q\log_2 R\rceil`$ with sufficiently large fixed $`H_q`$
makes the exceptional fraction $`O_A(R^{-5})`$. Otherwise
[Returns.lean](Returns.lean) gives a matching of size at least
$`r=\lfloor R^{1-\epsilon}/(s+1)\rfloor`$. The bound in B is also
$`O_A(R^{-5})`$, since $`pr`$ grows at least as a constant times
$`R^{3\epsilon}/\ln R`$ and $`B=O_A(\ln R)`$.

Each starting record occurs at most once. Sum over contents and then
over spans, using both consequences of a hit. The count of retained starts
in this order and scale is at most

```math
\begin{aligned}
O_A\left(R\sum_{g=0}^D 2^g
\left[R^{-5}+\mathbf1_{\{g\le D-j\}}e^{-\rho j}\right]\right)
&=O_A\left(2^D\left[R^{-4}+R e^{-(\rho+\ln2)j}\right]\right)\\[0pt]
&=O_A\left(2^D\left[R^{-4}+R^{-4\epsilon}\right]\right).
\end{aligned}
```

Since $`2^D/T=2^{b+1}`$, adding the discards and dividing by $T$ gives
a summable tail over dyadic $R$. Choose $`R_0`$ large enough across the
six orders that this tail is below $`1/(8q)`$. Then take $d$ large.
The fixed small gaps contribute $`o(T)`$, contradicting the median count.
This resolves the extra middle offset without assuming any fixed speed.

## What was tested

[checks.py](checks.py) replays all four-step move masks with symbol-dependent
decoding on every binary word of lengths zero through four. In 126,976 runs
it checked 225,078 first hits, including 17,034 arrivals at the right marker
and 31,686 terminal hits. It tests both choices of the new bit, ceiling jumps,
a separate exchange-and-stall trace with looping and rejecting endings, the
two-loop calculation through gain eight, and 256 adaptive binary grids.
Both conditional score means were one on these grids, with 33 grids avoiding
all hits. These are finite falsification tests.

I ran Lean 4.19.0 with warnings as errors and Mathlib
`c44e0c8ee63ca166450922a373c7409c5d26b00b`.
`ReturnCuts.matching` assumes the solo bound and monotonicity.
`PrefixCover.predictable`, `valid` and `trials` check the scan and cover
for arbitrary mark and good-letter tables. `GainCosts.doubling` assumes
the cost recurrence and `margins` assumes only a nonnegative rate.
Each reports `propext`, `Classical.choice` and `Quot.sound`.
I also replayed the pinned [Prefixes.lean](https://github.com/amcnamara/research-complexity/blob/d68e9910d951af4f923ad27930edfe81718a9a8e/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-syntax-three/Prefixes.lean)
and [Exposure.lean](https://github.com/amcnamara/research-complexity/blob/d68e9910d951af4f923ad27930edfe81718a9a8e/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-syntax-three/Exposure.lean). They verify a finite dyadic
maximal bound and integer score inequalities under local counting hypotheses.
Their printed dependencies are within `propext` and `Quot.sound`.
The machine realization, probability arguments connecting paths to these
lemmas, limiting choices, solo estimate and final counting proof remain by hand.

From this checkout with the Mathlib package cache available, replay with

```sh
cd lean
export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
d=../programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-three
python3 -B "$d/checks.py"
for f in Returns Reservations Costs
do
  "$HOME/.elan/bin/lean" -t0 -DwarningAsError=true "$d/$f.lean" || exit 1
done
rev=d68e9910d951af4f923ad27930edfe81718a9a8e
for f in Prefixes Exposure
do
  git show "$rev:programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-syntax-three/$f.lean" |
    "$HOME/.elan/bin/lean" -t0 -DwarningAsError=true --stdin || exit 1
done
```

## Comparison and boundary

[Ibarra and Tran, section 7.1, Theorems 14 and 16](https://www.researchgate.net/publication/267077351_On_synchronized_multi-tape_and_multi-head_automata)
treat undecidability of finite synchronization for unrestricted one-way
two-head deterministic automata and decidability of testing a supplied
constant even in a richer model. Here the all-input logarithmic hypothesis
itself forces existence of a constant. The two-head return argument has one
old stream. A third head adds both an offset and a second prefix to expose.
For the observation distinction see [Holzer, Kutrib and Malcher, p. 100](https://arxiv.org/pdf/0906.3051v1#page=8).

I compared program records and the academic index by synchronization,
head separation and maximal inequalities, including semantic search.
The local snapshots include arXiv through 2026-12-25, Crossref 2026-07 and
S2AG CS v2 from 2026-11-10 with citing coverage from 2020.
Reference and citation checks included `10.1007/978-3-642-22600-7_15`,
`10.1016/j.tcs.2012.04.006`, `arXiv:0906.3051` and `10.4204/EPTCS.1.9`.
Sparse citation links, incomplete reference lists and stale vectors limit
that comparison. It establishes no priority.

I found no missing implication in the assigned claim. A cap imposed only on
selected runs would leave the alternative replay without its ceiling.
The review supplies evidence for this part of `syntax` only.
