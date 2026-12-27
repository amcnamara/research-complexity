# A second proof of the switch price in Lean

[The exact price](switch.md#the-exact-test) holds on a shared trace of AND, OR and NOT gates. The Lean argument replaces the hand proof's analysis of redirecting a successor by a simultaneous restriction of one trace. It works on **arbitrary realizations** without a minimality or unique-reader premise.

## Formal statement

Use SOURCE's [semantic trace](https://github.com/amcnamara/research-complexity/blob/c84c83f65b2f928ee26f1b5ff192483c34b193fa/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source/Loss.lean). A primary signal is allowed by a predicate $P$ on Boolean wires over the core domain. A trace is a list of gate outputs in reverse topological order. At each step both pins must be constant, primary or available from the earlier part of the trace, independently for each pin. NOT repeats its pin. Constants and output choice are free.

Give a core $g$ which is nonconstant, a point $u$ with $`g(u)=1`$, and a lower bound $c$ on the size of every such realization of $g$. Here $c$ is any lower bound, independent of the ticket's saturation choice. The core pins ignore all the auxiliary bits. Let $k$ count the **other** selected conjuncts and let $h$ count the high bits **besides** the innermost one. Thus the number of pairs in switch.md is $`k+1`$ and its high length is $`h+1`$. In [Exact.lean](Exact.lean) `switchLower` gives the bound

```math
c+(k+1)+(h+1)+3
```

for the switched function. Given a realization of $g$ at $c$, `switchUpper` constructs one at this bound. For the match, `manyLower` and `manyUpper` give exactly $`c+k+1`$ when used with $`k+1`$ conjuncts. The same two lemmas apply to the pad bits. Higher bits are introduced by repeated products and $`h+1`$ high bits select the alternate block only on all ones. Reordering raw inputs and adding ignored bits are immediate by relabeling and restriction, as is the comparison with paid constants by propagation. These translations from the physical format are hand steps.

## Why three tests suffice

[Charges.lean](Charges.lean) records the operation and both actual pins of every gate in the trace before taking any restriction. A gate is charged for a restriction if at least one pin becomes a constant function over the remaining domain. Even semantic constancy suffices. `limit` constructs the residual trace and subtracts all charges once.

For a single control $w$ write $`F=g\land((\neg w\land x)\lor(w\land y))`$. Assume at most $`c+4`$ gates. The preliminary $`g\land(\neg w\lor y)`$ at $`x=1`$ needs $`c+3`$ gates by `auxLower`. This uses separate restrictions $`w=1`$ and $`y=0`$, with at most one loss each, so all direct readers must be AND and OR respectively. Under the joint zero restriction count an AND reading $w$, an OR reading $y$ and a gate at which dependence on $w$ passes from a constant pin to an output nonconstant on this restriction. The latter cannot be either named gate. It cannot be the OR since the changed pin cannot be the unchanged $y$, leaving both pins constant. These three losses would contradict $c$ for the core if the preliminary used only $`c+2`$ gates.

Hence at $`x=1`$ at most one gate disappears in the assumed trace for $F$. There is a reader of $x$ and every such reader is an AND. Indeed, along a pair where an input matters and the restricted output is nonconstant, some gate must convey a difference from a restricted constant pin to a restricted nonconstant output. It spends the one charge available. This rules out OR and NOT on $x$, whose outputs would become constant as well. This reasoning also covers a shared signal equal to the primary input.

Now take either $`t\in\{w,y\}`$ and let $z$ be the other. Suppose there is an OR or NOT reading $t$. Restrict to $`x=0,t=1`$, leaving $`g\land z`$. At most three charges are possible. The direct AND readers of $x$ and the OR or NOT readers of $t$ are two nonempty disjoint classes already charged. Every such gate has constant output on this restriction. Only one more charge is available.

Fix $u$ with $`g(u)=1`$ and consider these pairs, writing triples as $`(x,t,z)`$. The output changes on each pair for either choice of $t$.

| Test | First point | Second point |
|---|---|---|
| 1 | $`(1,0,0)`$ | $`(0,0,0)`$ |
| 2 | $`(1,0,0)`$ | $`(0,1,0)`$ |
| 3 | $`(0,0,1)`$ | $`(0,1,1)`$ |

**Before** the additional charge, every wire nonconstant on the restriction agrees on all three pairs. Every other wire agrees on at least one. Also every wire takes a value at the first point of test 1 at least as large as its value at the second. These properties hold initially. Gates with neither pin constant on the restriction preserve agreement on all pairs. An AND reading $x$ is zero at the second point of test 1 and agrees on test 3. NOT on $t$ agrees on test 1. An OR reading $t$ preserves the order on test 1. If its first value there is zero, its second is zero too. If its first value is one, it agrees on test 2 because the second point there has $`t=1`$. **The order condition is needed** for this OR argument.

**At** the additional charged gate, if the output is nonconstant on the restriction then at most one pin is constant there. This pin still agrees on some test, and the other agrees on all. Pick that test. If the output is constant on the restriction, pick any test. **Afterwards** all nonconstant signals agree on the one chosen test. Further gates from the named classes have constant output on the restriction, and all other gates use two nonconstant pins. This is `isolation` and `twoExtra` in Charges.lean, specialized in `missing` and `allReaders`. Since $F$ is nonconstant on the restriction and changes on all three tests, we have a contradiction. Every reader of $w$ or $y$ must consequently be an AND.

## Four different losses

[Switch.lean](Switch.lean) finishes at $`w=y=0`$. There the remaining function is $`g\land x`$, permitting at most three losses. Distinguish the change of $w$ at $`y=0,x=1`$ and the change of $y$ at $`w=1,x=0`$, both at $u$. Call them the first and second differences. Track four events on the same trace.

1. A gate reading $w$ has the first difference.
2. A gate reading $y$ has the second difference.
3. A gate passes the first difference from a pin constant on the joint restriction to an output nonconstant there.
4. A gate passes the second difference from a pin identically zero at $`y=0`$ to an output which is not identically zero there.

The outputs force all four by induction on availability. Events 1 and 2 are disjoint since an AND reading $y$ is identically zero at $`y=0`$. Neither direct reader can realize 3. Neither can realize 4 since an AND with an identically zero pin at $`y=0`$ remains zero there. Finally 3 and 4 cannot use the same pin because the latter pin has no first difference. Using opposite pins would make both constant on the joint restriction, contradicting 3. Thus every gate pays for at most one event, and each event is charged. `fourLoss` proves the resulting contradiction, irrespective of how many later pins reuse a wire. This gives `five`. Repeated essential restrictions and explicit gate constructions then give the stated bounds.

## Reproduction and scope

Run `python3 -B check_lean.py` in this directory. The wrapper verifies both SOURCE inputs against `c84c83f65b2f928ee26f1b5ff192483c34b193fa` and builds temporary dependencies using the repository's Lean 4.19.0 with `--trust=0`, warnings as errors. The printed `budget`, `restrictedLoss`, `fourLoss`, `limit`, `twoExtra`, `auxLower`, `allReaders`, `five`, `switchLower` and `manyLower` use `propext`, `Classical.choice` and `Quot.sound`. The printed `switchUpper` and `manyUpper` use `propext` and `Quot.sound`. This verifies the gate theorem in the trace model. The law, parsing and timed reductions, computation of $`C(g)`$ for SOURCE's walk, parity synthesis and asymptotic estimates are outside this formalization.
