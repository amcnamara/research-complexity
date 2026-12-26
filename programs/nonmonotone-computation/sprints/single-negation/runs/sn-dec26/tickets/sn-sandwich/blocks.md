# Giving the replacement its own NOT gates

The ticket asks for a positive replacement. The [single-block obstruction](explicit.md) also yields a comparison for **increasing** replacements implemented with internal negations. Two blocks suffice to defeat every polynomial-size such replacement with one NOT, while the supplied source still uses one NOT and the decision still has linear positive size.

Use $q,k,r,d$ from the explicit construction. For $`m=2^t`$ blocks and any integer $`t\ge0`$, the input count is $`n=\Theta(mq^2)`$. For every increasing $J$ with $`J\le J_K`$ and $`A\lor J=f`$, the construction has

```math
 s,b,S_0(f)=O(mq^2),\qquad R=O(mq^4),\qquad
 S_t(J)\gt q^{r/20}. \qquad (1)
```

Here $`S_t`$ counts all physical binary gates and unary NOTs, allowing up to $t$ NOTs, unrestricted depth and fan-out, and nonuniform redesign. Constants, inputs and wires are free.

## One source, one language

Take independent data and marker blocks with tests $`P_i,B_i,M_i`$ from [the construction](explicit.md#the-raw-bits-and-the-source). Keep just one selector pair $`u_0,u_1`$ in total. Put

```math
\begin{aligned}
 W&=\bigvee_i P_i M_i,& B&=\bigvee_i B_i,& D&=W(u_0\lor u_1),\\[0pt]
 C&= B\lor u_0u_1,& G&=B\lor u_0,& A&=DC,\\[0pt]
 f&=D(C\lor\neg G)=D(B\lor u_1).
\end{aligned}
```

This pays for the full guard and uses a **single** NOT. For $`D_i=P_i M_i(u_0\lor u_1)`$ take a disjoint producer per block, with one AND reading $`D_i`$ twice. OR their roots. The producer computes exactly $D$. Accept the chosen block proof if it passes its own test from [the single-block language](explicit.md#the-excluded-tests). A complete proof identifies its block even by support alone, since it has at least $d$ markers in that block and none in any other.

The enabled answer is the OR of the individual enabled bits. It implies $`D u_1\le f`$. At a miss $B$ is false, the selector is $`(0,1)`$ and some $`P_i M_i`$ is true. Such a block has a missed positive and supplies acceptance. Thus $`A\lor J_K=f`$ on the full cube. The old covers work inside each block because the OR path contributes no test. There is at most one rectangle per new tree node, and any common selector leaf has just one row even across all consumers. This proves the stated upper costs. The ordinary polynomial tests for rectangle sides and enabled existence are preserved.

## Why the disjoint OR promise is forced

Fix the selector to $`(0,1)`$. In each block prescribe just the following domain.

* A positive is a transversal clique with $d$ occupied marker positions and exactly one value at each, as in the positive distribution of the [separator](separation.md).
* A negative is any excluded word $`Y_p`$ or the all-zero block.

Take any increasing $J$ meeting the two requirements. A single positive block with all other blocks zero is a miss, so $J$ accepts it. By monotonicity it accepts every tuple containing a positive block, even if the other blocks now make $A$ true. If every block is negative no accepted proof can be enabled. Consequently $J$ agrees with the OR of the prescribed answers on the **entire product domain**. [Blocks.lean](Blocks.lean) checks this implication. The zero block is negative and has no conflict. Neither the individual circuit behavior outside the domain nor agreement with an OR of some fixed total completion is required.

## Extraction and price

This is exactly the hypothesis of the [promise split in the earlier packing proof](https://github.com/amcnamara/research-complexity/blob/2e399568bf49e9774f1a4354faca31b40bea4214/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-pins/packing.md#a-promise-version-of-deleting-negations). It matches the predicted frozen-guard argument. Credit the extraction to that proof and [Cruz, TR26-361, Lemma 1 and Theorem 2](https://eccc.weizmann.ac.il/report/2026/361/download/#page=2) for total disjunctions. The latter gives the sharper last step also used [on fixed slices](https://github.com/amcnamara/research-complexity/blob/d3ffe76aebb199cd07f2a25e024d1acf70a7c82d/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-four-corners/corners.md#what-the-fixed-slices-give).

To see the gate accounting on this domain, let the first NOT read $`g(x,y)`$ on two equal halves. Replace all reads of its output by $z$ in $`H(x,y,z)`$. If some valid losing $x$ makes $`g(x,0)=1`$, this stays true at every $y$, and $`H(x,y,0)`$ works on the second half. Otherwise $`g(x,0)\lor H(x,0,1)`$ works on every valid first half. Indeed a high guard already certifies a win there and a low guard makes the substitution exact. One binary OR suffices, retaining each gate once. For the last NOT, $H$ is positive and $`H(x,0,1)`$ alone suffices in the second case. It dominates the correct answer and agrees on valid losing inputs. The [pinned formal split](https://github.com/amcnamara/research-complexity/blob/2e399568bf49e9774f1a4354faca31b40bea4214/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-pins/Sections.lean) handles the two branches with the optional OR.

With $a$ binary gates and $`j\le t`$ negations we get a positive separator on one block of size at most $`a+\max(j-1,0)\le a+j`$, fixing any unused blocks to zero. The [single-block lower bound](separation.md#counting-each-shared-gate-once) proves (1). The length multiplier $`2^t`$ is paid in full.

## Scale and controls

At $t=r$ along the prime sequence,

```math
 \log_2 n=r+2\log_2 q+O(1),\qquad
 r=\log_2 n-2000\log_2\log_2 n+O(1).
```

Indeed $`\log_2 q=1000\log_2 r+O(1/r)`$ by the floor defining $r$. Thus the price $`1+s+b+R`$ is $`O(n(\log n)^{2000})`$ and the lower bound is $`n^{\Omega(\log\log n)}`$. This gives a superpolynomial obstruction to any increasing replacement below the supplied language even at that allowance. It is a comparison along a sequence of lengths.

* Without the increasing-output requirement the exact miss indicator $`D\land\neg G`$ is a cheap replacement with one NOT. Here $`D=1,G=0`$ implies $`B=u_0=0,u_1=1`$, and conversely every miss has $`D=1,G=0`$. Turning on $`u_0`$ at a miss turns this replacement off.
* With freedom to change the language, accept all proofs using $`u_1`$. Then $`D u_1`$ is already an increasing positive replacement. The very same producer suffices.
* An unrestricted positive decision can also compute $f$ directly. No separation between adjacent decision minima follows from (1).
