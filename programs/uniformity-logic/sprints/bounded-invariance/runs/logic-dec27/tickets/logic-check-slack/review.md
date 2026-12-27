# Checking square-root slack at degree three

Independent CHECK of [logic-synth-slack](https://github.com/amcnamara/research-complexity/blob/b4173980cd93c3cbe330ade64c3b9e4a1fb37823/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-slack/result.md) for [symmetry](../../../../../../OBLIGATIONS.md). The [handback](../../results/logic-check-slack.json) preserves the frozen test and prior exposure. I verified the eleven digests of the linked ticket and its record at `b4173980cd93c3cbe330ade64c3b9e4a1fb37823` and inspected the assigned argument with `git show`.

## Decisions

Let $G$ ask for a positive size $n$ through the unary horizon and **one** labelled simple undirected graph of maximum degree at most three on which

```math
 \min(b,n-b)\ge k(n)=\max(1,\lceil n/2\rceil-\lfloor\sqrt n\rfloor).
```

Here $b$ counts the vertices making the supplied two-name first-order sentence true when individually named by its singleton. The only other tests are equality and adjacency. Write $W$ for existence through the unary horizon of a positive size and **one** finite relational structure on which two auxiliary linear orders disagree for the supplied least fixed-point sentence.

| Implication for a single deterministic algorithm polynomial per fixed description | Verdict | Reason |
| --- | --- | --- |
| From an algorithm for $G$ to one for $W$ | **Confirmed** | Even after charging for missing votes, two different walks must agree on an endpoint in a region passing enough local tests. This forces an accepting history within the budget. |
| From an algorithm for $W$ to one for $G$ | **Confirmed** | Matching ranks and comparing a square of a list with the domain implement the rounded inequality exactly. |

Both queries reject zero. The supplied question uses **disagreement**, so neither direction needs a complement. The parent complements for the opposite convention of invariance. Both descriptions can be fixed before receiving a bound, charging compilation and writing. No algorithm for recovering the degree of an inspector's polynomial is needed.

**Exposure at freeze.** At 13:54:31 UTC on 2026-12-27 I had just reviewed the bounded-degree exact-half and sublinear minority arguments. I knew the coded arms, computation squares, clock, rank comparison, and the weak check that could double-count a tip. I had previous exposure to the other first-point and order arguments and to nearby summaries. I had not deliberately read this slack proof for this assignment. The frozen test challenged a missing corner or transition, repeated pieces with no real accepting run, overlaps, opposite signs, padding, and the precise rounding of both horizons.

## Why an approximate vote still forces a short computation

Fix a nondeterministic blank machine with a finite number of one-sided tapes, simultaneous unit moves or stays, and an accepting halt without continuation. A side $w$ means $`w-1`$ steps. I checked that there is a computable graph sentence and a fixed positive $B$ for which a graph through $`2Bw^8`$ exists exactly when an accepting side at most $w$ exists.

### Finite patches, including ones with no extension

The external input is the existence of a nonempty finite self-simulating set of Wang tiles. I checked [Durand, Romashchenko and Shen, v7, Section 2.1 and Theorem 2](https://arxiv.org/pdf/0910.2415v7#page=5). With an integer zoom $`a\ge2`$, the substitution $U$ assigns an internally matching square of side $a$ to each tile. It is injective, preserves and reflects matching in both directions, and gives a unique aligned decomposition of any plane tiling. Iteration on one tile provides arbitrarily large finite matching squares. Aperiodicity of the whole plane by itself would not justify the finite claim.

Here is my check of the [finite recognition argument](https://github.com/amcnamara/research-complexity/blob/b4173980cd93c3cbe330ade64c3b9e4a1fb37823/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-slack/windows.md). A phase is the residue pair of the center relative to an aligned grid of blocks of side $a$. A fit requires each whole block inside the tested patch to be an image of $U$.

1. There is a radius $`r\ge a`$ at which no matching square admits two phases. Otherwise two fixed distinct phases fit arbitrarily large centered examples. By successively stabilizing finite central squares, obtain a plane tiling in which each whole block for either phase lies in the image. This violates uniqueness.
2. With $r$ fixed, there is a radius $`R\ge r+1`$ at which every matching square admits a fit **on its central square of radius** $`r+1`$. The same limiting argument would otherwise produce a plane tiling with no fit on that fixed central square. Only whole blocks in the smaller square are tested.

Both tests, nonemptiness, injectivity and the finite compatibility checks are decidable on finite tables. Enumerate tables, substitutions, zooms and radii together by increasing description length. The theorem guarantees termination. The rest of the argument uses only data passing the finite checks. There is no need to decide extendibility or to know a bound for the search.

At every center at least $R$ from the edges of a finite matching square, the radius $r$ window determines its phase. Adjacent centers give the same absolute grid since one central fit of radius $`r+1`$ covers both smaller windows. This propagates over the connected interior. A whole aligned block in the interior is an image, by looking from any one of its points and using $`r\ge a`$. Decoding yields matching neighbors by reflection of compatibility.

**Signed period test.** Put $`K=2R+2a+4`$. Suppose a matching square of side $h$ has period $z$ of positive maximum norm $t$, meaning equality on the overlap with that translate, and $`h+K\ge 2Kt`$. Then $`h\ge Kt`$. Two centers separated by $z$ have the required margins. For a coordinate displacement $d$ start at $`R+\max(0,-d)`$. Their radius $R$ windows agree. The common grid therefore forces both coordinates of $z$ divisible by $a$.

Trim the margins and the two incomplete blocks per axis, losing at most $`2R+2(a-1)`$ positions on each axis. Take an aligned square of whole blocks with decoded side $l$ on the shorter axis. Then

```math
 h\le al+K,\qquad 2Kt\le h+K\le al+2K\le a(l+K).
```

Whenever two coarse points differ by $`z/a`$, their corresponding fine blocks agree at every offset. Injectivity of $U$ gives a period of norm $`t/a`$ and the same size inequality at this smaller norm. Descent is impossible. [Period.lean](Period.lean) verifies this step, with signed shifts and only the finite recognition and crop hypotheses just derived. In particular a matching square of side at least $`2KL`$ cannot have a nonzero period of norm below $L$.

### Checking the computation cuts

Use the [square rules](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/squares.md) with the tile field replacing the multiplier fields. First-column marks $X$ are constant vertically and first-row marks $Y$ constant horizontally. Steps into marks of their axis are cut. On uncut steps require tile matching. Along a row allow sign pairs $`(-,-),(-,0),(0,+),(+,+)`$, with a nonpositive first and nonnegative last sign. Reverse signs vertically. Thus between two consecutive marks, including the first and excluding the second, there is exactly one zero. Even a partial interval without internal cuts contains at most one zero.

Any pair of complete intervals gives a rectangle. The zeros counted by rows and columns give equal sides. The shared transition index in each row enforces a single instruction on all tapes. Initially there is one head per tape at column zero and all symbols are blank. Reads are tested at the head. For each tape its symbol changes only as instructed there, and the next head is required exactly at the arrival column. Outward moves and arrivals across cuts are forbidden. Induction gives one genuine run from the initial state to the accepting halt on the last row. All necessary tests are internal, since the next marks that certify the last row and column are present. No data from outside are needed for a missing predecessor across a cut.

Conversely a run of $`w-1`$ steps fits $w$ columns. Use a torus with modular successors, the two marks at coordinate zero, sign of column minus row, and a matching tile square obtained by substitution. Nothing must match across the cut. This also covers a single cell.

**Adverse case of a translated window.** Let $`L\ge2`$, $`S=4KL`$ and consider a locally correct array of side $`S+L`$. Assume there is no accepting side below $L$. I used the following test on the marks.

* If two $X$ columns are at distance $`d\lt L`$, each row needs at least one zero in those $d$ columns. This is true even with further intervening marks. In **each** of the first two disjoint strips of $L$ rows there must be an interior $Y$ cut. Otherwise the zeros in that strip would require $L$ distinct columns among $d$. The two row marks and the original column marks enclose a complete short rectangle by choosing consecutive marks within the intervals. This contradicts the assumption. The same reasoning interchanges the axes.
* Suppose two identical windows of side $S$ have distinct offsets in $`\{0,\ldots,L-1\}^2`$. Choose an axis on which the offsets differ, say horizontal. No $X$ occurs in the first window since it would repeat at distance strictly between zero and $L$, even if the vertical offset also changed. Two $Y$ marks there would force a zero in every column within fewer than $S$ rows. No row could supply two zeros. Thus at most one $Y$ occurs.
* One of the two halves of the rows has no mark. Inside the first window take a square of side $`S/2=2KL`$ there. It has only matching tile edges. Equality of windows makes the vector difference a period wherever both points lie in that square. Its norm is positive and below $L$, contradicting the signed period test.

[CutWindow in Cuts.lean](Cuts.lean) derives the zero constraints and the extraction of the unmarked half from the line rules and absence of the short marked box. This is where a cut through the middle or a diagonal shift could have spoiled the count.

### What a successful graph reading certifies

Use the [pinned graph interpretation](https://github.com/amcnamara/research-complexity/blob/b4173980cd93c3cbe330ade64c3b9e4a1fb37823/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-slack/packing.md) and its [two-name cell checks](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/ports.md). The alphabet contains an eight-valued tag and a tuple of four plane letters. Take arm length $`k_0`$ at least the alphabet size plus ten. There are three hubs, eight arms with $`k_0`$ positions and one side leaf each, and a tail of $`c=3+8(k_0+1)`$ positions. A cell costs $`2c`$. Only tail positions can vote true. A checked cell verifies both its own exact neighborhoods and the opposite arms of its joins.

I used the disjointness property **before** counting votes. After deleting leaves once, each arm position at distance $`i\le k_0`$ can reach its hub in $i$ steps. The opposite hub is $`2k_0+1-i`$ steps along the chain, and every internal nonleaf neighbor lies on the chain. A walk of length at most $i$ that reaches a hub must reach the first hub. Tail positions have just one exit and deleted leaves have a unique neighbor. Shared positions thus determine a common hub. Intrinsic codes at that hub determine the role and inward route to the same root, fixing all positions. The opposite-arm test prevents the shared-tip failure seen in the [earlier review](https://github.com/amcnamara/research-complexity/blob/0736e0dddaa7d3ad9941ea9dade8d1da2914d6ac/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-bounded-balance/review.md).

Each verified bundle is a closed cycle of eight horizontal joins through the distinct tags with one common tuple. It has a canonical tag-zero root. Shared cells imply the same entire cycle. Put $`B=8c`$. For signed direction $i$, navigate to tag $i$, take the appropriate vertical join and require a verified destination bundle at the same tag. Check every signed direction at the source and every prefix of every rule word, even inside alternatives. This uses finitely many unary set expressions made from the singleton, Boolean operations and taking neighbors. Each named point must be a singleton, tested by existence and pairwise equality. Rebinding inside these expressions needs only two names. The actual finite rule compares letters and equalities of reached roots. It tests the eight interpreted directions for pairwise commutation, constancy of a plane's letter under each outside direction, and the four plane rules. Imposing commutation on the two physical port maps would be an error.

A run of side $w$ realizes the product of four tori using $`w^8`$ bundles. Permutation joins are between distinct tips even on loops. The graph is simple of degree at most three. The eight tails in each bundle contain $B$ positions in total. They supply exactly half the votes, with all auxiliary vertices included.

### Bounding failed tests on arbitrary graphs

Call a verified bundle active if it contains any successful start. Let $m$ count these bundles, $e$ the distinct inactive bundles met on one signed step from an active one, and $`s=\lfloor\sqrt n\rfloor`$. No assumption on the remaining components is needed. All starts counted in $b$ are on active tails. Since $`b\ge1`$, we have $`m\ge1`$ and

```math
 2B(m+e)\le n\le 2b+2s\le 2Bm+2s.
```

Thus $`Be\le s`$. With $`B\ge8`$ we have $`n\ge16`$ and $`4s\le n`$, hence $`n\le4Bm`$ and $`Be^2\le4m`$. Even if the graph has extra isolated padding or some active tails fail, the same inequalities hold.

For each positive direction, reciprocal active links give a bijection between subsets of the active set. Their complements have equal size. Pair them and take the inverse permutation for the negative direction. No word that stays active changes its observations.

Let $P$ bound the total length of the list of abstract words, counting occurrences across all branches. This list is fixed **before** choosing extra arm length. If a test now fails at a formerly successful root, at least one word has a first departure to an inactive bundle in the original reading. Record its occurrence in the full word list and that inactive destination. Reciprocity at the specified tag gives a unique source for that step. The completed prefix is a permutation and recovers the starting root. Different directions and different prefixes can reach the very same inactive bundle. Charging by occurrence gives the bound $`f\le Pe`$ on failed roots after completion. [Exits.lean](Exits.lean) proves simultaneous preservation of both signs and this count assuming the stated local injectivity and agreement of the test when its words agree.

### Counting paths with correct windows

Choose the parameters

```math
 C=4K+1,\quad A=32C^2,\quad
 u=\min\{j\ge1:m\le j^8\},\quad L=u+1.
```

Among these parameters only $C$ and $A$ enter the choice of the graph size per bundle. Increase the arm length before seeing the horizon until $`B\ge8`$ and $`B\gt4\cdot3^8(AP)^2`$. This enlarges the physical graph and formula, leaving $P$ unchanged. Since $`(u-1)^8\lt m`$, for $`u\ge2`$ use $`u+1\le3(u-1)`$ and for $`u=1`$ use $`m=1`$. Thus $`L^8\le3^8m`$ and

```math
 B(AL^4f)^2\le (AP)^2 L^8 Be^2
 \le 4\cdot3^8(AP)^2m^2\lt Bm^2 .
```

For a root form four arrays of side $`CL=S+L`$ by moving right and then forward in time within the appropriate pair of completed permutations. Call a root clean if none of these visits lands on a failure. At a clean root each array obeys the finite patch rules. Time steps already follow the specified walks. Commuting the right step past successive time steps uses only the corresponding earlier positions in the same column. The predecessor needed internally is then the actual inverse. This argument allows repeated points and does not assert global commutation.

For a vector of eight offsets in $`\{0,\ldots,L-1\}^8`$ take its positive steps in a fixed order. Require clean roots at all positions of this path. A step outside a plane preserves that plane's array. It can be slid across the right and time steps by commuting at their prefixes, and at the end the letter is unchanged. A step inside a plane translates its array by one on the overlap, using the same prefix argument for a time step. Composing these statements, each endpoint's initial window of side $S$ agrees with the root window at the specified pair of offsets. At most $`L-1`$ entries have been consumed per coordinate.

**Count at one root.** A fixed vector uses at most $`8L`$ path positions, four arrays per position and $`(CL)^2`$ visits per array. Each visit, with the vector and slot fixed, is a permutation of the root. Hence at most $`AL^3f`$ roots are spoiled for this vector. Averaging over roots, the number of spoiled vectors per root is at most

```math
 \frac{L^8 AL^3 f}{m}\lt L^7.
```

Some root therefore has more than $`L^8-L^7\ge u^8\ge m`$ clean vectors. This strict inequality matters at a perfect eighth power. Two of them reach the same endpoint. In a plane where their offsets differ, the root array now contains equal translated windows. The finite argument forces an accepting side below $L$, hence at most $u$. If $`n\le2Bw^8`$, then $`m\le w^8`$ and $`u\le w`$. This is the promised bound in the presence of errors.

## Applying the bounds to the two algorithms

### A graph algorithm decides disagreement

For a least fixed-point sentence $`\chi`$, let $`W_\chi(j)`$ denote disagreement at size $j$. A blank nondeterministic machine guesses $`j\ge1`$. It guesses each relation table once, including one bit for each nullary relation, and two lists verified to be orders of the same domain. It evaluates both orders using the identical relations and accepts a disagreement. The evaluator has an effective polynomial bound for fixed syntax. At arity $a$ there are at most $`j^a`$ strict increases from empty, then a stability test. Evaluate all tuples at each stage, recursively charging nested evaluations, quantifiers, table scans, validation and initialization.

The [counted timer](https://github.com/amcnamara/research-complexity/blob/1c40eff9c4cafd828760b547b0fee358d5b69715/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-orders/trace.md) can be checked directly. Write the left delimiter, $j$ marks and the right delimiter simultaneously on the requisite tapes, stepping left on writing the right delimiter. Return across the marks and stay once at zero. This takes $`2j+3`$ steps. Each timer advances on signals, spending $`j+1`$ signals crossing and the next staying, turning and relaying on the same transition. A fixed finite control implements all concurrent relays. Choose $`D\ge1`$ so $`(j+2)^D`$ strictly exceeds the evaluator bound for all positive $j$, absorbing coefficients using $`j+2\ge3`$. Retain any early result. Only a positive result on the first final relay enters the accepting halt. Infinite guessing cannot give such a halt.

Thus the available accepting times are $`\tau(j)=2j+3+(j+2)^D`$ exactly for $`W_\chi(j)`$. For positive horizon $J$ ask one graph question through

```math
 N_\chi(J)=2B(\tau(J)+1)^8 .
```

Any successful $`j\le J`$ gives the product construction within this bound. Any qualifying graph through it yields an accepting run of at most $`\tau(J)`$ steps, forcing $`j\le J`$ by strict increase. The machine is part of the finite witness description. The translation and the resulting inspector are deterministic.

### An order algorithm decides the graph question

Guard nonemptiness, simple symmetric adjacency and absence of four distinct neighbors of one vertex. Full first-order syntax is available. Substituting $`x=z`$ for $`F(x)`$ with fresh $z$ defines an order-independent test $`T(z)`$. List the two classes in the auxiliary order and require both to be nonempty. Write their sizes as $`u,v`$ in this paragraph.

For two definable ordered lists, first, last and immediate successor are first-order tests. The positive least relation seeded by the pair of firsts and closed under simultaneous successor matches exactly equal ranks. The unmatched suffix has length $`|u-v|`$. Start at its first entry and repeatedly take two successor steps, giving a list $Q$ of the odd one-based ranks. Allow an empty list. Compare $`Q\times Q`$ in lexicographic order with the universe by the same rank test. Require that this product is empty or its last entry has a match. Indeed

```math
 |Q|=\left\lceil\frac{|u-v|}{2}\right\rceil
     =\lceil n/2\rceil-\min(u,v),\qquad
 |Q|^2\le n\ \Longleftrightarrow\ \min(u,v)\ge\lceil n/2\rceil-\lfloor\sqrt n\rfloor.
```

Together with nonemptiness this is the exact threshold. [Ranks.lean](Ranks.lean) verifies the closures on numerical ranks, the integer comparison and the forward vote inequality. Comparing $`(u-v)^2`$ directly with $`4n`$ would wrongly accept the split one versus six at size seven.

Conjoin $T$ at the first point of the whole order. A qualifying graph can start in either class. A rejected graph or malformed input is false on all orders. Thus disagreement occurs exactly on the desired graphs, with the original horizon. No extra relations have been guessed by this formula.

**Uniformity.** Compile the finite descriptions, tile search, clock and walks once for each supplied sentence. All expansion and writing costs are included. The forward unary output length is $`O_\chi((J+2)^{8D})`$. Computing it in binary and emitting that many marks costs polynomial time even with a scan per mark. The reverse bound copies linearly. At zero return no directly. Composing either translation with a single inspector preserves polynomial time per fixed description even without computing the inspector's polynomial.

## What was checked

**Independent finite controls.** [adverse.py](adverse.py) uses no code from the parent.

* It explicitly computed the ordered list closures for 32,767 binary words through length fourteen, grouping by class size. All 120 splits had precisely the expected possibilities for disagreement. The raw-square shortcut erred on four splits.
* For small arrays it kept only the mark fields and the necessary inequalities between runs and gaps. Among 547 surviving patterns it tested 868 matching pairs of shifted mark windows, including 162 diagonal shifts and 424 cases with one marked line. All admitted the required crop. This tests a projection, without tile matching or computation data.
* On three active points with one or two inactive points, the test enumerated pairs of permutations and every completion of their active restrictions. Across 24,912 cases and 373,680 signed word probes, 157,680 endpoints changed. In 20,880 cases more roots were affected than there were distinct inactive destinations. All charges by occurrence and destination were unambiguous.

**Replay.** The pinned [bundle tests](https://github.com/amcnamara/research-complexity/blob/b4173980cd93c3cbe330ade64c3b9e4a1fb37823/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-slack/bundles.py) checked 14,880 actual first points. The good graph had 2,480 votes among 4,960 points even with noncommuting physical ports. The wrong tag and wrong cycle each gave zero. The pinned [stress tests](https://github.com/amcnamara/research-complexity/blob/b4173980cd93c3cbe330ade64c3b9e4a1fb37823/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-slack/stress.py) also passed, including 525,824 threshold splits, 30,048 clean views and 774,440 comparisons of walks. Neither suite instantiated the full tile search or generated arbitrary two-name formulas.

**Formal scope.** The pinned [Transport](https://github.com/amcnamara/research-complexity/blob/b4173980cd93c3cbe330ade64c3b9e4a1fb37823/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-slack/Transport.lean) proves local swaps and transport from the clean-site hypotheses. [Packing](https://github.com/amcnamara/research-complexity/blob/b4173980cd93c3cbe330ade64c3b9e4a1fb37823/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-slack/Packing.lean) proves the collision and numerical bounds under the required visit, cardinality and error hypotheses. My four files above check the additional finite implications at their stated interfaces. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` reported only subsets of `propext`, `Quot.sound` and `Classical.choice`. The external tile theorem, compactness and grid construction, graph decoder, computation semantics, assembly of the interfaces, compilation into ordinary syntax and cost analysis remain outside those Lean proofs.

Run from the repository root.

```sh
set -eo pipefail
pin=b4173980cd93c3cbe330ade64c3b9e4a1fb37823
root=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets
par=$root/logic-synth-slack
for file in Transport Packing
do
  if [ "$file" = Packing ]
  then
    export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  fi
  git show "$pin:$par/$file.lean" | (cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true -j1 --stdin)
done
python3 -B - "$pin" "$root" <<'PY'
import subprocess, sys, tempfile
from pathlib import Path
pin, root = sys.argv[1:]
with tempfile.TemporaryDirectory() as work:
    for ticket, rev, names in [
        ("logic-symmetry-degree", "65c92b2356fd6c203e4bb7815879cd642ee42c06", "ports.py squares.py"),
        ("logic-synth-slack", pin, "seam.py bundles.py stress.py result.md windows.md packing.md evidence.md")
    ]:
        directory = Path(work)/ticket
        directory.mkdir()
        for name in names.split():
            data = subprocess.check_output(["git","show",f"{rev}:{root}/{ticket}/{name}"])
            (directory/name).write_bytes(data)
    subprocess.run(["node","graph/github_math.cjs",*directory.glob("*.md")], check=True)
    for f in ("bundles.py","stress.py"):
        subprocess.run([sys.executable,"-B","-u",f], cwd=directory, check=True)
PY
here="$root/logic-check-slack"
for file in Cuts Exits Period Ranks
do
  (cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true -j1 --stdin) < "$here/$file.lean"
done
python3 -B "$here/adverse.py"
node graph/github_math.cjs "$here/review.md"
```

## Attribution and limits

[Durand, Romashchenko and Shen, Theorem 2](https://arxiv.org/pdf/0910.2415v7#page=6) is the external existence input, with [publication record](https://doi.org/10.1016/j.jcss.2011.11.001). The finite recognition tests and short-period bound need the additional reasoning above. [Becker and Mosheiff, Theorem 1.16](https://arxiv.org/pdf/1811.00578#page=5) concerns stability of abelian actions. Repairing commutators alone would still leave the computation labels to justify. [Dawar and Kopczyński, Definition 2.3 and Theorem 2.4](https://lmcs.episciences.org/4050/pdf#page=4) allow unary colors and unrestricted first-order syntax. Here one externally varied singleton and two reusable names must suffice. [Chen and Flum, Definitions 5 and 6](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5) give the bounded order and uniform cost conventions.

I checked the program and history records, semantic and title searches, primary texts and available citation lists under preprint and publication identifiers. The shared snapshots cover S2AG CS v2 of 2026-11-10 with citing records from 2020 and abstracts from 2018, arXiv release 316 updated through 2026-12-25 and July 2026 Crossref links. Historical vectors were stale. The tile publication DOI lacked a local match and several outgoing and incoming lists were empty. Priority remains open.

**Decision for symmetry.** Both inclusive implications survive the square-root allowance. I give no verdict on other allowances, an exact-size equivalence or existence of either inspector. Changing the allowance would require checking the loss estimate again.
