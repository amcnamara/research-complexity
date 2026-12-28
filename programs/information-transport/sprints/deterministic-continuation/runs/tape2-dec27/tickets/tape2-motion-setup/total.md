# When the budget starts from blank

Keep [the construction and conventions](setup.md#statement-and-conventions) and the [parent reduction](https://github.com/amcnamara/research-complexity/blob/673770eb290987bfbacc62fc8c4970fff38cffc5/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-budget/transfer.md#the-exact-price-of-prescribing-the-future-as-a-reduction). Let $`E_M(w)`$ be the total number of steps of the normalized decider on $Fw$, through halt. In estimates on $Fz$ abbreviate
```math
U=U_M(B),\qquad P^-=P_M(z),\qquad T^-=T_M(z).
```
Recall that $U$ counts steps and the other two quantities count work moves. At the permanent marker, a maximal sequence of stationary steps on a halting run has length bounded by a machine constant. A repeated pair of state and scanned symbol would loop. Up to arrival the analogous bound holds **between** work moves or input advances. Consequently
```math
U+P^-+T^-\ \le\ E_M(z)\ \le\ O_M(U+B+P^-+T^-).
```
The estimates include transitions advancing and moving together only once in the actual time. The same upper bounds apply to total moves. For a comparison in the other direction the full count of moves plus $2B+1$ also bounds total steps up to a fixed factor.

## Two places to run the preparation

The [first construction](setup.md) has exactly the parent marker bounds and predictable total cost. Write
```math
G_M=Bn+\sum_{i=0}^{n-1}(i+1)U_M(2^i).
```
For every nonzero planting and each covered genuine negative it gives
```math
E_L(y)=O_M(G_M+BZ),\qquad
E_L(z)=O_M(G_M+K(B+P^-)+T^-).
```
This is one uniform decider. In particular a machine with $`U_M(B)=O(B)`$ at all large powers has $`G_M=O_M(Bn)=o(BZ)`$.

There is also a **second decider** $R$ with the same layout, read, and absence of future passages and with
```math
\begin{aligned}
U_R(B)&=O_M(Bn),\\[0pt]
E_R(y)&=O_M(BZ),\\[0pt]
T_R(z)&\le T^-+O_M\big(nU+K(B+P^-)\big),\\[0pt]
E_R(z)&=O_M\big(nU+K(B+P^-)+T^-\big).
\end{aligned}                                                     \qquad (1)
```
These bounds require no regular growth hypothesis on the sequence of prefix times. The extra $nU$ in the marker estimate is real in the accounting. When $`U=O(BK/n)`$ it is absorbed by the parent marker bound. This includes every fixed polylogarithmic factor over a linear prefix.

Indeed, prepare just the trial arrays and fixed fold from blank. Omit both virtual executions at **every** trial. Accept the nonzero planting by the same exact-fit test. On a covered NO, after retiring the data and transporting its exact archive to the fold, leave the archive **stationary** on separate tracks. The exponent and hence a counter for $B$ are available there from the trial and archive. With the actual marker held, do [the two synthetic zero executions](setup.md#two-executions-while-holding-the-same-zero) just **once**, for $B$. All simulated work and counter tracks on this side started blank, with the physical fold marked. The mark for the furthest site applies only to these tracks. Sweeps ignore the saved archive, including on their return. They stay entirely on the side beyond the data and end at the archive with the required folded image. Cost $`O_M(nU)`$. Resume the exact parent simulation with the true suffix. No long image is copied and the virtual marker work runs with precisely its old move count. The full-domain fallback is unaffected. The $`O(Bn)`$ setup and linear read fit the displayed totals since $`n=o(Z)`$.

One execution keeps the post-marker price unchanged for arbitrary prefix costs. The other improves the total accounting for arbitrary costs by moving a specified part of the work onto the actual rejection. Combining their separate minima as though achieved on the same run would be unwarranted.

## Implications for the shared law

Fix a single pairing before the decider. Use the original field seed marginal, genuine negatives within $33Z$, $`K=\Theta(Zn)`$ in general and $`K=\Theta(Z)`$ for the [chunk-supported law](https://github.com/amcnamara/research-complexity/blob/673770eb290987bfbacc62fc8c4970fff38cffc5/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-budget/archive.md#statement). Keep the [timing guarantees](https://github.com/amcnamara/research-complexity/blob/8430f286abcce52d07dc53e799b6b7fc7bf006c8/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-timing/direction.md#quantifiers). In particular the two $`\Omega(B\sqrt S)`$ movement requirements refer to runs **from the real cut** even when we also measure total time. With
```math
t=\lfloor Q/\sqrt n\rfloor,\qquad H=Q\lfloor Q/t\rfloor,
```
all implications below are for each fixed decider and cap, for all large lengths, outside original mass $`2^{-\Omega(H)}`$. No conditional probability given a cheap read is used. These quantifiers permit the pairing to be noncomputable.

For a price $J$ with $`BK=o(J)`$, consider the **total alternative**. On $`P_M(y)\le AB`$ for fixed positive $A$, require the timing collection with the direction strictly after its edits, or $`\max(E_M(y),E_M(z))=\Omega(J)`$. The future part keeps the common bounded blocks, common differences and edits, and the $`\Omega(H)`$ later passages, excluding the editing step. Since $`B=o(J)`$, counting total work moves gives the same asymptotic alternative. In particular preparation cannot be treated as free.

**Necessary condition with no read or preparation bound.** If the total alternative holds for every decider, then for **every** original $M$,
```math
nU_M(B)+K P_M(z)+T_M(z)=\Omega(J).                             \qquad (2)
```
It even suffices to assume the alternative for deciders with $`O(Bn)`$ setup. To see this, apply it to $R$ from (1), selecting the fixed packing for the cap. The all-zero planting has probability at most $`2^{-H/2}`$ by the [parent count](https://github.com/amcnamara/research-complexity/blob/673770eb290987bfbacc62fc8c4970fff38cffc5/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-budget/transfer.md#exact-scope-and-costs). Off this set the read is cheap and no bounded block meeting a marker difference can have even one complete passage after an edit there. For large $n$ every such edit is within distance less than $m$ of the differences and its own left edge has no later crossing. The compiled YES has **halted** within $`O_M(BZ)=o(J)`$ total steps. Therefore the compiled NO pays the total price. Apply (1) and absorb the $BK$ term. This argument does not need matched reads of $M$.

In particular if $`U_M(B)=o(J/n)`$ and the original NO read is linear, the original NO return must cost $`\Omega(J)`$ moves. For a linear NO read and completely unrestricted $U$ the conclusion about the original total from this calculation is $`E_M(z)=\Omega(J/n)`$. Without even a read cap (2) implies $`E_M(z)=\Omega(J/K)`$. Conversely a pure NO total bound at price $J$ for all linear NO readers implies the total alternative using matched reads. The factor $n$ on arbitrary preparation in (2) prevents claiming an exact equivalence at the same price by these two unrestricted implications.

**Exact equivalence in a common preparation class.** Restrict both assertions to the same class of exact deciders. Require that it contains all machines with $`O(Bn)`$ zero-prefix setup and that every member has $`U_M(B)=o(J/n)`$. For example take $`U_M(B)=O(Bn)`$, $`U_M(B)=O(BK/n)`$, or allow any fixed power of $n$ over linear time. With matched reads the total alternative is then equivalent to
```math
P_M(z)\le AB\quad\Longrightarrow\quad T_M(z)=\Omega(J)
```
for all such machines and fixed caps. Necessity follows from (2). For sufficiency use equality of the two reads on the cheap YES event and the pure rejection lower bound. Only finitely many exceptional events are united for each fixed machine. In this class (2) for **all** original machines is also equivalent, by the same two implications. This argument cannot impose a strictly linear setup cap on the **compiled** machine. [The gap count](clock.md) explains the obstruction for this layout.

The prices include $`B^2`$, $`B^2/\log B`$, and $`B^{1+\rho}`$ for fixed $`\mu\lt\rho\lt1`$. On the chunk-supported law any price growing faster than $BZ$ suffices. The earlier [clipped sum](../tape2-motion-budget/comparison.md#one-actual-yes) already forces order $BZ$ from the YES for a linear read. Equation (1) attains this order as an upper bound even from blank on every nonzero planting. None of these implications proves an unconditional quadratic NO bound.

## Conditional scale check

Under the external premise $P=NP$, the [SCALE comparison](https://github.com/amcnamara/research-complexity/blob/711955174ba320ab0b79f6cab729cf58eec7528c/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-scale/suffix.md) supplies an exact decider of time $`O_\mu(NS^d)`$ on valid lengths for fixed $d$ chosen before a sufficiently small rational $\mu$. Agreement on the zeros gives $`U_M(B)=O_\mu(NS^d)`$ by extending to one such valid table. Applying (1), both compiled totals are at most
```math
O_\mu(B S^{d+1} n^2)
```
even in the scattered case. Thus at any fixed $`0\lt\rho\lt1`$ and $`(d+1)\mu\lt\rho`$, both totals are $`o(B^{1+\rho})`$. This checks the parent's conditional comparison **with setup included**. The premise is external. There is no unconditional class separation, improved decision algorithm or new priority claim. A guessed accepting branch supplies neither the exact rejection nor the deterministic agreement used here.
