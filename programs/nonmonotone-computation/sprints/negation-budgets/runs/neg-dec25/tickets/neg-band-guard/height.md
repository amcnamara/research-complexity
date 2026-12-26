# Replacing the guard at bounded disagreement height

Here is a positive circuit transformation which allows **arbitrary** positive DAGs on both sides and inside the guard. It uses the direction of the errors made by a simpler guard. The cost depends on how many errors can occur on a single chain. The number of exceptional inputs or even their proportion in a layer can be large.

## Statement

Use [one shared NOT](core.md) with signal $G$ on $n$ inputs and size $s$, with total increasing output $F$. Use the band $`a\le |x|\le b`$. Let $H$ be another positive guard of size $h$. Define

```math
t_-=\mathrm{height}\{x: a\le |x|\le b,\ G(x)=0,\ H(x)=1\},\qquad
t_+=\mathrm{height}\{x: a\le |x|\le b,\ G(x)=1,\ H(x)=0\}. \qquad (8)
```

Height counts **words**, including both ends of a strictly increasing chain, with zero for the empty set. The two kinds of disagreement cannot occur on the same chain. Put $`t=\max(t_-,t_+)`$. For either kind the whole interval between two comparable disagreements is of the same kind. Consequently height is also the maximum endpoint weight difference plus one within one such interval, if nonempty.

**Transfer.** One can replace the negated $G$ by a single negated $H$, with new positive branches, at total size

```math
O\left(h+(s+n^2+1)\sum_{j=0}^{\min(t,n)}{n\choose j}\right). \qquad (9)
```

The new target is exactly $F$ on the band, zero below and one above. In particular it is increasing on the entire cube, including on words never tested by a subsequent band construction. If a class of guards admits polynomial elimination on the band, so do **all** polynomial guards at bounded height from that class, with a supplied or nonuniformly chosen representative. At $`s,h\le n^A`$ and fixed $t$, the input to the second simulation has size $`O(n^{\max(2,A)+t})`$. Its polynomial exponent is independent of the band width. There is no search or recognition assumption on the representative.

For example $H$ may have a polynomial list of minimal ones **or** maximal zeros by [the mask identities](https://github.com/amcnamara/research-complexity/blob/b324db8a895f2e73ae287de5ba46b7959a931809/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-eliminate/masks.md). It may instead admit [the mixed test (1)](core.md) with polynomial total map size or [the threshold-tree test](interval.md#polynomial-cost-for-a-tree-of-threshold-gates). For disjoint outer strips it suffices that the guards agree throughout the nonempty interior $`[a+t,b-t]`$. They may also disagree on interior words if each disagreement region has bounded height.

## Two directed approximations

Take the monotone dual $`G^*(z)=\neg G(\neg z)`$, with complements taken coordinatewise. Swap AND with OR and constants to obtain this circuit positively. The [deletion construction of SHARE](https://github.com/amcnamara/research-complexity/blob/b324db8a895f2e73ae287de5ba46b7959a931809/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-eliminate/restriction.md#a-recursion-on-positive-circuits) and its dual use the following two updates on the actual word $w$ of a copy.

```math
\begin{aligned}
D_0(w)&=B(w),&
D_{j+1}(w)&=B(w)\land G^*((D_j(w\setminus\{i\}))_i),\\[0pt]
E_0(w)&=A(w),&
E_{j+1}(w)&=A(w)\lor G^*((E_j(w\cup\{i\}))_i).
\end{aligned} \qquad (10)
```

For the gate count use copies indexed by the set of previously chosen coordinates. At a deletion state with set $S$, $`w=x\setminus S`$. In its update replace entries for $`i\in S`$ by one. At an insertion state $`w=x\cup S`$ replace those entries by zero. For all other $i$ use the state $`S\cup\{i\}`$. Stop at the budget. A state with no coordinate left can carry out a final update using constants if budget remains. These conventions maintain the inequalities proved next, without having to implement branches which choose a known absent bit to delete or an already inserted bit to insert. Use budget $`t_+`$ for deletion and $`t_-`$ for insertion. Denote the two root results by $D,E$.

* On a true low word, $D$ passes. Induct on remaining depth. Every absent position has a passing entry, by the convention or by induction on the same word. The vector dominates the complement of the word, on which $`G^*`$ answers one. Dually on a false high word, $E$ rejects since every present position has a rejecting entry and $`G^*`$ answers zero on the complement.
* On a false high word where $`H=0`$, $D$ rejects in at most $`t_+`$ rounds **provided the word is inside the band and all needed smaller words below it are handled**. At a high word force one deletion of a present position. Its child is still false and still has $`H=0`$. A low child is killed by $B$. When all present positions give zero the dual guard kills the state. At most $`t_+`$ successive high words can occur inside the band.
* On a true low word where $`H=1`$, the dual argument makes $E$ pass within $`t_-`$ rounds once larger words above the band are handled. Each genuine insertion preserves truth and $`H=1`$. A high child passes $A$. When all absent positions give one the dual guard accepts the state.

For precision, handle the two ends **inside each copy**. At deletion states AND the result with $`[|w|\ge a]`$, at insertion states OR with $`[|w|\gt b]`$. In the first bullet every induction at an absent or present bit uses exactly the original word, so these changes do not spoil either conclusion inside the band. In the other two bullets crossing the outside endpoint now terminates with the desired value. At depth zero a continuing disagreement in the band would give a chain of one more word than (8). If no coordinate is left, a high deletion state on the empty word is killed by $`G^*`$ on all ones, or a low insertion state on the full word is accepted by $`G^*`$ on all zeros. In this last all-coordinate case perform the update with the indicated constants if budget remains. This handles even constant guards.

The root bounds are

```math
L=A\lor(B\land E)\ \le\ F\ \le\ U=B\land(A\lor D)
\quad\text{on the band}.
```

Moreover $`L=F`$ where $`H=1`$, and $`U=F`$ where $`H=0`$ there. For example a false low word fails $B$ and a false high word fails $A$ and $E$. A true high word passes $A$ and $B$ and a true low word passes $B$ and $D$. The remaining agreements follow from the two directed inductions. Apply the same positive clipping $`C(Z)=[|x|\gt b]\lor([|x|\ge a]\land Z)`$ to both branches. They are now ordered on the full cube. The output $`C(L)\lor(C(U)\land\neg H)`$ has the required meaning.

## What is paid

There are at most two copies per subset in (9). Each uses a frozen branch, at most one dual guard, a constant number of binary gates and one positive threshold on the modified word. A prefix table for this last test costs $O(n^2)$ binary gates by updating each threshold as the OR of the old one and the conjunction of the previous threshold with the next bit. Thresholds outside the possible range are constants. Each modified word is a wiring. Both root branches can share the copies of the identity evaluations, with one more quadratic table for clipping. This proves (9). In the universal evaluation model this costs at most twice the subset sum in sites, since the new calls are just original inputs with fixed insertions or deletions. A subsequent substitution at a modified input must pay for that entire evaluation unless it can reuse existing gates.

## Finding simple representatives on the two forced sets

There is a useful equivalent way to check (8). Form the following two sets inside the band.

* Put a low word in $Z_t$ if at least $t$ distinct absent positions can be switched on together to give another low band word.
* Put a high word in $P_t$ if at least $t$ distinct present positions can be switched off together to give another high band word.

Then disagreement height is at most $t$ exactly when $H$ rejects $Z_t$ and accepts $P_t$. Indeed an error at either test endpoint propagates to a chain of $t+1$ errors. Conversely the bottom of any low disagreement chain of that length is in $Z_t$, and the top of any high such chain is in $P_t$. These tests depend only on $G$ and the band. They do not involve the target or either frozen branch.

For a prescribed class of positive representatives this gives a concrete covering test. A DNF with at most $m$ terms is possible precisely when there are $m$ or fewer sets, none contained in any member of $Z_t$, such that every member of $P_t$ contains at least one. The CNF criterion is dual. More general classes can use the same two sets. Taking $H=G$ is always possible at height zero but cannot by itself advance elimination.
