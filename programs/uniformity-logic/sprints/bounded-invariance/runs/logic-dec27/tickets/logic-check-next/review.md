# Independent check of the three-variable successor sentence

**Confirmed for the frozen statement.** The [direct construction](https://github.com/amcnamara/research-complexity/blob/6aa4f69c10aae28283de9f2ed77721915c438a35/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-next/direct.md) forces the entire digraph to be one directed path. At size $`F_M(t)=K_M(t+1)(2t+1)`$ on a fixed path there is precisely one satisfying traversal per indexed accepting history of length $t$. Each admits the claimed rejecting exchange on the same graph. No other size admits disagreement. Here $S$ must be the genuine directed immediate successor of a linear order on the whole finite carrier, with no last-to-first edge.

**Scope and exposure.** I pinned all 14 files of the `logic-symmetry-next` handback at `6aa4f69c10aae28283de9f2ed77721915c438a35`. For the direct proof I checked its imported [grid](https://github.com/amcnamara/research-complexity/blob/f7b97b91586ae220bc5232f376214b3cb1caca4e/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-fo/grid.md) and [machine rules](https://github.com/amcnamara/research-complexity/blob/f7b97b91586ae220bc5232f376214b3cb1caca4e/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-fo/machine.md) at `f7b97b91586ae220bc5232f376214b3cb1caca4e`. Earlier in this session I checked the flagged path, square-root, gap, power, squared-logarithmic and logarithmic two-head claims. I knew the path bit comparisons, joint tape tests, opening summaries and flag swap. I had seen a receipt mentioning three-variable fixtures and references to two-variable logic. I had no recollection of this precise proof or bijection. I froze the adverse tests before receiving the revision.

For each fixed blank nondeterministic machine $M$ with $`d\ge 1`$ two-sided tapes, all heads start at zero. One step reads all heads, writes and moves each by at most one. Acceptance is by a designated halt, possibly initially. My main test was to let a valid path coexist with a cycle, or to change the assembly while keeping every local history check. I derived the maps on successor ranks directly, without assuming that the cells form a rectangle.

## What the sentence can see

Write binary products in traversal order. Give each term two distinct endpoint names from $`x,y,z`$. In a product bind the remaining name for the intermediate point. In its first factor the outer target name may be rebound locally, and in its second the outer source name may be rebound locally. Neither scope extends into its sibling. Induction gives the intended semantics even when endpoint values coincide. Converse exchanges names, Boolean operations keep them, and inclusion forbids a pair in the difference. With equality $I$ and the full relation $U$ defined by a tautology, $`d(P)=I\cap PU`$ tests the domain. All unary tests below are diagonals. A singleton test on $D$ asks for nonemptiness and $`DUD\subseteq I`$.

The [adapter](https://github.com/amcnamara/research-complexity/blob/6aa4f69c10aae28283de9f2ed77721915c438a35/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-next/direct.py) discards the order axioms and the horizontal comparison, substitutes $S$ for the old successor term and rejects residual comparisons. Powers expand a fixed number of compositions. Ranks used in the proof, labels, table indices and the diagrams they describe introduce no symbols into $`\mathrm{FO}^3(E,S)`$.

Write $`K=3b+3`$ for the block size. Starts are $`A=d(E\cap S)`$. Coverage by offsets $`0,\ldots,K-1`$, completeness and exclusion of another start inside each block partition the traversal starting at rank zero. The corner test excludes the empty carrier. At each start the required $E$ walk visits offsets $`0,1`$, then the triples for $`j=b-1,\ldots,0`$, then offset $2$. With $`p=3(j+1)`$, the triples for zero and one respectively are

```math
(p+2,p+1,p),\qquad (p,p+2,p+1).
```

The test $`A\cap d((S^p E)\cap S^{p+2})`$ detects the edge from offset $p$ to $`p+2`$ exactly. A link between offsets $u$ and $v$ on cells meeting test $D$ is required by $`(S^u)^{-1}DS^v\subseteq E`$. This also handles joins by intersecting the two relevant bit tests. The walk visits every offset once. Since $E$ is required to be a partial injection, only tails at offset $2$ can have any remaining outgoing edge and only starts can receive one. Conversely, among all specified edges only the first step of a block advances one successor rank. A tail-to-start edge changes rank by a multiple of $K$ minus two. Hence the starts and bits reproduce themselves on encoding.

## Reconstructing all links from ranks

Let $n$ be the positive number of blocks. Number them from zero in $S$ order. Now $`C=AS^K A`$ is exactly the single next-block relation. The tail links give $`N=AS^2EA`$. The four border bits $`L,R,T,B`$ select left, right, top and bottom. Set

```math
H=(A\setminus R)N,\qquad V=(A\setminus B)C,\qquad W=RN.
```

By the exact domain and range tests, left and right mean missing incoming and outgoing $H$, and top and bottom mean missing incoming and outgoing $V$. The wrap map $W$ has domain $`R\setminus B`$ and range $`L\setminus T`$. The partial injection on vertices gives unique predecessors for $H$ and unique outputs for $W$. The equation on wrap links gives $`WV\subseteq VW`$. The vertical steps preserve left and right, the horizontal ones preserve top and bottom, all in both directions. These facts, the unique top left cell and the two successor tests supply the hypotheses of [BlockRanks.Local](Ranks.lean).

**Horizontal links.** From $`d(H)\subseteq d(C)`$ no link can start at the last block. From $`HC\subseteq CH`$, shift both ends of any link forward until its target is last. Its source must still be strictly earlier. By unique predecessors at that target, all links have the same positive jump.

If any link exists, the least source must be zero. Otherwise this source has no incoming $H$ since that would give an earlier source. It must have an incoming $V$, since zero already has neither predecessor. Right-border preservation along that $V$ gives an earlier source again. Call the jump from zero $h$, or take $`h=n`$ when there are no links. Shifting the first link gives **every** legal shift, including across column boundaries.

**Vertical links.** Exactly ranks below $h$ have no incoming $H$. Except at zero each of them needs a vertical predecessor. A vertical step cannot enter rank $h$ since it would change the left flag. The pattern of outgoing vertical steps repeats every $h$ ranks by bottom preservation along $H$. The last rank has no vertical step, so $`h\mid n`$.

**Row ends.** A wrap starts on the right with a vertical successor. Its source $i$ satisfies $`n-h\le i\le n-2`$. For $`h=1`$ there are none. Otherwise rank one is left and nontop, hence receives a wrap by the exact range test. Shift that wrap down $`h-2`$ times using $`WV\subseteq VW`$. The shifted source is at most $`n-2`$, so the original source is at most $`n-h`$. Equality follows. All intermediate shifts are forced, and functionality leaves no alternatives.

[BlockRanks.layout](Ranks.lean) gives $`0\lt h\le n`$, divisibility and exactly these three relations on nonnegative ranks.

```math
\begin{aligned}
H(i,j)&\iff j=i+h\ \land\ j\lt n,\\[0pt]
V(i,j)&\iff j=i+1\ \land\ j\lt n\ \land\ j\bmod h\ne 0,\\[0pt]
W(i,j)&\iff n\le i+h\ \land\ i+1\lt n\ \land\ j+n=i+h+1.
\end{aligned}
```

Write rank $`ch+r`$ for column $c$ and row $r$ with $`0\le r\lt h`$. Then $H$ goes one column right and $W$ takes the last column to column zero of the next row. Thus $`N=H\cup W`$ visits every block once in row order. Expanding the walks gives exactly one spanning path. Conversely these maps satisfy the full tests. In particular $`HV=VH`$ on cells with both steps, $`WV=VW`$ on the right border with two rows still below, and both products in each equation are absent elsewhere. The jump by $h$ obeys the shift inclusion whenever the target has any next block, even at the bottom of a column.

## Width, machine and multiplicity

Set $`t=h-1`$ and let $q$ be the final column index. One top origin at column $p$ propagates vertically. Both markers start there. A left marker in the next row at $x$ is equivalent to a current marker at $`x+1`$ within bounds. The right marker looks back to $`x-1`$ instead. By induction, in row $y$ the two predicates at $x$ are exactly

```math
x+y=p,\qquad x=p+y.
```

The required bottom corners give $`p=t`$ and $`q=2t`$. [BorderSignals.determined](Signals.lean) proves both dimensions and every marker value without assuming uniqueness on later rows. These values also satisfy the negative border tests before the bottom. For $`t=0`$ the rectangle has one cell.

There are four border bits, one origin, two markers, a symbol field and a head bit per tape, and one shared tag field. With $d$ two-sided tapes, alphabet $`\Gamma`$ containing the blank, and $g$ indexed instructions including one stop per accepting halt, the cost is

```math
\ell(j)=\min\{r\ge 1:2^r\ge j\},\qquad
b=7+d\bigl(\ell(\lvert\Gamma\rvert)+1\bigr)+\ell(g),\qquad K_M=3b+3.
```

Range tests forbid unused patterns, including the spare code for a singleton alphabet. With $`g=0`$ no tag can fill the required corner. Every row has exactly one tag because each tag test commutes with $H$. Its source encodes the state. The first source is initial and only the bottom row has a stop, which it must have. As in the assignment, halts have no outgoing machine steps.

At the top all tapes are blank and each head is at the origin. In any nonfinal row one indexed joint transition must pass all reads there. On each tape the scanned cell receives the write in the next row and all others copy. For a move $P$ equal to left, stay or right, the next head predicate at each destination equals the current head predicate pulled back along $`P^{-1}`$. The old head must be in the domain of $P$. Thus there is exactly one new head, including after a stay. The common tag applies also at the destination, and the next row's source must equal its target state. Induction reconstructs the history. Conversely after $y$ steps a head is within distance $y$ of zero. No write can occur outside the represented interval $`[-t,t]`$, and even a last move to an endpoint fits. The exterior stays blank. Hence every such history realizes all clauses.

**Inverse on a fixed path.** Number vertices in the unique directed path order. For a history the dimensions and all bits are now forced. Cut the path into consecutive pieces of size $`K_M`$ in row order. In each piece the walk specifies the path position of each successor offset by an invertible permutation. List these vertices by offset, taking pieces in column order. This is the only possible traversal because the rank maps and the internal walks are forced. A genuine successor on this nonempty carrier determines its list uniquely. Decoding recovers the table indices, so two identical instructions with different indices give different traversals. No free state, stop, marker or labelling choice remains.

The first two ranks are the first two path vertices. Exchange them on the same $E$. The new first vertex has no $E$ edge to its new successor, so it cannot be a start. Coverage fails regardless of all later bits. Thus truth and disagreement have the same size spectrum. Counting $`K_M`$ vertices per cell at each accepting time $`t\ge 0`$ gives

```math
F_M(t)=K_M(t+1)(2t+1),\qquad
F_M(t+1)-F_M(t)=K_M(4t+5)\gt0.
```

At $`F_M(t)`$ disagreement therefore tests exact acceptance at $t$, and through $`F_M(u)`$ it tests acceptance through $u$, including zero. An agreement answer has the opposite polarity. The bound is writable by nested unary loops in $`O_M((u+1)^2)`$ time. The fixed finite compilation has no dependence on the cutoff. Neither map incurs error.

## Evidence and limits

[controls.py](controls.py) constructs the successor list on the fixed increasing path independently of the parent encoder. It uses the pinned sentence and evaluator. The following are finite tests.

- At size $33$ immediate acceptance works. Absence of tags, a wrong initial state and all 50 nonidentity single-triple mutations fail.
- At size $216$ two indices for the same transition give two traversals differing at nine ranks. The six mixed patterns fail only row constancy. All 15 swaps of whole blocks and an unused tag fail.
- At size $630$ the two-tape example reaches the left boundary, rereads a write on a stationary head and later moves right. Five field corruptions, a wrong stop and a padded column fail. Reconnecting row zero to row two and the middle row to itself fails only the wrap test. Each positive example fails after the first-rank exchange.

I replayed the [parent grid check](https://github.com/amcnamara/research-complexity/blob/6aa4f69c10aae28283de9f2ed77721915c438a35/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-next/check_grid.py) including 102 row-link permutations, 120 column permutations and parsing a 2,081,204-character sentence. Only the identity column permutation passed. The checks concern supplied structures. They do not establish completeness by enumeration.

Lean 4.19.0 checked `horizontal`, `vertical`, `wrap`, `layout`, `trace` and `determined` with `propext`, `Classical.choice` and `Quot.sound`. The imported [term translation](https://github.com/amcnamara/research-complexity/blob/f7b97b91586ae220bc5232f376214b3cb1caca4e/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-fo/Form.lean) and [shift lemmas](https://github.com/amcnamara/research-complexity/blob/6aa4f69c10aae28283de9f2ed77721915c438a35/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-next/Shift.lean) replayed with `propext` and `Quot.sound`. The passage to rank and marker hypotheses, block interpretation, execution rules, bijection and resource analysis are hand proofs. There is no end-to-end verification of the compiler.

Run from the checkout root with the revisions above for the sibling inputs. The controls check their imports against Git.

```sh
d=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets
python3 -B "$d/logic-check-next/controls.py"
python3 -B "$d/logic-symmetry-next/check_grid.py"
node graph/github_math.cjs "$d/logic-check-next/review.md"
(
  cd lean || exit 1
  for f in logic-check-next/Ranks logic-check-next/Signals logic-symmetry-fo/Form logic-symmetry-next/Shift
  do
    "$HOME/.elan/bin/lean" -t0 -DwarningAsError=true "../$d/$f.lean" || exit 1
  done
)
```

**Prior work.** [Benedikt and Segoufin, Proposition 3.1, pp. 5–6](https://lsv.ens-paris-saclay.fr/Publis/PAPERS/PDF/BS-jsl09.pdf#page=5) use a computation grid with a string successor and an auxiliary order on labelled strings. [Manuel, MFCS 2010, Theorem 4(b), p. 523](https://devmanuel.github.io/papers/mfcs2010.pdf#page=11) states undecidability for three variables and two successors on labelled texts. Neither statement supplies the forced path on arbitrary digraphs with this exact size and indexed count. No such external result is a premise.

I searched the shared program and historical index for successor invariance, paths, three variables and computation grids, and the academic index for two successors and linear orders. The older local vectors were stale. The S2AG computer science snapshot of 2026-11-10 starts citing coverage in 2020. The arXiv metadata window ran through 2026-12-25 and Crossref matches were dated 2026-07. Both publication DOI lookups yielded citing records but empty local reference lists. Priority stays open.

**Decision.** Retain the directed successor claim under its semantic premise. Recheck if a pinned clause or the imported block or machine convention changes. The separate text route, variable minimality, general inspectors and proof systems are outside this verdict.
