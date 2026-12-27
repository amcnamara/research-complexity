# One more deletion can change the one-NOT price

**Supervisor candidate · 27 December 2026.** Consider a simple four-regular expander of order $v$ with fixed edge expansion at least $`\alpha\gt0`$, any odd charge and $`P=16v`$ [two-address ports](../../../CONTROL.md). Accept every raw Alice image with at most $a$ port additions in total. Reject every raw Bob image with at most $b$ deletions in total. Both allowances are nonnegative integers. Count binary AND and OR gates and at most one unary NOT, including input complements and the producer's gates. Count physical gates once with wires, inputs, constants, fan-out and depth free. Require exact answers only under the promise, with arbitrary circuit design.

* If $`a+b\le7v`$, polynomial size suffices unconditionally.
* If $`a+b\ge7v+1`$ and $`r=\min(a-1,b,v)`$, then $`\log_2(s+1)=\Omega_\alpha(r/\log_2 v)`$ for every size $s$ separator once the ratio exceeds a fixed threshold, conditional on the external inputs below.

In particular fix $`a=3v`$. Changing $`b=4v`$ to $`b=4v+1`$ takes the upper bound from polynomial to a lower bound of $`2^{\Omega_\alpha(v/\log_2 v)}`$. This concerns **total** edits. A constant allowance at every vertex is a different restriction.

## Upper bound at equality

Let $N$ test that all rows are nonempty and $`H_i`$ that the whole word has weight at least $i$. Both are monotone with polynomial size. A positive has weight at most $`p=v+a`$ and passes $N$. A negative passing $N$ had at least eight ports per vertex before deletion, since each raw row is empty, full or an affine half. Its weight is at least $`8v-b\ge p`$.

On weight $p$ realize each input complement by testing for at least $p$ other ones. Simulate the [polynomial total span extension](../../../../shared-computation/runs/lift-dec27/tickets/lift-game/tseitin.md#a-specified-total-extension) with both polarities by De Morgan's laws. This gives a monotone $D$ equal to its complement on that weight. Output

```math
N\land\neg\big(H_p\land(H_{p+1}\lor D)\big).
```

The smaller weights pass exactly when nonempty at each vertex, the larger fail and the common layer gets the span answer. This adapts the [row tie argument](joint.md#a-tie-costs-only-one-not) to the entire word.

## Two independent sets that defeat cheap tests

Use the cubic source with $t$ vertices, $t$ a sufficiently large multiple of six, in [HOST's construction](../tickets/l2-host/proof.md#two-cycles-give-sources-at-all-required-scales) before subdivision. Give it one charged vertex. Write $`A,B`$ for its raw sets of Alice and Bob words with $`n=tq^3`$ tuple ports for the fixed Index alphabet $`q=2^{32784}`$. Every member of $A$ has weight $t$. The monotone minimum $M$ satisfies $`\log_2(M+1)=\Omega(t)`$. A size $M$ separator gives a full-product rectangle DAG with at most $`2M+1`$ physical vertices, each leaf giving a fixed differing port and thus a defective vertex. Use the [source inequalities](../tickets/l2-host/proof.md#source-theorem-and-its-price), conditional on McGuire's [fixed Index lifting](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/AllDegrees.lean) and [connected rational degree](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinPC.lean) statements.

For some nonempty weight class $`B_L`$ of $B$ the monotone minimum against $A$ has $`M_L+1\ge(M+1)/(n+1)`$, by conjoining class separators. Necessarily $`L\ge t`$ at large $t$, since otherwise a weight threshold works.

Suppose $`M_L+1\gt(2n+2)(s+1)`$. By [GLOBAL's covering argument](../tickets/l2-same-host/relative.md#uniform-one-sided-tests) there are nonempty $`X\subseteq A`$ and $`Y\subseteq B_L`$ with the following properties for every monotone test of size at most $s$.

1. Rejecting all of $`B_L`$ implies accepting less than a third of $X$.
2. Accepting all of $A$ implies rejecting less than a third of $Y$.

Indeed peel at least a third of the remaining positives whenever possible. Exhaustion would give a separator by OR of at most $`2n+2`$ tests since $`(2/3)^{2n+2}2^n\lt1`$. Take the remaining set. Peel negatives independently and use AND for the other assertion.

## A selector that changes a single host port

Construct one positive substitution $`H(U,V,z)`$ of two source words and a bit. It contains a coherent host assignment whenever $`U\in A`$ and either $`z=1`$ or $`V\in A`$. It lies under a Bob image of weight exactly $`8v`$ whenever $`U\in B`$ or both $`z=0`$ and $`V\in B`$. These statements precede the budget check.

Use [the tuple coefficient construction](joint.md#keep-a-small-set-of-positive-witnesses) for both words. Each local tuple has one binary coefficient forced to zero unless its input port is one. For each edge and address equate the two sums of coefficients using that address. Require the sum at each vertex to be one in the first copy. In the second copy add the **same** extra variable $`\lambda`$ to every vertex sum before requiring one. Permit $`\lambda=1`$ only when $`z=1`$, at a single unary test. All equations are binary field equations. Use trivalent equality trees to copy coefficients and the extra variable, binary addition trees and unary pins. This gives a simple subcubic system of size $`O_q(t)`$ including edges, subdividing repeated edges where necessary.

On a positive choose coherent coefficients, with $`\lambda=0`$ if $`z=0`$. If $`z=1`$, use $`\lambda=1`$ and zero coefficients in the second copy. In either negative case a required copy has all vertex sums one and is inconsistent. Multiply the enabled tuple equations of its Bob tables by the coefficients and sum. Edge-address sums cancel the left side while the charge sum is odd.

Use [the spaced routing and half-row proof](joint.md#force-every-negative-witness-to-have-half-full-rows) unchanged, including on the new equality tree. In detail, replace each triple equality by three taps on a triangle. Space all degree-three centers at distance at least three using [ESCAPE's routing](../tickets/l2-escape/spacing.md). Add even parity on spare edges with neither endpoint a tap at every nontap. There is at least one such incidence there by spacing and degree four. Positives extend by zero on unused edges. In a contradiction sum each triple equality has zero or two selected incidences. Select the entire triangle in the first case and omit only the edge joining the selected ends in the second. Copy the incidences along paths, then add every spare parity equation. This gives a nonzero local mask at every vertex, matched on edges and with odd total right side. A spanning tree corrects the offsets to the given odd host charge. The resulting single Bob image contains every admissible tuple and has eight tuples per row.

Use $`m=\lceil7v/r\rceil`$ disjoint copies of the whole routed guest in one application of [Chuzhoy and Nimavat, Theorem 1.1](https://arxiv.org/pdf/1901.09349v2#page=3). The size including spacing amplification is at most $`C_q mt`$ vertices plus edges. Choose $t$ the largest multiple of six below $`c_\alpha v/(C_q m\log_2 v)`$ for a sufficiently small constant. Thus $`t=\Theta_\alpha(r/\log_2 v)`$ above threshold. Retain a copy occupying $`h\le v/m\le r/7`$ host vertices including path interiors. Discard the others before defining spare edges.

At ordinary occupied vertices enable all locally admissible tuples. There are between one and eight because the fixed local equations are consistent and have positive rank. At each variable unary test keep just the all-zero tuple and, gated by its input bit, the tuple with the wire one and spares zero. These suffice for the positive choices and retain the negative cover. Each input port and the selector occur exactly once. At unoccupied vertices keep any fixed one through eight allowed tuples including zero.

## One padding choice for all tests

At $`U\in A,V\in B_L,z=0`$ the weight on the occupied part is a constant $`h_0`$ between $h$ and $`8h`$. Exterior weights fill the integer interval from $`v-h`$ to $`8(v-h)`$. Choose a total $w$ in

```math
[h_0+v-h,\ h_0+8(v-h)]\ \cap\ [8v-b,\ v+a-1].
```

This is possible since $`h_0-h\le7h\le a-1`$, $`8h-h_0\le7h\le b`$ and $`a+b\ge7v+1`$. Fix that exterior once. For $`U\in A,V\in B_L`$ the four tests now have the following guarantees.

| Input | Weight | Required answer |
|---|---|---|
| $`x=H(U,V,1)`$ | $`w+1`$ | accept |
| $`y=H(U,V,0)`$ | $w$ | reject |
| $`H(U',V,1)`$ for $`U'\in B_L`$ | $`w+1+L-t`$ | reject |
| $`H(U,V',0)`$ for $`V'\in A`$ | $`w-L+t`$ | accept |

The negative weights are at least $`8v-b`$ inside their half-row covers, and the positive weights at most $`v+a`$ above coherent assignments. No other pairs are needed.

Cut the NOT to write the answer as $`F(\mathrm{input},\neg g)`$ with monotone producer $g$ and monotone continuations $`F_0\le F_1`$, each of size at most $s$. This also covers zero NOTs by ignoring the cut bit. Since $`y\le x`$, **either** $`F_0(x)=1`$ **or** $`F_1(y)=0`$. Otherwise acceptance at $x$ forces $`g(x)=0`$, so $`g(y)=0`$ and the circuit accepts $y$.

Choose independent uniform $`U\in X,V\in Y`$. For each fixed $V$, $`F_0(x)`$ as a function of the first word rejects all of $`B_L`$ by the third test. Its probability of one is below a third. For each fixed $U$, $`F_1(y)`$ as a function of the second word accepts all of $A$ by the fourth test. Its probability of zero is below a third. Substitution costs no gates. The union cannot cover every pair. Thus $`M_L+1\le(2n+2)(s+1)`$, proving the claim.

**Limits.** [Finite checks](one-port.py) cover 49,840 weight cases, 1,136 guard cases and all ordered Boolean cut values, including a failure when the producer decreases. [Local checks](joint.py) concern masks and trimming. These support a hand argument with external premises. Independent review, priority, smaller marginal budgets and additional NOTs remain open.
