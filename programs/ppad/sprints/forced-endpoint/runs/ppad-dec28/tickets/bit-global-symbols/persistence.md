# What the whole-box test decides

Fix $n\ge3$ and a budget of $m\ge1$ tested and listed candidates combined. Use $`X(P)=\{w:B_w\subseteq N(P)\}`$ and $`N(P)=\bigcup_{v\in P}B_v`$ from [the adaptive game](adaptive.md). Let $`M_n(m)`$ be the largest $`|X(P)|`$ over all dimensions and lists of at most $m$ rows. Pad lists by repetition if necessary. The results below leave open whether the strict inequality in the second row ever occurs **for a budget below the ordinary optimum**.

| Capacity test for $`m\lt C_n(k)`$ | Consequence over all ambient lengths $r=k+p$ |
|---|---|
| $`M_n(m)\le n^k`$ | No improvement with witnesses allowed to change, for $n\ge4$. Strict inequality in the test suffices for every alphabet. |
| $`M_n(m)\gt n^k`$ | A saving is possible at some length with one persistent, adversely chosen hidden endpoint. |
| $`M_n(m)=n^k`$ | The persistent version at a given length needs an exact partition by the sets of handled words. |

For $n=3$ the [ternary proof](ternary.md) with its stated numerical inputs already excludes even the equality case for a short list. Thus the strict test is a necessary condition for any saving in the assigned game, and sufficient for a saving somewhere in the persistent variant. These directions have different witness requirements.

## A finite dimension bound

To compute $`M_n(m)`$ it suffices in principle to consider at most $`(m-1)^2`$ positions.

Connect rows of $P$ at Hamming distance at most $m-1$, and take a spanning forest with $b$ components. Keep all positions of disagreement on the forest edges, at most $`(m-b)(m-1)`$. Outside these positions all rows within each component agree. There are at most $b$ different outside strings. Keep up to $b-1$ further positions distinguishing those strings, each step splitting a remaining class of strings that are still indistinguishable. The total is at most $`(m-1)^2`$ for $m\ge2$ and zero for $m=1$.

For every $`w\in X(P)`$ choose a minimal sublist $R$ handling $w$. By the [Hall deficiency argument](surplus.md#too-many-positions-for-the-rows), $R$ varies on at most $`|R|-1`$ positions. This part of that argument used no dimension assumption. Hence $R$ is in one component. The word $w$ must agree with all constant positions of $R$, so its outside string is one of the component strings. Projection to the kept positions is injective on $X(P)$. Moreover every projected word still has its box covered by the projected list. Extend any avoiding index by digits avoiding the omitted entries and use the original coverage. This proves the dimension bound. Constant padding allows exact rather than bounded dimension.

## A persistent name can use a strict surplus

By [the persistent code criterion](names.md#a-fixed-but-hidden-witness), a cover by at most $`n^p`$ sets $X(P)$ is sufficient for the hidden persistent version. If $`M_n(m)=n^k`$, the total size of those sets is at most $`n^{k+p}`$ and the cover has to be an exact partition into sets of size $`n^k`$.

Suppose instead $`s=|X(P)|\gt n^k`$ in dimension $d$. Put $N=n^d$ and concatenate $b$ blocks of $d$ positions. Use the first block where the word is in $X(P)$. For each fixed assignment of the other blocks with no earlier eligible block, extend every row of $P$ by those fixed words. The resulting list handles all $s$ choices in the selected block. Give words with no eligible block individual lists. The number of lists used is

```math
\sum_{i=0}^{b-1}(N-s)^i N^{b-1-i}+(N-s)^b
=\frac{N^b-(N-s)^b}{s}+(N-s)^b.
```

Dividing by $N^b$ gives a limit $`1/s\lt1/n^k`$. Thus for all sufficiently large $b$ at most $`n^{bd-k}`$ lists suffice. Digit questions applied to the fixed hidden name can send this list code in $`p=bd-k`$ calls. As a check on the counting alone, [names.py](names.py) takes $`P=\{000,001,110,220\}`$ with $n=3$, $s=11$, $k=2$ and $b=8$. It obtains $`29579928131\lt3^{22}`$ codes. Here $`m=4\gt C_3(2)`$, so this example illustrates packing and gives no saving.

## Why equality cannot save a candidate when witnesses can change

Let $n\ge4$ and $`M_n(m)\le n^k`$. Suppose a tree at $r=k+p$ works with $`m\lt C_n(k)`$. Remove repeated questions and use the [canonical finite game](adaptive.md#the-finite-game-at-any-length). Its loss set is empty even when witnesses change freely at the distinct original questions on each path. For $p=0$ we have an ordinary cover, impossible. For $p\ge1$ pad to depth $p$ using constant questions if needed.

Run each witness word unchanged throughout the tree. The leaf lists' sets $X(P)$ cover the word space and by counting form a partition into $`n^p`$ equal parts of size $`n^k`$. In particular the fixed-word path to a word's unique part is determined. Let $`A_a`$ be the words assigned root reply $a$. Each class has size $`n^{r-1}`$, being a union of $`n^{p-1}`$ parts. Crucially,

```math
X(A_a)=A_a.
```

Indeed for $`w\in X(A_a)`$ and **each** $`z\in B_w`$, some witness in $A_a$ permits the first reply $a$ at that same $z$. Use $w$ on all later calls. The leaf is independent of $z$ and covers all of $B_w$. Uniqueness of the part for $w$ forces its fixed-word path to use $a$. The reverse inclusion is immediate. This inference would fail if the first witness had to persist. Contraction of actual repetitions before using the argument preserves the repeated-question convention.

**Closed partitions.** A partition of a product into $n$ nonempty classes satisfying $`X(A_a)=A_a`$ must be a relabelled single coordinate for $n\ge4$. A line with two points of a class lies entirely in that class. Thus every line is constant or a permutation. On any two-dimensional face, three cells of a common colour on distinct rows and distinct columns force the entire face that colour. For any index avoiding a proposed point of the face, at most two of the three cells are ruled out by the two free digits, and their fixed digits agree with the point. This proves the forcing by closure.

If a row is a permutation, every parallel row must be a permutation. Otherwise a constant row has colour $a$ and its meeting column with colour $a$ on the permutation row is constant $a$. All other columns must be permutations. Every other row is then a permutation, having $a$ on the constant column and a different value elsewhere. Any colour other than $a$ occurs in $n-1$ distinct rows and columns, impossible since $`n-1\ge3`$. If all rows are permutations and any column is also a permutation, the same argument with the axes exchanged makes every column a permutation. Each colour then forces the face, again impossible. Thus a face with one permutation row has constant columns and all its rows are the identical permutation.

There is a permutation line because the product is connected by changes of single entries and the colouring is nonconstant. Apply the face property to move that line one position at a time in the other axes. The same permutation occurs on every parallel line. This proves the assertion. The restriction $n\ge4$ matters here. On three symbols the multiplication table modulo three has closed classes of sizes $5,2,2$. It is not a coordinate projection.

The root therefore reads one witness coordinate up to relabelling. Fix its value and pass to that child. Restrict subsequent witness words to this value and project every candidate off that position. Any failure in the smaller canonical game lifts using any index digit different from the fixed value, keeping the same index throughout. Thus the smaller game would succeed with depth $p-1$ and the same $k,m$. This contradicts induction. No assumption on the description complexity of the questions was used.

## When one later witness can be made consistent

There is also an exact criterion for a particular way of trying to realize the persistent code in the changing game. Given a nonempty earlier reply class $A$, suppose a later witness $w$ is available. A repair depending only on $A,w$ must return a word $`R(w)\in A`$ valid on **every** index compatible with that earlier reply and the new witness. This amounts to the inclusion below.

```math
B_w\cap N(A)\subseteq B_{R(w)}\quad\text{for every }w.
```

For $n\ge3$ such a repair exists exactly when $A$ is the whole product obtained by fixing its constant positions. To see necessity, if $`R(w)_i\ne w_i`$, every word $`v\in A`$ must have $`v_i=R(w)_i`$. Otherwise choose an index with that repaired digit at $i$ and digits avoiding both $w$ and $v$ everywhere else. It refutes the inclusion on a single common index. Thus a word already respecting all constant positions cannot change and must belong to $A$. Conversely, overwrite just the constant positions. Compatibility with the earlier reply guarantees that the index avoids the overwritten values.

In particular if every nonempty reply class of a nonconstant $n$-symbol question permits this repair, it partitions into at most $n$ proper products fixing positions. Each has size at most $`n^{r-1}`$, so all must be full slices fixing one digit. Disjointness forces parallel slices. More complicated decoding using a transcript need not repair witnesses this way. The criterion concerns the stated simulation only.

[Repair.lean](Repair.lean) checks the changed-entry restriction and both directions of the criterion. It assumes a third digit avoiding each pair and an inhabitant of $A$. Lean 4.19.0 reports `propext`, `Classical.choice` and `Quot.sound` for `changed` and `criterion`. The dimension bound, block construction and partition argument are by hand. From the root run

```sh
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true ../programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-global-symbols/Repair.lean)
```
