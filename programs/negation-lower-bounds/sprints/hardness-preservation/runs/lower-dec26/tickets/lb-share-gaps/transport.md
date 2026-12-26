# Moving layer errors with constant graph answers

Use [the active K3 convention](https://github.com/amcnamara/research-complexity/blob/d663d5f3f4f107201ff0c71054ae9a4808260821/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-cutoffs/result.md#the-simultaneous-witness). One tree word changing from constant rejection to constant acceptance contributes $`z^h(1+z)^Q`$ to the count polynomial by total weight, where $h$ is its tree weight. It contributes the same to each tree coordinate it contains. It makes no change in any graph pivotal count. This gives a way to move signed errors from weights where graph cutoffs are scarce to weights where we can adjust the answer at a single graph count. The size of the necessary changes matters in both places.

## Interpolation lemma

Take integers $`0\le j\lt y_1\lt \cdots\lt y_Q\le N=r+Q`$. Write
```math
L_i(j)=\prod_{k\ne i}\frac{j-y_k}{y_i-y_k},\qquad R_j(z)=\sum_i (-1)^{y_i-j}L_i(j)z^{y_i}.
```
Then
```math
z^j=(1+z)^Q A_j(z)+R_j(z) \qquad (1)
```
for a rational polynomial $`A_j`$ supported from $j$ through $`y_Q-Q`$. Its coefficients are integers below $`y_1`$ and obey
```math
0\le (-1)^{h-j}[z^h] A_j(z)\le \min\left\{\binom{Q+h-j-1}{h-j},\,\frac{\prod_i(y_i-j)}{Q!}\right\}\quad (h\ge j). \qquad (2)
```

Indeed after substituting $`z=-t`$ and multiplying by $`(-1)^j`$ the numerator of the quotient is the error interpolating $`x\mapsto t^x`$ at $j$ using the nodes $`y_i`$. By Lagrange interpolation its derivatives in $t$ of orders below $Q$ vanish at one, since the respective falling factorials of $x$ have degrees below $Q$. The degree, lower support and initial integrality follow by division.

For the product bound, use the classical positive refinement of divided differences, [de Boor, Proposition 23, p. 52](https://arxiv.org/pdf/math/0502036#page=7). Here is the short argument needed. The divided difference of order $q$ on distinct integer nodes $`x_0,\ldots,x_q`$ is the leading coefficient of their interpolation polynomial, hence is the sum of each function value divided by the product of differences from the other nodes. Insert a missing integer $b$ between the extreme nodes $a,c$. The old difference is the convex combination of the new differences omitting $c$ and omitting $a$, with weights $`(b-a)/(c-a)`$ and $`(c-b)/(c-a)`$. This follows by substituting in that sum. Both spans decrease. Iteration reduces to consecutive nodes. On consecutive nodes starting at $l$, the divided difference of $`t^x`$ is $`t^l(t-1)^q/q!`$ by the binomial theorem.

Multiply the divided difference of order $Q$ on $`j,y_1,\ldots,y_Q`$ by $`\prod_i(j-y_i)`$ to obtain the interpolation error. Thus $`(-1)^j A_j(-t)`$ is a nonnegative combination of monomials of total mass $`\prod_i(y_i-j)/Q!`$.

For the other bound put $`f(x)=\binom{Q+h-x-1}{Q-1}`$ for $`x\le h`$ and zero above $h$. Every forward difference of order $`q\le Q-1`$ has sign $`(-1)^q`$ or vanishes. This follows by Pascal's identity, ending with a step function. Refinement gives the same signs on arbitrary increasing integer nodes. In the Newton interpolant of $f$ at $j$ from $`y_1,\ldots,y_Q`$, each term is nonnegative. The divided difference of order $q$ is multiplied by $`\prod_{i=1}^q(j-y_i)`$. Equivalently this expansion follows by adjoining the nodes in order and using the leading coefficient at each step. Extracting $`[t^h]`$ after division by $`(1-t)^Q`$ gives $f(j)$ minus this interpolant. That proves (2).

## How to use the lemma for all the pins

Work with signed deficits (desired minus actual), writing $D$ for counts, $`Y_i`$ for the incidences of tree bit $i$, and $M$ for the sum of graph incidences. Each polynomial is indexed by total ones. Assume the graph-edge pivotal counts already agree at every weight. Subtracting the two pins of each edge shows
```math
M_0=0,\qquad M_{j+1}+M_j=Q D_j,\qquad \sum_i Y_i=zD'-M . \qquad (3)
```
The first recurrence uses the counts of positives containing the edge at weight $`j+1`$ and not containing it at weight $j$. Therefore
```math
(1+z)M=QzD.
```
In particular $D$ is divisible by $`1+z`$. The recurrence bounds $`|M_j|`$ by $Q$ times the sum of the absolute count errors strictly below $j$, or by $Q$ times the sum at and above $j$ by working backwards from $`M_{N+1}=0`$.

Apply (1) to $D$ and to all but **one** of the tree incidence polynomials. For terms near the high end apply (1) to their reversed indices $`N-j`$ and reverse the resulting identity using degree $r$ for $A$ and $N$ for $R$. Use the original signs and original one-incidences also on that end. The unmoved terms go directly into the remainder. Denote the sum of the quotient terms for counts by $A$ and for the indicated incidences by $`B_i`$. Take
```math
B_r=zA'-\sum_{i\lt r}B_i .
```
Thus at each tree rank $h$ the requested incidence corrections sum to $h$ times the count correction. When enough words are available we can implement integral changes of these sizes. First round $A$ and the other $`B_i`$ coefficientwise to nearest integers and then use the displayed definition for $`B_r`$. Below the first receiving node on either end there is no rounding error if the opposite quotient is supported away from that end. A unit rounding error contributes just a shifted binomial row to the remainder.

Modifying constants leaves (3) unchanged as an identity for the new deficits. Hence bounds on the new count remainder give bounds for $M$ by the recurrence and for the remaining incidence by subtraction. There is no requirement that the individual summands of $D$ be divisible by $`1+z`$. Using the recurrence on a single summand could give a spurious long tail.

[Transport.lean](Transport.lean) checks convex propagation for any refinement satisfying the two-child identity, the change of the sum constraint under constant moves and the alternating prefix formula for (3). The divided differences, signs and polynomial interpretation are hand arguments. [transport.py](transport.py) checks (1), (2), the exact mass and initial integrality for 7,800 choices of a source and nodes from thirteen consecutive integer weights.
