# Independent review of the four face bounds

**All four claims are confirmed in their stated scopes.** The circuit bound uses the ties of a single shared computation. A binary choice of winners by itself can lose the target face.

The local parent is `scalar-records`, obligation `signed`. This review covers only the [historical report](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-025116-prefix-faces.md) at `fe9030ddeae05df18f959085b8d8bd16d0da82c2`. I had no prior exposure to the result or its proof. I froze the selector, summand, opposite-sign sharing and grid collision tests on the statement alone before reading the brief or evidence. I checked the pinned text with `git show`. The verdict excludes later work by the parent, finite boxes, simultaneous outputs, matching calls, other transfers and priority.

Write $`C_n`$ for the convex hull of the singles and unordered pair products of binary words, $`D=n(n+1)/2`$, $`t=\lfloor n/2\rfloor`$ and $`m=n-t`$ for $`n\ge2`$. Count all nonempty faces including the whole polytope.

## 1. Independent orders give distinct faces — confirmed

An alternative check of (2) counts inverted pairs. Use $u$ active selectors and let $S$ be the selected payload labels, with $`s=|S|`$. Set $`P=m^2+1`$. With just selector $i$ on, let $`a_i(j)`$ be the position of $j$ in its order. The deficit from $P$ in the pinned score is

```math
\sum_{j\in S}(2a_i(j)-1)-s^2
=2\left(\sum_{j\in S}(a_i(j)-1)-\binom{s}{2}\right).
```

The sum in parentheses before the subtraction counts all earlier labels paired with a selected later label. Subtraction removes exactly the pairs with both selected. The remainder counts omitted predecessors, so precisely the prefixes tie, even at lengths zero and $m$. This uses one common payload quadratic. The order-dependent part uses only selector times payload, and $`-P(u-1)^2+P`$ uses only selector singles and pairs after reducing bit squares. Thus the price is available in the specified coordinates.

At $`u\ne1`$ the selector term is nonpositive and the order terms cannot increase the score above $`s^2\le m^2`$. Lowering $P$ to $`m^2`$ would tie the zero-selector full payload. Every binary word is uniquely identified and extreme by its singles. At the first order disagreement the appropriate singleton selector and prefix therefore give a vertex in just one face, with deficit at least two in the other. An adjacent swap attains two. Each selector can be read separately from its tied vertices even if several orders coincide. This gives $`N(C_n)\ge(m!)^t`$, including the trivial count at $`m=1`$.

## 2. An arbitrary positive lift pays — confirmed

For $`R=C_n+Q`$, a point $`c\in C_n`$ maximizes a price precisely when its translate $`c+Q`$ intersects the maximizing face of $R$. Indeed the two summand deficits add and are nonnegative, and $Q$ is nonempty and compact. This recovers the original face from the sum face alone, with no uniqueness of decomposition. Even a segment parallel to an edge, tied along its whole length, cannot merge two original faces.

For an affine surjection from the lift onto $R$, pull back each whole maximizing face inside the feasible set. It is nonempty, exposed by the composed objective and maps onto that face. To see why only $`2^b`$ such preimages are possible, represent each by the indices of the inequalities tight throughout it. Choose a point $z$ there strict on every remaining row by averaging a witness per row, or use any point if none remain. If a feasible $w$ satisfies the recorded equalities, $`z+\epsilon(z-w)`$ is feasible for small positive $`\epsilon`$. Every free equation persists, and finitely many strict rows leave room. A strictly smaller objective at $w$ would improve on $z$, impossible. Hence the indices recover the whole preimage. This also works after adjoining a free line, duplicate rows or equations. No lift vertex is needed.

Consequently $`2^b\ge N(R)\ge N(C_n)`$ and $`b\ge t\log_2(m!)`$. There is no hypothesis on a lift of $Q$.

## 3. The scalar circuit constant — confirmed

**First remove the error.** For fixed $n$ and each input $w$, divide every signal at $`\lambda w`$ by $`\lambda\gt0`$. Affine gates retain their coefficients and divide their bias by $`\lambda`$. A maximum commutes with this scaling. By induction and continuity the limit is the evaluation with zero biases, on the same acyclic graph. Homogeneity of the target and the error bound divided by $`\lambda`$ give exact equality everywhere. This step precedes all reasoning about ties. There is no need for the biased graph to have the same records as its limit.

**Independent face test.** Fix a direction $v$ of perturbation at $w$. Compute right directional derivatives through the homogeneous graph. Raw inputs give $v$, linear maps use the same signed coefficients, a strict maximum passes the winning derivative, and a tie takes the maximum of both derivatives. These rules follow by continuity at a strict gap and by subtracting the common base value at a tie. Thus the full ternary record at $w$ determines the derivative for every $v$, even on a reused wire. For the target the derivative equals

```math
\max_{p\in F_{C_n}(w)} p\cdot v.
```

Indeed the finitely many losing vertices stay below a winner for sufficiently small steps in that fixed direction. This support determines the entire face. In this binary hull one can even test a particular generator by giving its single bits prices $`+1`$ for ones and $`-1`$ for zeros, with pair prices zero. It is the unique winner on the hull, so its value is attained in the derivative exactly when it belongs to the face. This proves recovery independently of the report's extended segment argument.

**Adverse case.** Take $`a=\max(x,0)`$, $`b=\max(a,y)`$ and $`c=\max(-a,-y)`$. Then

```math
a+b+c=2\max(x,0,y)-y
=h_{\mathrm{conv}\{(2,-1),(0,-1),(0,1)\}}(x,y).
```

Choosing first inputs on ties, both $`(1,1)`$ and $`(0,0)`$ give three first choices. One exposes an edge, the other the triangle. Their weak cone is the ray $`x=y\ge0`$, with two opposed rows and a further tight row at the origin. The first comparison is shared with opposite signs. The last two tie along the whole ray.

The frozen positive-weight LP test also needs care. Relax each maximum to its two lower bounds at $`(x,y)=(0,1)`$. Minimizing $`a+b+c`$ permits every $`0\le a\le1`$ with $`b=1,c=-a`$, so even optimal values can lose gate tightness. One can force exact evaluation by weighting earlier gates heavily. After affine substitution let $`L_{ji}`$ bound the absolute coefficient of earlier gate $i$ in either branch at $j$. For deviations $`\delta_j`$ from true outputs, feasibility gives $`\max(0,-\delta_j)\le\sum_{i\lt j}L_{ji}|\delta_i|`$. Choose positive weights backwards with $`w_i\gt2\sum_{j\gt i}w_jL_{ji}`$. Then $`\sum_i w_i\delta_i\ge\sum_i(w_i-2\sum_{j\gt i}w_jL_{ji})|\delta_i|`$, strictly positive for a nonzero deviation. This uses two rows per gate and changes the minimized objective. It does not by itself establish the leading constant for the scalar output.

**Recover ties at low cost.** For any fixed binary record substitute the chosen branches in topological order. One linear form per wire suffices, including skip connections, and each physical maximum gives one weak inequality comparing these forms. On their common cone the substituted output is correct by induction, including at ties. The rows that vanish are exactly the ties. Choose a basis of those rows from their indices. Its span contains every vanishing row, and any row in that span vanishes. This recovers even identically zero rows, repeated rows and dependencies forced by a low-dimensional cone. At most $D$ indices suffice. Neither the number of paths nor the number of uses enters. Thus for $G$ physical maxima the pinned (4) holds,

```math
(m!)^t\le 2^G\sum_{j=0}^{\min(D,G)}\binom Gj .
```

For $`G\ge D`$ weight the binomial expansion by $`r=D/G`$. Each retained term has weight at least $`r^D`$, so the sum is at most $`r^{-D}(1+r)^G\le(eG/D)^D`$. For $`G\lt D`$ it is $`2^G`$. On every index with $`G\le n^2\log_2 n`$ its log is therefore $`O(D\log\log n)`$ asymptotically. Integral comparison gives $`t\log_2(m!)=\tfrac14 n^2\log_2 n+O(n^2)`$. On larger indices the desired inequality already holds. Hence $`\liminf_{n\to\infty}G_n/(n^2\log_2 n)\ge1/4`$ without any uniformity, depth or fan-out assumption.

## 4. All binary hulls have a common grid bound — confirmed

For a face of dimension $d$ choose $`d+1`$ affinely independent vertices and repeat one until the list has length $`k+1`$. If two lists give the same sum, their common average attains every supporting equality for either face. Since all entries are feasible and have positive weight, all entries of the other list must attain the equality as well. Its affine span contains that whole other face. This proves both inclusions, even across different dimensions, for a point or for the whole polytope using the zero objective. Each coordinate sum lies in $`\{0,\ldots,k+1\}`$. Thus $`N(P)\le(k+2)^k`$.

## Verification and scope

[TiedRows.lean](TiedRows.lean) checks the key step of part 3 for an arbitrary finite family of real linear rows. On a weak cone, `propagate` uses $`x-r y`$ with small $`r\gt0`$ to transfer zero gaps. `compress` chooses the bounded index set. `encode` proves that equal codes for feasible inputs give exactly the same tight linear forms dominated by the fixed output on that cone. Apply this with the output after substitution and the forms given by target points. The formal result assumes those rows, linear output and domination. Circuit substitution, passage to the limit, counting, asymptotics and the other three claims are hand proofs. No numerical simulation is needed. Replay from the repository root with Lean 4.19.0.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/check-four
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/TiedRows.lean"
)
```

All three `#print axioms` reports list only `propext`, `Classical.choice` and `Quot.sound`.

**Comparison only.** [Hertrich and Loho, arXiv v4, Theorem 4.1](https://arxiv.org/pdf/2411.03006v4#page=12) bounds virtual extension complexity by four times their network size. Combining that inequality alone with the positive lift bound loses a factor of four in their model. [Lemma 4.4](https://arxiv.org/pdf/2411.03006v4#page=14) gives the Minkowski face identity behind part 2. The review derives both needed face recovery statements directly. I compared the [sprint source notes](../../../../PRIOR-ART.md#faces-constants-and-reuse), the indexed prefix report, semantic results for virtual extension complexity and a sample of citation and reference links for `arxiv:2411.03006`. The local arXiv 316 view ran through 29 December 2026, S2AG CS through 10 November and Crossref links through July. The journal identifier `10.1137/25M180130X` did not resolve in that local citation lookup. No novelty inference follows.

**Next decision.** The logarithm of the target face count has order $`D\log D`$. To exceed this scale by charging several restrictions, bound how often the same physical maximum can serve those restrictions under arbitrary sharing. This review gives no such bound, no lower bound on the negative lift alone and no exclusion of polynomial representations.
