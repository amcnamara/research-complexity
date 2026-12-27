# A one-vote change in tolerance can remove the encoded decision

BALANCE · candidate extension of the [small-shortfall identity](squares.md). This uses **a different blank machine** in the historical one-isolate compiler. The claims about sums and shifts in that identity apply also to the original machine. The large-tolerance conclusions below use the new machine.

## Claim

Fix any binary language $`L\in\mathrm{NE}`$ with a specified exponential clock. There is one effective sentence $`\theta_L`$ and a fixed odd cell parameter $`c=2h+1`$, $`h\ge5`$. For each fixed integer $`D\ge0`$ let $`Q_D(n)`$ ask for a simple undirected graph on $n$ vertices of maximum degree three with $`|2b-n|\le2D`$. Use the same graph for all singleton choices and the same two-name sentence for all $D$. Restrict the comparison to positive **even** sizes, returning false on zero and odd inputs by convention. Only the size is supplied.

| Allowance in successful vertices | Consequence for this one sentence |
|---|---|
| $`0\le D\le h`$ | $L$ reduces to $`Q_D`$ by polynomial-time binary maps of linear output length. |
| $D=h+1$ | Outside finitely many inputs there is a direct arithmetic test given below. The exceptional set has no effective cutoff from this proof. |
| $`D\ge h+2`$ | All sufficiently large even sizes pass, with an explicit sufficient start. |

Take $L$ complete for $`\mathrm{NE}`$ under polynomial-time reductions of linear output length. The first row then gives binary $`\mathrm{NE}`$-completeness, and unary polynomial time there is equivalent to $`\mathrm E=\mathrm{NE}`$. Both later rows give binary polynomial time for the fixed sentence. The argument proves no inequality of these two exponential classes and supplies no algorithm for exact balance on the original complete instance.

For binary input this is a genuine change of complexity for that choice of $L$. The standard [deterministic time hierarchy argument](https://cs-people.bu.edu/mbun/courses/535_F23/lectures/lec5.pdf#page=1) gives $`\mathrm{P}\subsetneq\mathrm{E}`$. To see the needed case directly, on a word of length $m$ containing a self-delimiting deterministic machine description followed by arbitrary padding, simulate the machine on the whole word for $2^m$ steps and flip a completed decision. Reject invalid encodings and timeouts. Even polynomial overhead in $m+2^m$ fits $`\mathrm{E}`$. Any polynomial decider would be contradicted on a sufficiently long padded description of itself. Since $`\mathrm{E}\subseteq\mathrm{NE}`$, a binary polynomial algorithm in the first row for a complete $L$ is impossible. This conclusion uses the short **binary** input. The corresponding unary question still depends on $`\mathrm E=\mathrm{NE}`$.

The distinction between the reduction sizes and **all** sizes matters. At every $`2cK`$ with $K$ a positive square, tolerance two already suffices. At every $`2cK`$ with $`K\ge1`$, tolerance three suffices and is the least universal allowance on these multiples. Nevertheless other residues still carry $L$.

## Making the gaps between tested times accept

Use the [historical timer](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/inspection.md#prescribed-sizes). Let $j$ run over the positive integers. Its canonical binary numeral is $1y$, including $y$ empty at $j=1$. On unary $j$, conversion and testing $`y\in L`$ have an effective polynomial branch bound. Fix an integer $`p\ge15`$ so $`(j+2)^p`$ strictly dominates that bound including setup for all $j$. Define

```math
T(j)=2j+3+(j+2)^p,\qquad W_j=18T(j)+3,\qquad t_j=W_j-1.
```

Build a one-sided blank multitape nondeterministic machine with accepting sides (one plus transition count) **all** positive integers except $`W_j`$ with $`y\notin L`$. At scheduled sides it must enforce the test exactly. It suffices to use the optional stop convention in the [one-isolate premise](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md#transition-counts-including-zero).

1. Permit an initial stop. On a separate finite branch permit precisely the positive times below $`t_1`$. This may use a very long constant chain. Branch selection is in the first transition.
2. On the remaining branches spend two initial transitions staying still. Then simulate each logical tick in exactly 18 physical transitions. Idle for 17 and perform the joint tape action on the eighteenth. While guessing $j$ prepare **two** timers for $j$ and $j+1$ on separate groups of $p$ tapes. Both write a left delimiter and the same positive number of unary marks. At the tick closing the first tape group with its right delimiter, the second writes one further mark, then closes next tick. Each group returns left over its own marks and stays once at its left delimiter. Until the return each write moves right except the right delimiter write which moves left. The groups finish setup at $2j+3$ and $2(j+1)+3$ logical ticks. All actions on the two groups are simultaneous. An endless guess never stops.
3. After its own setup, each group starts a cascade. Give its first tape a signal every tick. A signalled head moves toward the opposite delimiter, or on reading that delimiter stays, reverses and signals the next tape on the same tick. For length $q$ each reversal requires exactly $q+2$ signals. Thus the $p$-th relay first fires at logical time $T(q)$. The earlier group can stay idle thereafter. Finite control suffices for all simultaneous signals. Run the test on separate tapes in parallel from the first setup completion with the unary input already written. Store a finished bit and idle after a decision, including rejection.
4. At the physical transition completing the first final relay, time $`t_j`$, allow stopping precisely on stored success. Allow stopping **after every physical transition** strictly between this relay and the second final relay, regardless of the bit. Forbid stopping on or after the second, including its transition at $`t_{j+1}`$. A finite phase counter and flags for the two relays distinguish these cases, including the 17 idle steps leading to the second relay. All noninitial stops can equivalently use a nondeterministic choice of a halting target state for that very transition.

Thus a branch for an earlier index cannot supply an erroneous yes on a later scheduled time. The intervals cover the complement of the schedule. The only unspecified bits are the prescribed tests. The cost of the machine, alphabet, cell constant and explicit formula is finite, computable and charged once per description. No part depends on the queried size or on a future tolerance.

## Which answers are hidden by a small tolerance?

Let $S$ be the resulting accepted **areas**. All nonscheduled sides are available without knowing $L$. Each scheduled side is $3$ modulo $18$. Write it as $3w$, so $`w\equiv1\pmod 6`$. Neither $w$ nor $2w$ is scheduled. Thus

```math
W_j^2=w^2+(2w)^2+(2w)^2.
```

At $`n=2cW_j^2`$ the three squares with one isolate and a spare edge give exactly two missed votes even if the slot rejects. If it rejects there is no balanced graph, including with different caps. If it accepts there is an unrestricted exact graph, while the full capped profile at radius at least two and threshold at least two still cannot be kept. At every other perfect-square area the untested single side suffices. This proves the tolerance-two statement.

By the [four-square count](supply.md) every $`K\ge1`$ is a sum of at most four nonscheduled positive square areas. Hence tolerance three covers all $2cK$. For $`K\equiv7\pmod8`$ even three ordinary squares cannot suffice, since each square is $0,1$ or $4$ modulo eight. The aligned identity rules out tolerance two there.

Now use the [positive shift](squares.md#a-different-prescribed-size-recovers-the-exact-answer) for $`0\le D\le h`$. Each string $y$ has a query

```math
n_D(y)=2cW_{\mathrm{value}_2(1y)}^2+2D,\qquad
Q_D(n_D(y))\ \Longleftrightarrow\ y\in L .
```

The fixed-degree arithmetic takes polynomial time in $`|y|+1`$ and the output has $`O(|y|+1)`$ bits. Writing the entire unary size takes $`2^{O(|y|+1)}`$ time. Conversely guessing one adjacency table, checking symmetry, simplicity and degree, evaluating the fixed formula on each mark and comparing counts costs polynomial time in the numeric size per branch. Thus each binary language lies in $`\mathrm{NE}`$. If $`\mathrm E=\mathrm{NE}`$ then binary deterministic exponential time gives unary polynomial time, including conversion.

For the completeness application one may take the [historical universal test](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/inspection.md#prescribed-sizes) with an explicit linear-length triple encoding. For example, prefix the machine and input fields separately by their lengths in unary terminated by a zero. The remainder must be unary $1^a$. Reject malformed encodings. Test for acceptance within $2^a$ steps, including a permitted initial acceptance. Use a fixed tape alphabet or an explicit table with the tapes listed, so simulating by table and tape scans costs polynomial time in the encoding length plus $2^a$. For a fixed exponential-time source choose its machine and $`a=C(|x|+1)`$ with fixed sufficient $C$. This is the standard completeness argument. The new comparison is between tolerances on the same sentence. It does not provide an independent review of another ticket.

## All size residues

Write $`n/2=cK+u`$ with $`0\le u\lt c`$. Take $`K\ge2h+71`$. The [supply proof](supply.md) gives $K$ as a sum of one to four accepted areas, and $K+1$ as a sum of **exactly** $a$ accepted areas for every $`7\le a\le2h+3`$.

1. **Left of the next multiple**, $`0\le u\le h-2`$. Use $a$ summands of $K$ with $`1\le a\le4`$. In formula (2) of the [counting argument](squares.md#closing-the-count), take one isolate and $`r=2u+a-1`$. This costs $`e=u+a-1\le h+1`$. The only exception is $r=1$, when $u=0$ and $a=2$. Take two isolates and no remainder for cost two.
2. **Upper residues**, $`h\le u\lt c`$. Put $t=c-u$, so $`1\le t\le h+1`$. Use area $K+1$ and one isolate. For $`t\ge3`$ take $a=2t+1$ and $r=0$ for cost $e=t$. For $t=1,2$ take $a=7$ and $r=6-2t$ for cost $e=6-t$. Both costs fit $h+1$.
3. **Remaining residue**, $u=h-1$. For allowance $h+1$, $`|n/2-cm|\le h+1`$ forces $m=K$, since the next multiple is $h+2$ away. Then $`e=u+a-s`$ with $`s\le1`$ forces $`a\le3`$. Conversely at most three summands suffice by the first construction. At allowance $h+2$, four suffice there as well.

All uses of the small-shortfall characterization have $`h+2\le c-2`$ and $`n\gt2(h+2)+2`$. Larger allowances follow by monotonicity. Thus $h+2$ is the **least** allowance eventually covering every positive even size. Infinitely many $`K\equiv7\pmod8`$ at $u=h-1$ witness sharpness.

At allowance $h+1$ the remaining test, away from finitely many inputs, is whether $K$ after stripping all factors of four is **different from seven modulo eight**. This follows from the [three-square estimate](supply.md). Division by a fixed constant and stripping pairs of low zero bits take polynomial time in the bit length. A finite exception list may be built into one fixed machine, without an effective bound here. An explicit unary procedure without that list first rejects the arithmetic obstruction at the remaining residue, then tests all triples of nonscheduled sides up to $`\lfloor\sqrt K\rfloor`$ with zero allowed. It takes $`O((K+1)^{3/2})`$ triples with polynomial bit overhead, using binary search on the increasing schedule. Only finitely many unobstructed failures need direct finite graph enumeration. The same fallback covers the fixed initial range. This is a per-sentence bound. At $`D\ge h+2`$ the explicit start above suffices without the three-square estimate. In particular every allowance tending to infinity eventually passes on the even sizes for this sentence.

[Verification and sources](supply.md) · [General counterexample](paths.md) · [Ledger proof](Deficit.lean) · [Residue proof](Threshold.lean)
