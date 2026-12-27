# A global obstruction when the first comparison is hidden

**Counting adds no expressive power here.** On the [three-symbol side](counts.md), every two-variable formula with fixed integer counting thresholds has an effective ordinary two-variable equivalent **on each structure and assignment**, using no new predicates. The argument allows extra unary predicates, including marked endpoints. It works with one visible strict order and any fixed finite list of directed partial injections. For the global conclusion below, specialize to the two promised successors, one belonging to the visible order.

## Eliminating one threshold

Use Boolean operations and lower thresholds only. Work from the inside out, so the body $`\beta(x,y)`$ already uses ordinary quantifiers. Eliminate $`\exists^{\ge k} y\,\beta(x,y)`$. A vacuous variable is allowed. With just two names, every quantified subformula in the body has at most one free name. Regard maximal such subformulas as unary tests at their own arguments or as closed bits. The finitely many unary tests, including input unary atoms, define colours by taking all truth patterns. A test needed at the other name is renamed by simultaneously exchanging the two names, including binders.

For fixed $x$, separate the following contributions.

* **Diagonal.** Test $`\exists y\,(x=y\land\beta(x,y))`$ for a contribution of one.
* **Contacts.** For $`y\ne x`$, record the direction in the visible order, the colour of $y$, and all forward and reverse successor bits on the pair. A record with any positive successor bit has at most one realization, since that bit fixes $y$ given $x$. Test each such record by ordinary existence. Distinct **complete** records have disjoint realizations. Thus even a neighbor shared in opposite directions counts once. There are at most four such neighbors for two paths.
* **Remaining points.** Split all off-diagonal points by direction and colour. In each bin count the points, then remove the number of realized contact records for that bin. The remaining points have all cross-successor bits false. In each case truth of $`\beta`$ follows from the record, colour and unary facts at $x$, and the closed bits. For general partial injections, include self-loop tests among unary facts.

For a colour predicate $P$ and anchor $x$, having at least $j$ earlier points of this colour is an ordinary unary test. With the other name rebound at each step use

```math
A_0(x)=\top,\qquad A_{j+1}(x)=\exists y\,(y\lt_2 x\land P(y)\land A_j(y)).
```

Pick the latest of $`j+1`$ earlier hits for the forward implication. In reverse the strict chain gives distinct hits. Reverse the order for later points. Inside $`A_j(y)`$ one can forget the former $x$. No name escapes its scope.

For threshold $k$, count each bin up to $`k+4`$ using these tests. If a bin of size $m$ has $`d\le4`$ contacts, then

```math
\min(k,\min(k+4,m)-d)=\min(k,m-d).
```

With more injections replace four by twice their number. Truncating each selected contribution at $k$ preserves the sum truncated at $k$. All arithmetic therefore occurs in a **finite truth table during translation**. Output a disjunction of the satisfying patterns of the unary and closed tests. Any unrealizable pattern is immaterial. This also handles zero thresholds. If the threshold has no free anchor, close the result by existentially choosing $x$ on the nonempty carrier. This does not change its value. For a vacuous counted name with a free anchor, the same partition counts the whole carrier or nothing. Induction preserves truth of arbitrary enclosing formulas on each assignment. Formula size may grow very rapidly.

## Global versus exact

Use the [marked exchange test](counts.md#two-routes-from-single-evaluations) after elimination. Ordinary two-name logic imposes a singleton for $B$ by existence and $`\forall x\forall y\,((B(x)\land B(y))\to x=y)`$, likewise for $C$. The new marks and neighbor predicates are unary and can be existentially quantified as sets. Require nonemptiness. If using a labelled alphabet, its letters can be all bit patterns of the unary predicates. Replace strict comparison by weak comparison with disequality when necessary.

[Manuel and Zeume, CSL 2013, Corollary 11](https://drops.dagstuhl.de/storage/00lipics/lipics-vol023-csl2013/LIPIcs.CSL.2013.484/LIPIcs.CSL.2013.484.pdf#page=9) decides finite satisfiability of existential monadic second-order logic with a two-name first-order part over $`+1_{l_1},+1_{l_2},\le_{l_2}`$. This matches **one** marked structure with the required two successors. See also the [longer author text](https://devmanuel.github.io/papers/fo2-full.pdf#page=21) and [Zeume and Harwath, LICS 2016, Theorem 9](https://informatik.rub.de/wp-content/uploads/Zeume/ZeumeH2016-fo2invariant.pdf#page=8). This global step relies on an external published decision theorem. Our elimination and the [direct finite-size argument](counts.md#direct-check-of-the-required-polynomial-bound) do not rely on it.

Global disagreement is therefore decidable even with these fixed thresholds. If it occurs, enumerate sizes to the first witness. The finite work depends on the sentence alone, so this also gives a linear-time inclusive inspector per fixed sentence after that initial expense. It does not classify subsequent exact sizes. Conversely a translation into this signature preserving even **eventual** disagreement for every blank machine would decide halting by compiling the machine that accepts on halt. Thus the requested exact or unbounded cofinal inclusive translation into the hidden-comparison signature is impossible under the published theorem. This is a genuine obstruction to that compiler, with no separation of deterministic time classes.

A second visible comparison invalidates the bin argument. Two points of the same colour on the same side of $x$ in order two can be on opposite sides in order one, even away from both paths' contacts. For example, take second order $`1,2,3,4,5`$, first order $`1,4,5,3,2`$ and anchor 5. Points 1 and 2 are both earlier in order two, both remote, and separated in order one by the anchor. An unrestricted additional binary predicate could also have unboundedly many contacts of a single kind.

## Scope and checks

The truncated rank idea is related to [Bednarczyk and Witkowski, TIME 2020, section 5 and Theorem 10](https://iccl.inf.tu-dresden.de/w/images/c/c2/BBE-TIME-20.pdf#page=6), which treats **data equality** and uses fresh unary labels for equisatisfiability. A foreign directed successor has singleton directions, so we can subtract complete contact records and work pointwise without added names or labels. This observation does not express general data equality by a successor.

From the repository root run

```sh
p=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-orders
python3 -B "$p/adverse.py"
(cd lean && ~/.elan/bin/lean --trust=0 -j1 -DwarningAsError=true "../$p/Threshold.lean")
```

[Threshold.lean](Threshold.lean) checks the chain criterion on ranks, capped subtraction and capped addition in Lean 4.19.0 with `propext` and `Quot.sound`. [adverse.py](adverse.py) checks 3,174,400 bin and threshold combinations over every binary colouring and foreign permutation through size six, fixing the visible order. The formula induction and application of the global theorem remain hand arguments.
