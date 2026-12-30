# Many slots must underpay on a broken path at almost every tuple

**Author bound.** Let $N=tp$ and let $r$ count the slots in [(6)](completion.md). For each product $P(A,B)=f(A)g(B)$ mark a tuple $A$ by $1$ if for some $Z$ on a shortest path from $A$ to some $B$,

```math
                   P(A,B)>P(A,Z)+P(Z,B).                            \qquad (24)
```

Mark $B$ by $0$ in this situation. Thus a slot receives a mark at an endpoint if it has **some** strict violation there. Diagonal zeros exclude opposite marks at one tuple. Leave other entries unspecified. Let $a(A)$ be the number of marked slots at $A$ and $b$ the number marked anywhere. Each is invariant under reciprocal rescaling. Here $b$ counts only slots violating interval subadditivity, possibly fewer than the noncuts in [(14)](exceptions.md).

Write $`V(N,h)=\sum_{i=0}^{\min(N,h)}\binom Ni`$. Then

```math
 \boxed{\quad \sum_A 2^{-a(A)}
       \le V\left(N,\left\lfloor r/(2q)\right\rfloor\right),\qquad
 2^{N-b}\le V\left(N,\left\lfloor(r-b)/(2q)\right\rfloor\right).\quad} \qquad (25)
```

If $r=o(Nq)$ these imply $`b\ge N-o(N)`$ and $`a(A)\ge N-o(N)`$ for almost all tuples. More precisely the fraction with

```math
 a(A)\le N-\log_2 V(N,\lfloor r/(2q)\rfloor)-u
```

is at most $`2^{-u}`$ for $`u\ge0`$. The logarithm of the volume is $o(N)$ in this range by $`V(N,h)\le(\mathrm e N/h)^h`$ for $`1\le h\le N`$, using weight $h/N$ in the binomial theorem. For $t=p=q=m$ and $`r=O(m^2\log m)`$ the loss before subtracting $u$ is $`O(m\log^2 m)`$. This strengthens the **count** in (14) even after the [binary packing improvement](../../reports/2026-12-30-082327-binary-packing.md) at `3d09dd07652d38b3fa65768b52fa40952a18f76f`. The projected-rank conclusions of those arguments measure a different cost.

If the $b$ products have complete supports there is also a linear inequality

```math
                         r-b\ \ge\ 2q(N-b).                         \qquad (26)
```

The lower bounds need only that at least $q$ slots pay positively on each directed edge. This follows from the rank $q$ of the required map there. All other uses of the equations concern the **numerical distance** on the same slots. Consequently the bounds are valid also after the moment conversion of [the finite test (3)](../../reports/2026-12-30-075327-hamming.md) at `ff6899888e36814958d2dd2fe5b50cc579904cb4` for every positive perturbation in its range. Marks then concern the products of the sign averages.

## Two compatible partial words

Suppose $A,B$ have marks admitting a common completion. In the direction from $A$ to $B$, each product has at least one of the following properties.

* It has no violation starting at $A$.
* It has no violation ending at $B$.

Otherwise the same position would have opposite marks. Consider a shortest path $`A=x_0,\ldots,x_l=B`$. In the first case the quantities $`h_i=P(A,x_i)`$ satisfy

```math
 h_0=0,\qquad h_i\le h_{i-1}+P(x_{i-1},x_i).
```

Thus the endpoint charge is at most the sum of edge charges. In the second case apply the same reasoning to the transpose product on the reverse path. Although the end used in this proof can depend on the slot, the path is the same. Summing these inequalities gives equality by Hamming distance. Hence equality holds **in every slot**.

In the first case, if the edge ending at $`x_i`$ pays positively then $`g(x_i)\gt0`$, so $`f(x_i)=0`$. Regularity at $A$ gives

```math
 P(A,B)\le P(A,x_i)+P(x_i,B)=P(A,x_i)
          \le\sum_{j=1}^i P(x_{j-1},x_j).
```

All later edge charges in this product vanish by equality with the whole sum. The second case gives the same one-edge limit by reversal. Any paying slot pays the **same** amount at the endpoints as on its unique paid edge. No rank-one product can pay at both $(A,B)$ and $(B,A)$ by its diagonal zeros. Applying the argument in both directions therefore uses at least $2ql$ distinct slots.

For any full binary word of length $r$, the tuples compatible with it thus have diameter at most $`\lfloor r/(2q)\rfloor`$. A ball around one of them bounds their number. Averaging this cardinality over the uniform word counts each tuple with probability $`2^{-a(A)}`$. This proves the first part of (25), including skipped intermediates and entries that are positive but never marked.

## Counting globally exceptional slots

For only the $b$ exceptional slots, code each tuple by its row support bits. Tuples with the same code have zero exceptional payments between them in **both** directions by diagonal zeros. They have compatible marks, so the preceding proof shows that all payments on every shortest path between them use only the $r-b$ other slots. Bounding this smaller diameter in each of the at most $`2^b`$ classes gives the second part of (25). When $b=0$ even an antipodal pair is available. This gives $`r\ge2tpq`$, attained by the two directed groups of $q$ slots per bit.

For (26) assume completeness of the exceptional supports. With endpoint codes agreeing, every exceptional product also pays zero between either endpoint and any intermediate $Z$, in both directions. Indeed on the two-leg path each globally regular product is subadditive and the exceptional endpoint charges are zero. Since total endpoint and leg charges agree, there is no room for a positive exceptional leg. Thus the code of $Z$ agrees with those of the endpoints by completeness. Each nonempty code class is closed under coordinatewise choices between any two of its members. It is a subcube, since taking one coordinate at a time gives all combinations of its available bits. At least one class has dimension at least $N-b$ by counting tuples. Apply the smaller diameter bound there.

## Failure tests and scope

The lower bound on the number of violations has the right **order** for these premises. The [single payment system](sharp.md) with $L=2$ is complete, has $O(N)$ noncuts in balanced sizes, and provides the true edge maps, all odd-distance maps and every weighted rank test. Only noncuts can have (24). Its unfilled even-distance directions are essential to the remaining question. The [all-pair redesign](mixing.md) places all violations in slots carrying no signed maps. Neither (25) nor (26) forces large width when the number of such slots is unrestricted. In particular a violation need not skip a point. It can be entirely due to the change of a positive magnitude.

[Exact tests](intervals.py) include two five-bit examples with $q=12$ and the necessary edge counts. Both use two raw bits and a parity of three others. The first has 2,880 skipped product and interval incidences, the second none. Both have eight violating slots, four marks per tuple and 1,184 compatible nonconstant directed paths checked. The [complete signed example](mixing.py) with four bits has 76 violating slots and 38 marks per tuple. The tiny cases illustrate the proof and do not test the large-size rate. [Lean](Intervals.lean) proves prefix telescoping, slotwise equality from totals, the zero suffix calculation, exclusion of both orientations and the incidence count under their stated hypotheses. Compatibility, the rank and volume steps, and the subcube argument remain hand proofs.
