# Independent check of the three-gate lower bound

**Confirmed for all four domains.** I reviewed [the linked claim](https://github.com/amcnamara/research-complexity/blob/ec1c2bdbbb16942a3734bf1dc8e7d7c615b67214/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-simultaneous-cuts/result.md) at `ec1c2bdbbb16942a3734bf1dc8e7d7c615b67214` under the [circuit obligation](../../../../../../OBLIGATIONS.md). In fact $`m\ge 2^{14}`$ suffices for this layout.

| Promise on nonzero endpoints | Additional requirement on mutual edges | Verdict for every exact circuit |
|---|---|---|
| Exactly one | A single path from zero of length at most four, no other edges | Confirmed $`G\ge 6n-13`$ |
| One common first bit | Same path restriction | Confirmed $`G\ge 6n-13`$. The path already ensures uniqueness. |
| Exactly one | None | Confirmed $`G\ge 6n-13`$ by restriction to those paths |
| One common first bit | None | Confirmed $`G\ge 6n-13`$ by the same restriction |

The bounds apply to **each** Boolean completion separately. The circuit sees the entire print, including arities, names, padding and tables. Each map has $m$ rows with two arity bits, two ordered one-based names and four truth bits, with unused fields zero. A circuit may be any nonuniform acyclic network of binary Boolean tables with free signs, constants and unbounded fan-out. Count each physical gate once. Allow arbitrary depth, placement and sharing, and arbitrary answers outside the chosen domain. The required output is coordinate one. No randomization or errors enter the bound.

**External premises.** None beyond these definitions and exactness. I check the elimination directly, including the substitution cost. No lower bound for a different addressed function, message bound, cut constraint or hardness assumption enters. The proof is mathematical with partial formal verification. I give no verdict on the separate placement and communication claims in the same directory.

**Independence.** Before disclosure I froze a test for uncharged decoding, address carries, stray mutual edges and repeated charges under reconvergence. I had already reviewed the model, earlier gate counts and related claims in this sprint. This was a statement-first check with substantial prior exposure. I verified all 15 pinned digests before using the source. My new checks trace changes in actual executions and test the printed equations at the specified widths.

## The same physical pins in every test

Write

```math
\begin{aligned}
\ell&=\lceil\log_2(m+1)\rceil, \qquad N=2m(6+2\ell),\\[0pt]
r&=\ell-2\lceil\log_2\ell\rceil, \qquad D=2^r,\qquad n=2r(m-80-11D).
\end{aligned}
```

For $`\ell=15,16`$ we get $`r=7,8`$. For $`a=\lceil\log_2\ell\rceil\ge5`$, the lower bound $`r\ge 2^{a-1}+1-2a`$ starts at seven and increases. Also $`2^{\ell-1}\le m`$, so $`D/m\le 2/\ell^2`$. Thus positions one through 80 and the eleven blocks from $D$ through $`12D-1`$ fit disjointly.

The [layout](https://github.com/amcnamara/research-complexity/blob/ec1c2bdbbb16942a3734bf1dc8e7d7c615b67214/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-simultaneous-cuts/lists.md) and [joint tests](https://github.com/amcnamara/research-complexity/blob/ec1c2bdbbb16942a3734bf1dc8e7d7c615b67214/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-simultaneous-cuts/triples.md) leave exactly the low $r$ bits of both names on every remaining row of both maps variable. This gives $`2n`$ common data pins. In a setting, assign distinct interior blocks to the selected fields in map, row and slot order. Unselected first and second slots use the first and last block, respectively. Each printed name is $`pD+u`$ with $`1\le p\le11`$ fixed and $`0\le u\lt D`$ unrestricted. Thus no carry, sorting operation or copy of a data bit enters any other field. The proposals on data rows are ORs. Multiple requests in one field inspect different digits of the same offset, with no duplicate name required.

The needed object is a family of constant settings on the remaining pins, each valid on this **entire** cube. One gives each projection. For any three distinct data pins in any order and with any signs one gives

```math
A\land(\neg K\lor B).
```

The circuit must handle all these settings with the same gates. There is no conversion of a binary address to a control word inside the counting argument. In particular a separate small circuit for each setting would not suffice.

### Exhausting the possible edges

Use $`d=1`$ or $`d=3`$ tests and $`L=d+1`$. Primes indicate heads. The clock equations set $`t'_1=1`$, $`t'_2=t_1`$, $`t'_j=t_{j-1}\land t_{j-2}`$ for larger indices and $`t_j=t'_{j+1}`$, taking high out-of-range bits as zero. In **any** mutual pair they imply $`t_L=0`$ and $`t_j\le t_{j-1}`$ for $`2\le j\lt L`$. Conversely every tail of $k$ initial ones, $`0\le k\lt L`$, gives exactly the head with $`k+1`$ initial ones. This already excludes loops.

At each end, a control for a subset of positive times is its membership bit. For a singleton, the forward rule tests the preceding clock time, including time zero by $`\neg t_1`$. The backward rule tests the next time on the head clock. Splitting off the least singleton and shifting the parts by one gives the two-input OR rule for larger subsets. The possible forward time zero is handled by the same negated clock bit, and a shift above $L$ drops out. Both endpoint values are therefore forced by induction on subset size. The colour control at coordinate one is one at the even positive times. At most four clock bits, sixteen subset bits and three separate guards fit in the first 80 positions.

For **every** offset of a used field, let $j$ be the first test of that field that fails at this offset, if any. Without a failure both proposals there are zero. With a failure the block bit $w$ obeys the following equations and profiles, using $`t_0=1`$.

| Map using that field | Head proposal | Tail proposal | Bit at vertex time $u$ | Bit the data row reads on step $k$ |
|---|---|---|---|---|
| $S$ | $`w'=t_{j-1}`$ | $`w=t'_{j+1}`$ | $`[u\ge j]`$ | $`[k\ge j]`$ |
| $P$ | $`w'=t_j`$ | $`w=t'_{j+2}`$ | $`[u\ge j+1]`$ | $`[k\ge j]`$ |

Both profiles start at zero. Thus the OR on any data row detects a failed test on that map and row among the first $k$ tests. The guard on a tested predecessor row imposes $`g'=v\land\neg g`$ and $`g=g'`$ for tail datum $v$. The successor guard imposes $`g'=g`$ and $`g=v'\land\neg g'`$ for head datum $`v'`$. In either case a one on the inspected datum gives a contradiction and zero forces both guard bits to zero. The guards are distinct even for the same row on opposite maps. All other data proposals read zero blocks.

Consequently step $k$ exists exactly when all of the first $k$ tests pass. On that step all data and guard bits are zero at both ends. Every remaining coordinate is determined by its vertex time alone. There is one pair for each allowed step and consecutive pairs join. All $P$ outputs vanish at zero, and step zero exists with a nonzero head. Hence $`P(0)=P(S(0))=0\ne S(0)`$. Every vertex outside this path is isolated. The last vertex is the only nonzero vertex with exactly one incident direction. Its colour is zero on failure of $A$, one on first failure of $K$, zero on first failure of $B$ and one on success. The single-test case gives the requested projection.

## Counting with redesign after every deletion

I used [the local steps](https://github.com/amcnamara/research-complexity/blob/ec1c2bdbbb16942a3734bf1dc8e7d7c615b67214/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-simultaneous-cuts/local.md) with all gates on one side. For a surviving set of pins minimize the number of gates subject only to the projection and triple settings on that set. Retain the original control words for those settings. Every assignment to the remaining pins extends with **any** value of a deleted pin. Thus an acyclic substitution for that pin, even depending on controls, preserves all retained tests. Comparing successive minima prices redesign without having to identify a gate across different circuits.

Remove unused gates. A constant input, repeated source, unary table or pair of opposite literals on the same source reduces to a constant or a signed wire at no cost. The remaining tables are XOR up to signs or AND up to signs, by inspecting the two essential inputs. With at least two data pins, deleting one must still permit a nonconstant output by another projection.

* Three distinct direct consumers suffice by fixing the pin. For two consumers including an AND type, force that AND constant. Both consumers disappear. The forced gate cannot be the output, and if its only successor were the other consumer their composition would fit in a single table on the pin and the other AND input. This contradicts minimality. A third distinct gate therefore disappears. For one AND consumer with two successors, forcing it removes all three.
* For one or two XOR consumers, find the earliest reachable gate in a topological order which is an AND type, a split or the output. Through the XOR part up to that event no two paths from the pin can meet. The first such meeting would cancel both occurrences, with no earlier split to preserve another route. This destroys the pin's projection. This also covers a direct use as one input of the meeting.
* Take the XOR chain ending just before an AND event, or including an XOR event. Its $`q\ge1`$ side inputs are unreachable from the pin by the preceding argument. Substitute their parity with a suitable sign for the deleted pin, spending at most $`q-1`$ gates. This makes the chain result any desired constant without feedback, including on a second use. The $q$ chain gates disappear. Force an AND event and remove it and a successor, or remove two distinct successors of an XOR split. All are downstream of the chain. A forced output is impossible. The net saving is at least three.

Stop with $s$ pins and minimum $g$ when $`s\le1`$ or the reductions stall. Then $`G\ge3(2n-s)+g`$, sufficient already in the first case. Otherwise each pin has exactly one use at its own entry $`E_i=x_i\land H_i`$, after orienting signs. Each $`H_i`$ is a signed earlier signal. Two pins cannot share their sole entry since killing one would erase the other's projection. The entry signs are fixed across settings, and the signed tests cover these orientations.

## Why two operands suffice to bound all the merges

I checked [the path argument](https://github.com/amcnamara/research-complexity/blob/ec1c2bdbbb16942a3734bf1dc8e7d7c615b67214/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-simultaneous-cuts/projection.md) by tracing **changes** in the circuit. This avoids treating an entry's actual value as independent of the other entries.

Cut incoming wires of the entries. Let $F$ be the union of the remaining entry-to-output paths. Every entry belongs to $F$. Request its projection and kill every other entry, then follow the changed signals to the output. For the same reason the output is a nonentry. Count $h$ nonentries in $F$, $b$ other gates reachable from entries after the cut, and $e$ outgoing edges of $F$ in excess of one per nonoutput vertex. No excluded reachable gate can return to $F$, as otherwise it would have a path to the output.

In a weak component of $u$ excluded reachable gates, at least $`u-1`$ wires are internal. At most $`u+1`$ input ports remain. Among the distinct suppliers from $F$ to the component, spare the last in topological order and mark the rest, using at most $u$ marks. The union costs at most $b$ marks even if suppliers repeat. For a signal in $F$ the last vertex of $F$ on any path to it is itself. For an excluded signal every such path exits to its component, which admits at most one unmarked supplier. Signals unreachable from entries need no marks.

Stop each entry path at the first mark, split in $F$ or output, including a stop at the entry itself. The prefixes form trees directed toward $z$ distinct stops. A prefix before a meeting has only one possible next vertex within $F$ and no marks. In particular **two disjoint such prefixes cannot both supply a common target while remaining within the prefixes or exiting to excluded gates**. A target in $F$ would have to belong to both. For a target outside, two different unmarked suppliers to its component would be required. This argument also covers a path of length zero.

### Choosing the correct projection

Pick leaves $i,j$ in the two children of any merge $C$, and a third entry $k$ with no cut path to $C$. Every cut path from either leaf to the output passes through $C$. By the preceding disjointness, at most one branch can reach $`H_k`$ while avoiding $C$. Name that branch $i$, breaking a tie arbitrarily if neither can. The ability to swap the projected leaf by controls matters here.

Suppose $`E_k`$ reaches neither $`H_i`$ nor $`H_j`$ in the cut graph. Kill all entries except these three and set controls once for $`x\land(\neg t\lor y)`$, with $`x=x_i`$, $`y=x_j`$, $`t=x_k`$. Trace a changed nonentry back through changed predecessors until a changed entry. All other raw inputs are fixed or used only at their own entries.

1. Flipping $t$ with $x,y$ fixed cannot change either pair entry. The earlier of any changed pair entries would need a change at its operand originating at $`E_k`$. This excludes even propagation through the other entry. Nor can $C$ change, since $`E_k`$ cannot reach it.
2. At $`t=0`$ the third entry is zero. For each $y$, varying $x$ must change $`E_i`$ since that is its only use. Thus $`E_i=x`$. The output is determined by $C$ and $`E_k`$, since a change avoiding both could have no source. The two values of $C$ at $`x=1`$ must therefore both differ from its value at $`x=y=0`$. A Boolean signal has only one such alternative.
3. Transfer this equality of $C$ and of $`E_i`$ to $`x=t=1`$ by step 1. Changing $y$ now cannot change $`H_k`$. A change traced back would have to come from $`E_j`$ while avoiding $C$, contrary to the choice of $j$. The entry $`E_k`$ is later than its operand and cannot supply it. Consequently $C$ and $`E_k`$ stay fixed even though the answer must be $y$.

This contradiction proves that $`E_k`$ reaches one of the two operands. A projection chosen in advance would leave open a bypass carrying the bit lost at the merge.

### From reachability to the additive constant

Suppress unary vertices in the prefixes. For a merge $C$, choose one outside leaf for every tree whose stop is later than its own stop, and one from the other child of each strict ancestor merge. None reaches $C$ in the cut graph. A path to $C$ stays in $F$, and the unique prefix of each such leaf either stops later or meets the chosen tree path strictly after $C$.

Each representative must reach an operand of the pair. Both operands precede $C$ in the topological order of the terminal circuit before the cut. Thus, up to the last vertex in $F$ on the required path, the leaf is still on its own unmarked prefix. If the leaf itself is later, the required path is already impossible. The portions strictly before $C$ are pairwise disjoint, since the chosen subtrees have no earlier common vertex. Applying the disjointness argument again, each operand accommodates at most one representative.

Therefore the number of later trees plus the number of strict ancestor merges is at most two at every merge. Count merges by depth starting at zero. The latest tree allows at most $`1+2+4=7`$ merges, the next $`1+2=3`$, the next one, and all earlier trees zero. Each binary merge reduces the number of components by one, giving $`s-z\le11`$.

The edges of $F$ use at most two input ports per nonentry. Each split contributes at least one excess edge. Counting gates and stops separately gives

```math
g\ge s+h+b,\qquad s+h-1+e\le 2h,\qquad z\le 1+e+b .
```

Hence $`s\le12+e+b`$ and

```math
G\ge 3(2n-s)+s+h+b\ge6n-s-1+e+b\ge6n-13.
```

Here $b$ counts actual excluded gates once. The marks bound the possible number of stops and add no second gate charge. Finally,

```math
\frac{6n-13}{N}=\frac{3r}{\ell+3}\left(1-\frac{80+11D}{m}\right)-\frac{13}{N}\longrightarrow 3
```

since $`r/\ell\to1`$ and $`D/m\le2/\ell^2`$. This is a lower bound. Neither tightness nor an extra cost for multiple answers follows. The first missing step for the circuit obligation is a superpolynomial bound for one fixed domain. In particular this count still allows a sequence saving just three gates per deletion down to one survivor.

## Comparison and attribution

The [earlier review](https://github.com/amcnamara/research-complexity/blob/ec1c2bdbbb16942a3734bf1dc8e7d7c615b67214/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-check-gate-count/review.md) gives a leading coefficient of $`5/2`$. The [switched-sign argument](https://github.com/amcnamara/research-complexity/blob/ec1c2bdbbb16942a3734bf1dc8e7d7c615b67214/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gate-attribution/price.md) gives $`11/4`$ subject to its deletion step. The present count works with both maps together, choosing which branch to project after testing access to the third operand. It does not sum two independent charges on shared gates.

[Paul, Theorem 3, pp. 433–440](https://sites.math.rutgers.edu/~zeilberg/EM11/WJpaul.pdf#page=7) uses an addressed pair with an AND or XOR choice. [Blum, Section 3, Theorem 3.1 and Lemmas 3.3–3.7, pp. 339–344](https://sites.math.rutgers.edu/~zeilberg/akherim/blum83.pdf#page=3) gives $`3t-3`$ on $t$ data bits for an addressed literal conjoined with a pair XOR. These are precedents for elimination and paths. The printed tests here are first-failure lists. The proof never needs an addressed XOR of arbitrary predecessor digits.

One bibliographic correction to the parent concerns the older report. [Blum, pp. 337 and 345, references 1 and 6](https://sites.math.rutgers.edu/~zeilberg/akherim/blum83.pdf#page=9) attributes Saarland report A 81/05 to Blum and lists Wegener's observation separately as a private communication. I did not retrieve that report or rely on the disputed step in Schnorr's proof.

[Carmosino, Dang and Jackman, v1, Theorem 12](https://arxiv.org/pdf/2604.23958v1#page=8) treats a multiplexer in the De Morgan basis. The affine disperser premise of [Mishra and Santhanam, TR26-260 rev. 1, Theorem 4.1](https://eccc.weizmann.ac.il/report/2026/260/revision/1/download/#page=21) fails here at small dimension. A projection setting with its selected pin fixed already makes every completion constant on an affine subcube of dimension $`2n-1`$. I checked the indexed theorem text for this last comparison. The direct report URL did not serve the PDF on recheck.

I compared the program index and local semantic results for gate elimination, addressing, paths and splits with the primary papers and a public search. The local graph and DOI vectors had staleness warnings. Offline coverage included S2AG CS v2 of 10 November 2026 with citing years from 2020 and abstracts from 2018, arXiv 316 with changes through 25 December, and Crossref to arXiv from July. Bidirectional searches found 15 citing records for [Paul's conference version](https://doi.org/10.1145/800116.803750) and 13 for [Blum](https://doi.org/10.1016/0304-3975%2883%2990029-4), with no outgoing S2AG references on these seeds. The [journal identifier for Paul](https://doi.org/10.1137/0206030) did not resolve there. The [February](https://arxiv.org/abs/2602.17942) and [April](https://arxiv.org/abs/2604.23958) preprints, queried also by their arXiv DOIs, had 42 and 16 outgoing references with no incoming records. Priority is open.

## Verification and replay

* [Trace.lean](Trace.lean) proves change tracing, the choice between the two control settings (`bothOrders`), and the exclusion of two disjoint prefixes at one earlier operand (`singlePort`). Use the gates and fixed sources of the cut graph as vertices, omitting the three raw pins. Orient signed entries as above. Fixed nonentry tables give the local changed-predecessor condition. Hidden components supply `Marking` by the input-port argument. For `Arm` take the branch strictly before $C$ with $C$ forbidden, or the portion of an outside prefix earlier than $C$ when its leaf can reach the target. The equations allow either entry to affect the other. The printed axioms are at most `propext`, `Classical.choice` and `Quot.sound`.
* [records.py](records.py) uses the pinned encoder with an independent parser and profile checks. Thirteen cases at widths 16,384, 16,387, 32,767, 32,768, 65,535 and 65,536 cover the drop from eight to seven low bits, both projections, repeated taps, multiple digits in one name, both guards at one row and all four lengths. It checks ordering and zero padding, compares the physical low fields with a zero baseline, tests all clock-word pairs and local guard assignments and checks every block offset. The chosen data words sample the full domains.
* The pinned [Projection.lean](https://github.com/amcnamara/research-complexity/blob/ec1c2bdbbb16942a3734bf1dc8e7d7c615b67214/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-simultaneous-cuts/Projection.lean), [routes.py](https://github.com/amcnamara/research-complexity/blob/ec1c2bdbbb16942a3734bf1dc8e7d7c615b67214/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-simultaneous-cuts/routes.py) and [triples.py](https://github.com/amcnamara/research-complexity/blob/ec1c2bdbbb16942a3734bf1dc8e7d7c615b67214/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-simultaneous-cuts/triples.py) replayed successfully. They cover the conditional Boolean and tree lemmas, 10,775 retained graphs and 26,112 scaled prints. The parent uses [an earlier encoder](https://github.com/amcnamara/research-complexity/blob/ec1c2bdbbb16942a3734bf1dc8e7d7c615b67214/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-crossings/pins.py) whose bytes I matched at both revisions. The all-width print, elimination, extraction of the marked graph and its prefix trees, and application to the circuit model remain hand proofs.

With Lean 4.19.0 and the specified mathlib checkout, run from the repository root.

```sh
set -eo pipefail
here=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-check-three-gates
parent=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-simultaneous-cuts
pin=ec1c2bdbbb16942a3734bf1dc8e7d7c615b67214
pkgs=$HOME/Workspace/math/.lake/packages
test "$(git -C "$pkgs/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
export LEAN_PATH="$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
check_lean_file() {
  "$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" -j 2 --trust=0 -DwarningAsError=true "$@"
}
enc="$(dirname "$parent")/bit-shared-crossings/pins.py"
git diff --exit-code a88b85e1895c63454c88bb560c146370e79d0ade "$pin" -- "$enc"
git show "$pin:$enc" | cmp - "$enc"
for file in lists.py triples.py routes.py; do
    git show "$pin:$parent/$file" | cmp - "$parent/$file"
done
git show "$pin:$parent/Projection.lean" | check_lean_file --stdin
python3 -B -Werror "$parent/routes.py"
python3 -B -Werror "$parent/triples.py"
check_lean_file "$here/Trace.lean"
python3 -B -Werror "$here/records.py"
node graph/github_math.cjs "$here/review.md"
node --test graph/test_markdown_math.cjs
```
