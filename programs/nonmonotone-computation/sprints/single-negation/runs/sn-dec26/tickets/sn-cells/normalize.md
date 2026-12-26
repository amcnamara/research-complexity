# Moving the corrections into the masks

Use the [cell conditions and costs](statement.md#two-universal-assertions). This argument is for one supplied increasing output $f$, without substituting blocks. The positive masks may be redesigned. It applies to raw affine thresholds of either sign.

## A form depending only on the output

We will obtain new positive masks $`P'_i,Q'_j`$ with the same row and column counts and the same thresholds such that everywhere on the original cube

```math
\begin{aligned}
f(x)=1&\ \Longrightarrow\ \exists i,\ P'_i(x)=1,\\[0pt]
f(x)=0&\ \Longrightarrow\ \exists j,\ Q'_j(x)=0,\\[0pt]
P'_i(x)=1,\ Q'_j(x)=0&\ \Longrightarrow\ T_{ij}(x)=1-f(x).
\end{aligned}
\qquad (17)
```

In particular these masks work with **empty** correction lists on every other one-NOT source computing $f$ on the same inputs. On the other source's disagreement set its guard equals $`1-f`$. A change of source in this direction only requires paying for the constructed masks.

### Unordered correction words

Take the union of all high lists and the union of all low lists with $D$ distinct words in total. Use the [two-list comparisons](https://github.com/amcnamara/research-complexity/blob/b871492035f821a02862a4017c1edd9c4b1bcbc2/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-guard-prior/cover.md#a-sufficient-condition) once, globally, to form

```math
L=A\lor\bigvee_w B(x\cap w),\qquad
U=B\land\bigwedge_z A(x\cup z).
```

Here $w$ ranges over low words and $z$ over high words. We have $`A\le L\le f\le U\le B`$ since each new term is the value of $f$ at a subset or superset. Replace **every** mask $X$ by $`L\lor(U\land X)`$. At $`L=1`$ or $`U=0`$ all masks equal the answer. Elsewhere the old coverage applies since we are in $S$. An error of any test on the remaining part of its cell would make either a deletion or an insertion exact at that word and would give $`L=1`$ or $`U=0`$. This proves (17). The new joint cost is at most

```math
V'=V+(D+2)(s-1)+D+2(a+b).
\qquad (18)
```

Indeed use the two frozen copies, one per distinct shifted word, $D$ combining gates and two gates per mask. This includes the case of no corrections. The union is safe because the listed supports certify the guard globally. No bound on repeated uses of the same support is needed. The [previous per-cell formula](https://github.com/amcnamara/research-complexity/blob/8d5ea33795ebe3bda2521db72a8e184f67781e72/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-majority/result.md#using-the-new-comparison-on-each-cell) addressed a different price, the cost per resulting threshold call.

### Ordered rules, local to each cell

We can even allow the [supervisor's ordered corrections](https://github.com/amcnamara/research-complexity/blob/949b16b9cd632925d5af08f661d07bb1d22caa9c/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/reports/ordered.md#sweep-with-two-initial-values). The first matching rule returns one for containment of a specified support or zero for disjointness from a specified support. With no match, return the cell's threshold. Require the resulting value to equal $G$ only on this cell. Individual supports need no global validity. Let $R$ count **all rule occurrences** and $D$ the distinct pairs of rule type and support across the grid. Repetitions of a predicate within a list can be dropped after its first occurrence.

Use the positive branches below for a fixed pair of masks $P,Q$.

```math
A_{ij}=A\lor(B\land Q),\qquad
B_{ij}=A\lor(B\land(Q\lor P)).
```

They differ precisely on the specified cell. Switching between them by $G$ gives the increasing bit

```math
f_{ij}=A\lor\big(B\land (Q\lor(P\land f))\big).
```

The two initial values for the reverse sweep are $`A_{ij},B_{ij}`$. For a one rule on $z$, AND both values with $`A_{ij}(x\cup z)`$. For a zero rule on $w$, OR both values with $`B_{ij}(x\setminus w)`$. Let the final pair be $`L_{ij},U_{ij}`$. The exact guarantee we use is

```math
A_{ij}\le L_{ij}\le f_{ij}\le U_{ij}\le B_{ij},\qquad
f_{ij}=L_{ij}\lor(U_{ij}\land\neg T_{ij}).
\qquad (19)
```

To see this, the two values stay ordered and between the initial bounds by positivity of the branches. Track the value selected by the terminal test throughout. Each matching rule forces that value to the corresponding original branch at $x$. At the earliest match it therefore becomes correct. Without any match it starts correct. At an earlier one rule, if $`f_{ij}(x)=1`$, the enlarged word is true. No preceding zero rule can have started matching under enlargement, so at the enlarged word the first matching rule returns one. There $`A_{ij}`$ is one, whether the branches agree or differ. The update preserves truth. At an earlier zero rule, if $`f_{ij}(x)=0`$, the reduced word is false. No preceding one rule can have started matching under reduction, and $`B_{ij}`$ is zero there. This preserves falsity. These arguments apply to every rule before the earliest match or to all rules if none match. They use no monotonicity of the terminal test.

Now set

```math
P'_i=\bigwedge_j U_{ij},\qquad Q'_j=\bigvee_i L_{ij}.
```

Each true word has an entire row of ones in $`(f_{ij})`$, using the original coverage on $S$ or $`A=1`$. Likewise each false word has a column of zeros. Thus the new masks cover. If $`P'_i=1,Q'_j=0`$, then $`U_{ij}=1,L_{ij}=0`$. By (19) the original branches there differ. We are in that very cell and $`f=f_{ij}=1-T_{ij}`$, proving (17).

Use one copy of the whole positive mask and frozen-branch network at the input and at each distinct shift. Each original masked pair takes at most five gates, each shifted value at most three, each rule two updates and the final row and column aggregates at most $`2ab`$ gates. Thus a joint bound is

```math
V'=(D+1)\big(V+2(s-1)\big)+7ab+5R.
\qquad (20)
```

The ordered-versus-unordered gap for one **fixed** cell can therefore disappear when masks may change. In fact the number of masks on each side need not increase. This does not contradict the fixed-cell example, where the tests must handle all of the old cell. The changed masks may read many additional inputs, including complementary bits on the [paired slice](pairs.md#certificates-chosen-at-the-input).

## Consequences

For (17) the parallel increasing signals can be taken to be

```math
H_{ij}=Q'_j\lor(P'_i\land\neg T_{ij})=Q'_j\lor(P'_i\land f).
```

The second identity follows on the overlap by (17) and on its complement because either $`Q'_j=1`$ or $`P'_i=0`$. Thus every signal is increasing on the whole cube. We have $`f=\bigvee_i\bigwedge_j H_{ij}`$, by the full accepting row and full rejecting column. The joint positive branch network needs at most $`V'+ab`$ gates, the outer circuit $`ab-1`$, and the number of signals is $ab$. No implementation of the tests themselves is charged **in this stronger lower-bound model**.

* For one cell (17) is exactly a raw threshold representation with positive branches. Its masks satisfy $`Q'_1\le f\le P'_1`$. Conversely the ordered positive branches of such a representation give the masks in reverse order. For nonnegative integral tests of small total weight the [paid projection](https://github.com/amcnamara/research-complexity/blob/8d5ea33795ebe3bda2521db72a8e184f67781e72/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-majority/controls.md#making-one-integer-threshold-into-a-full-majority) still turns each signal into a raw-majority call. The simple branch descriptions here do not by themselves delete such a NOT.
* By [the substitution bound (1)](statement.md#quantitative-claim), universal polynomial ordered corrections, universal polynomial unordered corrections and universal polynomial systems (17) are **all equivalent** to polynomial positive deletion. This remains true if a new one-NOT source for the same output is allowed at polynomially bounded cost before looking for the grid. Apply the construction to the **substituted** output, normalize whichever source was chosen and use (1). The converse uses $`P'_1=Q'_1=f`$. Thus one cannot assume inexpensive corrections on all instances as a shortcut to proving deletion.
* On the [conditional family in (12)](price.md#3-a-near-quadratic-obstruction), every system (17) has $`V'+ab\ge s^{2-o(1)}`$, with $s$ now the family's size parameter. For any new supplied source of size $u$ on the same inputs, (18) gives $`V+ab+(D+2)u\ge s^{2-o(1)}`$ for globally valid unordered corrections. Equation (20) gives $`(D+1)(V+u)+ab+R\ge s^{2-o(1)}`$ for ordered rules. For the particular padded source, [avoidance (8)](price.md#1-avoiding-every-listed-support) gives a stronger unordered bound without a factor for the lists. That avoidance need not apply after changing the guard.
