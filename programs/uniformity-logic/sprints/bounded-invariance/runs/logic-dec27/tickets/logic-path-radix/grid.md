# From digits to an ordinary two-variable sentence

Take a finite nondeterministic machine $M$ on a blank one-sided tape. The head starts at position zero, can stay or move one step, and cannot move left from zero. Replace accepting instructions by stationary accepting loops. Acceptance includes time zero.

**Claim.** Compute a sentence $`\theta_{r,M}`$ with one binary adjacency and one unary first predicate, and an integer $d$, before seeing any size bound. At size $`n\ge1`$ there is a labelled simple graph with at least $`\lceil\log_r(n+1)\rceil`$ starts of each sign for that sentence if and only if

```math
 n=r^{d+2a}-1 \quad\text{for some integer } a\ge1
 \quad\text{with acceptance by time } r^a-1 .
```

Use the [digit and population lemma](levels.md), adding the following tests **only to the selectors**. This generalizes the [binary grid](../logic-synth-minority/grid.md) at `f38bdbf0abce50027f38075eff4eb6259878de41`. The count tolerates arbitrary subsets of passing selectors. We only use the intended meaning of the grid after it forces all selectors to pass.

## Testing a whole axis with two names

Write $`\mathrm{Every}(J)`$ for the vertices adjacent to all of a unary set $J$, and $`N_J`$ for those adjacent to some member. At the selector under test let $K$ be its set of later selectors. Use

```math
 K\setminus N_{R\setminus\mathrm{Every}(K)}
```

as the set of immediate successors. Once the column sets are strictly nested, these are the later selectors whose columns belong to **every** later selector. There is just the first of them when $K$ is nonempty. Require axis $X$ if no earlier selector exists, axis $Y$ if no later selector exists, and opposite axes across each immediate step. Thus $`m=2a`$ for $`a\ge1`$.

With $`T=r^a`$, the words of length $m$ encode all elements of $`\{0,\ldots,T-1\}^2`$ bijectively. The $X$ digits give position, the $Y$ digits give time, each in increasing significance. In the top level there is exactly one representative per address in each of $`A,S,H,V`$. The edges required from $A$ to the three copies preserve all digits and their tile tags. Each address therefore has a single tile shared by all four.

For any unary set $J$ of selectors put $`P_0(J)=J`$ and $`P_p(J)=Q_p\cap N_J`$ for $`0\lt p\lt\ell`$. At a word vertex $w$ define

```math
 \mathrm{Const}(J,z)(w) =
 \bigwedge_{p:\,\mathrm{bit}_p(z)=1}\mathrm{Every}(P_p(J))(w)
 \land
 \bigwedge_{p:\,\mathrm{bit}_p(z)=0}\neg N_{P_p(J)}(w),
```

where both conjunctions use the $\ell$ channels. After saturation these are exactly the endpoints owned by $J$ in their respective channels. The formula says that every digit on $J$ equals $z$. For $`J=F`$ only the current selector needs its private endpoints for this test. The construction uses an adjacency check on a pair, with a unary test on the second endpoint that can locally rebind the first variable. It handles the empty set vacuously. For example the ternary maximum requires **absence** on channel zero and presence on channel one. Requiring every bit to be one would break carry.

* At each selector $i$ test **every** edge from $S$ to $H$. At the source, carry holds if $i$ has axis $X$ and $`\mathrm{Const}(J,r-1)`$ holds for the set $J$ of earlier $X$ selectors. For each possible source digit $z$, require target digit $`(z+1)\bmod r`$ on carry, and $z$ otherwise. For $S$ to $V$ use $Y$ instead. This is a finite list of forbidden pairs of unary types.
* Only at the last selector, use its own marker for the top level. Use $`\mathrm{Const}`$ on whole axes with values $`0,r-1`$ to recognize the four boundaries. Every top $S$ off the right boundary needs a top $H$ neighbor, with such a neighbor forbidden at the right boundary. Apply the analogous condition for $V$ and last time. Require the corresponding tile relations on all such top pairs and the unary tile conditions on top $S$.

The initial run of maximal digits changes to zeros, the first smaller digit increases, and all remaining digits and the other coordinate stay fixed. The all-maximal case cannot wrap at the top by the boundary test. Hence every required edge goes to the intended address. Lower levels cannot supply a missing neighbor or a different tag.

## The finite alphabet

[tiles.py](tiles.py) enumerates triples of symbols. A cell symbol is a letter alone or a letter with a head and its entire enabled outgoing rule, including the state, write, move and next state. The rule records a single nondeterministic choice visible to all triples reading that cell. A missing neighbor is a distinct symbol allowed only on the sides of the triple. Enforce it exactly at the two corresponding boundaries. At most one head occurs in a triple, and a center head cannot move to a missing cell.

Horizontally adjacent triples must overlap on two symbols. This gives one row of cell symbols. At time zero require blanks, with the initial head exactly at position zero. For a vertical pair, the old center keeps its letter unless its head writes. The new center has a head just when a head in the old triple moves or stays there. Its state must be the indicated next state. Its new rule can be any enabled one. A dead nonaccepting branch need not extend to a row. At the last time require every head to be accepting.

By induction each row has exactly one head, so the rectangle yields one accepting computation. Conversely a branch accepting by $`T-1`$ needs at most the cells numbered $0$ through $`T-1`$. Pad with accepting loops. Construct the prefix layout with these triples on top and arbitrary matching tiles on copies below. Insert just the indicated top successor edges in the two new blocks. All tests pass and the size is exactly as claimed. Renaming vertices arbitrarily preserves the argument.

## Ordinary syntax and cost

[language.py](language.py) builds the actual reader and selector tests. [syntax.py](syntax.py) implements unary sets by Boolean operations, $N$, $`\mathrm{Every}`$, a one-step closed ball and two closed sentences for nonemptiness and singleton. The closed ball uses

```math
 \exists y\,((x=y\lor E(x,y))\land U(y))
```

with one occurrence of $U$. A closed test as a unary set denotes the universe or the empty set. The root intersects the parse with $F$ and the union of the bonus sites and passing selectors. Its existential closure is the sentence. Induction on `Terms.pieces` gives a formula with at most the displayed variable free. In a unary subcall with free name $y$, only the outer occurrence of $y$ needs preserving. The subcall may quantify $x$. Closed tests may rebind both names. No slot, role, tile, set name or subterm index occurs as a predicate in the emitted tree.

For a finite instruction table, the triple list and both pair tables cost polynomial time in the listed alphabet and rules. Here is a conservative size bound for the rest. Set $`z=2+r+q`$ with $q$ the larger of two and the tile count. At the first $d$ with $`r^d\ge z^{12}`$ we have $`d\ge3`$, $`r^d\lt z^{13}`$, $`h\le z`$, $`C\ge h+5`$ and $`q(C+h)+r^d\le 2z^{14}`$. Thus $`g+4\le 7+14\log_2 z`$ and $`s+1\le (g+4)^2\le z^{12}`$. The search stops by then. All lists of codes, positions and cases are polynomial in numeric $`r+q`$.

Even the plain text has a polynomial bound in that numeric parameter for this implementation. Each ball iteration copies the previous ball once. A layer uses two balls. The farthest-set recursion includes its previous expression once per step, adding two occurrences of the new layer. Each inward step uses the previous vertex expression once. The occupied set is a union of the resulting positions. Each tag test adds one site test per channel of its attachment code. These are a fixed number of successive stages of polynomially many sums of earlier tree lengths. The remaining tests have bounded nesting of such lists, constant-arity operators and singleton tests with three copies. No recursion duplicates a growing subexpression at every step. All constants can be enormous, and numeric $r$ need not be small compared to its bit length.

For example, the stationary base-four instance has $`q=12`$, $`d=h=4`$, $`C=192`$ and $`g=13`$. The 151 arm and center slots and 104 fillers give 255 fixed vertices. With two selectors the remaining cost is $`8+(192\cdot4-4)+(192\cdot16-4)=3840`$ vertices. The sentence has 7,087 stored terms but **383,240,375,016,133** ASCII characters when expanded. For the moving example the respective counts are 17,331 and 7,352,633,382,672,941. The algorithm can stream `Terms.sentence` to an ordinary input tape, charging every character and all traversal steps. `Terms.length` sums these lengths in dependency order, with multiplicities. The measurements use this count and evaluate shared subterms. Only a small syntax example was printed in full.

## Verification scope

[fixtures.py](fixtures.py) follows a supplied branch and permutes vertex labels. [controls.py](controls.py) evaluates the generated subterms on the adjacency sets and a start alone. The true counts use all selector evaluations and the proved bonus count. Further sampled starts include guide tips, arm sites, markers, a channel, a column and word vertices.

| Base | Levels | Vertices | True starts | Qualifies | Branch |
|---|---|---|---|---|---|
| 2 | 2 | 511 | 9 | Yes | Stationary |
| 3 | 4 | 19,682 | 9 | Yes | Stationary |
| 4 | 1 | 1,023 | 4 | No | Stationary |
| 4 | 2 | 4,095 | 6 | Yes | Stationary |
| 4 | 2 | 4,095 | 6 | Yes | Right, return, accept |
| 4 | 2 | 4,095 | 5 | No | Rejecting loop of the same machine |
| 5 | 2 | 15,624 | 6 | Yes | Stationary |

Fifteen single-edge changes fail at their expected tests, including a shared channel, a high-bit discrepancy, a missing sparse copy and a time wrap. A duplicate zero vertex preserves all selector tests but raises the size to 4,096, one too many. Further changes expose a mismatched copy, a damaged overlap and a horizontally consistent head shift on a stationary machine. Ternary tests reject the unused code even beyond a prefix, a missing carry and a false carry. At 65,535 vertices in base four, all four selectors pass, three erroneous carry edges fail when added separately, and a length-one word still has an extension across two intervening levels after 15 of 16 choices are removed. Removing the last one fails.

[Carry.lean](Carry.lean) proves the increment identity including wrap and the numerical rank threshold used for the reverse direction. Lean 4.19.0 reports `propext` and `Quot.sound` for `increment`, with `Classical.choice` also used for `threshold` and `fromZero`. These are arithmetic checks. Formula semantics, layout recovery, tile consistency and cost estimates are hand arguments.
