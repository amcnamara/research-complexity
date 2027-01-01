# Sharing factors across a factorial number of optimizer changes

**GLUE · [slack](../../../../../../OBLIGATIONS.md) · adverse case.** A convex subfamily of the [direct mixtures](../../../../MODEL.md) admits one negative body and a single joint dictionary at total cost $`O(D\log D)`$. At selected prices even the single-label frequencies are identical, yet both the target winner lists and the negative winner lists are pairwise incomparable. The negative lists are actually disjoint. Their number $N$ satisfies

```math
                    \log_2 N=(2+o(1))r^2\log_2 r .
```

The same bank comparisons pay target and negative losses, including at switches where other vertices lose. This realizes the scale of [the direct charge](orders.md) and [the negative charge](blocks.md) together, with the large ranks on disjoint supports there. The subfamily imposes a guard weight and a uniform pair law. The conclusion leaves the full simplex open.

## The family

Use $`r=\lfloor n/12\rfloor\ge7`$, $`k=3r`$, $`D=n(n+1)/2`$. Reserve $`t=2(r-2)`$ selectors, two banks of $`m=\lfloor r/2\rfloor`$ items $`L_j,R_l`$, and two guards. These fit in $k$ labels. Write $t$ for the selector count, keeping the two special bits separate.

* Let $`\nu`$ use both guards and a uniform half of the selectors.
* Let $`\mu`$ use a uniform cross pair $`L_j,R_l`$ and **any** conditional distribution on halves of the selectors, separately at each pair.
* Use every $`\lambda=(32\nu+\mu)/33`$. All masks have size $r$. This family is a polytope and the zero word always wins.

For each selector $i$ write $`A^i_{jl}`$ for its conditional inclusion probability in the second law. Define the two score lists

```math
          d^i_{L_j}=\sum_l A^i_{jl},\qquad
          d^i_{R_l}=\sum_j (1-A^i_{jl}).                              \qquad (1)
```

They are the fractional indegrees of a complete bipartite graph, one unit per edge divided between its two endpoints. The first is $`33m^2`$ times the probability in $`\lambda`$ of jointly including $i$ and $`L_j`$. The second is $m$ minus the analogous quantity for $`R_l`$. Thus they are affine readings of the specified prices. All the calculations use only this family.

## One body and one set of bank comparisons

For each selector and bank take an independent permutahedron on the permutations of $`(0,\ldots,m-1)`$. Embed their product as $Q$ so a vertex with permutations $`w^i_L,w^i_R`$ has reading

```math
              \sum_i (d^i_L\cdot w^i_L+d^i_R\cdot w^i_R).
```

Indeed put the left permutation entries times $`-33m^2`$ on the corresponding selector and left item pair coordinates, the right entries times $`33m^2`$ on the right pair coordinates, and pay the constant term with the special coordinate whose price is $`-1`$. The pair coordinates make the map injective. All vertices, including strict losers, are kept.

Write $`C_j`$ for the number of comparators in a fixed sorting network on $j$ inputs. Use $`C_j=O(j\log j)`$ by the [AKS bound](https://doi.org/10.1007/BF02579338). By [Goemans, Theorem 3 and following paragraph](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=4), the negative lift costs at most $`4tC_m`$ inequalities. Briefly, keep the sum at each comparator and bound its smaller output by each input. The input pair lies between the two output orders. With final output fixed to the sorted permutation, working backwards gives containment in the permutation hull. All permutations are feasible by actual comparisons. Equations are free.

For the joint factors the key identity for two ascending comparisons is

```math
\begin{aligned}
 \min(x,y)\min(a,b)+\max(x,y)\max(a,b)-xa-yb
     &=(x-y)_+(b-a)_+\\[0pt]
     &\quad +(y-x)_+(a-b)_+ .                                       \qquad (2)
\end{aligned}
```

Here $`v_+=\max(v,0)`$. Compare the two lists independently, using their values immediately before each comparator. Telescoping gives two nonnegative factors per comparator for the gain of the pairing after sorting both lists. The first list contributes the two row entries. The second contributes the two column entries. The row entries do not depend on which second list is used.

For each bank use (1) as the first list. A negative column uses its permutation as second list. Sorting gives exactly the maximum pairing, by rearrangement, including equal scores. Therefore these $`4tC_m`$ factors already pay every negative deficit. Below we will **add** target column entries to the same slots. All terms are nonnegative.

## Every target word

It suffices to pay $`32H_\nu+H_\mu`$ for the target losses and divide their column coefficients by $33$. For special bits other than $`(0,1)`$, the loss on a mask hitting $j$ selected labels is $`\binom j2`$ or $`j+\binom j2`$. Use one constant row for the fixed part and the singleton and pair probabilities of $`\mu`$ for the rest. For special bits $`(0,1)`$ write $`g(j)=1-j+\binom j2`$. Let $s$ count the word's selected selectors and $a$ its selected guards. Unused labels do not matter.

### Zero or several selectors

At $`s=0`$ the whole loss is constant since the pair law is uniform. For $`s\ge2`$, the guard loss is

```math
 G=1-s/2+z\binom s2+a(s/2-1)+\binom a2,
 \qquad z=\frac{t-2}{4(t-1)}\ge\frac29 .
```

Each selector is present with probability one half and each pair with probability $z$. We have $`32G\ge s+1`$ since $`32s^2-185s+279\gt0`$ bounds $`9(32G-s-1)`$ from below.

Let $P$ and $W$ be the expected numbers of selected selectors and selected bank items hit under $`\mu`$. Denote the expected count of selected pairs hit by $J$. Then the scaled target loss is

```math
                  (32G-s-1)+(s-P)+(2-W)+J.                            \qquad (3)
```

The first and third terms are nonnegative constants for the word. The second uses the $t$ complementary inclusion probabilities of selectors. The last uses the same pair probabilities as above. This covers arbitrary conditional correlations.

### One selector

Let the selected selector be $i$, $B$ the left items set to one and $X$ the right items set to **zero**. Write $`p=|B|,q=|X|`$. The guard loss is constant. For the remaining part use the binary identity

```math
 g(1+u+b-x)=ub+(1-u)x-bx ,
```

where $u$ indicates the inclusion of selector $i$, $b$ membership of the left item in $B$ and $x$ membership of the right item in $X$. Summing over cross pairs gives

```math
             m^2 H_\mu=\sum_{j\in B}d^i_{L_j}+\sum_{l\in X}d^i_{R_l}-pq .
                                                                         \qquad (4)
```

The following decomposition uses one network of size $`C_{2m}`$ in addition to the two shared bank networks per selector.

1. On each bank apply (2) to its scores and the **complement** of the subset indicator. This pays the sum of the scores in the subset minus the sum of that many smallest scores. Reuse the bank row entries from the negative deficits.
2. In each sorted bank add $`0,1,\ldots,m-1`$ to its ascending scores. Concatenate the two lists to obtain $e$. Let $U$ be the first $p$ positions in the first bank together with the first $q$ in the second. The unpaid part of (4) is

```math
                   \sum_{j\in U}e_j-\binom{p+q}{2},
```

since the two staircases add $`\binom p2+\binom q2`$. Each pair of positions now contributes one unit split between its endpoints, using the original weights across banks and giving the later position the whole unit inside a bank. Therefore **every** subset of $v$ positions has score sum at least $`\binom v2`$.

3. Apply (2) to $e$ and the complement of the indicator of $U$. This pays the excess over the $`p+q`$ smallest scores of $e$. Give one row entry per size $`1\le v\le2m`$ for the sum of the $v$ smallest scores minus $`\binom v2`$. They are nonnegative by the preceding paragraph. Use the entry for $`v=p+q`$, with zero cost at size zero.

Thus after dividing by $`m^2`$ this pays (4). In step 1 add these scaled column terms to the negative column terms with the additional target normalization $`1/33`$. For steps 2 and 3 only the selected mode has nonzero target column entries. The combined joint width is at most

```math
              4tC_m+t(2C_{2m}+2m)+1+k+\binom k2+t .                   \qquad (5)
```

The formula never identifies a winner in advance. A pair of columns with the same sum need not have identical factors. At every exact cell vertex in the restricted price polytope take precisely the rows just given. Interpolate within each closed cell by [the finite test](cells.md#which-finite-test-is-exact). The union after all sharing still obeys (5). The point body also works for this restricted family by deleting the negative column terms. It would lose the negative switches used in the next test.

## Simultaneous target and negative changes at fixed frequencies

Take $`f=\lceil r^{2/3}\rceil`$ and use $`t-2f`$ main selectors, half ordinary and half reversed. Give each a separate alternating order of the two banks as in [the order test](orders.md#how-to-put-an-array-of-orders-into-a-mixture). Include an ordinary selector on pair $`(j,l)`$ exactly when $`L_j`$ comes later than $`R_l`$. Reverse this condition for the reversed selectors. If $`h_{jl}`$ main selectors are included, fill the remaining $`t/2-h_{jl}`$ places **uniformly** among the other $`2f`$ selectors. Retain arrays where this is possible. Independently uniform main orders give mean $`t/2-f`$ at each pair. The [same two-tail argument](orders.md#size-of-the-family) gives lost fraction at most $`2m^2\exp(-f^2/(4(t-2f)))=o(1)`$. This proves the claimed count from $`N=(1-o(1))(m!)^{2(t-2f)}`$.

Each ordinary selector has inclusion probability $`(m-1)/(2m)`$ under $`\mu`$ and each reversed selector its complement. Every remaining selector has probability one half since their aggregate mean is $f$ and they are exchangeable. All single-label frequencies are fixed across arrays. The whole convex hull of these examples shares this property.

For a main ordinary selector the scores (1) are the ranks minus one on the left and the ranks on the right, counting within each bank from one. Reversal replaces each score by $m$ minus itself. Thus all the bank optima in the main modes are unique, and any two different arrays give disjoint lists of optimal negative vertices. With one main selector on, one guard on and the prefix words of [the order test](orders.md#how-to-put-an-array-of-orders-into-a-mixture), the guard masks give one or two hits. Use complemented bank bits for a reversed selector. This changes the hit count on the cross masks from $j$ to $`3-j`$, preserving the loss. The same prefix comparison separates each array from every other one in both directions.

Both lower bounds of $`\log_2 N`$ now follow from the diagonal zero patterns, independently of how the two factorizations are supplied. The [basis code](orders.md#two-charges-on-disjoint-indices) also applies on each side. On a segment joining different arrays the change of a bank order forces a tie. For a concrete boundary, use complementary selector halves on each pair, with two selectors taking opposite orientations and fill out the halves by other fixed selectors. Vary the first selector's inclusion probabilities to give its left bank two equal scores and some strictly different scores, splitting each unit with the second selector. For $`m\ge3`$ this gives a tie with losing vertices. Equation (2) and interpolation still give every deficit.

## A limit on counting target lists

Even on the **entire simplex**, counting different target winner lists alone can never exceed this order in the logarithm. Given any mixture, choose a basis of the pure price vectors in its positive support, using at most $D$ of those vectors. The equal sum over the basis determines the same zero set. Indeed each loss is nonnegative, and vanishing on a basis implies vanishing on every price in the support. Each coordinate of the sum is an integer of magnitude at most $D$. Thus there are at most $`(2D+1)^D`$ lists. The same argument applies to simultaneous vanishing on subsets of tied words. It gives no such upper bound on the number of normal cones of arbitrary $Q$.

## Verification and remaining obstruction

The bank comparison uses the [permutahedron formulation](https://doi.org/10.1007/s10107-014-0757-1) and its external sorting network size bound as in [the earlier check](../../../../../cost-of-convolution/runs/convolution-dec31/tickets/cv-check-fan/review.md#order-ratios-and-heights) at `e3025eedbe3e319c083029bb0b8dabd841e366d2`. The [SWITCH comparison](../om-switch/chambers.md) at `497407ef2881e427b5d973049a160a838a964747` gives many switches while leaving hard smaller slices inside the regions. Here the restrictions allow all positive columns to be paid as well. The earlier [historical and literature scope](cells.md#verification-and-attribution) applies. Additional lexical, semantic and public comparisons included graphical zonotopes, bipartite degree sequences, permutahedra and extended formulations. No priority determination is made.

[Lean](Guards.lean) checks (2), the one-mode identity, staircase subtraction, the two probability bounds behind (3), its payment identity and reversal. Seven axiom reports use only standard axioms. [Exact checks](guards.py) used a small fixed network on 32,768 bipartite entries and 245,760 word and mixture tests, 36 orders and a six-vertex boundary with losses $`0,3,0,6,3,6`$. Network size, gluing on the whole restricted continuum and the counting argument are by hand. Independent review is open.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-glue
python3 -B "$d/guards.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Guards.lean")
```

**First missing implication.** Dropping the guard mass destroys the bound in (3) and puts many selected modes back into the same near-zero loss. Dropping uniformity replaces the product in (4) by an arbitrary sum of pair weights over a rectangle. The two staircases then do not supply that subtraction. A solution on those extensions would still have to treat every other mask in the original simplex.
