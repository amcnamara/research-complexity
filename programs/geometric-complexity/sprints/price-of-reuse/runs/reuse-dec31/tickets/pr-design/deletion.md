# How many columns can survive a failed cut?

**DESIGN · [recourse](../../../../../../OBLIGATIONS.md) · author deductions.** For the [price of reuse](../../../../SPRINT.md), the proposed design bound on physical payments never exceeds a direct count of incidences. Even a change of basis leaves a rank ceiling from any cut, **plus the rank of the actual payments missed by its edges**. That last term can retain full rank at arbitrarily small total mass. The unrestricted decision stays open.

## One matrix throughout

Take any exact pair of real affine lifts of a nonempty polytope $Q$ and $`R=Q+C_n`$ with $`a,b`$ physical inequalities, allowing free equations, unbounded fibers and all redesigns. Here $`C_n`$ is the convex hull of the binary singles and pair products in dimension $`D=n(n+1)/2`$. Fix any finite collection of legal switches. Keep the witnessing positive positions, target words, end payments and all lifted columns. For each start price $`w_e`$ fix the optimal negative multipliers $`\beta_e`$ and let $`z(q_f)`$ be the physical slacks at the chosen lift over end optimizer $`q_f`$. Use each indexed column across **every** price. With $`d_w(q)=w\cdot q-\min_{v\in Q}w\cdot v`$ we have

```math
 A_{ef}=d_{w_e}(q_f)=\sum_{\ell=1}^a\beta_{e\ell}z_\ell(q_f),
 \qquad P_{\ell e}=\pi_{e\ell}=\frac{\beta_{e\ell}z_\ell(q_e)}{A_{ee}}.
```

All terms are nonnegative by lift duality. The diagonal is positive by the original demand. Thus $P$ has unit column sums. The affine rank ceiling $`D+1`$ on $A$ does not bound the rank of $P$ by this argument. The latter matrix has only $a$ rows. A point $Q$ admits no positive demand here, and the positive lift then represents a translate of $`C_n`$.

## Exact comparison with the design theorem

Use [Dvir, Saraf and Wigderson, v1, 2 November 2012, p. 2, Definition 1.1 and Theorem 1.3](https://arxiv.org/pdf/1211.0330v1#page=2), over the complex numbers (real matrices have the same rank). The [journal publication](https://doi.org/10.1017/fms.2014.2) appeared in 2014. We compare the v1 statement as an external result. Neither our ceiling on its expression nor the cut argument needs its proof.

Keep rows $U$ and columns $E$ of $P$. Write $`M=|U|`$, $`N=|E|`$, both positive. On this very submatrix let $`S_e=\{\ell\in U:P_{\ell e}>0\}`$ and set

```math
 q=\max_{\ell\in U}|\{e\in E:\ell\in S_e\}|,\qquad
 k=\min_{e\in E}|S_e|,\qquad
 t=\max_{e\ne f\in E}|S_e\cap S_f|.
```

Use overlap zero for a singleton column. The symbols $`q,k,t`$ here are the design parameters only. This computes the tight row, column and pair parameters together. Empty columns must be discarded to apply the positive $k$ bound. Renormalizing a surviving column leaves all three parameters unchanged. A lower bound on *distinct recipients over a list* need not give even two recipients at any one column.

For $`k\ge1`$ the quoted theorem gives

```math
 a\ge M\ge\mathrm{rank}(P[U,E])\ge
 F=\frac{N}{1+q(q-1)Mt/(Nk^2)}
 \ge N-\frac{Mtq(q-1)}{k^2}.
```

But $`Nk\le Mq`$ by counting nonzeros. If $`q>1`$ a row meets two columns, so $`t\ge1`$. Also $`k+(q-1)t\ge q`$ when $`q=1`$. Consequently

```math
 F\le\frac{Nk}{k+(q-1)t}\le\min\{N,Nk/q\}\le M\le a.                 \qquad (1)
```

The direct incidence bound already suffices whenever the proposed expression would win. Using weaker parameters cannot increase $F$. When all $N$ columns use every one of $L$ identical recipients and no others, with $`N\ge2`$, one has $`(M,q,k,t)=(L,N,L,L)`$, so $`F=1`$ even if their values differ. Deleting those $L$ rows loses all columns. With uniform payments the rank is exactly one.

An invertible left map of the entire matrix preserves its rank and the physical upper bound $a$. If arbitrary basis choice after seeing the data is allowed, any $r$ independent columns can be mapped to the first $r$ coordinate vectors by extending them to a basis. This gives the design $`(1,1,0)`$ on those columns. Conversely any retained submatrix after any linear row map has rank at most that of $P$. Thus the best rational certificate with unrestricted basis and column choice equals ordinary rank (zero by convention for an empty collection). Coordinates in such a basis need not be physical positions. A different lift requires a fresh argument with its own costs.

## What the cut misses

Let $X$ be a set of positive sources, $`E_X`$ their comparisons, $H$ **any** set of physical recipients. Write $`\bar H`$ for its complement on the selected rows. On a physical submatrix $P$ as above, any further row map $`U'`$ satisfies

```math
 \mathrm{rank}(U'P)
 \le |E\setminus E_X|+|H|+
          \mathrm{rank}\big(P[\bar H,E_X]\big).                      \qquad (2)
```

Delete the other columns, losing rank at most their number, then the named rows, losing rank at most their number. The row map cannot increase the original rank. The last term is at most the number of columns in $`E_X`$ with a strictly positive contribution outside $H$. In particular deleting $H$ kills **exactly** the columns supported inside $H$, with surviving sums $`1-\sum_{\ell\in H}\pi_{e\ell}`$ when starting on the whole physical list.

For the sprint cut with $I$ sources, cap $L$ on each and cap $`B\ge1`$ on recipients, first select at most $L$ comparisons per source. Take $H$ to be the graph neighbors of $X$. Its size is at most $`\sum_\ell\min\{B,d_X(\ell)\}`$. Thus the first two costs in (2) fit the value of **this particular cut**. If the graph covers all nonzeros on the chosen comparisons, the last term vanishes. A failed cut for a graph of large assigned amounts need not have this property. With more than $L$ columns per source one must also pay the actual excess outside $X$. No conclusion for a different split or collection of comparisons follows. This applies to any supplied cut, with no reliance on an unpublished selection.

For example, use $`A=M_0\mathbf1\mathbf1^\top+I_N`$ with one shared factor and $N$ singleton factors, $`M_0>1`$. This full negative table is realized on the cube $`[0,1]^{N+1}`$ at costs $`2(N+1)`$ by taking prices $`M_0 e_0+e_i`$ and columns $`e_0+e_j`$ (coordinate vectors). The columns minimize the negatives of those same respective prices. Deleting the shared row leaves $`(1+M_0)^{-1} I_N`$ of rank $N$, however small its entries. This is a negative-table control in dimension $`N+1`$, without a register or positive-side claim.

### Common additions preserve an exact escape

For the product lift of a common summand $Z$ added to both bodies, use the old prices, old choices and an optimizing $Z$ point at each end. The price sequence must implement the intended minima also on $Z$. Take product positive columns consisting of the old translated preimage and that same added lift. At each end the added component pays zero there, so every old retained positive witness survives (the new threshold is no higher). Keep the original multiplier orders for those uses. If $`B_{ef}`$ is the full added table, product dual certificates give $`A'=A+B`$ and

```math
 P'[\text{old},E]=P\,\mathrm{diag}\left(\frac{A_{ee}}{A_{ee}+B_{ee}}\right)_{e\in E}.   \qquad (3)
```

For these old switches every scale is positive. Every old entry survives deletion of **all** new rows, with identical support and rank. All former demand splits remain feasible in raw units. Added terms can pay almost all the normalized mass. This is compatible with (3), including for the large common segments proposed by REGISTER, ENERGY, CYCLE and RED. Product costs increase by twice the chosen size for $Z$. Equation (3) concerns inherited switches and product witnesses only. Selecting new positive witnesses or replacing either presentation may change the conclusion.

[Ordinary padding](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md) at `9a6915411e271543cc4797fdfd0969ec83aba1d9` gives $`Q+R,2R`$ at total cost at most $`a+2b`$ using a scaled positive output. This can exceed the finite cap. The scaled presentation is different from a product with two positive copies. The old negative block still scales as in (3) for the same prices and end decompositions, but positive witnesses must be checked again for the scaled lift. Under any redesign (1) and (2) apply to its own actual payments.

The [crossed-zero ceiling](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-dual/packing.md) at `cfa743b5c00cb39f33df80df8afdfb892c67c53c` concerns adding logarithmic cover costs under intergroup zeros. Here no such sum is taken. The [changing partners](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-partners/midpoints.md) at `5a8294a4310366f74885b3b86eb1f2d6d132784d` allow one shared payer to face disjoint destinations at two prices. Our sets $`S_e`$ are computed independently at each occurrence. We never transport a split as prices change. The [common-addition stress](../../../../../simultaneous-failure/runs/failure-dec31/reports/2026-12-31-113034-separated.md) at `55c00c3a1a8808b606add2e417e9718e2b0c3c2f` uses special representatives for a selector test. Its large demands give no bound on recipient reuse or on the residual in (2).

## Checks and limits

[Lean](Deletion.lean) at 4.19.0, trust zero, checks (1)'s comparison with $`Nk/q`$ from the incidence and overlap hypotheses, the scalar rescaling, column deletion and the general real block inequality (2) after any left map. All four declarations print only `propext`, `Classical.choice` and `Quot.sound`. The incidence hypotheses, geometric applications and attribution are by hand. No independent review.

[Exact arithmetic](deletion.py) tests all binary patterns of positive sizes through three by three (441 without zero columns, 37,448 cuts overall), and the tiny-term control. The reciprocal uniform energy in sprint (2) for order $s$ is one on all ones, $s$ on identity, and $`s/(1+(s-1)/s^2)\ge s/2`$ for unit diagonal and constant $`1/s`$ off it. The directed three-cycle control has reciprocal energy one. These are algebra tests.

```sh
d=programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-design
python3 -B "$d/deletion.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Deletion.lean")
node graph/github_math.cjs "$d/deletion.md"
```

I checked the v1 theorem directly, searched the program and local history indexes for design rank and multiplier support (local semantic index flagged stale), and checked the offline academic graph for both arXiv:1211.0330 and the journal DOI. An abstract scan hit a resource limit. The title search resolved the same paper under both identifiers. Each seed returned 26 incoming and zero outgoing S2AG links and one each way under Crossref. Coverage includes S2AG CS of 10 November 2026 (citing years since 2020), Crossref to arXiv of July 2026 and arXiv release 316 with updates through 29 December 2026. Historical and cross-field coverage is incomplete. Priority remains open.

For JOINT the exact remaining term is $`P[\bar H,E_X]`$ in (2). On the same columns the whole contributions of $H$ must still be included in both the negative table and the translated positive readings. The identity $`T=S+H_{\mathrm{target}}`$ does not license deleting their contributions from a nonnegative factorization of $T$. Neither (1) nor (2) forces surviving independent comparisons of order $`\omega(D\log D)`$ for every cheap pair.
