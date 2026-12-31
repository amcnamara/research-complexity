# How large a price can be needed to witness a failure?

**Supervisor result for [signed reuse](../../../../../OBLIGATIONS.md).** On a graph with $N$ price inputs and $A$ physical additions, failures of three full-price tests have integer witnesses with $`O(A+\log(N+1))`$ bits per coordinate. This includes failure of the original parity condition. For the apex-wall test it also gives a positive lower bound on the defect of an approximate Minkowski identity. The dependence on $A$ is necessary in order, even in fixed dimension.

This is a size-dependent constraint on failures. It gives **no exclusion of polynomial size** and no bound on how many prices can be required. The [sprint decision](../../../SPRINT.md) remains **Open**.

## Statements

Use only the $`N\ge1`$ raw signed prices and zero, binary maximum and addition with exact values. All physical gates count once, with arbitrary depth, repetition, fan-out and redesign. In the estimates $A$ counts the addition gates alone. Put

```math
          R=2^A,\qquad B=6N^3R^2,\qquad M=RB.
```

1. **Parity.** Let $C$ be the hull of any nonempty family of distinct binary vectors of dimension $N$. If the output differs from $`h_C`$ modulo two at any integer price, it does so at one of sup norm at most $`M+1`$. This applies directly to $`C_n`$ with all singles and pair products. No restriction on the lattice slack or on which vertices of the graph are responsible is used.
2. **Contact.** Use the setting of [the two wires](contacts.md#three-measurements) with $`N=1+d+\binom d2`$ including the apex. Formal slopes in $U$ have even apex coefficient and those in $V$ have odd apex coefficient. If equality on the prescribed boundary fails, there is an integer boundary price of norm at most $B$ where $`|U-V|\ge1`$. In particular the uniform support discrepancy on boundary prices of unit sup norm is then at least $`1/B`$.
3. **Apex walls.** Use [SUM's smaller test](../tickets/po-sum-centers/sections.md#quantitative-statement), including bypassed maxima with no output requirement. On every generic simple apex wall some physical maximum must expose a nonzero direction. If this fails there is a generic simple wall price of integer coordinates and norm at most $`2NM+N`$ where **all** wire faces are points. Further, with $P$ the sum of the maximum-wire polytopes once each, $C$ the base in the height-zero hyperplane and $K$ the pyramid, any nonempty compact convex $Q$ with $`Q+K\subseteq P+C`$ must then satisfy

```math
         \sup_{\|w\|_\infty=1}
             \big(h_{P+C}(w)-h_{Q+K}(w)\big)\ \ge\ \frac{1}{2M}.
```

This $Q$ denotes an arbitrary candidate in the [summand test](../tickets/po-sum-centers/moves.md#domain-and-derivation). It is unrelated to the free lattice slack in the original problem. The probe for the last inequality can have several tied words.

## The price of one coherent trace

Take the common refinement of the normal fans of **all** wire polytopes. A chamber below is a closed full-dimensional cone of this fan, before adding any auxiliary coordinate cuts. In its interior all wire faces are points. Each wire has a fixed slope there. Use one attaining child at every maximum, consistently for all consumers. Tied children on an open set have the same slope.

The chamber is described by weak inequalities between the chosen and other child slopes at each maximum. Indeed inductively these inequalities make every selected slope maximizing. Conversely, if all selected slopes are maximizing, no rejected child wins strictly. Thus each nonzero comparison row pairs strictly positively with every interior point. At an integer interior point the slack is at least one. Every slope has nonnegative integral entries summing to at most $R$, by induction over the physical additions. Every entry of a comparison row has absolute value at most $R$.

**Simultaneous minor bound.** Every square minor of rows from those comparisons and signed coordinate rows has magnitude at most $R$, independent of the number of selected rows.

Lift the trace with a separate variable for each physical addition. On this trace every other wire is a reference to a raw price, zero or one of these variables. Each comparison is now a difference of two node variables, with zero allowed. Append one constraint row per addition,

```math
                            e_j-e_p-e_q ,
```

where $j$ is its lifted node, $p,q$ the two references and $`e_0=0`$ for the zero node. For the requested minor keep its raw columns and all lifted columns. This square determinant agrees up to sign with the original minor. Eliminate lifted variables in reverse order using the unit pivot of each defining row. This substitutes the actual slope on precisely the retained raw columns.

Split each defining row as $`(e_j-e_p)+(-e_q)`$. By multilinearity there are $`2^A`$ determinants, each of magnitude at most one. Each row now has at most one $+1$ and at most one $-1$. If any row has fewer than two nonzeros, expand there and induct. Otherwise the all-ones vector is killed. This argument spends a factor two just **once** for an addition even when the resulting slope occurs in many rows.

Every chamber is generated by integral vectors of sup norm at most $R$. To prove this also with lineality, intersect it separately with the closed coordinate orthants. These pieces are pointed. Each ray is obtained from $`N-1`$ independent tight rows by cofactors, so an integral generator satisfies the bound, including the empty determinant in dimension one. The combined generators generate the original chamber. For each face, its generators lying on the face generate it, by the supporting equality. The sum of any linearly spanning subset of those generators is in its relative interior. We can take at most $N$. The orthant cuts are used **only** to obtain generators. An artificial cut must never be counted as a physical change.

## A crossing with bounded coordinates

Consider a full-dimensional closed cone $X$ defined by nonzero integral rows $H$ with entries in $`\{-1,0,1\}`$ and inequalities $`H\cdot w\ge0`$. Assume there is an integral strict point $s$ with $`\|s\|_\infty\le1`$. Call a chamber mixed if it meets the interior of $X$ and also has a point outside $X$.

**Claim.** If any chamber is mixed, some chamber has in its interior an integral $`w\in\partial X`$ of norm at most $B$.

Choose a full chamber containing $s$. If it is mixed, take $v$ to be a generator outside $X$ and $u$ to be

```math
           (N^2R+1)s + \text{the sum of a spanning subset of at most }N
                         \text{ chamber generators}.
```

The second term has norm at most $NR$. Hence $u$ is strictly in $X$ and interior to this chamber, of norm at most $`3N^2R`$.

Otherwise start inside that chamber and inside $X$ and travel to an interior point of a mixed chamber still inside $X$. Such endpoints exist by openness and density of the relative interior. Perturb both endpoints slightly so the path crosses facets only in their relative interiors and misses all faces of codimension at least two. The whole segment stays in the interior of $X$. At the first mixed chamber its shared facet with the preceding chamber lies entirely in $X$ and meets the interior of $X$. Take $u$ to be a sum of at most $N$ generators spanning that facet. This relative interior point is strictly in $X$, because no defining inequality of $X$ vanishes on the whole facet. Again take a generator $v$ outside $X$ in the mixed chamber. It is off the shared facet. In both cases **every strictly positive combination of $u,v$ lies in the interior of the chosen chamber**.

Among rows with $`H\cdot v\lt0`$ take a first crossing along $`u+\lambda v`$, minimizing $`(H\cdot u)/(-H\cdot v)`$. Then

```math
                 w=(-H\cdot v)u+(H\cdot u)v
```

lies on the required boundary. Each coefficient is positive and integral. Their upper bounds are $NR$ and $`3N^3R`$ respectively. This proves the claim. The argument needs only one target row in the final combination, even when many tie. It does not charge different chambers together.

## Applying the crossing

**Original parity.** For each target vertex $x$ take its closed winner cone, with rows $`x-y`$ over the other vertices. A strict seed is $`2x-\mathbf1`$. Suppose first some such cone has a mixed chamber. At the resulting price $w$ two winning vertices differ at some coordinate $i$. Put $`z=Rw`$. Both $`z+e_i`$ and $`z-e_i`$ are in the same closed graph chamber as $w$. Each nonzero comparison has slack at least $R$ at $z$, and changing one coordinate by one consumes at most that much.

The graph outputs at these two prices differ by twice one integral coefficient. The true supports differ by exactly one. Indeed one winning vertex has bit one, another has bit zero, and no coordinate exceeds one or falls below zero. At least one price fails parity. This includes the possibility $w=0$ if the entire space is one linear chamber.

Otherwise each full chamber lies in a single closed winner cone, by choosing an interior price with a unique target vertex. If parity fails, choose such a chamber whose closure contains a failure. Its slope differs from the target vertex modulo two at some coordinate $i$. Express $`e_i`$ as a real combination of $N$ independent integral chamber generators of norm at most $R$. Subtract even integer multiples of those generators until **all coefficients** are in $`[0,2)`$. The resulting vector is integral, still congruent to $`e_i`$ modulo two and in the chamber, of norm at most $2NR$. It witnesses the discrepancy. This also covers a one-vertex target.

**Apex contacts.** Write $`e=(1,0)`$ for the apex, $`c_x=(0,p(x))`$ for the base vertices, $`X=\{w:(e-c_x)\cdot w\ge0\text{ for all }x\}`$. A strict seed is $e$. Append one maximum between $U$ and $V$ for the fan argument. It adds no addition. On the interior of any chamber the two wires have different slopes by formal height parity, so their values are unequal there. Otherwise the nonzero linear difference would change sign in the chamber, contradicting linearity of the appended maximum.

If a chamber is mixed for $X$, the crossing price therefore violates the contact. If none is mixed, $X$ is covered by full chambers contained in it, first on its interior and then by closedness and finiteness. Any boundary failure belongs to such a chamber. The active defining row of $X$ cuts out a face there. The linear difference cannot vanish on all generators of the face, so one of norm at most $R$ witnesses failure. In each case integer values separate by at least one.

**Apex walls and uniform error.** Here there is no appended comparison. If the wall requirement fails at a generic simple price, every physical maximum has a point face. So does every addition by induction. The price is interior to a graph chamber, hence a mixed one for $X$. Take the crossing $w$ and again put $`z=Rw`$. The whole segment $`[z-e,z+e]`$ is in the same closed chamber. The support of $P+C$ is affine along this segment, since $C$ is at height zero. The support of $K$ has second difference exactly one there. Adding the support of any convex $Q$ cannot decrease that second difference. By the inclusion at the two ends,

```math
                       2\big(h_{P+C}(z)-h_{Q+K}(z)\big)\ge1 .
```

If $z=0$ this precludes such a $Q$. Otherwise normalize and use $`\|z\|_\infty\le M`$. This proves the uniform bound.

To get a **simple** wall price, choose any tied base vertex $`c_x`$ at $w$. Give the base coordinates the vector $`t=2p(x)-\mathbf1`$ and set $`b=(p(x)\cdot t,t)`$. This price ties the apex and just that word. At $`2Nz+b`$ each previously strict graph comparison stays strict, since its slack before adding $b$ is at least $2NR$ and its change is at most $`(2N-2)R`$ by the coordinate bound. The resulting price has the claimed norm, ties just that word with the apex, and all wire faces are still points. It is generic in the sense of exposed wire differences. No assertion about incidental ties between losing formal terms is needed.

## How much dependence on additions is necessary?

Here is a fixed-dimensional failure test. For two base prices $x,y$ and $`k=2^t`$ with $`t\ge0`$ integral, examine

```math
  p=\max(0,x),\qquad q=\max(y,kx),\qquad
  h=p+q,\qquad g=\max(x+q,p+y).
```

It uses $t$ doublings and constant further cost. The discrepancy

```math
  h-g=\min(p-x,q-y)
```

is nonnegative. It can be positive only for $`x\lt0,\ y\lt kx`$, so it vanishes at every integral price with $`|y|\le k`$. It equals one at $`(-1,-k-1)`$. In fact $`(k+1)(h-g)\le |y|`$ since in the positive case $`x\le -(h-g)`$ and $`y\le kx-(h-g)`$.

* For a supplied valid parity graph on a fixed length with two base fields, adding $h+g$ passes all the bounded tests and flips parity at the displayed price. This uses that $`h+g\equiv h-g\pmod 2`$.
* For a supplied exact two-wire contact, add $h$ to one wire and $g$ to the other. Formal height parities are unchanged. The new discrepancy on the boundary is uniformly at most $`1/(k+1)`$ on the unit box, yet is nonzero. For the displayed price use two singleton fields with the rest zero and the apex at zero.
* For the smaller direction test take the fixed two-bit fixture with base fields $x,y,u$ and apex price $a$. Inspect the three comparisons of $a$ with $x,y,x+y+u$ and the comparison of $a+g$ with $h$, including their predecessors. At every bounded integer contact the three nonempty words have their required directions whenever tied. At an empty-word contact $a=0$ with $h=g$, the exposed faces of $h,g$ have a common slope, since either $p=x$ or $q=y$. Thus the last comparison exposes the apex direction. Yet at $`(a,x,y,u)=(0,-1,-k-2,-1)`$ every comparison is strict, and the empty word ties the apex alone. This is a test of exposed directions, with no required output.

Hence these failures can remain invisible up to $`2^{A-O(1)}`$ at fixed dimension. No optimal constant in the exponent is claimed.

## Scope, comparisons and verification

The [earlier anchor certificate](anchor.md#an-integer-certificate-for-a-missed-patch) at `2de14f5184095ff3a06eb16240f82d47e2ebc864` uses an entrywise determinant estimate for a **specified** patch. Here the lift bounds all trace minors simultaneously. Passing to a first mixed chamber can change the word and the patch. The argument gives a witness of **some** failure. The [two-coordinate determinant charge](../tickets/po-glue-cuts/coincidence.md#one-price-forces-both-large-coordinates) cites the classical determinant method. The additional steps here are the lift for many differences with arbitrary reuse, the common-fan crossing and the quantitative defect.

SUM's [contemporaneous bound](../tickets/po-sum-centers/bits.md) at `c096c57b2d569f993d4b0751c5f5b202f20c0269` also charges each physical addition once. SUM keeps the same signed face or wall and the whole pattern of strict and tied choices. Its bit estimate has coefficient one on $A$ plus $`O(N\log(N+1))`$. The proof here uses incidence rows to avoid expanding each comparison separately. By allowing a different failed wall we replace the dimension term by a logarithm, with larger constants on $A$. We also treat contact, uniform error and parity. The argument here does not give this logarithmic dimension term for a prescribed failed signed face.

At `a5212dfa01c92cd1208273cc42be64cbfc9664af`, SUM's [bounded-price counterexample](../tickets/po-sum-centers/rays.md) fixes a budget **before** the graph. Its [uniform approximation](../tickets/po-sum-centers/precision.md#consequence-for-the-exact-summand-test) also fixes the tolerance in advance. The bounds here depend on the resulting graph. They leave open the first missing size implication, a superpolynomial cost of covering all approaches with shared predecessors or of maintaining the contact after arbitrary redesign. A linear bit requirement in the number of additions cannot by itself give that implication.

[Exact tests](trace_budget.py) verify 2,700 lifted minors with 10,800 incidence terms, 1,640 apex crossings including 311 with multiple tied words, 1,569 opposite unit tests, 2,112 parity representatives and 132,880 control pairs. [Lean](TraceBudget.lean) checks the determinant bound given the row-splitting tree with incidence leaves, the crossing arithmetic, slack, opposite parity, the loss inequality and the thin example. The lift, incidence interpretation, polyhedral paths, cone generation, rounding and applicability to physical graphs remain written proofs. Independent review and priority are open. No class consequence follows.

```sh
r=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/reports
python3 -B "$r/trace_budget.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$r/TraceBudget.lean")
node graph/github_math.cjs "$r/trace-budget.md"
```
