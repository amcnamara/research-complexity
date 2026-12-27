# Voting with the support of a prefix

Fix integers $`k\ge1`$ and $`r\ge2`$. Set $`L=\lceil\log_r(n+1)\rceil`$ on a single labelled simple graph of positive size $n$. We need at least $`L^k`$ true and $`L^k`$ false choices of the first singleton $F$. The power is **outside** the ceiling.

**Idea.** Leave the computation graph in place. A spare word copy already records a set of selectors by its bits. Interpret that set as the distinct variable letters of an ordered tuple. The copy role specifies the order, repetitions and constant letters. A word can vote only if it certifies all selectors it uses. Nothing in the graph is duplicated to count these votes.

For example, take $`k=2`$ with $d$ constants and $m$ certified selectors. The empty set gets $`d^2`$ ordered pairs of constants. For $`\{i\}`$ there are $`2d+1`$ choices, namely $`(i,c)`$ and $`(c,i)`$ for each constant $c$ and the diagonal pair $`(i,i)`$. For $`\{i,j\}`$ with $`i\ne j`$ there are two orders. Thus the intended count is

```math
 d^2+(2d+1)m+2\binom{m}{2}=(d+m)^2.
```

## Graph facts used before any count of votes

Use [the radix layout](../logic-path-radix/levels.md) and [grid checks](../logic-path-radix/grid.md) at `cfad8bd783934af14f5aa207414ef4dde196b6a7`. We change the search for $d$ and the final voting test. The old bonus sites and selectors no longer vote by virtue of their old roles. Here are the properties needed, including why the earlier count applies **before** a threshold is reached.

* One successful structural parse forces the same roles, tags, arms and filler positions from every start. The two unattached guide arms identify a farthest tip and then the common center. All data are at distance two from the center, and the interiors of the arms admit no data attachments. If no parse succeeds, no start votes. Require the selector role $I$ to be nonempty.
* Say that selector $i$ is good if it passes **all** the old local and grid tests with $i$ as the first singleton. This refers to the tests inside the old sentence and is independent of the new vote. Let $G$ be the set of good selectors, $`m=|G|`$ and $`e=|I|-m`$. A good selector has a nonempty set of adjacent columns in role $R$, strictly comparable by inclusion with every other selector's set. Thus $G$ is linearly ordered. Each good selector has a private level marker in $M$ and a private vertex in each of the $`\ell-1`$ high-bit roles $`Q_p`$, where $`\ell=\lceil\log_2 r\rceil`$. A word reads its low bit by adjacency to the selector itself.
* There are $`h=\ell+2`$ structural roles per level, counting the selector, column, marker and high bits. Strict nesting and privacy require at least $`hm+e`$ vertices in these roles. Set $`C=(r-1)r^{d-1}`$. Among $C$ word roles, $`A,B`$ generate the prefixes, $`S,H,V`$ carry grid copies, $h$ sparse copies omit the zero word and $`C-h-5`$ full copies $`W_0,W_1,\ldots`$ have no grid duty.
* At the $j$-th good selector there are at least $`r^j`$ distinct prefixes per full role, including $`A,B`$. At the first good level all digits occur on $B$ and copy to $A$. Every earlier $A$ must reach a $B$ at the current level of each possible new digit. The checks at the earlier good selectors preserve all their digits on these edges, and the edge from $B$ back to $A$ preserves the enlarged prefix. This works across failed levels. The copy edges preserve the same digits. Each sparse role needs at least $`r^j-1`$ copies, since every nonzero prefix has a channel with bit one. The marker tests separate these counted levels.

With exactly $`r^d-1`$ fixed vertices this gives

```math
 n\ \ge\ r^d-1+hm+e+\sum_{j=1}^m(Cr^j-h)
    =r^{d+m}-1+e. \qquad (1)
```

No assertion about the answers of the **new** sentence has entered (1).

## Allocating all voters

Write $`c_s(k,d)`$ for the number of words of length $k$ on $d$ optional letters and $s$ specified letters, with every specified letter required. It is zero for $`s\gt k`$. For length zero the count is one just when $`s=0`$. The first letter is optional or makes one of the required letters optional for the remaining positions. Hence

```math
 c_0(k,d)=d^k,\qquad
 c_s(k+1,d)=d\,c_s(k,d)+s\,c_{s-1}(k,d+1)\quad(s\ge1).
```

For a subset $`J\subseteq G`$ of size $s$, use its increasing selector order to name the $s$ specified letters. The constants are distinct from all selectors. A word over the combined alphabet has a unique such support and pattern. Conversely these data give an ordered tuple, including all repeated entries. Thus

```math
 \sum_{s=0}^m \binom ms c_s(k,d)=(d+m)^k . \qquad (2)
```

Choose $`d\ge3`$ by increasing search, given the bound $`q\ge2`$ on tags per role from the tile list. Use the old guide lengths $`3,\ldots,g+4`$ with

```math
 g=1+\lceil\log_2(q(C+h)+r^d)\rceil,\qquad
 f=r^d-1-\left(1+\sum_{i=3}^{g+4}i\right).
```

Here $f$ counts the distinct filler codes after the center and arms. Put $`B_*=(d+k)^k`$. Require

```math
 f\ge d^k,\qquad C-h-5\ge B_*,\qquad r^d\ge2B_*+1 . \qquad (3)
```

For fixed $`k,r,q`$ the arm cost is quadratic in $d$ up to constants. Exponential growth dominates it and all three polynomial requirements. For every $s$, $`c_s(k,d)\le B_*`$ by counting unrestricted strings when $`s\le k`$ and using zero otherwise.

Give the first $`d^k`$ filler positions one vote each. For every nonempty possible support size $`s\le k`$ use the **first** $`c_s(k,d)`$ spare roles $`W_i`$. A role index can be reused at different supports since the vertices read their own supports. In each case its index is a pattern number, for example in lexicographic order. Only the number of patterns needs to appear in the compiler. No extra role tags or graph vertices are necessary.

## How one start certifies its support

All definitions below expand to ordinary formulas using only $`x,y`$, equality, adjacency and $F$. For unary $U$ write $`N_U`$ for vertices with a neighbor in $U$ and $`\mathrm{Every}(U)`$ for vertices adjacent to all of $U$. Corrections for a missing edge are ordinary negations. For example $`\mathrm{Every}(U)(x)`$ is $`\forall y\,(\neg U(y)\lor E(x,y))`$, where $`U(y)`$ may rebind $x$ locally. Singleton, emptiness and containment are closed tests on unary sets.

At a potential word voter form the unary support $`J=I\cap N_F`$. For a branch $`1\le s\le k`$, require all the following.

1. Start with $`P=J`$. Repeat $s$ times, as a fixed formula expansion. Form
   $`D=P\setminus N_{R\setminus\mathrm{Every}(P)}`$.
   Require $D$ a singleton. Require the old local and grid tests with this $D$ in place of the first singleton. Then replace $P$ by $`P\setminus D`$. Require the final remainder empty.
2. For one $`0\le i\lt c_s(k,d)`$ require the following set $`Z_i(J)`$ to be a singleton containing the actual start. Write $Q$ for the union of all high-bit roles, empty in base two.

```math
 Z_i(J)=W_i\cap\mathrm{Every}(J)\cap
 \neg N_{I\setminus J}\cap\neg N_Q\cap N_{M\cap N_J}. \qquad (4)
```

Complements in (4) are in the vertex domain. The last factor requires a marker touching a member of the support. Both checks use the **same** original parse. Substitution into the old selector test means inserting $`D(x)`$ or $`D(y)`$ at its selector atoms. Inside those unary subformulas the actual predicate $F$ still names the voter. The parsed role formulas can stay as they are, since every successful parse recovers the same partition. This does not call the new voting test recursively.

At a successful start the peeling process removed exactly $s$ distinct selectors and proved every one good. This conclusion needs no prior ordering assumption on malformed data. Conversely, on a subset of good selectors the column sets are strictly nested. The unique row whose columns belong to every remaining row is the least one. Thus the peeling tests succeed on exactly the desired nonempty good supports of that size.

Equation (4) tests equality of selector neighborhoods with $J$, absence of high bits and the marker condition. Its value depends only on the common layout, $i$ and $J$. Two starts with the same index and support would therefore have to be the same singleton. Even a second candidate that fails some other test cannot supply a second vote. The only other eligible vertices are the distinct designated fillers. So the total number $b$ of votes satisfies

```math
 b\le (d+m)^k . \qquad (5)
```

## Saturation and the reverse construction

If the graph qualifies, $`L^k\le b`$. As $`k\ge1`$, (5) gives $`L\le d+m`$. Now

```math
 r^{d+m}+e\le n+1\le r^L\le r^{d+m}.
```

We obtain $`L=d+m`$, $`e=0`$, $`n=r^{d+m}-1`$ and $`b=(d+m)^k`$. Every key in (2) must be used. The argument also excludes $`m=0`$, since $I$ was required nonempty. A missing level cannot create room for a failed one. There is no slack at any intervening integer size. In particular the binary interval with $`L=t`$ runs from $`2^{t-1}`$ through $`2^t-1`$, but qualification in this construction can use only its last size.

All lower bounds in (1) are now tight. Every selector passes, every required prefix has a unique representative in its role at its level, and the grid argument applies. The alternating axes start with position and end with time, giving $`m=2a`$ with $`a\ge1`$. The top level supplies a square of side $`r^a`$. Increment checks and the tile overlaps give a single blank computation accepting by time $`r^a-1`$.

Conversely use the radix construction from such an accepting branch, with zero trailing digits at every shorter prefix. At any nonempty $`J\subseteq G`$ of size at most $k$, take the word with digit one exactly on $J$ and zero elsewhere. Its first possible level is the largest member of $J$. Every later level also has that word, but its marker belongs to a later selector outside $J$. The last factor of (4) selects exactly the copy at the largest member. A shorter level cannot have that support. High bits are forbidden on the candidate even in bases above two, so digits other than zero and one cannot give a second copy. Each eligible role thus supplies exactly one vote for $J$. All fixed votes are present, yielding equality in (5).

Finally (2) bounds the number of votes by $`2^m B_*`$, one allowance per subset. By (3),

```math
 2b+1\le2^m(2B_*+1)\le r^{d+m}=n+1.
```

Thus $`n-b\ge b=L^k`$ on the witness, proving both signs. No check imposes a relation on physical labels. Every bijective labelling works.

## Checks and attribution

The support count combines the [rational-power distinction between required vertices and allowed voters](../logic-symmetry-thin/words.md) at `cc6f9a8e4bf492ee32b51337698e48f5811e8fde` with the previously cited radix prefix count. Here the required population grows exponentially and the votes use existing word copies. The subset and pattern split is what permits both counts on the same graph.

[Supports.lean](Supports.lean) constructs the list of keys from Boolean support vectors and pattern numbers. It proves membership, distinctness, (2) by splitting a letter into unused or required, an upper bound on every support allocation, saturation including exhaustion of keys given the vote injection and (1), and the false-side bound. The finite list deletion argument follows the method in [Words.lean](../logic-symmetry-thin/Words.lean). Lean 4.19.0 reports `propext` and `Quot.sound` for `addresses` and `bothSigns`, with `Classical.choice` also reported for `distinct`, `memKeys` and `saturation`. The parse, singleton substitution, injection from actual vertices and grid semantics are hand proofs.

[counts.py](counts.py) independently grouped 791,112 ordered tuples, covering 576 choices of the constants, power and surviving selector subset. It checked 37,440 populations for powers one through sixteen and bases two through ten using inclusion-exclusion for the pattern counts. For the binary square and twelve tiles it gets $`d=8`$, $`C=128`$, $`g=12`$ and $`f=121`$. The fixed slots total 255. With two levels the six structural vertices and $`128(2+4)-6`$ word vertices give $`n=1023`$. The votes are $`64+2\cdot17+2=100`$.

Replay from the repository root.

```sh
p=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-path-polylog
python3 -B "$p/counts.py"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 "../$p/Supports.lean")
```
