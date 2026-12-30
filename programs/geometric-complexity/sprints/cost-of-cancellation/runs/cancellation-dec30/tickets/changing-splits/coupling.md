# A linear cost can meet both lists of numerical demands

**COVER · adverse case.** We can supply all the lower bounds on support drops in [Flags](flags.md) at `7b81ea42ac00f5063456c3135e232daeab9b4a54` and Section 4 of [Walls](walls.md) at `36a5ca00698832aeea353129ad5d1f99659a02c5` with a single addition of cost $`O(D)`$. This includes every tested split and every listed direction at once. It does **not** give the required equalities on payments. We exhibit one pair of actual columns violating them on the same example.

Use the original $`C_n+Q_0=R_0`$ with any budgets. Take both the positive and negative pair simplices from those notes with a common scale $`M\ge1`$, which can also exceed $`\mathrm{diam}_1 Q_0`$. Put $`N=\binom n2`$. Each simplex costs $N+1$. The following two pieces form one more addition. Use all four summands on both sides. For any face and its specified refinement the support drop in a further direction adds over summands and is always nonnegative. When taking a sequence choose each later perturbation sufficiently small for all the finitely many summands.

## 1. All the nested tests

Use variables $`0\le t_e\le1`$ and $`0\le u_e\le M\sum_c t_c`$ on **all** pairs, with output

```math
                 \sum_{e=ij} t_e\left(e_{ij}+(e_i+e_j)/3\right)
                               +\sum_{e=ij} u_e e_{ij}.                         \qquad (1)
```

Here $`e_i,e_{ij}`$ are coordinate vectors. This costs $4N$ inequalities.

At a primary of Flags (1) the single prices on $B$ are three and the pair prices inside $B$ are minus two, with a further negative penalty on the deleted pairs. Thus all $`u_e`$ on outside pairs must be zero. All others range up to the common upper bound. For $`t_e`$ the price is zero on remaining outside pairs, strictly negative on deleted pairs, one on crossing pairs and zero on free pairs. In particular the winning face fixes the deleted variables at zero and crossing variables at one.

At any further $z$ on free pairs all the $`u_e`$ with positive price may be taken at their upper limits, all others zero. Increasing a remaining outside $`t_e`$ by one can only help and gains exactly $`M\sum_c[z_c]_+`$. Hence the support drop from **each** deletion equals that amount, whatever the behavior on the free $`t_e`$. It dominates both the demand $p-c$ of the two-group test and the larger-scale demand $`M(\sum_c[z_c]_+-\max_c[z_c]_+)`$ of the positive simplex test. This supplies the bounds even with zero repeated mass on the left of those inequalities. It makes no assertion that such payments exist.

## 2. Every all-ones wall with positive pair prices

Use variables

```math
 0\le y_i\le1,\quad 0\le l_i\le\min(y_i,1-y_i),\quad
 0\le v_{ij}\le\min(y_i,y_j),\quad 0\le u_{ij}\le M\sum_k l_k.
```

Output $`y_i`$ and $`v_{ij}-u_{ij}`$. This costs $5n+5N$. The **total** additional budget including (1) and both simplices is at most $5n+11N+2$ per supplied lift.

Let $a$ on $B$ have strictly positive pair prices inside $B$ and expose precisely the zero and one outside words. Take both small refinements of Section 4 of Walls, preserving the signs. At all three primaries the best pairs inside $B$ require $`v_{ij}=\min(y_i,y_j)`$ and $`u_{ij}=0`$. At given singles the resulting outside vector is a convex combination of target words. Indeed it is the average of the threshold words $`x_i(t)=[t\le y_i]`$ for $t$ uniform in $`[0,1]`$. This identity merely proves containment and uses no randomness in the formulation. The winning threshold words must be optimal almost everywhere. Thus at the tie all outside singles share a common value $`\lambda`$ ranging over $`[0,1]`$. At either refinement they are fixed at the respective endpoint.

Price two distinct free pairs at minus one as in Walls. Take their $`v_{ij}=0`$ and both $`u_{ij}`$ maximal. The free singles can be one half and all the $`l_k`$ as large as allowed. At the tie the best $`\lambda`$ is one half. At either endpoint the outside $`l_i`$ vanish. The support drop is exactly $`M|B|`$, supplying the whole right side of Walls (5) before any credit for the old pair. This works even with the same block for all $B$. The calculation concerns that sign pattern and those directions only. It does not ensure Walls (1) for general outside edges.

## 3. Actual payments still fail

Start with $`Q_0=0`$ and $`R_0=C_n`$, with available simplex budget $`2^n`$. Take any tested $B$ with $`h\in B`$ and at least three free labels. Use primary $`e_h`$ and a row $z$ pricing two different free pairs at **plus** one. In (1) take every $`t_e=1`$ and all $`u_e`$ maximal. In the second piece take all singles and $`v_{ij}`$ equal to one and $`l_i,u_{ij}`$ zero. Both choices maximize both prices separately. Use zero on the negative simplex. Take target outside word zero and all free bits one. For the positive simplex use zero and the two positive $M$-axis points in turn.

The three sums are separated for this split at $`e_h`$ with identical outside total. On the actual row $z$ their slacks are $`M,0,0`$ because all other terms, including the target, maximize $z$. The two endpoint payment vectors therefore vanish, while their required distance is $2M$. Every positive decrease from the base is repeated. This failure is independent of the choice of factorization, with contributions measured on the final pair. A body can pass both lists of numerical demands at linear added cost and still fail even an individual separated pair.

For simultaneous absorption one must control the support available to a **whole family of actual sums**, including movements introduced by the new pieces themselves. Lower bounds on the sizes of selected face losses in isolation miss this condition.

## 4. Checks of both notes

[Exact arithmetic](flags.py) checks 1,080 ordered deletions, 625 support differences, 120,000 threshold scores, 6,561 repeated mass bounds and 1,050 endpoint conflicts. [Lean](Flags.lean) checks the repeated mass inequality, telescoping, two-group identity and the two scalar height estimates with axioms contained in `propext`, `Classical.choice` and `Quot.sound`. Face and column choices, separation and the uniform size analysis are by hand.

```sh
t=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/changing-splits
python3 -B "$t/flags.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j1 --trust=0 -DwarningAsError=true "../$t/Flags.lean")
```
