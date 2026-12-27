# Paying for one incident pair at a time

**RANDOM · saving · candidate.** An input can be removed from the exceptional graph if one can supply a suitable second word to one list's comparison. A single signal can remove many inputs, even if they have different neighbors and unbounded total degree. Here is a sufficient condition in the exact total model, with a separate accounting for the parts of the comparison that can be shared.

## Inputs

Use [the previous conventions](https://github.com/amcnamara/research-complexity/blob/d4158805d5f1079d32e1be03c173b8278062ac2a/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-total-price/result.md#decision-for-the-exact-total-bit). For an increasing nonconstant $h$ on $m$ bits, let $`Y,Z`$ be its minimal winners and maximal losers. Count every binary AND and OR and every unary NOT once, including input complements. Inputs, constants, wires, arbitrary fan-out and depth are free. Use nonuniform circuits, with one exact final output. Set $`M=S_0(h)`$, $`a=S_1(h)+1`$ and $`d=m+1`$. Thus $`S_j`$ minimizes size with at most $j$ NOTs.

Fix $`t\ge1`$ lists of positive tests $`P_{ij}`$ with weights $`w_{ij}\ge0`$ satisfying, for $`y\in Y,z\in Z`$,

```math
\begin{aligned}
g_i(y,z)&=\sum_j w_{ij}(P_{ij}(y)-P_{ij}(z))\ge1,\\[0pt]
B_i(y,z)&=\sum_j w_{ij}(1-P_{ij}(y))P_{ij}(z),\\[0pt]
T_i&=\sum_j w_{ij}(a+S_0(P_{ij})),\qquad T=(1+b)\sum_i T_i .
\end{aligned}
```

Take $`b\ge1`$. Put an edge of index $i$ at $`(y,z)`$ if $`B_i\le b g_i`$. Edges can have several indices. Write $R$ for the maximum minimum positive gate count to accept one side and reject the other on any nonempty product of winners and losers without edges, zero if there is none. A separator can use arbitrary new gates on the raw inputs. The statements also hold on prescribed sets $`Y,Z`$ with $M$ their separator price and any fixed $`a\ge1`$.

## The two signals

Use any maps $v$ from the cube to itself for which $`x\mapsto\overline{v(x)}`$ is computed by positive gates on $x$. The bar means bitwise complement. The map $v$ is an object in the description. The circuit produces only the indicated positive vector, and the cost of that vector counts.

* A map used at the **winner** end must send every loser above or equal to some winner. It can remove a winner $y$ for list $i$ whenever $`v(y)\le z`$ for **one** neighbor $z$ of index $i$.
* A map used at the **loser** end must send every winner below or equal to some loser. It can remove a loser $z$ for list $i$ whenever $`v(z)\ge y`$ for **one** neighbor $y$ of index $i$.

These validity conditions refer to the whole two sides, including inputs subsequently removed. For the total problem the first condition just requires $`h(v(z))=1`$ on $Z$, and the second $`h(v(y))=0`$ on $Y$. No behavior is imposed on incomparable pairs beyond the given conditions. One map can be used at either or both ends if valid there.

Take $`k_i`$ such uses for index $i$, and let $G$ pay for the joint positive DAG producing all their vectors, counting a repeated wire only once. Let $D$ bound the number of remaining neighbors per remaining loser **after all covered endpoints have been removed**. Use $`D=0`$ for no remaining edge. The following bound holds with an absolute constant.

```math
M\le G+O\left(d^3(1+b)\sum_i k_i T_i + d^4(D+1)(R+1)\right).
\qquad (1)
```

The $D$ in (1) counts distinct neighbors, without multiplicity. One may instead use a bound on remaining winner degree by dualizing. Maps can depend on all the given lists. They are chosen in the description of one circuit and never chosen afresh at evaluation.

### Why real lists allow this substitution

We can suppose $`T\lt 2^m`$ when seeking an improvement over [the direct bound](https://github.com/amcnamara/research-complexity/blob/d4158805d5f1079d32e1be03c173b8278062ac2a/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-total-price/bound.md#charging-the-degree). For (1) itself, if any used $`(1+b)T_i\ge2^m`$, the direct bound $`M\le2(2^m-1)`$ suffices. Hence for each used list take the [positive two-word comparison (6)](https://github.com/amcnamara/research-complexity/blob/d4158805d5f1079d32e1be03c173b8278062ac2a/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-total-price/comparison.md#a-single-circuit-comparing-two-words) separately. Its price is $`O(d^3(1+b)T_i)`$. Writing its monotone circuit as $`C_i`$ on two formal groups of inputs, it satisfies

```math
C_i(y,\bar z)=1\ \text{on every edge of index }i,\qquad
C_i(z,\bar y)=0\ \text{on the entire reverse product}.
\qquad (2)
```

Use the following one-output circuits at the two ends, with $`C_i^*`$ obtained by swapping AND with OR and zero with one.

```math
A_{i,v}(x)=C_i(x,\overline{v(x)}),\qquad
E_{i,v}(x)=C_i^*(\overline{v(x)},x)=1-C_i(v(x),\bar x).
\qquad (3)
```

At a covered winner, $`A_{i,v}=1`$ by the first part of (2) and monotonicity. At any loser, $`A_{i,v}=0`$ by the second part and validity. Dually, $`E_{i,v}=0`$ at a covered loser and $`E_{i,v}=1`$ at every winner. No raw NOT is paid or used in (3). Duality is implemented on the gate list.

Use [the bounded-degree estimate (3)](https://github.com/amcnamara/research-complexity/blob/d4158805d5f1079d32e1be03c173b8278062ac2a/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-total-price/bound.md#separating-with-bounded-degree-on-just-one-side) to handle all remaining points. Its product queries avoid every original edge because they are entirely within the remaining sets. For zero degree use one separator and for an empty side a constant. OR the winner corrections into that answer and AND all the loser corrections. A correct answer cannot be spoiled, proving (1). If incidence alone is given, a rail can strictly order every edge of a matching and still activate on other reversed pairs. The second half of (2) is the first step requiring extra information.

## A finer charge with common wires

For the same sample used by (2), the test outputs $`P_{ij}(x)`$ are common to **all** uses of list $i$. To state what else can be shared, for each $`i,j`$ let $`c_{ij}`$ bound the additional binary gates to produce jointly

```math
\left(1-P_{ij}(v(x))\right)_{v\ \mathrm{used\ with}\ i}
```

from the paid vector wires, the raw inputs and a copy of $`P_{ij}(x)`$. A possible choice is $`k_i S_0(P_{ij})`$ by duality. A cheaper joint computation is allowed. Put

```math
J=(1+b)\sum_{i:\,k_i\gt0}\sum_j w_{ij}(c_{ij}+k_i).
```

An alternative to (1) is

```math
M\le G+O\left(d^3(T+J)+d^4(D+1)(R+1)\right).
\qquad (4)
```

Indeed each draw in the [signed disagreement test](https://github.com/amcnamara/research-complexity/blob/d4158805d5f1079d32e1be03c173b8278062ac2a/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-total-price/comparison.md#a-single-circuit-comparing-two-words) uses the same original test output and the corresponding member of the vector above. This works at the loser end too. Dualization swaps which argument supplies the original output, and the dual of the second test circuit is the original test. Fix the samples for a list of mass $`W_i`$ by the proof of (2), using the new per-draw price $`a+S_0(P_{ij})+c_{ij}+k_i`$. There are $`O(d(1+b)W_i)`$ draws with independent indices of probability $`w_{ij}/W_i`$. The probability of any failed comparison is below one quarter. Markov gives simultaneous success at most four times the expected price. The samples need only work on the original pairs. The inequalities at the substituted words follow by monotonicity. Each extra sort costs $`O(d^2)`$ per draw per use. This proves (4), absorbing the output joins. This argument avoids charging the whole source term for each new copy of the comparison.

## Below four thirds

Write $`X=(T+R)/a\ge1`$. Suppose for fixed $`\gamma\in[0,1/3)`$ the remaining degree is at most $`\mathrm{poly}(d)X^\gamma`$ and

```math
G+(1+b)\sum_i k_i T_i\le \mathrm{poly}(d)(T+R)X^\gamma .
\qquad (5)
```

Then (1) gives $`M/a\le\mathrm{poly}(d)X^{1+\gamma}`$. The same holds if $`G+J`$ satisfies the right side by (4). In particular, polynomially many maps **per list** with joint price at most a polynomial times $T$, and polynomial residual degree, give exponent one even if there are superpolynomially many lists. For example, $`v(x)=\overline{\pi(x)}`$ for a coordinate permutation $`\pi`$ needs only free vector wires. The validity condition must still be checked.

As a control on the role of the edge hypothesis, specifying a positive vector equal to the exact answer in every coordinate makes $v$ zero on winners and one on losers. Its joint cost is $M$ if $M$ is the separator price and the vector is prescribed only on the two sides. Existence at an unrestricted cost says nothing about (5). The tests in this argument remain the original ones, including their prices.
