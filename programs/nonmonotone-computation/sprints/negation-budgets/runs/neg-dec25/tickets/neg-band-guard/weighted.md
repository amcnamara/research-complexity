# Singleton changes at a weighted threshold

For $`p=q=1`$ the [crossing test (6)](interval.md#bounded-changes-including-adaptive-calls) has a useful interpretation for **any** positive guard. It also gives an exact polynomial-cost criterion for all positive weighted thresholds, even with large weights. The permitted sites can simultaneously insert one coordinate and delete one, adaptively, with both budgets measured from the original word.

## Restrictions and the width of a counterexample

Condition (6) says that the restriction of the guard to every subcube inside the band is *linear read-once*. In the positive case this means a constant or a nested AND/OR expression with one fresh variable per step. Indeed in a nonconstant subcube with endpoints $`X,Y`$, a successful insertion at the bottom gives an OR literal, since setting that position to one suffices throughout. A successful deletion at the top gives an AND literal. Recurse on the opposite face. Conversely a restriction of such an expression is of the same form after simplifying constants, and its outermost literal suffices. Unused inputs are allowed.

One cannot check only subcubes of bounded dimension. Take the known [Lozin et al. family, Section 5.1, Lemma 8 and Theorem 8](https://arxiv.org/pdf/1805.10159#page=14) ([journal](https://doi.org/10.1016/j.dam.2018.05.001)). On $`k\ge3`$ variables use

```math
(z_1\land (z_2\lor\cdots\lor z_k))\lor(z_2\land\cdots\land z_k).
```

This is threshold $`k-1`$ with weight $`k-2`$ on the first bit and one elsewhere. No single insertion from empty or deletion from full suffices. Fixing the first variable yields an AND or OR. Fixing any other one leaves the first variable combined with the remaining AND or OR. Hence every proper restriction is linear read-once. Add ignored inputs so that a chain of length $`k+1`$ on these active positions fits starting at the center. Every interval with weight difference below $k$ passes the singleton test, but all $k$ changes together can defeat it. The example has a small DNF, so allowing large masks changes the conclusion.

## Polynomial implementation of the interval test

Let $`G(Z)=[w(Z)\ge K]`$ where $`w(Z)=\sum_{i\in Z}w_i`$, $`w_1\ge\cdots\ge w_n\ge0`$. We use the representation to design a nonuniform circuit. No promise about finding weights from a supplied DAG is needed. Use the same bits $`D_i=B(x\setminus\{i\})`$ and $`P_i=A(x\cup\{i\})`$ as in [the tree construction](interval.md#polynomial-cost-for-a-tree-of-threshold-gates).

The existential test seeks $`X\subseteq x`$ of size at least $a$, containing each $i$ with $`D_i=0`$, such that

```math
w(X)+\max(\{w_i:i\notin X,\ P_i=0\}\cup\{0\})\lt K. \qquad (16)
```

This one inequality enforces a low word and low status after any one insertion whose reply is zero. The upper count cap is automatic since $x$ is in the band.

Try a bound $r$ on the maximum from $`\{0,w_1,\ldots,w_n\}`$. The bit for permission to omit $i$ is

```math
O_i=D_i\land ([w_i\le r]\lor P_i).
```

The weight comparison in brackets is a hardwired constant. Require $`x_i\lor O_i`$ for every $i$ and $`|x|\ge a`$. This ensures all mandatory positions are available and enough positions can be selected. For the proof write $`M=\{i:O_i=0\}`$. Among allowed choices take all of $M$ and then the cheapest available optional positions until the size requirement holds, resolving ties in favor of larger indices. This single choice minimizes every heavy-prefix count simultaneously. With $`[j]=\{1,\ldots,j\}`$ the minimum is

```math
h_j=\max\big\{|M\cap[j]|,\ a-|x\setminus[j]|\big\}. \qquad (17)
```

Both lower bounds are necessary. If no optional position in the prefix is selected then the first is attained. Otherwise all available positions outside the prefix were selected, and the size is exactly $a$, attaining the second.

Now $`j-h_j`$ has a positive unary encoding. To reach level $u$ require at least $u$ omission permissions in the prefix and at least $`a-j+u`$ available positions in the suffix. With $`w_{n+1}=0`$ the minimum weight is $`\sum_{j=1}^n (w_j-w_{j+1})h_j`$. So for this trial use the positive test

```math
\sum_{j=1}^n(w_j-w_{j+1})(j-h_j)
  \ \gt\ r+\sum_{j=1}^n w_j-K. \qquad (18)
```

Take the OR of successful trials. Any witness to (16) supplies its actual maximum as a successful bound. A successful trial supplies a witness with all omitted zero replies of weight at most $r$, proving (16). Only the existence bit is computed. The witness, the set $M$ and the minimized counts need no negative wires.

For completeness the weights in (18) can be taken integral with $`O(n\log(2n))`$ bits each. For a nonconstant guard impose weak lower margin zero on all high words and upper margin minus one on all low words relative to the threshold, and require weights and threshold nonnegative. Scaling the original weights gives feasibility because the low side is finite with strict slack. This pointed polyhedron has a vertex, for instance take a vertex on the face minimizing the sum of the nonnegative coordinates. Cramer's rule on $`n+1`$ tight independent rows and the determinant bound $`(n+1)!`$ give the claim after clearing the common denominator. Sort the resulting weights. The argument uses only the ordering and the guard values for this new representation.

Use the standard positive carry computation of [Beimel and Weinreb, Section 2, Claim 2.4](https://www.cs.bgu.ac.il/~beimel/Papers/monoIPL.pdf#page=4) ([journal](https://doi.org/10.1016/j.ipl.2005.09.008)). For a nontrivial integer test of reaching $T$, add a constant $`2^l-T`$ with $`2^l`$ greater than the possible original sum. In each binary column, count the selected inputs whose coefficient has that bit, the constant bit and the previous carry in unary. Each new carry threshold $u$ is the threshold at $2u$ of this count. Induction gives the ordinary carry and the final nonzero carry is exactly the test. With $`O(n^2)`$ unary input wires, a quadratic size table per column and $`O(n\log(2n))`$ columns suffice for each trial. The whole simulation uses $`O(n(s+1)+n^6\log(2n))`$ binary gates, counting all $`n+1`$ trials, threshold tables, identity and singleton sites. As in the tree case, combine the resulting test with $B$ by AND and then with $A$ by OR.

Thus for weighted thresholds, (6) with unit radii is necessary even with free positive processing and sufficient with polynomial gates. A general threshold can fail it, including the centered majority when both distances are greater than one. This classification is for branch access at the specified radii. It gives no lower bound on unrestricted rewriting.
