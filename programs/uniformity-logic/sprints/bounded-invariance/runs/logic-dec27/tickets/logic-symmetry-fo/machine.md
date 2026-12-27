# An exact accepting spectrum

Let $M$ have $`d\ge1`$ two-sided tapes, alphabet $`\Gamma`$ with a blank, a start state and designated accepting states. Initially all symbols are blank and all heads are at position zero. Each nondeterministic step takes a state and the tuple of symbols under the heads and gives a new state, a tuple of writes and one displacement in $`\{-1,0,1\}`$ per tape. All heads read before the writes. Count one such joint transition as one step. An accepting history ends in an accepting state, possibly at time zero. Use no outgoing steps at halting states.

For this model [machine.py](machine.py) defines one sentence $`\theta_M`$ independent of $t$. Its finite models of size $s$ exist exactly when

```math
s=F_M(t)=K_M(t+1)(2t+1)
\quad\text{for some accepting history of exactly }t\text{ steps}.
```

Every such model has one spanning directed path as its entire digraph. Moreover on a **fixed** directed path of this size, satisfying orders correspond bijectively to accepting histories with transition choices indexed by the table. Here the two-sided, blank convention and the exact fields below matter for the bijection.

## Fields and their cost

Apply the [grid lemma](grid.md). Time increases downwards via $V$, tape position increases to the right via $H$. Each cell has the four border bits, one origin flag $O$, two moving markers $`D_-,D_+`$, a symbol field and a head bit per tape, and one tag field. Tags index the transition table followed by one stop tag for each accepting state. A stop tag has that state as its source. With $g$ tags and $`\ell(j)=\min\{r\ge 1:2^r\ge j\}`$ the exact constants are

```math
b=7+d(\ell(\lvert\Gamma\rvert)+1)+\ell(g),
\qquad K_M=3b+3.
```

Values start at zero, low bit first. Test a value by intersecting its bit conditions on the anchor diagonal $A$. Require each field to be in the union of its valid values. Distinct values are disjoint by construction. An empty list of tags makes the sentence unsatisfiable. These finite unions and the transition clauses can be arbitrarily large as $M$ varies. There is no table, width parameter, state predicate or number supplied at evaluation time.

The following rules use the diagonal operations and product convention of the grid lemma. For a map $P$ and a test $D$ write $`[P:D]=d(PD)`$ for the test that a $P$-successor satisfying $D$ exists. Here $`d(\cdot)`$ denotes the domain diagonal.

## Width without an input bound

Require a unique top origin and $`OV=VO`$. On the top row both markers coincide with the origin. Impose

```math
\begin{aligned}
[V:D_-]&=(A\setminus B)\cap [H:D_-], &
[V:D_+]&=(A\setminus B)\cap [H^{-1}:D_+],\\[0pt]
L\cap D_-&=L\cap B, &
R\cap D_+&=R\cap B.
\end{aligned}
```

Thus before the bottom neither marker has reached its own border. From one marked cell each, the equalities force exactly one leftward and one rightward move into the next row. Write the top origin column as $p$ and the last column as $q$, counting from zero. On row $i$ the positions are $`p-i`$ and $`p+i`$. Both reach their respective borders at the bottom row $t$. Hence $`p=t`$ and $`q=2t`$. This also forces one column when the top is the bottom. The last numerical step is `RowLinks.width` in [Wrap.lean](Wrap.lean).

## Joint transition and tape constraints

For each tag diagonal $C$ require $`CH=HC`$. Every row is a single chain so it has one common tag. Let $`Q_s`$ be the union of tags with source state $s$. Require $`T\subseteq Q_{\mathrm{initial}}`$, and $B$ equal to the union of stop tags. At the top every symbol must be blank and every head must coincide with the origin.

For each ordinary tag $C$ with target state $s$ impose $`CV\subseteq VQ_s`$. For each tape let $J$ mark its head, let $`X_a`$ denote the symbol test for $a$, and let $`u,v`$ be the prescribed read and write. Choose $P$ to be $`H^{-1},A,H`$ for a left move, stay, or right move respectively. Require

```math
\begin{aligned}
C\cap J &\subseteq X_u\cap [V:X_v]\cap d(P),\\[0pt]
(C\setminus J)\cap X_a &\subseteq [V:X_a]\qquad (a\in\Gamma),\\[0pt]
C\cap [V:J] &= C\cap[P^{-1}:J].
\end{aligned}
```

The last equality looks back from each prospective destination in the current row. The transition tag is the same even at that destination. The bound check prevents the old head from leaving the row. Consequently exactly one head on a tape implies exactly one on that tape in the next row. A second head cannot appear spontaneously. There is no need to hold two source cells and two target cells simultaneously.

## Both directions

In any satisfying structure, first reconstruct the rectangle and the spanning path without assuming that the input is connected. The markers give $`t+1`$ rows of width $`2t+1`$. Interpret column $j$ as position $`j-t`$ and all positions outside the represented interval as blank. The initial row gives the actual initial configuration. Inductively the common tag checks all reads in one transition, the constraints fix all writes and copies and the head locations, and the next source state is forced. The bottom stop must be for the state actually reached. These rows give one accepting history on the infinite tapes. The exact cardinality follows by counting blocks.

Conversely place an accepting history in precisely that rectangle, with the two markers at distance $i$ from the origin on row $i$. After $i$ steps no head is farther than $i$ from zero. Every transition has its destination inside the represented interval, including a last move to the border. Fill all fields, including the final stop, and use the block walks and column order of the grid lemma. This realizes all rules. On a prescribed path, transport the constructed order by the unique directed path isomorphism. The sentence can be made false on that very path by exchanging the first two ranks.

For the bijection, an indexed history fixes all fields. The block order must be by column then row and the within-block ranks of every visited offset are specified. The path order fixes the successive vertices to which these ranks belong. Thus there is at most one satisfying order for each history. Decoding recovers its transition indices even if two table entries have identical effects.

Since $`K_M\gt0`$, $`F_M(t)\le F_M(n)`$ iff $`t\le n`$ by `RowLinks.cutoff`. The construction uses the actual transition count, with no simulation slowdown hidden in this inequality. A one-sided **variant** can split tags by the bits indicating which heads are at the persistent origin, checking each bit against that tape's head and $O$. At zero forbid a left move or replace it by a stay according to the chosen convention. Induction then keeps every head nonnegative, still counting one step per transition. The executable example implements the two-sided version.

## Reproduction

`History(m).text()` emits a formula with all abbreviations expanded. The Python implementation assumes well-formed finite descriptions and is intended for small instances. Memory, output size and Python recursion limits can restrict literal expansion. The mathematical compiler is ordinary finite tree substitution.

Run `python3 -B replay.py` from this directory. It checks the possible and impossible zero-step cases, two distinct two-tape histories with three symbols and five tags ($`K_M=51`$, $`F_M(2)=765`$), and their changes of order. A splice with matching tape contents and the wrong state fails just the state link. A valid history with a detached middle row fails just the wrap condition. A mixed transition row, widths three and seven in place of five, and twelve single-bit corruptions are rejected. The parser checks all 5,519,418 characters of the sample formula against its term tree. Evaluation on these supplied examples uses shared term computations.
