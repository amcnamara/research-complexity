# What the attributed separation already implies for real lists

**Attribution decision for the simulation question.** [Göös et al., v3, §2.5(3)](https://arxiv.org/pdf/2205.02168v3#page=10) ask whether unary Nullstellensatz polynomially simulates integer Nullstellensatz on CNFs. [Braulov, Filmus and Smal, v1, Definition 2.1](https://arxiv.org/pdf/2612.37676v1#page=5) call the corresponding cube lists Signed and Weighted Hitting. Their [Theorem 3.4(b,c)](https://arxiv.org/pdf/2612.37676v1#page=12) supplies the strong equivalences with twins. [Theorem 4.1](https://arxiv.org/pdf/2612.37676v1#page=13) reports the strictness of this particular inclusion. The [reference on page 30](https://arxiv.org/pdf/2612.37676v1#page=30) is a 2026 personal communication from Cavalar, Göös, Riazanov, Sofronova and Sokolov. Retire a first-separation claim. The attribution by itself supplies neither a construction nor parameters.

Here is a further deduction. **Conditional on the reported strictness**, one cannot generally replace a short binary integer refutation by a real one of both polynomial support and polynomial mass, even allowing any degree. Thus this qualitative real conclusion is already implicit once one combines two methods. It is important to determine what stronger estimates the reviewed proofs provide. I give the combination explicitly. I have no evidence that the cited communication takes this route.

## Conventions

Use cube indicators with both literal signs, on the original Boolean variables, without proof extensions. A refutation sums weighted refinements of violations to one on every assignment. A refinement must include one full violation. Drop conflicts, remove repetitions and retain one legal source when collecting equal cubes. Write $S$ for the resulting support size, $L$ for the sum of absolute weights, and $U$ for the minimum integer mass on this formula. Repeating a term with unit signs and collecting gives exactly this cost convention, up to the fixed bits per unit in the paper.

## Small integral functions

An **integer-valued function** $P$ may have a real list of $s$ cubes with mass $A$ and maximum width $d$. There is an integer list for it of mass at most
```math
 A+E(s),\qquad E(s)=s^\alpha-s,\qquad \alpha=\log_{3/2}2,
 \qquad\text{and width at most }\lfloor 3d/2\rfloor. \qquad (1)
```
This assertion has no source constraint. Applying it directly to a proof would only yield another representation of the constant one.

**Derivation.** Adapt the minimum-sparsity split of [Braulov, Filmus and Smal, Lemma 3.1](https://arxiv.org/pdf/2612.37676v1#page=10). Their polynomial vanishes on valid assignments and they generate formal side terms. Here the residual takes integer values. At each recursive call remove the integer part of each coefficient toward zero and print those integers on the same cubes. The mass removed pays exactly for this print. The remainder is integer-valued with coefficients of absolute value below one. Collect first if necessary. The function $E$ is nondecreasing on nonnegative integers, so dropping zeros and merging equal cubes can only help.

If only constants remain, print their sum. Otherwise at a variable $x$ write
```math
P=P_*+(1-x)P_0+xP_1
```
for the remainder. If possible choose a variable where some literal part is strictly smaller in term count than the absent part. Use a smallest part as pivot. With absent pivot take the two branches $`P_*+P_0`$ and $`P_*+P_1`$, guarded by $1-x$ and $x$ respectively. With pivot $`P_0`$ take $`P_*+P_0`$ unguarded and $`P_1-P_0`$ guarded by $x$. Interchange the roles for pivot $`P_1`$. Each child takes integer values, since it is a restriction or the difference of two restrictions.

Sort the three term counts as $`a\le b\le c`$. Only the pivot is duplicated, costing at most $a$ extra mass. With $s=a+b+c$ the published power inequality gives
```math
 (a+b)^\alpha+(a+c)^\alpha\le s^\alpha,\qquad
 a+E(a+b)+E(a+c)\le E(s).
```
Indeed the difference of the right and left powers is increasing in $b,c$ and is zero at $b=c=a$. This pays for the children by induction. For a literal pivot the guarded difference has input width at most $d-1$, the unguarded child at most $d$. If no variable admits the strict choice then each remaining variable appears in at least two thirds of the terms. There are at most $3d/2$ active variables, and no split introduces a new one. This proves (1), including the width bound.

For rational input the algorithm takes polynomial bit time for the compressed integer list. At each depth the sum of squared child counts is bounded by the sum of squared parent counts. The depth is bounded by the number of variables. A common denominator divides the product of the input denominators, and all residual sums before truncation have polynomial bit length. Literal indexing and collecting cost polynomial time as well. For arbitrary real data this is an existence result.

## Keeping the sources

Suppose one integer identity has $k$ terms of width at most $D$, and one real identity has $l$ terms of width at most $d$ and mass $R$. They may use entirely different supports. Then
```math
 U\le R+kl+kE(l)+lE(k+1). \qquad (2)
```
A witness has width at most $`\max(D+\lfloor3d/2\rfloor,d+\lfloor3D/2\rfloor)`$.

Use the [rectangular correction](../ge-unary-ratio/ceiling.md#a-rectangular-correction) at `c1d949ce370e6987fb6877a245aff87ab1a46579` without its top-degree grouping. Write the two lists as $`\sum_i w_i G_i=\sum_j r_j H_j=1`$. For nearest integers $`n_{ij}`$ to $`w_i r_j`$, put $`e_{ij}=w_i r_j-n_{ij}`$. The following are integer-valued functions.
```math
\begin{aligned}
T_i&=w_i-\sum_j n_{ij}H_j=\sum_j e_{ij}H_j,\\[0pt]
V_j&=\sum_i n_{ij}G_i=r_j-\sum_i e_{ij}G_i.
\end{aligned}
```
By (1) each row costs at most $`l/2+E(l)`$, each column at most $`|r_j|+k/2+E(k+1)`$. Print their integer realizations in
```math
 \sum_i G_i T_i+\sum_j H_j V_j=1.
```
The cross terms cancel. Every printed product retains its **outside** source on all consistent branches. This proves (2). The previous bound gives a better degree ceiling for equal input degrees, with exponential dependence on degree in its mass estimate. Equation (2) removes that dependence for unrestricted replacements. No rounding of the refutation entries one at a time suffices for this argument.

## Reading the implication

* On any family with $k$ polynomial and $U$ superpolynomial, simultaneous polynomial $l,R$ are impossible. If $`U\ge2^{\Omega(n)}`$, (2) already forces an exponential support or mass tradeoff at some positive exponent in $n$. This preserves no particular leading constant. A small real mass alone, with a long list, does not trigger the test.
* When $`\log_2 U=h^2+O(h\log h)`$ and $`k,R=2^{O(h)}`$, (2) gives only $`\log_2 l\ge h^2/\alpha-O(h\log h)`$. The [joint report](../../reports/2026-12-26-065058-alignment.md) at `1b70b3d7a5c93b84f67181b69f6cd233812e465e` claims leading constant one and a distinct-source requirement. The integer exponent alone would leave these comparisons open.
* Formula (2) is for pointwise lists. For formal twins, [Lemma 3.1 and Theorem 3.4](https://arxiv.org/pdf/2612.37676v1#page=10) give polynomial conversion, without retaining the exact numerical right side. The list on the left of (2) needs no new variables or branching proof rules.

## Checks

[Pivot.lean](Pivot.lean) proves the integrality of differences and a finite-tree budget inequality with a checked square potential. The sharper analytic exponent, width analysis, rectangular use and general conversion are hand arguments. Lean 4.19 with trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. [pivot.py](pivot.py) checks equality on every input of 360 seeded integer-valued functions of two to seven variables, checking the square budget and the width. For two opposing units the rectangle reduces a list of mass above $`2^{120}`$ to mass two on two controls, with input widths five and 53. It checks all six-bit assignments and 500 seeded assignments on 73 bits respectively. These are cancellation tests on easy formulas.

```sh
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-synth-attribution
python3 -B "$d/pivot.py"
cd lean
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/Pivot.lean"
```
