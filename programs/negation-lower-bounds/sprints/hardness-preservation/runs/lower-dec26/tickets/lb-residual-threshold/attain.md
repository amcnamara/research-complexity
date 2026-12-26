# Matching recovery by using every pair of groups

**Claim.** For the [tree-dependent prefix (7)](https://github.com/amcnamara/research-complexity/blob/afb24aa47598bb40fcb46b32885434e721aea98c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-one/tree.md#physical-model-and-the-new-prefix), a legal single query using only constants and wires recovers

```math
r=D/2+Q/(4m)-o(D)
```

whole bottom words with the exact OR objective. This matches the upper bound from [the graph capacity](capacity.md) and the tree charge to within $`o(D)`$ at **all** large lengths. At crossing lengths the attainable count is asymptotic to $D$.

## Sharing the selector role

Use the [single selector and display](https://github.com/amcnamara/research-complexity/blob/afb24aa47598bb40fcb46b32885434e721aea98c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-one/graph.md#the-graph-with-spare-vertices), building on the [selector projection](https://github.com/amcnamara/research-complexity/blob/8566d740546d9d5bfe7312b3cee0c7b141a73901/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-native/review.md#independent-projection-using-a-single-selector) and [matching stars](https://github.com/amcnamara/research-complexity/blob/5d1ccff69f6fcab1de43f0f854a6f3cd1ed408cc/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-density/stars.md). With a permanent division of $z$ active vertices between selectors and data, the edges between the two sides number at most $`z^2/4`$. Here a vertex can serve as selector in some witnesses and as data in others. We use almost half of that square.

Make $m$ groups indexed by $`a\in[m]`$. Each group has $m$ slots indexed by $`s\in[m]`$. Each slot is an independent part containing an inactive choice and $B$ active choices, one for each panel number in $`[B]`$. The panel count is set below. Between distinct slots of one group allow all pairs except active choices with different panels. Between different groups allow all pairs involving at least one inactive choice. For $`a\lt b`$, put on the edge between active choices $`(a,s,u)`$ and $`(b,t,v)`$ the single input bit

```math
x_{a,b,s,u,v,t}. \qquad (9)
```

Thus each tuple $`(a,b,s,u,v)`$ indexes an independent word, with $t$ ranging over its $m$ positions. No edge carries more than one bit and no bit occurs twice.

A clique must certify a tag $`(a,b,s)`$ with $`a\lt b`$. In group $a$ only slot $s$ is to be active and its activity is mandatory. Group $b$ displays the set of its active slots, with a witness that this set passes $h$. All other groups must be inactive. The tag does **not** include a panel number.

Here are the constant edges enforcing those requirements. Use Boolean constraints of bounded arity for the [existential seed check](https://github.com/amcnamara/research-complexity/blob/afb24aa47598bb40fcb46b32885434e721aea98c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-one/graph.md#the-graph-with-spare-vertices), with a Boolean display variable for each of the $m$ positions. The witness gives coefficients, the constraints check their ranges, evaluate the polynomial on the $k$ arguments, form the image and require both containment in the display and at least $`k/2`$ distinct values. Ordinary arithmetic in binary and a final acceptance constraint suffice in $`\mathrm{poly}(m)`$ size. Include a unary part allowing either value for each display variable to ensure it occurs.

* Add one independent part for tags. For each constraint add one independent part with a vertex for each pair of a tag and a satisfying local assignment. Between these different auxiliary parts require identical tags and agreement on common variables.
* Between the tag part and the slots require exactly the stated activity pattern in the first and unused groups, with no restriction in the second. Between a constraint vertex and a slot of its tag's second group require agreement with activity if the slot's variable occurs in that local assignment. Permit all remaining auxiliary-to-slot pairs.

Let $V$ and $d$ be the number of auxiliary vertices and parts respectively. The size of the tag alphabet is $`\binom m2 m`$, so $`d\le V=\mathrm{poly}(m)=o(w)`$, independently of $B$. Set

```math
B=\left\lfloor\frac{w-K-V}{m^2}\right\rfloor,\qquad
g=\binom m2 m B^2 .
```

There are $`m^2+d=o(K)`$ parts in total. Add $`K-m^2-d`$ mutually adjacent fillers joined to all parts. With the fillers the graph uses $`K+m^2B+V-d\le w`$ vertices. Isolate the remaining vertices. All edges except (9) are constants. In particular there are exactly $`gm`$ free edges and $`Q-gm`$ pinned edges. No Boolean verifier is charged as a free gate on the input. Its local constraints are represented by the fixed graph just counted.

Every $K$-clique uses all fillers and exactly one choice in each part. The common tag fixes the two groups and the selecting slot. Its active vertex determines $u$. Consistency gives a passing display in the second group. This display is nonempty since $`h(0)=0`$. All of its active choices have a common panel $v$ by the within-group edges. Thus the variable edges used are exactly the ones at the displayed positions of a **single** word in (9). That word passes by monotonicity. In reverse, choose a passing word, use its whole support as the display in group $b$, select its slot and panel in group $a$, and take all other slots inactive. An accepting witness and the tag extend these choices to the required clique. This proves the exact OR on the full cube.

Since $`m^2 B=w-K-o(w)`$ and $`m\to\infty`$,

```math
gm=\frac{1-1/m}{2}(m^2B)^2=(1/4-o(1))Q . \qquad (10)
```

## A legal transcript independent of the free words

Put $`U=\lceil\sqrt D\rceil`$ and $`f=D/2-1`$. Route $f$ free words to bottom positions of the first tree. At $`2U`$ other bottom positions place a fixed **losing** word of weight at least $`k/2`$. Such a word exists by the product estimate in [the comparison](compare.md). Use zero on the other bottom positions. This fits since $`f+2U\le D`$ eventually. Set the internal fresh words and the entire second tree to the identity polynomial's image. Each of these passes and contributes a leaf score of one. The second tree passes with score $D$. The first computes the OR of the $f$ free seed tests and scores $`2U`$ plus the sum of their threshold indicators, since the fresh unit cancels the subtraction at each internal node.

Put the other $g$ free words in (9), yielding $`r=f+g\le2D`$ by $`Q\lt4Dm`$ and (10). The root takes the OR of the first tree and the graph. The query fixes $`(4D-2-f)m`$ tree bits, $`Q-gm`$ graph bits and $`n-(4D-2)m-Q`$ padding bits, using zero on the padding. With $`P_0=Q(D/2+U)`$ the prefix weight on **every** free assignment satisfies

```math
2P_0=Q(D+2U)\le W\le Q(D+2U+f+U)=3P_0-Q .
```

So the first NOT input is one and the second input at proposal zero is zero. The simultaneous proposals $`(0,1)`$ are legal, including on every dependency through the second input. For any correct completion, including the wrapper, the one response is exactly the target. Retain the binary gates once, delete the two NOTs, and use at most $`q-2`$ NOTs for an original budget $`q\ge2`$. No extra gates are needed for the query or decoder. This construction works even though direct thinning failed. It uses no general threshold edge to achieve (10).
