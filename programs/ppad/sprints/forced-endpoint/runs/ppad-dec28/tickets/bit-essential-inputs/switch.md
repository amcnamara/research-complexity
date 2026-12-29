# Simultaneous switches with essential records

Keep [the fixed old truth vectors](template.md). We reinstate a bit $r$ of choice at tag one and give several disjoint pairs of rows the option of constraining that same bit. The graph must remain valid even if only one of the two records at a given index can choose its helpers freely.

Use $`u=r`$ and the default flag $`S_f=C(t)`$ throughout. On any mutual pair $`X\to Y`$ the witness $r$ agrees at the two ends and vanishes at tag zero. The comparison block, relays, auxiliary witnesses and tree retain their defaults. The helper names are fixed.

## Which records can vary?

Each ordinary record of $U$ is separately designated eligible or ineligible. This classification can depend on the printer positions. It changes no table.

- An ineligible record uses its own two [parity blocks](template.md#four-independently-addressed-blocks), with unrestricted low digits. Every one of its named arguments remains essential.
- Eligible successor records default to two distinct helpers carrying $t$, eligible predecessors to two distinct helpers carrying zero, one from each half. Their outputs are the same as for the default names in the template.
- An arm uses two distinct old indices $`(i,j)`$ with eligible $`S_i,P_j`$. No old index belongs to two arms. Select the two reciprocal names at $`S_i,P_j`$ to be $`j,i`$ respectively. In each row the other name points to a helper in the opposite half from that reciprocal name. Call the helper values $`A,B`$ respectively. On a mutual edge we need

```math
                   Y_i=\neg(X_j\lor A),\qquad X_j=Y_i\land B .
```

Use one of the following choices for an arm. The two varying digits are in the address of just **one** helper. A square lists the values reached at digit settings $`00,10,01,11`$ in that order.

| Side selected | $A$ | $B$ | $`P_i`$ |
|---|---|---|---|
| Successor | Square $`t,t\oplus r,r,r`$ | $t$ | Ordinary default or ineligible |
| Predecessor | $0$ | Square $`0,r,t\oplus r,t\oplus r`$ | Must be eligible, both names select distinct helpers carrying $t$ |

In the final comparison we use only $00$ (idle), $10$ (require zero) and $11$ (require one). Passing between the active requirements changes one digit. The square is available with any sufficiently large set of free correction positions by the placement argument. The row $`S_j`$ is a default or an ineligible row, never another switch.

## Whole graph, including the two red incidences

At tag zero all offsets and helpers vanish. Every ordinary and relay successor gives one, including every reciprocal row since the other equation forces $`X_j=0`$. All ordinary predecessor outputs are zero. The equations on the special bits therefore give exactly the same source edge as in the template and $`P(0)=0`$. In particular, the many ones on the arrival do not cause a nonzero return.

At tag one let $p$ be one for a predecessor switch and zero for a successor switch. A failed requirement gives $`A=0,B=1`$, which is impossible since $`X_j=\neg X_j`$. An idle or satisfied arm gives $`(A,B)=(1,1)`$ for $`p=0`$ or $`(0,0)`$ for $`p=1`$. In both cases $`X_j=0`$ and $`Y_i=p`$ uniquely.

Write $L$ for the value of $`S_j`$ on the red word and $M$ for the value of a default or ineligible $`P_i`$ on the red word. Default gives zero and the ineligible values are the indicated functions of the address parities. For $`p=1`$ take $M$ arbitrary, since the extra return reads $`t,t`$. Let $`q_X,q_Y`$ be the two colours. The old records now force

```math
  (X_i,X_j)=\bigl(p\lor(q_Y\land M),0\bigr),\qquad
  (Y_i,Y_j)=\bigl(p,q_X\land L\bigr).
```

On the blue-to-red edge, the arrival thus has $`(p,0)`$. On the red-to-blue edge, the departure has $`(p,0)`$ as well. The bits $`L,M`$ can vary independently when supplied by ineligible rows. They occur only at the blue ends. At an unused index the two incidences of the red word both have zero data by the same parity-block calculation. The special coordinates, bank labels and all helper values also agree at the middle. The unused bits in the auxiliary area are forced by their rules. This accounts for every coordinate of an arbitrary putative mutual pair.

Consequently, for **each** permitted value of $r$, the prescribed words give precisely one detached blue–red–blue path. Different $r$ values have disjoint vertices. There are no other incidences. In particular a missing return at $`P_i`$ with $`p=1`$ would force $`X_i=0`$ at the red departure while $`Y_i=1`$ at the red arrival. This is why that extra record is charged.

## A comparison on promised inputs

Keep all arms but two idle. Require $a$ on one and $`1-b'`$ on the other. On the two diagonal settings $`a=b'`$ only the edge from zero survives. In each of the other two settings exactly one witness gives a detached path. Changing the active requirement on one arm alone therefore creates or removes a path. In the direction removing one, the digit alters the selected proposal on **both** detached incidences. Its companion is $`X_j=0`$ for the successor choice or $`Y_i=1`$ for the predecessor choice. No table or other printed position changes.

[Join.lean](Join.lean) verifies the reciprocal equations, the unrestricted blue labels, uniqueness and existence at the shared red vertex, and failure with the extra return replaced by zero. The six reports use at most `propext` and `Quot.sound`. Matching these equations to all printed rows and constructing the simultaneous helper squares are hand arguments.

[switch.py](switch.py) checks $`1{,}408`$ two-arm prints with the same essential truth vectors as [template.py](template.py). It covers all four square corners, both switching sides, both halves and cases using independently addressed rows wherever allowed. Using the two unknown $`X_j`$ bits in addition to the template's four free tail bits, the remaining rows are forced and every mutuality condition is tested. It found $352$ one-edge, $968$ three-edge and $88$ five-edge prints. The last are idle diagnostics. The width proof only invokes correctness on one- and three-edge inputs. In each direction $176$ active changes removed the two detached edges and changed both corresponding proposals. A further $88$ checks moved a detached endpoint using a parity-block name while the two active requirements were held fixed.
