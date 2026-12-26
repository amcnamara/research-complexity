# One fewer NOT on the same bit

**RANDOM · saving · candidate.** An exact source with $`q\ge2`$ NOTs gives a two-thirds law at $`q-1`$ with at most **three times the source size plus three gates on every draw**, uniformly in $q$. At $q=1$ small positive mean cost gives a small exact positive circuit. This case controls the whole question. Any exact adjacent separation on increasing outputs would imply a **one-to-zero separation even against randomized mean cost**, on a related increasing bit. Conversely a one-to-zero separation gives an exact versus randomized gap at **two to one**.

## Resources and immediate comparison

Fix one total increasing bit $f$ on $n$ inputs. Minimize over all nonuniform binary AND, binary OR, unary NOT circuits, with one charge per gate, including negated literals. Inputs, constants, fan-out and wires are free. Depth is unrestricted. For $`p=q-1`$, compare the exact minimum $`S_p`$ with $`R_p^{\rm mean}`$ and $`R_p^{\max}`$, minimizing expected size and maximum size separately over input-independent external laws. Every draw, including an erroneous draw, must use at most $p$ NOTs. At each input at least two thirds of the probability must be correct. Individual draws need not be increasing. The external chooser is free. A finite law suffices, since for each realized Boolean table one can keep a cheapest allowed implementation and pool its mass.

```math
\begin{aligned}
R_p^{\rm mean}(f)&\le R_p^{\max}(f)\le S_p(f),\\[0pt]
R_p^{\max}(f)&\le 3S_{p+1}(f)+3 &&(p\ge1),\\[0pt]
S_0(f)&\le O\big((n+1)(R_0^{\rm mean}(f)+n+1)\big).
\end{aligned}
```

Thus polynomial mean and polynomial maximum agree under the source hypothesis, even when $q$ varies with $n$ and visits one infinitely often. On lengths with $`q\ge2`$ the upper bound uses the exact source directly. No common law across functions or lengths is required.

For the last inequality take $`m=36(n+1)`$ independent draws from a positive law of mean $u$. At a fixed word the probability of at most half correct is at most $`\exp(-m/18)`$ by [Hoeffding's inequality](https://doi.org/10.1080/01621459.1963.10500830). A union bound over the cube costs less than a quarter. Markov gives probability at most a quarter of total size above $`4m(u+1)`$. Fix a list avoiding both events. A positive majority needs at most $`m(m+1)`$ gates by updating every prefix threshold with one AND and one OR. The result is exact at zero NOTs. A direct majority of arbitrary $p$-NOT draws could use $mp$ NOTs.

## A constant independent of the source budget

If the source uses at most $p$ NOTs it is already eligible. Otherwise keep the entire prefix before the penultimate NOT. Call its size $c$, and the whole size $s$. Treat **all** available wires as inputs to a two-NOT suffix. They may carry nonmonotone bits. No promise is needed for the suffix.

Write $a,b$ for the successive inputs to those NOTs, $y$ for the answer and $`T=4a+2b+y`$. Each test $`C_j=[T\ge j]`$ costs at most $`s-c`$ additional binary gates. Freeze the two NOT outputs to the complements of the two leading bits of the three-bit word $j$. Start with the frozen answer if $j$ is odd and one otherwise. Sweep the two frozen guard inputs in reverse order, taking AND at a proposed one and OR at a proposed zero. The earliest disagreement decides, since every earlier frozen value there is correct. Use one frozen DAG per test, replacing two NOTs by two binary gates.

Choose one row uniformly, using

```math
C_t\lor(C_l\land\neg C_j),\qquad
(l,j,t)\in\{(1,2,7),(3,4,5),(1,6,7)\}.
```

The three truth strings in increasing $T$ order are `01000001`, `00010111` and `01111101`. Their majority is parity. Each row uses exactly one additional NOT. Total size is at most $`c+3(s-c)+3`$. This applies the [reviewed two-NOT table](https://github.com/amcnamara/research-complexity/blob/2f90744cff7ffeb096ca9557e533aaa64c9429f3/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-dyadic/review.md#three-equal-choices) to the **final two gates of this kind**. The [previous format comparison](https://github.com/amcnamara/research-complexity/blob/39a749fa557adc6a4dbce8d6ce664a6619f52f52/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-053558-budgets.md) gives a linear bound for each fixed budget by enumerating its ranks. Here no factor grows with that budget.

## A single total increasing test for the last NOT

Take a source of size $s$ with increasing output and exactly $`p+1`$ NOTs. There is an increasing bit $g$ on $`n+p`$ inputs satisfying

```math
S_1(g)\le s+3p,\qquad
S_p(f)\le s+S_0(g).
\qquad (1)
```

The second inequality also holds with $S$ replaced throughout by $`R^{\rm mean}`$ or throughout by $`R^{\max}`$. These are one-way bounds from a transformed instance. A costly extension from one source alone does not lower-bound every redesign of $f$.

Write the first NOT as $`\neg A(x)`$ with positive $A$, and the remaining computation as $`H(x,z)`$ using a fresh input $z$ at every use of this output. The other NOTs may use $z$. Define

```math
f'(x,z)=\mathrm{Maj}(A(x),z,H(x,z))
       =\mathrm{Maj}(A(x),z,f(x)).
\qquad (2)
```

When $`z=\neg A(x)`$ both expressions return $f(x)$. Otherwise the two agreeing bits decide both. The right side proves monotonicity on **all** inputs. Implement the left side. Retain $A$ once and append $`(A\land z)\lor((A\lor z)\land H)`$, using four gates for one removed NOT. For a failure of raw substitution take $`\neg(x\land \neg x)`$. The substituted $`\neg(x\land z)`$ falls at fixed $x=1$.

Iterate (2) on the first remaining NOT, $p$ times. The extra majorities are appended after the original gates. The new guard each time is exactly its old computation with preceding NOT outputs replaced by the preceding fresh inputs. In reverse, supply the actual first $p$ NOT outputs by one copy of the original prefix through the $p$th NOT. This costs at most $s$ including all shared producers. Run any positive implementation of $g$ on this deterministic embedding. Every fresh bit is correct, so (2) recovers $f$. Composition retains pointwise success and adds the same fixed cost on each draw. For $p=0$ use $g=f$.

## Consequences under full redesign

For total increasing families the following **existence** statements are equivalent. Each source bound has one fixed polynomial exponent. Hardness means exceeding each fixed power along arbitrarily large lengths. Equivalence also holds if hardness is required eventually against each fixed power.

1. There is an exact adjacent separation at some schedule $`q(n)\ge1`$.
2. Some one-NOT polynomial source requires superpolynomial **mean** cost for two-thirds positive draws.
3. Some two-NOT polynomial source has polynomial maximum cost for two-thirds one-NOT draws but superpolynomial exact one-NOT cost.

For 1 to 2 use (1) and the positive-majority inequality. If the supplied source already fits the target budget, use a constant for that length. Otherwise $`p\le s`$. To handle every large output length $N$, fix an integer $`A\ge1`$ with $`s(n)\le n^A`$ eventually and use $`n=\lfloor (N/2)^{1/A}\rfloor`$. Pad $g$ by unused inputs. Then $`n+p\le N`$, and $`N\lt2(n+1)^A`$. Every large $n$ occurs, in particular at $`N=2n^A`$. A polynomial bound for the resulting randomized positive cost at such an $N$ bounds the original exact target by a fixed polynomial in $n$. Restricting unused variables back to constants preserves the resource bounds. This covers both hardness quantifiers.

For 2 to 3 form the OR of two private copies of the one-NOT bit $h$. Use $`\lfloor N/2\rfloor`$ bits per copy, ignoring a possible last bit. The exact source uses at most two NOTs. Apply the suffix construction for the randomized receiver. A putative exact one-NOT receiver has the form $`Z(x,y,\neg G(x,y))`$ for positive $G,Z$, using a dummy guard when necessary. Take $h$ nonconstant, hence $h(0)=0$. If a no word $x$ has $`G(x,0)=1`$, fixing it forces the NOT output to zero and gives $`h(y)`$ positively. Otherwise $`G(x,0)\le h(x)`$ and $`G(x,0)\lor Z(x,0,1)`$ gives $h(x)$ positively at one extra gate. This is the two-copy argument of [Cruz, TR26-361](https://eccc.weizmann.ac.il/report/2026/361/). It permits arbitrary replacement guards. A cheap positive circuit is itself a cheap positive law. Constants are harmless and the same length reasoning applies. Statement 3 directly implies 1.

Equivalently, a universal polynomial simulation for the last NOT, **even just to randomized positive mean cost**, would give the sprint's uniform polynomial exact deletion for every $q$. For a direct degree bound pad (1) to $`N=4n^A`$ so the one-NOT source costs at most $N$. A uniform positive mean bound $`N^b`$ on linear one-NOT sources would give exact cost $`O(n^{A(1+\max(1,b))})`$ after majority and reattachment. No such bound is assumed. Failure of a uniform polynomial at fixed source degree gives a family by selecting successively larger violating lengths and using constants elsewhere.

## What the earlier advantage result assumes

The [advantage review](https://github.com/amcnamara/research-complexity/blob/93178236d281d34fdcd44b95e4b60c4cac837104/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-advantage/review.md#dependencies-verification-and-limits) concerns equivalence of **class guarantees**. For the passage from one source class to every margin it needs one polynomial and one onset on all eligible functions, including larger disjoint ORs. In that class all inputs are essential, size is at most $`N^a`$ for fixed $`a\gt1`$ and the same source uses at most $`\lfloor\log_2 N\rfloor-k`$ NOTs for fixed $`k\ge0`$. The law has one NOT per draw and signed advantage $`2\Pr[\mathrm{correct}]-1\ge\lambda\log_2 N/N`$ pointwise. An isolated law supplies no bound on those enlarged inputs. In contrast the [individual calibration](https://github.com/amcnamara/research-complexity/blob/36e454eadc45980861efc7439745d05f1ac1a491/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-advantage/calibration.md) can trade one-NOT advantage above $1/4$ by inverse polynomial slack for **two** exact NOTs. That direction does not recover a one-NOT exact target. No implication here uses the class hypothesis.

## Checks and prior work

[Prefix.lean](Prefix.lean) models topological circuits with reusable earlier wires, including fixed constants by domain restriction. `splitSpec` proves the new gate counts and identity, `splitInc` proves preservation on the product with the full new bit, `plugSpec` checks attachment, and `reduce` iterates on any number of gates. Its replay can recompute a prefix each time, giving overhead $`p(s+3p)`$. The sharper shared-prefix bound in (1), sampling, the ternary law and family comparisons are hand arguments. Lean 4.19.0 prints only `propext` and `Quot.sound` for all four declarations.

[circuits.py](circuits.py) evaluated 360 DAGs on 4,464 words with an actual shared prefix and three rebuilt suffixes. For 281 increasing sources it checked 113,044 extension words, monotonicity by cube edges, and recovery on the true prefix. Omitting the majority wrappers caused a decrease in 87 examples. This finite check includes unused or redundant gates. It is separate from the formal proof.

Run from the ticket directory.

```sh
~/.elan/bin/lean +leanprover/lean4:v4.19.0 -t0 -DwarningAsError=true Prefix.lean
python3 -B circuits.py
```

[Fathi, working paper v1, 23 December 2026, Lemma 7 and Theorem 47](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=9) supply the fixed cut and a pairing comparison for arbitrary outputs. [Cslib's adjacent transfer](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Circuit/Boolean/NegationTransfer/Transfer.html) permits a nonmonotone attached bit. [Kardeş v1, sections 5–6](https://arxiv.org/pdf/2612.00464v1#page=10) gives fixed savings near the logarithmic budget and a separate feasible NP threshold. The comparisons here preserve increasing outputs in the deletion reduction and make no class separation. Priority and independent review remain open.
