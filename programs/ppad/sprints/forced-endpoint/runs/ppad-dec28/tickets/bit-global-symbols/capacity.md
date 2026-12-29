# How many fixed witnesses can one leaf handle?

For the [cycle game](adaptive.md#the-finite-game-at-any-length) put $`k=\max(0,r-p)`$ and $`L=v+\ell`$. The following exact costs hold for **any ambient length** and **all adaptive budgets** in the specified ranges. Functions may read the entire label. There is no other access to the printed input.

| Alphabet | Remaining length $k$ | Minimum $L$ |
|---|---|---|
| $n\ge3$ | $0\le k\lt n$ | $k+1$ |
| Three | $3,4,5,6$ | $5,8,12,18$ respectively |
| Four | $4,5$ | $7,10$ respectively |

All entries equal $`C_n(k)`$. The same argument gives $`L\ge n+3`$ at $k=n\ge4$. In particular at $n=4$, six candidates cannot suffice even with arbitrarily many additional blocks and one additional global question for each. The bound here also shows that for $n=3,k=7$ the cost is at least $`\min(C_3(7),28)`$. The indicated lower bounds use no external skirting estimates.

## A necessary covering by lists

For each word $d$ of $r$ digits, answer **every** question using its canonical endpoint. This is legal for every hidden index in $`B_d`$, and is a single deterministic rule on those indices. Any list $P$ on the resulting path, including the tested candidates from the negative continuation, must satisfy

```math
d\in X(P),\qquad X(P)=\left\{d:B_d\subseteq\bigcup_{c\in P}B_c\right\}.
```

Indeed every index in that box either accepts a tested candidate or has to be hit at the leaf. Thus at most $`n^p`$ such sets $X(P)$ must cover $`D^r`$. For $p\le r$ at least one list of length at most $L$ has

```math
|X(P)|\ \ge\ n^{r-p}=n^k.
```

This necessary condition applies because the guarantee quantifies over all legal choices. Using the same witness on every call would change the problem if it were assumed for **sufficiency**. A colouring at an earlier node can have different witnesses on different calls, so a covering by these sets alone need not implement the tree.

## Counting in any dimension

For any nonempty list, a position constant on the list must be constant with that value throughout $X(P)$. Otherwise choose an index with that entry and avoid the proposed word everywhere else. Deleting this position from the list and $X(P)$ preserves the latter's size. Ignore such positions.

Define $U(0)=0$, $U(1)=1$. For $m\ge2$ use

```math
U(m)=\max_{\lceil m/n\rceil\le h\le m-1}
 \left((n-1)U(m-h)+U\left(m-\left\lceil\frac{m-h}{n-1}\right\rceil\right)\right).
```

Then $`|X(P)|\le U(m)`$ for lists of length at most $m$ in every dimension. The values are nondecreasing since $h=m-1$ gives at least $U(m-1)$. If all positions are constant the claim is immediate. Otherwise split on **any** varying position. Write $h$ and $b$ for its largest and second largest digit multiplicities. For digit $s$ remove the entries with that digit from the list and delete the split position from the remaining entries, obtaining $`P_s`$. The section of $X(P)$ with split value $t$, projected to the other coordinates, is exactly

```math
\bigcap_{s\ne t} X(P_s).
```

Indeed, fix the index at $s$. This discards exactly the removed candidates. To cover the entire proposed box one must pass all these tests and together they suffice. All but one section are bounded in size by $U(m-h)$, and the last by $U(m-b)$. Since $`b\ge\lceil(m-h)/(n-1)\rceil`$, induction on $m$ proves the formula. One can use stronger estimates at earlier sizes when available. Monotonicity of the revised values must be checked.

**Equality test.** Suppose the bound in a varying position attains $`n^k`$ only if at least two digits have the maximum multiplicity and the projected bound for each is $`n^{k-1}`$. If $`|X(P)|=n^k`$, all sections have size $`n^{k-1}`$ and coincide. Each section lies inside the projected sets for every maximum digit except its own. There is a third digit, whose section forces the two projected sets to coincide. This works at every varying coordinate. Closing under single-digit replacements gives the full product of these coordinates with the others fixed. Its size forces exactly $k$ varying coordinates, so the projected list covers all $k$-digit indices. In particular $`|P|\ge C_n(k)`$.

## General short lengths

Each recursive call uses lists shorter by at least one. Thus $`U(m)\le n^{m-1}`$ for $m\ge1$. For $m\le n$ equality follows by taking $h=1$. Consequently $k\ge1$ always requires at least $k+1$ candidates. For $k\lt n$, $k+1$ constant words cover, giving equality, also for $k=0$. More generally the upper bound $`C_n(k)`$ follows from [one failure per queried block](https://github.com/amcnamara/research-complexity/blob/8690a75663fcca6ba4c5e52926dfcb83aae8dd85/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-joint-answers/cycles.md#why-the-thresholds-are-sharp).

For $m=n+1$ the maximum uses $h=2$ and gives $`U(n+1)=(2n-1)n^{n-2}`$. For $m=n+2$, a split with $h\ge3$ gives at most $`(3n-2)n^{n-2}\lt n^n`$. At $h=2$ the second multiplicity must also be two. This yields $`U(n+2)=n^n`$ and the equality test applies.

For $n\ge4$, no $n+2$ words of length $n$ can cover the product. Pad smaller lists to that size. If any column has a triple of equal entries, set the index there to meet those three words and assign the other $n-1$ words to separate columns. Otherwise each column has at least two disjoint pairs of equal entries. If two columns have disjoint pairs between them, use them both and meet the remaining $n-2$ words separately. To avoid this, every repeated pair in the other columns must touch both chosen pairs of the first column. Two disjoint such pairs therefore give a perfect matching on those same four rows. Two columns cannot use the same matching since opposite edges are disjoint. There are only three matchings, contradicting $n\ge4$. This gives $`L\ge n+3`$ at $k=n\ge4$ in all dimensions.

## Three symbols

The recurrence at list lengths $`1,2,4,7,11,17`$ gives $`1,3,15,57,171,537`$, respectively, strictly below $`3^k`$ for $k=1$ through six. At lengths 26 and 27 it gives 1659 and 2187. For 27 the unique maximizing split has $h=b=9$. Thus attaining the threshold at 27 would already give a seven-dimensional cover by 27 words. This proves the stated minimum lower estimate at seven. At 28 the raw upper estimate on the number of witnesses is 2241, strictly above $`3^7`$.

## Four symbols and the first loose count

The raw recurrence at lengths four through nine gives $64,112,256,448,1024,1216$. The last exceeds the target $`4^5=1024`$. The following sharper bound on six centres suffices.

**Four-centre observation.** If four centres have more than 28 witnesses in $X$, every varying position uses all four distinct digits. Otherwise the recurrence with $h\ge2$ gives at most 28. If there are four or more varying positions, every proposed witness different from all four centres fails. Indeed on the varying positions it differs from each centre somewhere, and for any two distinct centres the union of their sets of differing positions contains every varying position. By Hall's condition one can assign a different such position to each centre. There an index can meet that centre while avoiding the proposed witness. Fill the remaining positions by any avoiding digits. Thus there would be at most four witnesses. There must instead be exactly three varying positions, since two allow at most 16. Every pair of the four rows then differs precisely on those three positions.

**Six centres.** With a digit of frequency at least three in a varying column the bound is at most 160. Otherwise take any varying column. At least two digits occur twice. The two projected lists obtained by discarding these respective digits have four entries each. If either has at most 28 witnesses the count is at most $`3\cdot28+64=148`$. If both have more than 28, they share two rows, so the four-centre observation identifies the same three varying positions for both. They agree on the constants too. Together they contain all the projected entries, hence the six centres vary on just four coordinates. They cannot cover those four coordinates by the matching argument. An uncovered index excludes all $`3^4`$ avoiding witnesses, leaving at most $`256-81=175`$.

Substitute 175 at length six. The bounds at seven, eight and nine become 448, 700 and 973. They are increasing, and nine candidates can no longer meet the threshold for five remaining blocks.

## Replay and comparisons

Run `python3 -B check.py --lean` here. [Boxes.lean](Boxes.lean) proves extraction of at most $`n^p`$ lists for a tree with interleaved tests, the length and whole-box guarantee on the selected path, and the necessary projection inclusion. Lean 4.19.0 with `--trust=0` gives `propext` and `Quot.sound` for `necessary` and `slice`. The canonical-label reduction, cardinality arguments and equality tests are hand deductions.

[check.py](check.py) verifies the arithmetic and checks actual covers by scanning every index. For lengths four, five and six on three symbols, it uses the construction of Kuang and Wang, [v1, 13 August 2026, equation (3) and Lemma 2.2](https://arxiv.org/pdf/2608.13252v1#page=3), on three particular small graphs. The neighbourhood masks are in increasing vertex order with bit zero representing the first vertex. The masks came from finite enumeration of simple graphs. Only the direct coverage checks are needed. For $`k=n\in\{3,4\}`$, use the nonzero constant words and the unit vectors as in Adriaensen et al., [v1, Lemma 4](https://arxiv.org/pdf/2602.01080v1#page=3). For four symbols and five positions use their [ten-column matrix, p. 5](https://arxiv.org/pdf/2602.01080v1#page=5). Their [table, p. 4](https://arxiv.org/pdf/2602.01080v1#page=4) concerns ordinary covers. The new lower bounds also allow global adaptive observations and rejected tests. The finite checks give the matching examples without relying on reported optimizer results.

The same script counts $X$ directly for all subsets up to size five in the ternary square and cube and up to size six in the four-symbol square. The largest values in the ternary cube for list lengths one through five are $1,3,9,11,27$. In particular the raw recurrence at four is already loose in that dimension. Raw counts at or above the target do not exhibit an improvement.
