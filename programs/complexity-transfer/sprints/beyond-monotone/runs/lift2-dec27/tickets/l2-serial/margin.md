# An exact distribution test for serial separation

**SYNTH for SUPPORT.** Take the same [two closures](../../../../CONTROL.md#the-promise-matters) on any one of the specified four-regular expanders with a single charge, $P=16v$. Let $U$ be the upward positive set, $V$ the downward negative set. In particular the top word belongs to $U$ and the bottom to $V$. Fix $`k\ge1`$ at most polynomial in $P$ and put $M=2k$, $m=M-1$. The main case is $`k=\lceil P/\sqrt{\log_2 P}\rceil`$. Use the [same physical gates](transfer.md), exact deterministic computation and arbitrary behavior off the promise. Polynomial bounds are nonuniform with one fixed exponent along the given family. No hardness assumption enters this test.

For a size allowance $s$ let $`\mathcal A_s`$ consist of the monotone tests computable by at most $s$ binary AND and OR gates. For arbitrary probability laws $`\mu,\nu`$ supported respectively on $U,V$ define

```math
\Delta(T)=\mathbb E_\mu T-\mathbb E_\nu T,\qquad
a=\max_{T\in\mathcal A_s}\Delta(T).
```

The laws may depend on the graph, charge and test allowance. They are used only for analysis.

**Criterion.** Polynomial-size separation using at most $k$ serial NOTs is equivalent to the following condition for some polynomial $s$, at every order under consideration.

> For **every** pair of laws for which $`\Delta(T)\ge0`$ on all of $`\mathcal A_s`$, some test in that same class has $`\Delta(T)\ge 1/M`$.

The test attaining the advantage can depend on both laws. The order on the laws only concerns the chosen small tests. Requiring a coordinatewise ordered coupling would be a stronger premise on the laws. Ignoring incomparable words generally changes the question.

There is a second exact version. Require the first producer and **both** predecessor substitutions of each remaining serial producer to be global comparisons $`[|x|\ge t]`$ on the entire cube, allowing constants. For that restricted separation question the premise on the laws becomes just $`\Delta([|x|\ge t])\ge0`$ for every $t$. The conclusion still asks for some test from $`\mathcal A_s`$. Thus the restricted case allows a larger collection of adversarial laws. These criteria include equality at $`1/M`$ and polynomial overhead in $P,s,M$. No extra NOT is lost to rounding.

## Why one direction of comparison suffices

Use $`\mathcal B=\mathcal A_s`$ for the general version or the set of global weight cuts for the restricted version. Put $`b=\max_{T\in\mathcal B}(-\Delta(T))`$, nonnegative by constants. In either version the stated test is equivalent to

```math
M a+(M-1)b\ge1\qquad\text{for every pair of laws}. \qquad (1)
```

One implication uses $b=0$. For the other, add mass $b$ at the all-one word in the positive law and at the all-zero word in the negative law. Divide both by $1+b$. These are legal. Every nonconstant monotone test has value one at the top and zero at the bottom. Its new gap is $`(\Delta(T)+b)/(1+b)`$. Constants have gap zero. The new pair therefore meets the premise, and its best forward gap is at most $`(a+b)/(1+b)`$. The bound $`1/M\le(a+b)/(1+b)`$ gives (1). In particular every strict failure of (1) gives a strict counterexample with $b=0$.

## Forward implication with a cut for every count

First flatten the chain by [the two continuations](transfer.md#open-both-continuations), padding with constant-zero producers up to $m$. Every parallel producer $`g_i`$ is monotone. In the restricted case all belong to the weight-cut class. Let $B$ count binary gates after flattening and put $`r(x)=\sum_{i=1}^m g_i(x)`$. For each $`0\le j\le m`$ evaluate the old positive continuation with NOT output $i$ replaced by

```math
D_{i,j}(x)=\left[\sum_{h\ne i}g_h(x)\ge j\right].
```

Call this monotone output $`F_j`$. On count $j$ all replacements equal their desired complements. This covers **all** inputs of that count, even if they disagree in every producer position. If $F$ denotes the given circuit's actual output on the whole cube, form

```math
A_j=[r\ge j+1]\lor([r\ge j]\land F_j),\qquad
\sum_{j=0}^m A_j-\sum_{i=1}^m g_i=F. \qquad (2)
```

At count $r$ the first $r$ terms of the first sum are one, its term of index $r$ equals $F$, and all subsequent terms are zero. The $`A_j`$ are the odd cuts of $`2r+F`$. The even cuts are $`[r\ge j]`$ for $`1\le j\le m`$. Together they give $2m+1=4k-1$ nested monotone predicates. Equation (2) uses the **original** producers for the negative terms so that their class is preserved.

The total and all deletion tables by prefix thresholds cost at most $`2(m+1)^3`$ gates. Use $`[c+x\ge t]=[c\ge t]\lor(x\land[c\ge t-1])`$ for a bit $x$. A shared bank of all producers, $M$ copies of the continuation and the clipping cost at most $`(M+1)B+2M`$ more gates. Any one test fits this aggregate allowance. Taking expectations of (2) under the two laws gives a difference of exactly one. This yields (1).

## Converse including the equality case

Assume (1). Play the finite game with an input player choosing $`(u,v)\in U\times V`$ and a test player choosing $`(A,B')\in\mathcal A_s\times\mathcal B`$. The payoff to the test player is

```math
M(A(u)-A(v))-m(B'(u)-B'(v)).
```

Against any mixed input strategy the best response earns at least one by (1) on its two marginals. Finite minimax gives a law on tests earning at least one simultaneously for every pair. Write $p(x),q(x)$ for the respective mean answers.

Sample $`N=512M^4(P+2)`$ independent test pairs and let $`\hat p,\hat q`$ denote the empirical means. Fix one list approximating **both** means on every word within $`1/(16M^2)`$. Indeed Hoeffding's inequality and a union bound give failure probability at most $`4\cdot2^P\exp(-4(P+2))\lt1`$. For any legal pair the empirical payoff is at least

```math
1-\frac{2(M+m)}{16M^2}\gt 1-\frac1M=\frac mM . \qquad (3)
```

Partition $`[0,1]`$ into $M$ consecutive intervals of width $`1/M`$, including the left endpoints and also the right endpoint of the last. If $`\hat q(u),\hat q(v)`$ lie in one interval then $`\hat q(u)-\hat q(v)\ge-1/M`$, so (3) forces $`\hat p(u)\gt\hat p(v)`$. On each interval choose a threshold of the first count strictly above all its negative counts and at most all its positive counts. Empty sides allow constants. Denote these $M$ positive decisions by $`H_j`$, indexed from zero.

The $m$ tests $`Q_j=[M\hat q\ge j]`$ for $`1\le j\le m`$ select the interval. Use $`Q_0=1`$ and $`Q_M=0`$. Output

```math
\bigvee_{j=0}^{M-1} (Q_j\land H_j\land\neg Q_{j+1}).
```

Only the internal $m$ comparisons are negated, all in parallel. Compute all samples and both prefix tables once. With $`s'=\max(s,2P^2+2)`$ to cover individual global comparisons, a bound is $`2Ns'+4(N+1)^2+3M`$ binary gates before [serializing](transfer.md#invert-arbitrary-signals-by-a-chain). Add at most $`42m+4(k-1)`$ binary gates for that conversion and use $k$ NOTs in total. The list and the cutoffs are wired into the circuit. There is no randomness in its execution.

When $`\mathcal B`$ consists of global weight cuts, so do all the $`Q_j`$, since their count is a nondecreasing function of weight. Even the forward comparators in the serial inverter preserve this class by taking minima and maxima. For an ordered pair $`l_i\le h_i`$ in that inverter the two substitutions give exactly $`l_i,h_i`$. Hence the final chain meets the restricted requirement. The same assertion would need a new argument for unrelated linear thresholds. A threshold of the number of such tests need not be a single linear threshold.


## Finite bad lists and a restriction on their weights

For the polynomial-size criterion one can restrict the adversary to **equal-length lists with repetitions** of polynomial length. Use the uniform laws on their positions. Here are explicit bounds. Take $`s\ge2P^2+2`$, so $`\mathcal B\subseteq\mathcal A_s`$ also for the global version. Suppose separation fails even at the converse size allowance above. The one-sided criterion must then fail even with threshold

```math
\rho=\frac1M-\frac{1}{4M^2}.
```

Indeed if the weaker guarantee held, the same top and bottom construction would give $`M a+mb\ge1-(1+b)/(4M)\ge1-1/(2M)`$. After the same sampling loss of less than $`1/(4M)`$ the result would still be strictly above $`m/M`$, enough in (3).

Take failing laws with $b=0$ and $`a\lt\rho`$. Sample two lists of length $`L=4096M^4(s+1)(P+s+2)`$. Each law can be approximated within $`1/(64M^2)`$ simultaneously on all tests. There are at most $`(2(P+s+2)^2)^{s+1}`$ tests by listing padded gates and one output. Hoeffding and a union bound give total failure probability at most this count times $`4\exp(-2(s+1)(P+s+2))\lt1`$. Add $`L/(32M^2)`$ copies of the top to the first list and of the bottom to the second. Every nonconstant test gains this much numerator before renormalizing, enough to offset any reversal on $`\mathcal B`$. Every forward gap stays strictly below $`1/M`$, since even before renormalization the increase from both operations together is at most $`1/(16M^2)`$ in units of the old list length.

So for these polynomial lengths, checking every ordered list pair suffices. Conversely a full separator implies the gap condition on lists of *any* length at its forward test allowance. To disprove a polynomial bound along a specified family one needs failing pairs at arbitrarily large orders for **each** fixed polynomial test cap, with the same host for the two lists at any counterexample. A single failure at one cap does not exclude larger circuits.

Here is an adverse test for proposed laws, also applicable without sampling. For any interval of weights $`[l,h]`$ admitting a monotone separator $D$ on that interval, use

```math
T=[|x|\ge h+1]\lor([|x|\ge l]\land D).
```

Allow for the two clipping gates and the weight table in the test cap. Write $I$ for membership in this interval. Then

```math
\Delta(T)=\mu(I)+\Delta([|x|\ge h+1])
=\nu(I)+\Delta([|x|\ge l]).
```

Both tail gaps are nonnegative on an ordered pair. Thus **each law must assign less than $`1/M`$ to every such interval**. The argument applies verbatim to any integer rank whose two boundary tests are in $`\mathcal B`$ and fit with the separator. For example, a single weight always has a polynomial-cost monotone continuation on this host. Use the ordinary polynomial [span extension](https://github.com/amcnamara/research-complexity/blob/903493fe28eaaf5d42519021a790070c2471d130/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-parallel/windows.md#removing-and-reinstating-the-cuts), compute both polarities by De Morgan's rules and replace each input complement by the deletion test at that weight. At a sufficiently large fixed polynomial cap both laws must therefore meet more than $M$ different weights. The [end intervals](https://github.com/amcnamara/research-complexity/blob/903493fe28eaaf5d42519021a790070c2471d130/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-parallel/range.md#monotone-tests-at-the-ends) similarly carry less than $`1/M`$ each at the corresponding caps. Raw rows alone cannot give the hard positive law. In particular, comparing laws concentrated at the same weight would miss the witness.

## Prior results and scope

[Artsemyeu, Theorems 1.2 and 1.3](https://hexagonmath.org/pdf/2612.06086v1#page=2), [signed transcript](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/SignedTranscript.lean#L317-L347) and [converse](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/SignedMargin.lean#L213-L245) give the two-sided method for unrestricted wiring of $q$ NOTs with $`M=2^q`$. The signed identity, minimax, finite sampling and binning argument here use that method. Compare the [earlier local account](https://github.com/amcnamara/research-complexity/blob/d00267032db4e1cd899f41b58ea21a8d60600b89/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-mean/comparison.md#where-public-results-stop) and the [positive cuts of a transcript score](https://github.com/amcnamara/research-complexity/blob/7d27e718b517d1b19cd5dd16966bcf5bf28ec9ed/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-065058-chains.md#returning-to-the-supplied-law). [Blais, Canonne, Oliveira, Servedio and Tan, Theorem 1.1 and Corollary 1.2](https://cs.uwaterloo.ca/~eblais/assets/pdf/few_negations.pdf#page=3) give a parity decomposition from alternations without the physical price required here.

What changes in this deduction is the count $M=2k$ at any serial budget, the control of **which** monotone tests appear on the negative side, and the one-sided form for the two closures. In particular at $`2k=2^q`$ the serial model and unrestricted $q$ NOTs have the same polynomial-size power by these tests. The new count argument does not rely on a power of two. The finite list and clipping bounds state what a failure of the criterion would need to look like. They do not establish such failure. These are hand implications. There is no independent verdict or priority claim.

## Replay

Run `python3 -B margins.py` in this directory. The [finite checks](margins.py) exercise 32,764 producer patterns with an extra bit, 99,624 tests of the top and bottom adjustment on three-bit list laws, 41,510 clipped intervals on 4,151 pairs with ordered tails, and 17,318 same-bin count pairs including 41 tight endpoint cases. They check 130 frozen producer values on complete cubes through ten raw bits, using the actual serial converter with repeated global thresholds. The finite checks do not verify minimax or circuit lower bounds.
