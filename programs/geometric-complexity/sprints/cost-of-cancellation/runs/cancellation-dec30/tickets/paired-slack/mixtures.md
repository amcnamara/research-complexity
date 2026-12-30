# Sparse mixtures with arbitrary fractional assignments

The [single-edge test](edges.md) has a cubic conditional lower bound. Can taking many weights simultaneously prevent cheap cancellation? Here is a ceiling at the counting scale even with **continuous** freedom at every selector. The proof uses only assignment of nonnegative amounts to endpoints, a transportation polytope, and sorting networks.

Fix a split with $t\ge1$ selectors, $m\ge2$ payload labels, $N=\binom m2$ and a budget $1\le s\le N$. At unit scale let up to $s$ payload pairs have weights $1\le\gamma_e\le U$ with $U\ge1$ fixed for the size. Others have zero weight. At each selector $i$ independently, split each edge weight arbitrarily between its two ends. Write $`b_{ij}`$ for the total assigned to label $j$. Use the score

```math
 P(1-(u-1)^2)+\sum_{e=\{a,b\}}\gamma_e x_a x_b
 -\sum_{i,j}b_{ij}y_i x_j,\qquad u=\sum_i y_i,\qquad P=sU+1.
```

Its support is $P$. For one selector on, each rewarded edge pays its full weight in cross costs, and the other costs are nonnegative. With zero or several selectors the total is at most $sU$. A single selector and empty payload attain $P$. The argument includes all positive scalings and zero.

**Claim.** For all these tests together, there is one $Q$ and one paired factorization with costs

```math
 \begin{aligned}
 \mathrm{xc}(Q)&=O(m^2\log(2m)),\\[0pt]
 r&=O\big((m^2+t(m+s))\log(2m)\big).
 \end{aligned}                                                    \qquad (13)
```

The columns include every word and every $q\in Q$. For $s=O(m)$ the width is $O(D\log D)$. The support and every evaluation of the added term depend on the edge weights and scale **alone**. Thus across changes in the fractional assignments, every difference of paired slacks on a fixed column equals the original difference. One can see the entire changing numerical surplus and still have this upper bound. For [stars with integral designations](stars.md) the earlier bound can save the logarithm, but its digit equation fails for fractional counts.

## A linear test at exact evaluations of maxima

Here is an extension of [the cone criterion](cone.md). Suppose we want to enforce $g$ acyclic binary maxima of homogeneous linear forms in the price $w$ and earlier gates. Further linear conditions on the gate values, bound and arbitrary witnesses need be sound only when all maxima are exact. Write

```math
 h_i\ge L_{ik}=a_{ik}\cdot w+\sum_{j\lt i}B_{ikj}h_j,\qquad k=0,1 .
```

There is a fixed positive linear combination $z=\sum_i c_i h_i$ and a polytope $H$ with $2g$ lift inequalities such that everywhere on these gate inequalities $z\ge h_H(w)$, with equality **exactly** when every gate equals its maximum.

Indeed set $`A_{ji}=\max_k |B_{jki}|`$ for $j\gt i$. In reverse order put

```math
 c_i=1+\sum_{j\gt i}A_{ji}d_j,\qquad d_i=2c_i-1 .
```

Use nonnegative multipliers $`p_{ik}`$ satisfying

```math
 \sum_k p_{ik}=c_i+\sum_{j\gt i,k}B_{jki}p_{jk},\qquad
 H=\left\{\sum_{ik}a_{ik}p_{ik}:p\text{ as above}\right\}.
```

The total at each gate lies in $[1,d_i]$ by backward induction. It can be assigned entirely to either input, so the polytope is nonempty and bounded. For any such assignment,

```math
 z-w\cdot\sum_{ik}a_{ik}p_{ik}
   =\sum_{ik}p_{ik}(h_i-L_{ik}).
```

At exact gates put all mass at each gate on a maximizing input, including any choice at a tie. If some gate overestimates both inputs, every feasible assignment gives strictly positive slack. This proves the statement. In the rational case of polynomially many gates with polynomial-bit coefficients, the constants have polynomial bit length by the triangular equations and determinant bounds.

Consequently the remaining linear conditions plus these $2g$ inequalities suffice for the price cone. This uses the same LP principle as [Hertrich and Loho, Theorem 4.1](https://arxiv.org/pdf/2411.03006v4#page=12). Here only the switches in an auxiliary test are specified. No circuit for computing a target support on general prices is an input or an output.

## One common sorting order for all the selectors

Read $\lambda$ from the first selector single divided by $P$. Impose $\lambda\ge0$, the bound $P\lambda$, the stated price pattern with penalty scaled by $\lambda$, and $`0\le b_{ij}\le sU\lambda`$. Read $\gamma_e$ from the payload pairs. The following describes the cone **at exact gate values**. All gates depend only on $\lambda,\gamma$. All other conditions are homogeneous linear constraints on those gates and continuous witnesses.

1. Form $a_e=\min(\lambda,2\gamma_e)$ by signed linear operations and one maximum. Impose

```math
 0\le a_e\le\gamma_e\le U a_e,\qquad
 \sum_e a_e\le s\lambda.
```

For $\lambda\gt0$ this gives either $\gamma_e=a_e=0$ or $a_e=\lambda$ and $\gamma_e\in[\lambda,U\lambda]$. Call the latter active.

2. The keys used below are distinct integer multiples of $\lambda$ at positive scale. For two keys $K,L$ sort by a comparator, using minima and maxima and a switch $q=\min(\lambda,\max(0,K-L))$. This equals $\lambda$ for a swap and zero otherwise. A nonnegative tag $v\le B\lambda$ computed from the price can follow its key through the comparator using $\min(v,Bq)$ as the swapped part. Subtract each swapped part and add the other's. This uses constantly many gates per tag. For witness amounts, possibly signed, bounded by $B\lambda$ in magnitude, use linear inequalities instead. Bound the absolute discrepancy of each straight connection by $2Bq$ and of each crossed connection by $2B(\lambda-q)$. Bound the wire amounts as well. The correct connections are then equalities, the others unrestricted within those bounds. Use [sorting networks of size linear times logarithmic](prefix.md#a-cone-for-every-split-together) on the indicated lists. Each comparator acts on two wires. Wires untouched between comparisons use the same variables.

3. Number the edges $1,\ldots,N$. Sort the $N$ keys $e\lambda+N(\lambda-a_e)$, so that the first $s$ slots contain every active edge. Carry $\gamma_e$ as an amount and the following two incidence keys per edge as tags. Assign distinct consecutive numbers $1,\ldots,T$ with $T=2N+m$ to all incidences and the $m$ label markers in order by label, with each marker last at its label. An incidence of number $h$ has key $h\lambda+T(\lambda-a_e)$. A marker of number $h$ has key $h\lambda$. The tag bound $B=2T$ suffices. Only inactive slots may be discarded. No equality of edge weights produces a key tie.

4. For each selector separately, at each of the retained $s$ slots place two nonnegative amounts summing to the carried edge weight, one on each of its incidence keys. Adjoin the $m$ markers with amount $`-b_{ij}`$ on label $j$ for selector $i$. Sort these $2s+m$ keys together. Carry a marker tag equal to $\lambda$ on markers and zero on incidences. Carry all $t$ sets of amounts by the linear connections above. The same price-dependent comparator decisions govern all of them. The amount bound $B=sU$ suffices in both sorts.

5. For each selector take prefix sums of the sorted amounts. At each position with marker tag $v$, bound the absolute prefix sum by $2sU(\lambda-v)$. Thus every marker requires exact balance. The total weight is at most $sU\lambda$, so a valid assignment respects even the bounds at nonmarkers. Inactive incidences are at the end and carry zero.

At positive scale the marker equalities force exactly the required totals, by subtracting consecutive equalities starting from zero. Conversely each feasible splitting supplies all amounts. At zero scale all prices vanish. The validity argument for the score therefore applies on the entire part of the cone at exact height.

The gates and first sort require $O(m^2\log(2m))$ inequalities. The second sort uses $O((m+s)\log(2m))$ comparators with a constant number of tags and $O(t)$ inequalities per comparator for the amounts. The other inequalities cost $O(m^2+t(m+s))$. Selector pair prices can be fixed by free equations. Applying the scale lemma proves (13) with one sufficiently large $Q=M H$. Rational $U$ of polynomial bit length permits polynomial-bit coefficients and scale. These are existence statements for restricted tables.

The lower cutoff on nonzero weights is used in step 1. Passing to a limit as $U$ grows need not preserve the added term or its scale. With dense graphs the $t$ sets of amounts already cost cubic order on balanced instances. This proof does not settle common width for arbitrary dense mixtures.
