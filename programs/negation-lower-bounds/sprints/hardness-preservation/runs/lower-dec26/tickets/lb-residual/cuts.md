# Correcting two dependent negations

**Result for the residual obligation.** For a universal correction using the remaining circuit on unchanged data, **three** monotone separation problems characterize the cost up to constant factors and the price of reading the prefix. Each problem concerns one cut between consecutive two-bit transcripts. The second signal can depend arbitrarily on the first complemented wire. The comparison below also permits some changes to the data. It does not give a lower bound against arbitrary redesign.

## The model and the three tests

Use the [shared model](../../../../../../../negation-bounds.md) with one exact increasing output $T$ on the entire cube, possibly after a face restriction. Count each binary AND and OR and each unary NOT once in an arbitrary DAG. Wires, fan-out and constants are free. Cut the **outputs** of the first two NOTs in topological order. Present replacements $z,w$ to all their respective consumers, including any path from the first NOT to the second. For input $x$, write $a=a(x)$ for the first NOT input, $b(z)=b(x,z)$ for the second and $C(z,w)=C(x,z,w)$ for the output. The prefix computing $a,b$ is positive in the indicated inputs. Later NOTs are unrestricted. Put

```math
d=b(\neg a),\qquad v=2a+d,\qquad C(\neg a,\neg d)=T(x).
```

For each $i$ from one to three, let $c_i=[v\ge i]$. Its test $M_i$ is a positive circuit from $x$ satisfying

```math
c_i\ne T\ \Longrightarrow\ M_i=T .
\qquad (1)
```

Thus a missed positive forces one and a false positive forces zero. Write $\mu_i$ for the minimum binary gate count of such a circuit. The three cuts are positive since $c_1=a\lor b(1)$, $c_2=a$ and $c_3=a\land b(0)$. In particular testing the second signal at just one unconditional setting can miss a whole boundary.

## Sufficiency with one invocation

Use $J(p,q,u)=(p\land q)\lor((p\lor q)\land u)$, costing four gates. Supply

```math
z=M_2,\qquad w=(z\land M_1)\lor(a\land M_3)
```

and output

```math
J\big(a,z,J(b(z),w,C(z,w))\big).
\qquad (2)
```

When $a=z$, (1) for the middle cut makes their common value correct. Otherwise $z=\neg a$. For $a=0$ the relevant test is $M_1$, since $c_1=b(1)=d$ on this branch. For $a=1$ it is $M_3$, since $c_3=b(0)=d$. Thus if $w=d$ the two equal bits give $T$. In the remaining case both replacements are legal and $C$ supplies $T$. Starting with $B$ binary gates and $q\ge2$ NOTs gives at most

```math
B+\mu_1+\mu_2+\mu_3+11\quad\text{binary gates and}\quad q-2\quad\text{NOTs}.
```

The tests can be built from raw inputs. The original prefix and continuation each occur once, with $b(z)$ shared. There is no assumption that the continuation increases with either supplied bit.

## A converse for adaptive calls

Wrap **any** legal $C$ by making (2) its new response $R(x,z,w)$, now with the query bits $z,w$ supplied from outside. This adds eight binary gates and zero NOTs even if the unwrapped circuit already uses its entire NOT budget. The original pair still gives the correct answer. At a wrong proposal the first incorrect supplied bit determines the wrapped answer. Indeed when $z=a$, the outer majority returns $z$. When $z=\neg a$ and $w=d$, the inner majority returns $w$.

For cut $i$, consider replacing **every** call by the same positive function $P_i$ of the query wires.

| $i$ | $c_i$ | $P_i(z,w)$ |
|---|---|---|
| 1 | $a\lor b(1)$ | $z\land w$ |
| 2 | $a$ | $z$ |
| 3 | $a\land b(0)$ | $z\lor w$ |

For all proposals, including the correct one,

```math
c_i=0\ \Longrightarrow\ R(x,z,w)\le P_i(z,w),\qquad
c_i=1\ \Longrightarrow\ R(x,z,w)\ge P_i(z,w).
\qquad (3)
```

To see this, regard $2z+w$ as the integer proposal. The legal integer is $3-v$. Below it the wrapper returns zero, above it one, and at equality either answer is possible. Meanwhile $P_i$ tests $2z+w\ge4-i$.

Give the decoder raw data and responses, with $s$ positive gates and $p$ calls. Charge any exposed monotone prefix gates within $s$. The circuit can be chosen after seeing the entire implementation, and can use earlier replies to form later queries. Only the responses of the continuation are accessible. Fix the data. If $c_i=0$, replacing all calls by $P_i$ only increases the final answer. In topological order, the actual proposal is at most the replacement proposal coordinatewise. Apply (3) to the **actual** proposal and use positivity of $P_i$. The $c_i=1$ comparison goes in the other direction. There is no monotonicity assumption on $C$ in this argument.

It follows that an exact decoder on unchanged data yields a test (1) by each of these three replacements. Hence $s+p\ge\max_i\mu_i$, with $s\ge\mu_2$. The call count prices one AND or OR per response at the outer cuts. This diagnostic grants arbitrary numbers of later NOTs inside calls. Duplicating a real continuation in an elimination proof would require charging all those gates. For instance, if a size bound is only polynomial and positive decoding makes polynomially many calls, all three tests must be polynomial. Conversely their availability gives the one-call implementation above, which actually saves two NOTs.

**Changing data.** The same comparison for a cut holds on any inputs for which each actual query is on that side of the cut. Data may even change as a function of previous answers. After replacing calls, the new queries need not obey this condition. Only the actual execution was used in (3). In particular let $L(y)\le U(y)$ be installations in a retained face, with target $F(y)$ on both. Require every actual call on $L(y)$ to lie below the cut when $F(y)=1$, and every actual call on $U(y)$ to lie above or at it when $F(y)=0$. The positive replacement circuit evaluated at $L(y)$ then gives $F(y)$. In the negative case use monotonicity from $L(y)$ to $U(y)$. Wire and constant installations give the same bound $s+p$ on monotone size of $F$. A positive implementation of $L$ adds its gate count.

## Where the comparison ends

For any given prefix and target there is a legal tail, for instance a direct monotone implementation of the target. Its size may be very large. Wrapping preserves any available completion up to eight gates, without proving that a small one exists with that prefix. The result tests proofs justified by legality of the replies. Reading an internal wire of the tail, changing data across the relevant cut, or exploiting constraints on which prefixes have small completions requires another argument.

This extends the [one-NOT test and paired restriction](https://github.com/amcnamara/research-complexity/blob/12d06029a8b742afed3039fd75b90b930d2a3ca0/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-repair/interface.md). [Dunne's pseudo-complements as presented by Jukna, Lemma 1](https://web.vu.lt/mif/s.jukna/boolean/ceilings.html) address literal replacement in De Morgan circuits. [Fathi v1, Lemma 7](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8) orders transcripts and realizes monotone comparisons. Here the three comparisons constrain the **cost of correction** even with adaptive access to a single wrapped circuit. Priority remains open.

[Lean](Cuts.lean) checks legality, sufficiency, (3), positivity and a straight-line program comparison for arbitrary adaptive proposals. The last theorem allows a separate response table per call, which may be fixed at its actual data for each execution. It assumes the displayed low and high inequalities. The translation from circuits, all cost bounds and the interpretation on changed data are hand arguments. From the checkout root run

```sh
(cd lean && `/.elan/bin/lean -t0 -DwarningAsError=true ../programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual/Cuts.lean)
```

Lean 4.19.0 reports no axioms for `positive` and `compareRuns`, and only `propext` for `legal`, `sufficient`, `sides` and `extract`. No independent review is claimed.
